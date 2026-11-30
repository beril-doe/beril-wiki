#!/usr/bin/env python3
"""Post-compile citation and numeric-fidelity checks for the OpenKB wiki.

Carried over from the v2 compendium's citation-whitelist idea, recast as a
checker over OpenKB output. Run after every `openkb add` / `recompile`:

    python3 check.py [<kb-root>]

Checks (concepts/ and entities/ pages):
  ERROR  [src: id] cites an id with no corresponding source document
  ERROR  a page has no H1 title (every generated collection)
  WARN   a paragraph containing figures (numbers/percentages) has no [src:] tag
  WARN   a number in a cited paragraph appears in none of its cited sources

Exit code 1 if any ERROR, else 0. WARNs are reported but do not fail.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys
from decimal import Decimal, InvalidOperation

import yaml

from beril_wiki import lakehouse
from beril_wiki.paths import ROOT
from beril_wiki.wording import asks_to_redo

SRC_TAG = re.compile(r"\[src:\s*([^\]]+)\]")
WIKILINK = re.compile(r"\[\[([^\]|#]+?)(?:[|#][^\]]*)?\]\]")
ORCID = re.compile(r"\b\d{4}-\d{4}-\d{4}-\d{3}[\dXx]\b")
# Numbers worth verifying: decimals, percentages, thousands-separated, or >=4 digits.
# Skips small integers (list positions, "3 lines of evidence") to avoid noise.
#
# Ordering and boundaries both carry weight, and the previous one-line version got
# them wrong in ways that silently disabled the check:
#   - scientific notation must come FIRST, or `1.3e-43` matches the decimal
#     alternative and is verified as the mantissa `1.3` alone — every p-value in
#     the corpus was effectively unchecked.
#   - the tail guard must reject only a CONTINUING number (`,` then a digit).
#     Rejecting any following comma dropped `0.038,` in prose, so ordinary
#     decimals never got verified.
#   - the identifier guards keep Pfam/assembly accessions out: without them
#     `PF00034` and `PF13442` are read as the figures 00034 and 13442.
NUMBER = re.compile(
    r"""
    (?<![\w.])
    (?:
        \d[\d,]*(?:\.\d+)?\s*[x×]\s*10\s*
        (?:\^\s*[-+]?\d+|[⁺⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)  # 1.3 x 10^-43, 1.3×10⁻⁴³
      | \d[\d,]*(?:\.\d+)?[eE][-+]?\d+     # 1.3e-43, 2.0E+4
      | \d[\d,]*\.\d+\s?%                  # 59.3%
      | \d[\d,]*\.\d+(?!\d|,\d)            # 0.038, 1,234.56
      | \d[\d,]*\d\s?% | \d\s?%            # 66%, 7%
      | \d[\d,]{2,}\d(?!\d|,\d)            # 7,609, 10000
    )
""",
    re.X,
)
# NOTE: no trailing (?!\w) guard. The LEADING guard already excludes identifiers
# (PF00034, GCF_000005845 — their digits follow a letter or underscore), while a
# trailing one also rejects unit suffixes: sources write "+7.8pp" and "18.8M", so
# it made those figures invisible and every page quoting them looked unsupported.

_SRC_NUMS: dict[tuple[str, str], set[str]] = {}
SUPERSCRIPTS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "0123456789+-")

FRONTMATTER = re.compile(r"^---\n.*?\n---\n", re.S)
H1 = re.compile(r"^# +\S", re.M)
# A `# comment` line inside a code block is not a heading.
FENCED = re.compile(r"^(`{3,}|~{3,}).*?^\1", re.M | re.S)


def has_title(text: str) -> bool:
    """Whether the page body has an H1, which publish turns into its title."""
    return bool(H1.search(FENCED.sub("", FRONTMATTER.sub("", text, count=1))))


def _decimal_spelling(tok: str) -> str:
    value = re.sub(r"\s+", "", tok).replace(",", "").rstrip("%")
    value = re.sub(r"[x×]10(?:\^|(?=[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]))", "e", value)
    return value.translate(SUPERSCRIPTS)


def norm_num(tok: str) -> str:
    """Percent-insensitive on purpose: sources routinely state a proportion that a
    page renders as a percentage, and treating `%` as significant flags 143 such
    pairs on this corpus against 28 genuine misses."""
    value = _decimal_spelling(tok)
    if re.fullmatch(r"[\d.]+[eE][-+]?\d+", value):
        mantissa, exponent = format(Decimal(value), "e").split("e")
        if "." in mantissa:
            mantissa = mantissa.rstrip("0").rstrip(".")
        return f"{mantissa}e{int(exponent):+d}"
    return value


def prose_only(par: str) -> str:
    """Paragraph text with citation tags and wikilink TARGETS removed.

    A link target is a filename, not a claim: `[[conflicts/conflict--a--b--57107100]]`
    carries the 8-hex set-digest this repo puts in conflict slugs, and reading it
    as the figure 57107100 invents a violation the prose never made."""
    # HTML comments are machinery, not prose: stages.conflicts stamps a
    # `<!-- tension-hash: 9514b16e -->` cache key on line 1 of every page, and
    # its hex digits read as a figure the page never claimed.
    par = re.sub(r"<!--.*?-->", " ", par, flags=re.S)
    text = WIKILINK.sub(
        lambda m: m.group(0).split("|", 1)[1][:-2] if "|" in m.group(0) else " ",
        SRC_TAG.sub("", par),
    )
    # ORCIDs are identifiers: 0000-0003-2728-7671 is four 4-digit "figures".
    return ORCID.sub(" ", text)


def numbers_in(text: str) -> set[str]:
    """Complete figures in `text`, with equivalent scientific spellings normalized."""
    return {norm_num(t) for t in NUMBER.findall(text)}


# Integers below four digits, which NUMBER leaves out on purpose for prose checks.
# Card records promise every figure is in their quote, counts included, so their
# checks add these; the guards keep them out of identifiers and larger numbers.
# A hyphen after a capital marks a name ("E. coli K-12", "SARS-CoV-2"); after a
# lowercase word it is still a count ("the top-100 species").
SMALL_INT = re.compile(r"(?<![\w.,])(?<![A-Z]-)\d{1,3}(?!\d|[,.]\d)")
PMID_MENTION = re.compile(
    r"PMIDs?\s*:?\s*((?:\d+(?:\s*(?:,|and|&)\s*)?)+)|pubmed\.ncbi\.nlm\.nih\.gov/(\d+)"
)


def figures_in(text: str) -> set[str]:
    """Every figure in text for card records' quote checks: small integers included,
    and a percent sign kept, since a card that turns "42 genes" into "42%" states a
    figure its quote does not (paragraph checks drop it on purpose; see norm_num)."""
    out = {t.replace(",", "").replace(" ", "") for t in NUMBER.findall(text)}
    # Exponent digits belong to the scientific value, not a separate small count.
    counts = NUMBER.sub(lambda m: " " if re.search(r"[eEx×]", m.group(0)) else m.group(0), text)
    return out | set(SMALL_INT.findall(counts))


def pmids_in(text: str) -> set[str]:
    """PMIDs a sentence names, as "PMID 123", "PMIDs 1, 2 and 3" or a PubMed link."""
    found = set()
    for listed, linked in PMID_MENTION.findall(text):
        found |= set(re.findall(r"\d+", listed)) | ({linked} if linked else set())
    return found


def source_numbers(sid: str, text: str) -> set[str]:
    """Tokenized figures of one source, memoized — validate_page runs per paragraph."""
    key = (sid, hashlib.sha256(text.encode("utf-8")).hexdigest())
    if key not in _SRC_NUMS:
        _SRC_NUMS[key] = numbers_in(text)
    return _SRC_NUMS[key]


def _derivable(val: Decimal, pool: set[Decimal], tolerance: Decimal) -> bool:
    """True if `val` is a difference or ratio of two figures in the cited sources.

    A concept page legitimately computes across its sources: "core 24.4% vs
    non-core 16.6%" supports a stated "+7.8 percentage-point excess" that appears
    nowhere verbatim. Accepting these is a deliberate loosening — with pools of
    20-40 figures a coincidental pair is entirely possible, so a derivable value
    is REPORTED in its own class rather than silently passed, and it is never
    accepted at write time in compile.validate_page."""
    xs = sorted(pool)
    for i, a in enumerate(xs):
        for b in xs[i + 1 :]:
            if abs(abs(a - b) - abs(val)) < tolerance:
                return True
            if b and abs(abs(a / b) - abs(val)) < tolerance:
                return True
    return False


def _as_decimal(tok: str) -> Decimal | None:
    try:
        return Decimal(norm_num(tok))
    except InvalidOperation:
        return None


def derivable_numbers(par: str, ids: list[str], sources: dict[str, str]) -> set[str]:
    """Of the unsupported figures in `par`, those computable from cited figures."""
    known = [s for s in ids if s in sources]
    if not known:
        return set()
    pool = {
        v
        for v in (_as_decimal(t) for s in known for t in source_numbers(s, sources[s]))
        if v is not None
    }
    out = set()
    for tok in unsupported_numbers(par, ids, sources):
        v = _as_decimal(tok)
        if v is None:
            continue
        # Preserve two-decimal rounding without treating every tiny value as zero.
        precision = Decimal(_decimal_spelling(tok)).as_tuple().exponent
        assert isinstance(precision, int)
        tolerance = min(Decimal("0.0051"), Decimal("0.51").scaleb(precision))
        if _derivable(v, pool, tolerance):
            out.add(tok)
    return out


def unsupported_numbers(par: str, ids: list[str], sources: dict[str, str]) -> list[str]:
    """Figures in `par` that appear in NONE of its cited sources.

    Matches whole tokens against each source's tokenized figures rather than
    substring-searching a concatenation of them. The substring form passed
    `12%` against a source containing only `123.4%`, `66%` against a bare count
    `66`, and `2.4%` against a source whose only `2.4` was the version string
    `v2.4`."""
    known = [s for s in ids if s in sources]
    if not known:
        return []
    allowed = set().union(*(source_numbers(s, sources[s]) for s in known))
    return [t for t in NUMBER.findall(prose_only(par)) if norm_num(t) not in allowed]


def source_ids(kb: pathlib.Path) -> dict[str, str]:
    """Map source id -> source text. Ids match the [src: <id>] convention:
    the staging filename minus __REPORT.md / .md."""
    texts: dict[str, str] = {}
    # wiki/sources is the committed in-corpus copy, so a fresh clone without a
    # populated staging/ can still run every check.
    for d in (kb / "staging", kb / "raw", kb / "wiki" / "sources"):
        if not d.is_dir():
            continue
        for f in d.glob("*.md"):
            sid = re.sub(r"__REPORT$", "", f.stem)
            texts.setdefault(sid, f.read_text(encoding="utf-8", errors="replace"))
    return texts


def all_paragraphs(body: str) -> list[str]:
    """Every paragraph, including the forward-looking sections paragraphs() drops.

    Evidence coverage needs these: a plan may route a finding to Open Directions,
    and the writer that does so must still be able to show the paragraph carrying
    it. Numeric and citation checks keep using paragraphs(), which excludes those
    sections because a proposal has nothing to cite."""
    body = re.sub(r"^---\n.*?\n---\n", "", body, flags=re.S)
    return _blocks(body)


HEADING_LINE = re.compile(r"^\s*#{1,6}\s")


def _blocks(body: str) -> list[str]:
    """Paragraphs without their heading lines. Prose that follows a heading with no
    blank line between them is a paragraph like any other: skipping the whole block
    let a number or an uncited statement under a ``###`` line pass every check."""
    out = []
    for block in re.split(r"\n\s*\n", body):
        prose = "\n".join(
            line for line in block.splitlines() if not HEADING_LINE.match(line)
        ).strip()
        if prose:
            out.append(prose)
    return out


def paragraphs(body: str) -> list[str]:
    # Fold bullet lists into their own paragraphs; skip headings and frontmatter.
    # Literature Context sections cite external papers (PMID-verified by
    # stages/literature.py), so their numbers are exempt from corpus-source checks.
    body = re.sub(r"^---\n.*?\n---\n", "", body, flags=re.S)
    # Forward-looking sections propose future work rather than asserting
    # evidence, so their figures have nothing to cite: "Re-run the comparison at
    # n=500" is a plan, not a claim. Literature Context is exempt for the
    # adjacent reason — it cites external PMIDs, verified by stages/literature.py.
    body = re.sub(
        r"^## (Literature Context|Open Directions|Resolving Work|Possible Reconciliations)"
        r"\s*\n.*?(?=\n## |\Z)",
        "",
        body,
        flags=re.M | re.S,
    )
    return _blocks(body)


def cited_ids(par: str) -> list[str]:
    ids: list[str] = []
    for m in SRC_TAG.finditer(par):
        for part in re.split(r"[,;]", m.group(1)):
            sid = re.sub(r"__REPORT$", "", part.strip())
            if sid and sid not in ids:
                ids.append(sid)
    return ids


def is_table_or_links(par: str) -> bool:
    """Tables and link-list bullets get cited at section level; don't warn on them."""
    lines = [ln.strip() for ln in par.splitlines() if ln.strip()]
    return all(ln.startswith("|") or ln.startswith("- [[") for ln in lines)


# Pairs a person read and judged distinct. The detector keys on shared sources
# plus shared name tokens, so it cannot tell a shared subject from a shared
# vocabulary; without this, a warning nobody can act on fires on every run and
# teaches readers to skim past the ones that matter. Reviewed 2026-09-08.
NOT_DUPLICATES = {
    # what transfer produces vs the route it travels
    frozenset(
        {"horizontal-gene-transfer-driven-innovation", "chromosomal-and-integrative-gene-transfer"}
    ),
    # core genes can be costly to keep vs core genes can be uncharacterised
    frozenset({"core-genome-burden-paradox", "core-gene-annotation-paradox"}),
}


def duplicate_concepts(kb: pathlib.Path) -> list[str]:
    """Near-duplicate concept pairs: heavy source overlap + shared name tokens.

    Shared with compiler.py's plan step, which injects the current output so
    extend-don't-duplicate is enforced at write time, not just audited here.
    Pairs in NOT_DUPLICATES have been reviewed and dismissed.
    """
    stops = {"the", "of", "in", "and", "for", "to", "a", "vs", "with"}
    # Pairs a model compared and a reviewer of the other vendor let stand as distinct.
    told = kb / "knowledge" / "merges.json"
    apart = (
        {
            frozenset(page.split("/", 1)[1] for page in pair["pages"])
            for pair in json.loads(told.read_text(encoding="utf-8"))["distinct"]
        }
        if told.exists()
        else set()
    )
    cinfo = []
    for page in (kb / "wiki" / "concepts").glob("*.md"):
        text = page.read_text(encoding="utf-8", errors="replace")
        srcs = set(re.findall(r"summaries/([\w.-]+?)__REPORT", text[:1500]))
        toks = set(page.stem.split("-")) - stops
        cinfo.append((page.stem, srcs, toks))
    out = []
    for i, (a, sa, ta) in enumerate(cinfo):
        for b, sb, tb in cinfo[i + 1 :]:
            if frozenset({a, b}) in NOT_DUPLICATES or frozenset({a, b}) in apart:
                continue
            if sa and sb and len(sa & sb) / max(1, len(sa | sb)) >= 0.5 and len(ta & tb) >= 2:
                out.append(
                    f"duplicate-concepts? '{a}' and '{b}' share {len(sa & sb)} sources "
                    f"and name tokens {sorted(ta & tb)}"
                )
    return out


def card_errors(kb: pathlib.Path, sources: dict[str, str]) -> list[str]:
    """Finding and research-direction records: every figure and reference traceable.

    A finding's quote must be verbatim in its report and its key figures in that
    report; a literature label must be one of the six, dated, and name only papers
    it retrieved. A research direction must rest on findings or conflicts that exist,
    name only databases and tables the lakehouse catalog holds, cite only papers the
    novelty stage retrieved, and not be a request to redo existing work. A page without
    `databases` or `tables` passes; its `collections` field, written before the catalog,
    is not read."""
    from beril_wiki.stages.novelty import LABELS, NOT_ASSESSED

    wiki = kb / "wiki"
    errors: list[str] = []
    squash = lambda t: re.sub(r"\s+", " ", t).strip()  # noqa: E731
    findings = {p.stem: p for p in sorted((wiki / "findings").glob("*.md"))}
    for stem, page in findings.items():
        text = page.read_text(encoding="utf-8", errors="replace")
        fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        meta = yaml.safe_load(fm.group(1)) if fm else {}
        rel = f"findings/{page.name}"
        sid = meta.get("source", "")
        if meta.get("finding_id") != stem:
            errors.append(f"{rel}: finding_id does not match the file name")
        if sid not in sources:
            errors.append(f"{rel}: unknown source {sid!r}")
            continue
        report = sources[sid]
        quote = re.search(r"^## Evidence\s*\n+> (.+?)(?: \[src: [^\]]+\])?$", text, re.M)
        if not quote or squash(quote.group(1)) not in squash(report):
            errors.append(f"{rel}: the evidence quote is not verbatim in {sid}")
        pool = figures_in(report)
        for q in meta.get("quantities") or []:
            value = str(q.get("value", ""))
            missing = figures_in(value) - pool
            whole = re.search(rf"(?<!\w){re.escape(value)}(?!\w)", report)
            if missing or (not figures_in(value) and not whole):
                errors.append(f"{rel}: key figure {value!r} is not in {sid}")
    labels_path = kb / "state" / "novelty.json"
    labels = json.loads(labels_path.read_text(encoding="utf-8")) if labels_path.exists() else {}
    for fid, entry in labels.items():
        where = f"state/novelty.json {fid}"
        if fid not in findings:
            errors.append(f"{where}: no such finding")
        if entry.get("label") not in LABELS:
            errors.append(f"{where}: unknown label {entry.get('label')!r}")
        elif entry["label"] != NOT_ASSESSED and not entry.get("retrieved_on"):
            # A person may pin a label the pipeline never reached; it says so instead.
            if not entry.get("override"):
                errors.append(f"{where}: label without a retrieval date")
        retrieved = set(entry.get("candidates") or [])
        named = {p.get("pmid") for p in entry.get("closest") or []}
        named |= pmids_in(entry.get("difference") or "")
        for pmid in sorted(n for n in named if n not in retrieved):
            errors.append(f"{where}: PMID {pmid} was not retrieved")
    catalog = lakehouse.load(kb)
    papers = {p.get("pmid") for entry in labels.values() for p in entry.get("closest") or []}
    for page in sorted((wiki / "directions").glob("*.md")):
        text = page.read_text(encoding="utf-8", errors="replace")
        fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        meta = yaml.safe_load(fm.group(1)) if fm else {}
        rel = f"directions/{page.name}"
        title = re.search(r"^# +(.+)$", text, re.M)
        if title and asks_to_redo(title.group(1)):
            errors.append(f"{rel}: the title asks to redo existing work, not a research question")
        for kind, key in (("database", "databases"), ("table", "tables")):
            for n in meta.get(key) or []:
                row = catalog.exists(str(n))
                if row is None or ("table" in row) != (kind == "table"):
                    errors.append(f"{rel}: {kind} {n!r} is not in the lakehouse catalog")
        refs = meta.get("builds_on") or []
        if not refs:
            errors.append(f"{rel}: builds on no finding or conflict")
        for ref in refs:
            if not (wiki / f"{ref}.md").exists():
                errors.append(f"{rel}: builds on {ref!r}, which does not exist")
        for pmid in sorted(set(meta.get("papers") or []) | pmids_in(text)):
            if pmid not in papers:
                errors.append(f"{rel}: PMID {pmid} is not a closest paper of any finding")
    return errors


def main() -> int:
    argv = [a for a in sys.argv[1:] if not a.startswith("--")]
    kb = pathlib.Path(argv[0]) if argv else ROOT
    sources = source_ids(kb)
    if not sources:
        print(f"check: no sources found under {kb}/staging or {kb}/raw", file=sys.stderr)
        return 1

    # --strict promotes numeric mismatches and dead links from warning to error.
    # The pre-existing violations this waited on are repaired (stages/repair.py),
    # so the publish workflow now runs --strict and the gate is real. Kept as a
    # flag rather than the default so a mid-pipeline run can still report them
    # without aborting the stages that follow.
    strict = "--strict" in sys.argv
    errors: list[str] = []
    warns: list[str] = []
    n_pages = n_cited_pars = n_numeric_pars = n_derived = 0

    # Every LLM-written publishable collection, not just three of them. Conflict
    # pages and author profiles were unscanned, which is how eight unsupported
    # figures and 26 dead concept links reached publish with the gate reporting
    # zero errors.
    # Summaries are LLM-written and published, so their citations and figures
    # are gated too. NOT sources/: those are the verbatim research reports and
    # are the evidence, so a figure there needs no [src:] tag. NOT data/: those
    # are built deterministically from collections.yaml, not written by a model.
    wiki = kb / "wiki"
    roots = [
        (wiki, sub)
        for sub in (
            "concepts",
            "entities",
            "summaries",
            "topics",
            "conflicts",
            "authors",
            "findings",
        )
    ]
    # Research directions are proposals, like Open Directions: their figures are
    # checked against the findings they cite by the stage, not against a source.
    linked = [*roots, (wiki, "directions")]
    for base, sub in roots:
        for page in sorted((base / sub).glob("*.md")):
            n_pages += 1
            rel = f"{sub}/{page.name}"
            for i, par in enumerate(
                paragraphs(page.read_text(encoding="utf-8", errors="replace")), 1
            ):
                ids = cited_ids(par)
                nums = NUMBER.findall(prose_only(par))
                if ids:
                    n_cited_pars += 1
                unknown = [s for s in ids if s not in sources]
                for s in unknown:
                    errors.append(f"{rel} ¶{i}: unknown source id [src: {s}]")
                if nums and not ids:
                    warns.append(
                        f"{rel} ¶{i}: {len(nums)} figure(s) but no [src:] citation: {par[:90]!r}"
                    )
                    continue
                if nums and ids:
                    n_numeric_pars += 1
                    bad = unsupported_numbers(par, ids, sources)
                    deriv = derivable_numbers(par, ids, sources) if bad else set()
                    for tok in bad:
                        if tok in deriv:
                            n_derived += 1
                            continue
                        msg = f"{rel} ¶{i}: number {tok!r} not found in cited source(s) {ids}"
                        (errors if strict else warns).append(msg)

    # Corpus-format contract (docs/wiki.md): `sources` must never list a project
    # the body does not cite. Nothing checked it, so six pages drifted — one
    # entity listed 47 sources against 31 real citations. A padded list reads as
    # synthesis without being it, and it also drives compile's resume-skip, so a
    # phantom entry tells the next run "already integrated" about a document
    # that is not.
    for base, sub in [(kb / "wiki", "concepts"), (kb / "wiki", "entities")]:
        for page in sorted((base / sub).glob("*.md")):
            text = page.read_text(encoding="utf-8", errors="replace")
            m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
            if not m:
                continue
            listed = {
                re.sub(r"__REPORT$", "", s.rsplit("/", 1)[-1].removesuffix(".md"))
                for s in re.findall(r'"([^"]*summaries/[^"]+)"', m.group(1))
            }
            cited = {s for par in paragraphs(text) for s in cited_ids(par)}
            for extra in sorted(listed - cited):
                msg = (
                    f"{sub}/{page.name}: frontmatter lists source {extra!r} "
                    "that the body never cites"
                )
                (errors if strict else warns).append(msg)

    # Dead [[wikilinks]]. compile.generate_page validates targets at write time,
    # but stages.topics, stages.conflicts and stages.authors use their own llm() and
    # never did, so their pages accumulated links to concepts that no longer
    # exist. publish.ingest downgrades them at publish, which hid the problem
    # rather than fixing it.
    targets = {str(f.relative_to(wiki)).removesuffix(".md") for f in wiki.rglob("*.md")}
    for base, sub in linked:
        for page in sorted((base / sub).glob("*.md")):
            text = page.read_text(encoding="utf-8", errors="replace")
            dead = sorted(
                {m.group(1).strip().lstrip("/") for m in WIKILINK.finditer(text)} - targets
            )
            for d in dead:
                msg = f"{sub}/{page.name}: link [[{d}]] targets a page that does not exist"
                (errors if strict else warns).append(msg)

    # Without an H1 a page publishes under its slug: 31 pages read
    # `foreign-dump-ingestion-fidelity` and `cohens-d` in titles, cards and search.
    # The home page is model-written too (stages.topics), outside every collection.
    titled = [
        wiki / "index.md",
        *(p for base, sub in linked for p in sorted((base / sub).glob("*.md"))),
    ]
    for page in titled:
        if page.exists() and not has_title(page.read_text(encoding="utf-8", errors="replace")):
            errors.append(f"{page.relative_to(wiki)}: no H1 title (run stages.titles)")

    # Integration-depth audit: every project should feed >=2 concept/topic pages.
    uptake: dict[str, int] = {}
    proj_ids = {s for s in sources if not s.startswith(("discoveries", "pitfalls"))}
    for base, sub in [(wiki, "concepts"), (wiki, "topics")]:
        for page in (base / sub).glob("*.md"):
            for sid in set(cited_ids(page.read_text(encoding="utf-8", errors="replace"))):
                if sid in proj_ids:
                    uptake[sid] = uptake.get(sid, 0) + 1
    for p in sorted(proj_ids):
        if uptake.get(p, 0) < 2:
            warns.append(
                f"uptake: project '{p}' cited by only {uptake.get(p, 0)} concept/topic "
                "page(s) — under-integrated"
            )

    warns.extend(duplicate_concepts(kb))
    errors.extend(card_errors(kb, sources))

    print(
        f"check: {n_pages} pages, {n_cited_pars} cited paragraphs, "
        f"{n_numeric_pars} numeric paragraphs verified against {len(sources)} sources"
    )
    for w in warns:
        print(f"  WARN  {w}")
    for e in errors:
        print(f"  ERROR {e}")
    if n_derived:
        print(
            f"  NOTE  {n_derived} figure(s) not verbatim in a cited source but derivable from "
            f"two of its figures (a difference or ratio) — accepted, not verified"
        )
    print(f"check: {len(errors)} error(s), {len(warns)} warning(s), {n_derived} derived")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
