"""A second look at a summary, section by section, against the whole report.

The summary of a long report is written a section at a time, each from the claims of
that section. Its writer cannot see that the report says otherwise elsewhere: that a
later phase finished what an earlier one calls pending, or that a number is given
differently in another table. Judged blind after the outline rework, the summaries of
the two longest reports still scored 4 to 5.5 of 10 on fidelity, and a reader given
the whole report beside one of them listed 91 such statements.

``look`` gives one session the whole report and one section, and that session lists
the statements the report as a whole contradicts or supersedes. Each faulted section
then goes through the ordinary section edit, with those objections as its instruction,
the gate of ``edit_section`` and the other vendor's review. A section whose edit is
refused keeps its text.
"""

from __future__ import annotations

from pathlib import Path

from beril_wiki.kb import index, pages
from beril_wiki.kb.store import Busy, Store, checkout_lock, sha256
from beril_wiki.kb.tools import FORWARD
from beril_wiki.kb.workflow import (
    Config,
    Launch,
    Runner,
    Stop,
    run_records,
    run_targets,
    target_key,
    unfinished,
)

# Characters of the report one session is shown, and the shortest section worth a look.
REPORT_CHARS = 320_000
WORDS = 40
SKIP = (*FORWARD, "Slots Into", "Figures", "Data files, notebooks and scripts")
INSTRUCTION = (
    "A reader who had the whole report beside this section found the statements below "
    "wrong for the report as a whole. Correct each one and change nothing else. Where a "
    "statement gives a state of the work that held at an earlier phase, say when it held "
    '("At Phase 2 the report deferred ...") or cut it. Where the report gives another '
    "value elsewhere, name the part of the report this section's value comes from, or "
    "cut the sentence. Write no value and no fact that the claims of this section do "
    "not hold. List in `dropped` every figure or citation you remove.\n"
)


def sections_of(store: Store, page_id: str) -> list[tuple[str, str]]:
    """The sections of a summary that state evidence: ``[(section id, body)]``."""
    parsed = pages.parse(store.page_path(page_id).read_text(encoding="utf-8"))
    out = []
    for section in parsed.sections:
        if section.heading.strip() in SKIP or len(section.body.split()) < WORDS:
            continue
        anchor = section.anchor or pages.LEAD
        out.append((f"{page_id}#{anchor}", section.body))
    return out


def section_claims(store: Store, section: str) -> dict:
    page_id, _, anchor = section.partition("#")
    return dict(store.sidecar(page_id)["sections"].get(anchor, {}).get("claims", {}))


def keep_links(store: Store, section: str, before: dict) -> None:
    """A correction changes a few sentences, and its editor lists the claims of those.
    The rest of the section still rests on the claims it rested on, so they stay
    linked: recorded as the editor listed them, one section went from 40 claims to 3."""
    page_id, _, anchor = section.partition("#")
    sidecar = store.sidecar(page_id)
    entry = sidecar["sections"].get(anchor)
    if entry is None:
        return
    entry["claims"] = dict(sorted({**before, **entry.get("claims", {})}.items()))
    store.write_sidecar(page_id, sidecar)


def brief(section: str, body: str, title: str, report: str) -> str:
    # The report first: the sessions of one page then share a long cached prefix.
    return "\n".join(
        [
            f"REPORT ({title})",
            report,
            "",
            f"Section under review: {section}",
            f"sha of the section: {pages.body_sha(body)}",
            "",
            "SECTION",
            body,
        ]
    )


def look(root: Path, page_ids: list[str], config: Config, launch: Launch | None = None) -> dict:
    """Check named summaries against their reports and correct what is faulted."""
    store = Store(root)
    config.check()
    wanted = list(dict.fromkeys(p.removesuffix(".md") for p in page_ids))
    unknown = [
        p for p in wanted if not p.startswith("summaries/") or not store.page_path(p).exists()
    ]
    if unknown:
        raise Stop(f"look reads summaries that exist; not one: {', '.join(unknown)}")
    try:
        with checkout_lock(root):
            subject = sha256("|".join(sorted(wanted)))[:10]
            # Resumed only for the same text: a verdict is about the section it read.
            pin = sha256(
                "".join(store.page_path(p).read_text(encoding="utf-8") for p in sorted(wanted))
            )
            runner = Runner(root, config, "look", subject, launch, pin)
            try:
                return _look(runner, wanted)
            except Stop as exc:
                return runner.finish("stopped", reason=str(exc))
    except Busy as exc:
        raise Stop(str(exc)) from None


def _look(runner: Runner, wanted: list[str]) -> dict:
    summary, result, targets = read_and_correct(runner, wanted)
    if summary.get("unsettled"):
        return runner.finish("stopped", **summary, reason=summary["unsettled"])
    # Figures are placed by the hash of the page they sit on.
    summary["records"] = run_records(runner, "", "refresh", result, targets, stages=("figures",))
    why = unfinished(runner, result, summary["records"])
    if why:
        return runner.finish("stopped", **summary, reason=why)
    return runner.finish("done", **summary)


def read_and_correct(runner: Runner, wanted: list[str]) -> tuple[dict, dict, list[dict]]:
    """Read every evidence section of the named summaries against its report and put
    the faulted ones through a correction. Returns the counts, the outcome of the
    corrections and their targets; ``unsettled`` in the counts says why to stop."""
    from beril_wiki.kb import compile as compiler

    store = runner.store
    todo: list[tuple[str, str, str, str]] = []
    # Planned once: the pin is taken before any edit, and an edit changes the page.
    plan = runner.step(
        "look-sections", lambda: {p: [list(s) for s in sections_of(store, p)] for p in wanted}
    )
    for page_id in wanted:
        source = page_id.partition("/")[2].removesuffix("__REPORT")
        report = store.source_text(source)[:REPORT_CHARS]
        title = compiler.report_title(store, source)
        todo += [(section, body, title, report) for section, body in plan[page_id]]
    seen: list[str] = []

    def checked(item: tuple[str, str, str, str]) -> dict:
        section, body, title, report = item

        def make() -> dict:
            task = {
                "section": section,
                "sha": pages.body_sha(body),
                "candidate": body,
                "quoted": True,
            }
            try:
                reviewed, run = runner.dispatch(
                    f"look-{target_key(section)}",
                    "findings_review",
                    task,
                    brief(section, body, title, report),
                    tools="verdict",
                    skill="wiki-report-check",
                )
            except Stop as exc:
                return {"status": "budget", "detail": str(exc)}
            verdict = reviewed.reviews.get(section)
            if verdict is None:
                return {"status": "failed", "detail": run.error or "no verdict"}
            if verdict["verdict"] == "accept":
                return {"status": "clean"}
            return {"status": "faulted", "objections": verdict["objections"]}

        outcome = runner.step(f"look-{section}", make)
        seen.append(section)
        runner.stage("sections read against the report", len(seen), len(todo))
        return outcome

    runner.stage("sections read against the report", 0, len(todo))
    outcomes = compiler.each(runner, todo, checked)
    counts: dict[str, int] = {}
    for outcome in outcomes:
        counts[outcome["status"]] = counts.get(outcome["status"], 0) + 1
    summary = {
        "sections": len(todo),
        "read": counts,
        "objections": sum(len(o.get("objections", [])) for o in outcomes),
    }
    empty: dict = {"outcomes": {}, "queued": 0, "sections": []}
    if runner.halted or counts.get("budget") or counts.get("failed"):
        why = compiler.unsettled(runner, "sections read against the report")
        return summary | {"unsettled": why}, empty, []
    targets = [
        {
            "section": section,
            "claims": [],
            "withdrawn": [],
            # A correction is exacting work on accepted text: the writer's model.
            "role": "write",
            "instruction": INSTRUCTION
            + "\n".join(f"- {o.get('quote', '')!r}: {o['problem']}" for o in outcome["objections"]),
        }
        for (section, _, _, _), outcome in zip(todo, outcomes, strict=True)
        if outcome["status"] == "faulted"
    ]
    db = index.connect(runner.root)
    try:
        claims_by_id = {r["id"]: dict(r) for r in db.execute("SELECT * FROM claims")}
    finally:
        db.close()
    runner.stage("corrections", 0, len(targets))
    linked = {str(t["section"]): section_claims(store, str(t["section"])) for t in targets}
    result = run_targets(runner, None, targets, claims_by_id) if targets else empty
    with runner.lock:
        for outcome in result["sections"]:
            if outcome["status"] == "accepted":
                keep_links(store, outcome["section"], linked[outcome["section"]])
    summary |= {"corrections": result["outcomes"], "sections_edited": result["sections"]}
    why = unfinished(runner, result)
    return (summary | {"unsettled": why} if why else summary), result, targets
