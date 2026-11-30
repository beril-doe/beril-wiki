"""Bring evidence together once the page list is settled.

The page list is merged from each report's proposals topic by topic, and a report's
claims are routed in one session against every page. Measured on the first full
compile, that left a concept page citing a median of 2 reports where the deployed
wiki's cited 9, a third of the concept pages citing one report, and 129 pairs of concept
pages sharing most of their reports and their title words, two thirds of them in
different topics. A concept page is where reports meet, so three bounded steps follow
the routing:

1. ``merge_jobs``: concept pages that share reports and title words are shown to a
   model together, across topics, to be merged or told apart. A reviewer of the other
   vendor reads each merge; one it faults is not made.
2. ``compile.route_jobs`` routes a long report in parts (the longest report had 28% of
   its claims on a page; its one routing session read 1,909 claims against 551 pages).
3. ``gather_jobs``: each concept page is shown the claims of other reports that match
   its subject by words and takes the ones that are direct evidence.

``gather`` runs the three on a wiki that exists and names the pages whose evidence
changed; ``rewrite`` then writes those again. A compile runs them before it writes.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from typing import Any

from beril_wiki.kb import index, jobs, pages
from beril_wiki.kb.store import DIGESTS, Busy, Store, checkout_lock, sha256, write_jsonl, write_text
from beril_wiki.kb.tools import Rejected, fts_query
from beril_wiki.kb.workflow import Config, Launch, Runner, Stop

# Pages one merge decision reads, and claims shown for each.
CLUSTER = 8
SHOWN = 8
# Candidate claims one page is shown, how many one report may supply, and how many
# the page may take.
SHORTLIST = 40
PER_REPORT = 8
TAKE = 15
STOPS = frozenset("the of in and for to a vs with on by from across versus as its".split())


def _compile():
    from beril_wiki.kb import compile as compiler

    return compiler


def decisions(store: Store) -> dict:
    """Merges made and pairs told apart, so neither is asked about twice."""
    path = store.dir / "merges.json"
    if not path.exists():
        return {"merged": {}, "distinct": []}
    return json.loads(path.read_text(encoding="utf-8"))


def fed(store: Store, sources: list[str]) -> dict[str, list[dict]]:
    """Route rows by page."""
    compiler = _compile()
    out: dict[str, list[dict]] = {}
    for source in sources:
        for row in compiler.routes(store, source):
            out.setdefault(row["page"], []).append(row)
    return out


def near_pairs(listed: dict[str, dict], by_page: dict[str, list[dict]], told: dict) -> list[tuple]:
    """Concept pages that share at least half of their project reports and two title
    words: the rule ``check.duplicate_concepts`` warns by, read from the routing table."""
    apart = {frozenset(pair["pages"]) for pair in told["distinct"]}
    info = []
    for page_id, page in sorted(listed.items()):
        if page["kind"] != "concepts":
            continue
        reports = {r["claim"].split(":")[0] for r in by_page.get(page_id, [])} - set(DIGESTS)
        words = set(page_id.split("/", 1)[1].split("-")) - STOPS
        info.append((page_id, reports, words))
    out = []
    for n, (a, ra, wa) in enumerate(info):
        for b, rb, wb in info[n + 1 :]:
            if frozenset({a, b}) in apart or not (ra and rb):
                continue
            if len(ra & rb) / len(ra | rb) >= 0.5 and len(wa & wb) >= 2:
                out.append((a, b))
    return out


def clusters(pairs: list[tuple]) -> list[tuple[list[str], list[tuple]]]:
    """Linked pairs as groups of at most ``CLUSTER`` pages, each with its pairs. A pair
    that would make a group too large waits for the next run."""
    groups: list[tuple[list[str], list[tuple]]] = []
    where: dict[str, int] = {}
    for a, b in pairs:
        ia, ib = where.get(a), where.get(b)
        if ia is None and ib is None:
            where[a] = where[b] = len(groups)
            groups.append(([a, b], [(a, b)]))
        elif ia is not None and ib is not None:
            if ia == ib:
                groups[ia][1].append((a, b))
        else:
            at = ia if ia is not None else ib
            new = b if ia is not None else a
            if at is not None and len(groups[at][0]) < CLUSTER:
                where[new] = at
                groups[at][0].append(new)
                groups[at][1].append((a, b))
    return groups


def merge_job(
    store: Store,
    members: list[str],
    pairs: list[tuple],
    listed: dict[str, dict],
    by_page: dict[str, list[dict]],
    claims: dict[str, dict],
) -> jobs.Job:
    compiler = _compile()
    tag = {page_id: f"K{n + 1}" for n, page_id in enumerate(members)}
    of = {t: page_id for page_id, t in tag.items()}
    most = compiler.PASS * compiler.MAX_PASSES["concepts"]

    def check(record: dict) -> dict:
        problems: list[str] = []
        merges: list[dict] = []
        joined: dict[str, int] = {}
        for item in record.get("merges") or []:
            if not isinstance(item, dict):
                problems.append("each merge is an object with keep, fold, title and scope")
                continue
            keep = str(item.get("keep", "")).strip()
            fold = [str(f).strip() for f in item.get("fold") or []]
            ids = [keep, *fold]
            title = " ".join(str(item.get("title", "")).split())
            scope = " ".join(str(item.get("scope", "")).split())
            where = f"merge of {', '.join(ids)}"
            if any(i not in of for i in ids) or not fold or len(set(ids)) != len(ids):
                problems.append(f"{where}: keep and fold are different page tags of the list")
                continue
            if any(i in joined for i in ids):
                problems.append(f"{where}: a page is in one merge at most")
                continue
            if not 3 <= len(title) <= 110:
                problems.append(f"{where}: title must be 3 to 110 characters")
            if not 20 <= len(scope) <= 300:
                problems.append(f"{where}: scope must be one sentence of 20 to 300 characters")
            held = {r["claim"] for i in ids for r in by_page.get(of[i], [])}
            if len(held) > most:
                problems.append(
                    f"{where}: the page would hold {len(held)} claims; the limit is {most}"
                )
            for i in ids:
                joined[i] = len(merges)
            merges.append({"keep": keep, "fold": fold, "title": title, "scope": scope})
        apart: list[dict] = []
        for item in record.get("distinct") or []:
            ids = (
                [str(i).strip() for i in (item.get("pages") or [])]
                if isinstance(item, dict)
                else []
            )
            why = " ".join(str(item.get("why", "")).split()) if isinstance(item, dict) else ""
            if len(ids) != 2 or any(i not in of for i in ids):
                problems.append("distinct: pages are two page tags of the list")
                continue
            if not 15 <= len(why) <= 240:
                problems.append(
                    f"distinct {ids[0]}, {ids[1]}: why is one sentence of 15 to 240 characters"
                )
            apart.append({"pages": ids, "why": why})
        told = {frozenset(a["pages"]) for a in apart}
        for a, b in pairs:
            ta, tb = tag[a], tag[b]
            together = ta in joined and joined.get(ta) == joined.get(tb)
            if not together and frozenset({ta, tb}) not in told:
                problems.append(
                    f"{ta} and {tb} are listed as a pair: merge them or say under distinct "
                    "what separates them"
                )
            if together and frozenset({ta, tb}) in told:
                problems.append(f"{ta} and {tb} are both merged and called distinct")
        if problems:
            raise Rejected("the decision fails its checks", problems[:20])
        return {"merges": merges, "distinct": apart}

    def publish(record: dict) -> None:
        apply(store, record, of)

    def fallback(last: dict | None, objections: list[dict]) -> dict:
        if last is None:
            return {"merges": [], "distinct": []}
        said = " ".join(f"{o.get('quote', '')} {o.get('problem', '')}" for o in objections)

        def faulted(ids: list[str]) -> bool:
            return sum(bool(re.search(rf"\b{i}\b", said)) for i in ids) >= 2

        # A merge the reviewer faulted is not made, and what it did not fault stands.
        return {
            "merges": [m for m in last["merges"] if not faulted([m["keep"], *m["fold"]])],
            "distinct": [d for d in last["distinct"] if not faulted(d["pages"])],
        }

    listing = []
    for page_id in members:
        page = listed[page_id]
        rows = by_page.get(page_id, [])
        reports = sorted({r["claim"].split(":")[0] for r in rows})
        shown = compiler.spread([claims[r["claim"]] for r in rows if r["claim"] in claims], SHOWN)
        listing.append(
            {
                "page": tag[page_id],
                "title": page["title"],
                "scope": page["description"],
                "topic": page.get("topic", ""),
                "reports": reports,
                "claims": len(rows),
                "evidence": [f"[{c['id'].split(':')[0]}] {c['text']}" for c in shown],
            }
        )
    return jobs.Job(
        stage="merge",
        key=f"merge/{sha256('|'.join(members))[:12]}",
        pack={"pages": listing, "pairs": [[tag[a], tag[b]] for a, b in pairs]},
        check=check,
        publish=publish,
        writer="curate",
        reviewer="review",
        skill="wiki-merge",
        review_skill="wiki-merge-review",
        fallback=fallback,
    )


def apply(store: Store, record: dict, of: dict[str, str]) -> None:
    """Make the merges of one decision: the kept page takes the folded pages' claims,
    names and links, and the folded pages go. Safe to run again."""
    compiler = _compile()
    told = decisions(store)
    listed = compiler.catalog(store)
    moved: dict[str, str] = {}
    for merge in record["merges"]:
        keep = of[merge["keep"]]
        folded = [of[f] for f in merge["fold"]]
        if keep not in listed:
            continue
        page = listed[keep]
        names = {page["title"], *page.get("aliases", [])}
        reports = set(page.get("reports", []))
        for old in folded:
            gone = listed.pop(old, None)
            if gone:
                names |= {gone["title"], *gone.get("aliases", [])}
                reports |= set(gone.get("reports", []))
            moved[old] = keep
        page["title"], page["description"] = merge["title"], merge["scope"]
        page["aliases"] = sorted(names - {merge["title"]})
        page["reports"] = sorted(reports)
    # The ledger first: whatever stops after this, ``settle`` finishes from it.
    told["merged"] |= moved
    known = {frozenset(d["pages"]) for d in told["distinct"]}
    for item in record["distinct"]:
        ids = sorted(of[t] for t in item["pages"])
        if frozenset(ids) not in known:
            told["distinct"].append({"pages": ids, "why": item["why"]})
    told["distinct"].sort(key=lambda d: d["pages"])
    write_text(store.dir / "merges.json", json.dumps(told, ensure_ascii=False, indent=1) + "\n")
    if moved:
        path = store.dir / "catalog.json"
        whole = json.loads(path.read_text(encoding="utf-8"))
        whole["pages"] = listed
        write_text(path, json.dumps(whole, ensure_ascii=False, indent=1) + "\n")
        settle(store)


def settle(store: Store) -> None:
    """Finish every merge on record: the folded page out of the catalog, its routes,
    links, files and topic membership moved to the page that took it in. Each step is
    safe to repeat, so a merge a stop cut short is completed by the next run."""
    moved = decisions(store)["merged"]
    if not moved:
        return
    path = store.dir / "catalog.json"
    whole = json.loads(path.read_text(encoding="utf-8"))
    if any(old in whole["pages"] for old in moved):
        whole["pages"] = {p: v for p, v in whole["pages"].items() if p not in moved}
        write_text(path, json.dumps(whole, ensure_ascii=False, indent=1) + "\n")
    for routes in sorted((store.dir / "routes").glob("*.jsonl")):
        rows = [
            json.loads(line) for line in routes.read_text(encoding="utf-8").splitlines() if line
        ]
        if not any(r["page"] in moved for r in rows):
            continue
        keep_rows: dict[tuple[str, str], dict] = {}
        for r in rows:
            r = r | {"page": moved.get(r["page"], r["page"])}
            keep_rows.setdefault((r["claim"], r["page"]), r)
        write_jsonl(routes, [keep_rows[k] for k in sorted(keep_rows)])
    redirect(store, moved)


def redirect(store: Store, moved: dict[str, str]) -> None:
    """Remove folded pages and point what named them at the page that took them in."""
    for old in moved:
        store.page_path(old).unlink(missing_ok=True)
        store.sidecar_path(old).unlink(missing_ok=True)

    def fix(m: re.Match) -> str:
        target = m.group(1).strip().lstrip("/").removesuffix(".md")
        if target not in moved:
            return m.group(0)
        # The folded page's sections are gone with it, so an anchor is dropped.
        _, bar, words = m.group(0)[2:-2].partition("|")
        return f"[[{moved[target]}{bar}{words}]]"

    for page_id in store.page_ids():
        if page_id.startswith("sources/"):
            continue
        path = store.page_path(page_id)
        text = path.read_text(encoding="utf-8")
        fixed = pages.WIKILINK.sub(fix, text)
        if fixed != text:
            write_text(path, fixed)
    for name in ("litcontext.json", "figures-placements.json", "figures-state.json"):
        path = store.root / "state" / name
        if not path.exists():
            continue
        state = json.loads(path.read_text(encoding="utf-8"))
        kept = {k: v for k, v in state.items() if k.removesuffix(".md") not in moved}
        if len(kept) != len(state):
            write_text(path, json.dumps(kept, indent=2, sort_keys=True))
    # Topic membership: the folded pages leave their topics. Nothing else changes, so
    # a concept a later ingest placed in a topic keeps its place.
    path = store.root / "state" / "curator-topics.json"
    if path.exists():
        state = json.loads(path.read_text(encoding="utf-8"))
        stems = {old.split("/", 1)[1] for old in moved}
        before = json.dumps(state, sort_keys=True)
        for group in state.get("groups", []):
            group["concepts"] = [c for c in group.get("concepts", []) if c not in stems]
        state["concepts"] = {
            k: v
            for k, v in state.get("concepts", {}).items()
            if k.removeprefix("wiki/").removesuffix(".md") not in moved
        }
        if json.dumps(state, sort_keys=True) != before:
            write_text(path, json.dumps(state, indent=2, sort_keys=True))


def merge_jobs(store: Store, sources: list[str]) -> list[jobs.Job]:
    compiler = _compile()
    settle(store)
    listed = compiler.catalog(store)
    by_page = fed(store, sources)
    pairs = near_pairs(listed, by_page, decisions(store))
    if not pairs:
        return []
    claims = {c["id"]: c for s in sources for c in compiler.active(store, s)}
    return [
        merge_job(store, members, linked, listed, by_page, claims)
        for members, linked in clusters(pairs)
    ]


def shortlist(db: Any, page_id: str, page: dict, rows: list[dict], routed: Counter) -> list[dict]:
    """Claims of other project reports that match the page's subject by words."""
    compiler = _compile()
    have = {r["claim"] for r in rows}
    mine = {c.split(":")[0] for c in have}
    query = fts_query(f"{page['title']} {page['description']}")
    if not query:
        return []
    found = db.execute(
        "SELECT c.id, c.kind, c.text, c.source FROM claims_fts f JOIN claims c ON c.id = f.id "
        "WHERE claims_fts MATCH ? AND c.status = 'active' "
        "AND c.kind IN ('finding', 'null', 'caveat') ORDER BY rank LIMIT 600",
        (query,),
    ).fetchall()
    out: list[dict] = []
    per: Counter = Counter()
    for row in found:
        source = row["source"]
        if source in mine or source in DIGESTS or row["id"] in have:
            continue
        if routed[row["id"]] >= compiler.PAGES_PER_CLAIM or per[source] >= PER_REPORT:
            continue
        per[source] += 1
        out.append(dict(row))
        if len(out) == SHORTLIST:
            break
    return out


def gathered(store: Store) -> dict[str, str]:
    path = store.dir / "routes" / "gathered.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def gather_jobs(store: Store, sources: list[str], only: set[str] | None = None) -> list[jobs.Job]:
    """One job for each concept page whose shortlist holds claims it was not shown
    before. A page asked once is asked again only when new claims match it."""
    compiler = _compile()
    listed = compiler.catalog(store)
    by_page = fed(store, sources)
    routed = Counter(r["claim"] for rows in by_page.values() for r in rows)
    seen = gathered(store)
    owed = []
    db = index.connect(store.root)
    try:
        for page_id, page in sorted(listed.items()):
            if page["kind"] != "concepts" or (only is not None and page_id not in only):
                continue
            rows = by_page.get(page_id, [])
            if len(rows) < compiler.MIN_CLAIMS["concepts"]:
                continue
            found = shortlist(db, page_id, page, rows, routed)
            mark = sha256("|".join(sorted(c["id"] for c in found)))[:16]
            if not found or seen.get(page_id) == mark:
                continue
            owed.append(gather_job(store, page_id, page, rows, found, mark))
    finally:
        db.close()
    return owed


def gather_job(
    store: Store, page_id: str, page: dict, rows: list[dict], found: list[dict], mark: str
) -> jobs.Job:
    compiler = _compile()
    offered = {c["id"] for c in found}

    def check(record: dict) -> dict:
        problems: list[str] = []
        taken = record.get("claims")
        if not isinstance(taken, list):
            raise Rejected("the record needs a claims list", ['use {"claims": [...]}'])
        ids = list(dict.fromkeys(str(c).strip() for c in taken))
        unknown = [c for c in ids if c not in offered]
        if unknown:
            problems.append(f"not among the candidates: {', '.join(unknown[:10])}")
        if len(ids) > TAKE:
            problems.append(f"at most {TAKE} claims; keep the most direct evidence")
        if problems:
            raise Rejected("the record fails its checks", problems)
        return {"claims": ids}

    def publish(record: dict) -> None:
        by_source: dict[str, list[str]] = {}
        for cid in record["claims"]:
            by_source.setdefault(cid.split(":")[0], []).append(cid)
        for source, ids in by_source.items():
            have = compiler.routes(store, source)
            keep = {(r["claim"], r["page"]): r for r in have}
            on = Counter(r["claim"] for r in have)
            for cid in ids:
                # Counted again here: another page's job may have taken the claim since
                # this one's candidates were drawn.
                if (cid, page_id) in keep or on[cid] >= compiler.PAGES_PER_CLAIM:
                    continue
                on[cid] += 1
                keep[(cid, page_id)] = {"claim": cid, "page": page_id, "by": "gather"}
            write_jsonl(store.dir / "routes" / f"{source}.jsonl", [keep[k] for k in sorted(keep)])
        seen = gathered(store) | {page_id: mark}
        write_text(
            store.dir / "routes" / "gathered.json",
            json.dumps(seen, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
        )

    path = store.page_path(page_id)
    lead = ""
    if path.exists():
        parsed = pages.parse(path.read_text(encoding="utf-8"))
        section = parsed.section(pages.LEAD)
        lead = (section.body if section else "")[:900]
    pack = {
        "page": {
            "title": page["title"],
            "scope": page["description"],
            "reports_now": sorted({r["claim"].split(":")[0] for r in rows}),
            "lead": lead,
        },
        "take_at_most": TAKE,
        "candidates": "\n".join(f"{c['id']} [{c['kind']}] {c['text']}" for c in found),
    }
    return jobs.Job(
        stage="gather",
        key=f"gather/{page_id}",
        pack=pack,
        check=check,
        publish=publish,
        writer="curate",
        reviewer="",
        skill="wiki-gather",
    )


def fingerprints(store: Store, sources: list[str]) -> dict[str, str]:
    """What each page is written from, as one hash a page."""
    compiler = _compile()
    by_page, _ = compiler.writable(store, sources)
    listed = compiler.catalog(store)
    return {
        page_id: sha256(
            "|".join(
                [
                    listed.get(page_id, {}).get("title", ""),
                    listed.get(page_id, {}).get("description", ""),
                    *sorted(c["id"] for c in rows),
                ]
            )
        )[:16]
        for page_id, rows in by_page.items()
        if not page_id.startswith("summaries/")
    }


def settled(runner: Runner, outcomes: dict[str, dict]) -> bool:
    return not runner.halted and all(
        o["status"] in ("accepted", "rejected", "fallback") for o in outcomes.values()
    )


def run_steps(runner: Runner, sources: list[str], long_reports: bool = True) -> dict:
    """The three steps, in order: each reads the routing table the one before left."""
    compiler = _compile()
    store = runner.store
    summary: dict[str, Any] = {}
    runner.stage("near-duplicate concept pages")
    merged = jobs.run_jobs(runner, merge_jobs(store, sources))
    summary["merges"] = compiler.tally(merged)
    if not settled(runner, merged):
        return summary | {"unsettled": "merges"}
    if long_reports:
        runner.stage("routing of long reports, in parts")
        listed = compiler.catalog(store)
        owed = [
            job
            for source in sources
            # A digest restates project reports; routed further, it would stand in
            # for a second report on pages its projects already feed.
            if source not in DIGESTS
            and len(compiler.routable(store, source)) > compiler.ROUTE_CLAIMS
            for job in compiler.route_jobs(store, source, listed)
        ]
        routed = jobs.run_jobs(runner, owed)
        summary["routes"] = compiler.tally(routed)
        if not settled(runner, routed):
            return summary | {"unsettled": "routing"}
    runner.stage("claims of other reports for each concept page")
    index.build(runner.root)
    found = jobs.run_jobs(runner, gather_jobs(store, sources))
    summary["gathered"] = compiler.tally(found)
    if not settled(runner, found):
        return summary | {"unsettled": "gathering"}
    return summary


def gather(root: Path, config: Config, launch: Launch | None = None) -> dict:
    """Merge near-duplicate concept pages, route long reports in parts and offer each
    concept page the matching claims of other reports, on a wiki that exists. Returns
    the pages whose evidence changed; ``rewrite`` writes them again."""
    compiler = _compile()
    store = Store(root)
    config.check()
    sources = sorted(s for s in store.claim_sources() if store.source_path(s).exists())
    try:
        with checkout_lock(root):
            subject = sha256("|".join(sources))[:10]
            runner = Runner(root, config, "gather", subject, launch)
            try:
                before = runner.step("before", lambda: fingerprints(store, sources))
                summary = run_steps(runner, sources)
                after = fingerprints(store, sources)
                changed = sorted(p for p, mark in after.items() if before.get(p) != mark)
                summary["changed"] = changed
                summary["removed"] = sorted(p for p in before if p not in after)
                write_text(runner.dir / "changed.json", json.dumps(changed, indent=1) + "\n")
                if summary.get("unsettled"):
                    why = compiler.unsettled(runner, summary["unsettled"])
                    return runner.finish("stopped", **summary, reason=why)
                return runner.finish("done", **summary)
            except Stop as exc:
                return runner.finish("stopped", reason=str(exc))
    except Busy as exc:
        raise Stop(str(exc)) from None
