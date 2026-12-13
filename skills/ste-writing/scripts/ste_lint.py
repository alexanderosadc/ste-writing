#!/usr/bin/env python3
"""Checker for a subset of ASD-STE100 Issue 9 rules, for Markdown and plain text.

The checker counts rule breaks that a machine can see. It is a heuristic. A low
score does not mean that the text follows ASD-STE100. It runs locally.

Portions are based on ste-lint.py by Ege Çelebi (woosal1337),
https://github.com/woosal1337/blog/tree/main/videos/ep01-the-cure-for-ai-slop
Copyright (c) 2026 Ege Çelebi. Used under the MIT License. See NOTICE.

Changes from the original:
  - Skips YAML frontmatter (the `---` block at the top of a file).
  - Skips HTML comments.
  - Markdown table rows are removed from the sentence and paragraph checks,
    because a cell is a fragment, not a sentence. Cell text is then checked
    separately against the WORD rules only (banned words, marketing
    adjectives, hedge openers, phrasal verbs, passive voice, -ing main verbs,
    nominalizations, contractions). Use --skip-tables to turn this off.
  - Adds --show, --rank, --skip-tables and --max-per100w.
  - Adds present perfect and Latin abbreviation checks. Text in parentheses
    counts as one word for the sentence-length rule.
  - Adds --domain, which loads a dictionary from references/.
  - Adds checks for British spelling and "this" with no noun.
  - Adds --glossary, which loads a project glossary in the same table format.
    The last glossary wins over the dictionaries and the earlier glossaries.
  - The em dash is reported but is NOT counted as a violation. STE does not
    ban it, and documents use it as a definition marker.

Usage:
    python3 ste_lint.py FILE [FILE ...]        # one summary line per file
    python3 ste_lint.py --show 10 FILE         # JSON detail, worst sentences,
                                               # offending table cells
    python3 ste_lint.py --rank "docs/**/*.md"  # worst files first
    python3 ste_lint.py --skip-tables FILE     # prose only, ignore table cells
    python3 ste_lint.py --max-per100w 2.0 FILE # exit 1 when above the limit
    python3 ste_lint.py --domain software FILE # load references/dictionary-software.md
    python3 ste_lint.py --glossary terms.md FILE  # flag the words that terms.md marks "avoid"
    cat FILE | python3 ste_lint.py             # JSON detail from stdin

Exit codes: 0 for success, 1 when a file is above --max-per100w, and 2 for a bad
argument or a file that the script cannot read. With exit code 2, there are no
scores.
"""
import re, sys, json, glob, os

MARKETING = ["seamless","seamlessly","robust","powerful","cutting-edge","effortless","effortlessly",
    "world-class","next-generation","revolutionary","blazing","lightning-fast","elegant","delightful",
    "turnkey","best-in-class","state-of-the-art","game-changing","first-class","battle-tested",
    "enterprise-grade","supercharge","unlock","unleash","empower","empowers"]
BANNED = ["begin","begins","commence","commences","initiate","initiates","originate",
    "utilize","utilizes","utilizing","leverage","leverages","leveraging","facilitate","facilitates",
    "ensure","ensures","ensuring","prior to","subsequent to","obtain","obtains","acquire","acquires",
    "demonstrate","demonstrates","regarding","concerning","additionally","furthermore","moreover","comprehensive","comprehensively",
    "utilization","aforementioned","henceforth","therein","whilst","amongst","numerous","myriad","plethora",
    "in order to","a variety of","in the event that","due to the fact that","it is important to note"]
PHRASAL = ["spin up","spin down","reach out","dive into","dives into","diving into","kick off","kicks off",
    "roll out","rolls out","tear down","ramp up","circle back","drill down","spun up","reaching out"]
MODAL_HEDGE = ["it is important to note","it should be noted","it is worth noting","please note that",
    "as mentioned","as noted above"]
BE = r"(?:am|is|are|was|were|be|been|being)"
PP_IRREG = r"(?:done|made|sent|read|built|kept|held|set|put|run|written|shown|given|taken|found|got|gotten|seen|known|thrown|drawn)"

REF_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references")

MAX_INSTRUCTION_WORDS = 20    # longest sentence the word-count rule allows
MAX_PARAGRAPH_SENTENCES = 6   # longest paragraph the paragraph rule allows
CELL_PREVIEW_CHARS = 160      # table cell text kept in a finding
SENTENCE_PREVIEW_CHARS = 300  # sentence text kept in the --show output
SAMPLE_LIMIT = 6              # sample words listed per rule
CELL_SUMMARY_LIMIT = 5        # cell findings listed when --show is off
EXIT_USAGE = 2                # exit code for a bad argument or a file that the script cannot read
MIN_TABLE_COLUMNS = 4         # a dictionary row needs Word, Type, Meaning, Use instead
JSON_INDENT = 2               # spaces in the JSON output
SCORE_DECIMALS = 2            # decimals in the per-100-word score
NAME_COLUMN_WIDTH = 44        # width of the file name column in the summary line


def read_text(path):
    """Read a UTF-8 file. Raise ValueError with the path and the reason if that fails."""
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    except UnicodeDecodeError:
        raise ValueError(f"{path}: not valid UTF-8") from None
    except OSError as e:
        raise ValueError(f"{path}: {e.strerror}") from None


def load_table(path):
    """Read one dictionary or glossary table.

    TN and TV rows become safe words, so the word lists do not flag a correct
    technical term. Avoid rows become words to flag, with their replacement.
    """
    safe, avoid = [], {}
    for line in read_text(path).split("\n"):
        if not line.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < MIN_TABLE_COLUMNS:
            continue
        if cells[1] in ("TN", "TV"):
            safe.append(cells[0].lower())
        elif cells[1] == "avoid":
            avoid[cells[0].lower()] = cells[3]
    return safe, avoid


def term_pattern(term):
    """Return a pattern that matches a whole term and its regular plural."""
    body = re.escape(term) + "(?:s|es)?"
    if re.search(r"[^aeiou\W]y$", term):
        body = f"(?:{body}|{re.escape(term[:-1])}ies)"
    return rf"(?<![a-z]){body}(?![a-z])"


def same_term(a, b):
    """Tell if two terms are equal, or if one is the plural of the other."""
    return bool(re.fullmatch(term_pattern(a), b) or re.fullmatch(term_pattern(b), a))


def load_domain(names, glossaries=()):
    """Read references/dictionary-<name>.md for each name, then each glossary file.

    The last file wins. Its rows replace the earlier rows for the same term. Its
    avoid words also remove each earlier approved phrase that contains them.
    """
    paths = [os.path.join(REF_DIR, f"dictionary-{n}.md") for n in names] + list(glossaries)
    safe, avoid = [], {}
    for path in paths:
        s, a = load_table(path)
        safe = [t for t in safe if not any(re.search(term_pattern(w), t) or same_term(w, t) for w in a)] + s
        avoid = {w: use for w, use in avoid.items() if not any(same_term(w, t) for t in (*s, *a))}
        avoid.update(a)
    return safe, avoid


def avoid_finder(avoid, safe):
    """Return a function that lists the avoid words in a text.

    The longest term matches first, so an approved phrase hides an avoid word
    inside it, and no passage counts two times.
    """
    if not avoid:
        return lambda text: []
    words = [re.compile(term_pattern(w)) for w in avoid]
    phrases = [t for t in safe if any(w.search(t) for w in words)]
    terms = sorted([*avoid, *phrases], key=len, reverse=True)
    pattern = re.compile("|".join(f"({term_pattern(t)})" for t in terms))

    def find(text):
        hits = (terms[m.lastindex - 1] for m in pattern.finditer(text.lower()))
        return [t for t in hits if t in avoid]
    return find

# True contractions only. A possessive such as "the operator's screen" is
# correct English and is not a contraction.
CONTRACTION = (r"\b(?:\w+n['’]t|\w+['’](?:re|ve|ll|m)|"
               r"(?:it|that|there|here|what|who|let|he|she|which|one)['’]s)\b")

# A line that belongs to a list, a heading, or a quote. The paragraph-length
# rule does not apply to these, because a list is not a paragraph.
LIST_LINE = re.compile(r"^\s*(?:[-*+]|\d+[.)]|#{1,6}\s|>)")

# Present or past perfect. No exception: "may have failed" is also a
# break. Write "it is possible that the request failed".
PERFECT = rf"\b(?:has|have|had)\s+(?:not\s+)?(?:\w+ed|{PP_IRREG})\b"

# British spellings. A fixed list, so a proper noun does not hit.
BRITISH = ["behaviour","behaviours","colour","colours","favour","favourite","honour","labour",
    "neighbour","organisation","organisations","organise","organised","organising","analyse","analysed",
    "analysing","centre","centres","catalogue","programme","grey","fulfil","enrol","judgement",
    "initialise","initialised","optimise","optimised","normalise","normalised","serialise",
    "synchronise","synchronised","customise","customised","recognise","recognised","minimise",
    "maximise","summarise","summarised","prioritise","prioritised","authorise","authorised",
    "standardise","visualise","centralise","finalise","finalised","realise","realised","emphasise",
    "localise","localised","modelling","travelled","labelled","cancelled"]

# "this" or "these" with no noun after it. A heuristic.
BARE_THIS = (r"\b(?:this|these)\s*[.,;:)]|\b(?:this|these)\s+(?:is|are|was|were|can|could|will|"
             r"would|may|might|must|should|means|mean|makes|causes|has|have|does|do|shows|helps|allows)\b")

LATIN = r"(?<![A-Za-z])(?:e\.g\.|i\.e\.|etc\.|viz\.|cf\.|vs\.)"

NOMINALIZATION = (r"\b(?:perform(?:s|ed)?|conduct(?:s|ed)?|provide(?:s|d)?|carry out|"
                  r"carries out|make use of|makes use of)\b|\b\w{4,}(?:tion|ment|ance|ence)\s+of\b")


def strip_frontmatter(t):
    """Remove the leading YAML frontmatter block, if present.

    Frontmatter is metadata, not prose, so it must not be scored.
    """
    if t.startswith("---\n") or t.startswith("---\r\n"):
        m = re.match(r"^---\r?\n.*?\r?\n(?:---|\.\.\.)\r?\n", t, flags=re.S)
        if m:
            return t[m.end():]
    return t


def strip_tables(t):
    """Remove Markdown table rows and separator rows.

    A table row is a line whose first non-space character is `|`. Cell text is
    still prose and still follows the word rules, but the sentence-length and
    paragraph rules do not apply to it, so the script skips these lines.
    """
    return re.sub(r"^[ \t]*\|.*$", "", t, flags=re.M)


def strip_code(t):
    """Remove fenced blocks (including ```mermaid), inline code, HTML comments."""
    t = re.sub(r"<!--.*?-->", " ", t, flags=re.S)
    t = re.sub(r"```.*?```", " ", t, flags=re.S)
    t = re.sub(r"~~~.*?~~~", " ", t, flags=re.S)
    t = re.sub(r"`[^`]*`", " ", t)
    return t


def clean(t):
    """Full preprocessing chain applied before any check."""
    return strip_code(strip_tables(strip_frontmatter(t)))


def table_cells(t):
    """Return the prose cells of every Markdown table.

    Cell text is prose and follows the WORD rules. It does not follow the
    sentence-length or paragraph rules, because a cell is a fragment, not a
    sentence. Separator rows, empty cells, and cells with no real word
    (numbers, FR ids, status emoji) are dropped.
    """
    out = []
    for line in t.split("\n"):
        s = line.strip()
        if not s.startswith("|"):
            continue
        for c in [c.strip() for c in s.strip("|").split("|")]:
            if not c or re.fullmatch(r":?-{2,}:?", c):
                continue
            if not re.search(r"[A-Za-z]{3,}", c):
                continue
            out.append(c)
    return out


def cell_findings(cells, safe, avoid, find_avoid):
    """Apply the word rules to table cells. One entry per rule break."""
    found = []
    for c in cells:
        for label, phrases in (("banned word", BANNED),
                               ("marketing adjective", MARKETING),
                               ("hedge opener", MODAL_HEDGE),
                               ("phrasal verb", PHRASAL)):
            for hit in count_ci(c, phrases, safe)[1]:
                found.append({"rule": label, "term": hit, "cell": c[:CELL_PREVIEW_CHARS]})
        for hit in find_avoid(c):
            found.append({"rule": "domain avoid word", "term": hit,
                          "use_instead": avoid[hit], "cell": c[:CELL_PREVIEW_CHARS]})
        for label, pattern in (("passive voice", rf"\b{BE}\s+(?:\w+ed|{PP_IRREG})\b"),
                               ("-ing main verb", rf"\b{BE}\s+\w+ing\b"),
                               ("nominalization", NOMINALIZATION),
                               ("present perfect", PERFECT),
                               ("latin abbreviation", LATIN),
                               ("contraction", CONTRACTION)):
            m = re.search(pattern, c, re.I)
            if m:
                found.append({"rule": label, "term": m.group(0), "cell": c[:CELL_PREVIEW_CHARS]})
    return found


def sentences(text):
    """Split text into sentences. A wrapped line joins the line before it."""
    segs = []
    for line in text.split("\n"):
        s = line.strip()
        if not s:
            segs.append(None)
        elif LIST_LINE.match(line) or not segs or segs[-1] is None or segs[-1].startswith("#"):
            segs.append(s)
        else:
            segs[-1] += " " + s
    out = []
    for s in filter(None, segs):
        s = re.sub(r"^\s*#{1,6}\s*", "", s)
        s = re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+", "", s)
        s = re.sub(r"^\s*>\s?", "", s)
        if not s: continue
        parts = re.split(r"(?<=[.!?:])\s+(?=[A-Z0-9\"'\-])", s)
        for p in parts:
            p = p.strip()
            if p: out.append(p)
    return out


def wc(s):
    return len([w for w in re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-/]*", s)])


def slen(s):
    """Sentence length for the word limit. Text in parentheses is one word."""
    return wc(re.sub(r"\([^()]*\)", " x ", s))


def count_ci(text, phrases, safe=()):
    n = 0; hits = []
    low = text.lower()
    for word in sorted(safe, key=len, reverse=True):
        low = re.sub(term_pattern(word), " ", low)
    for ph in phrases:
        for m in re.finditer(r"(?<![a-z])" + re.escape(ph) + r"(?![a-z])", low):
            n += 1; hits.append(ph)
    return n, hits


def prose_lines(paragraph):
    """Return the lines of a paragraph that are prose, not list items.

    A line that continues a list item (indented under it) is not prose.
    """
    prose, in_list = [], False
    for ln in paragraph.split("\n"):
        if not ln.strip():
            continue
        if LIST_LINE.match(ln):
            in_list = True
        elif not (in_list and ln[:1] in " \t"):
            in_list = False
            prose.append(ln)
    return prose


def count_long_paragraphs(body):
    """Count the paragraphs with more than MAX_PARAGRAPH_SENTENCES sentences."""
    n = 0
    for p in re.split(r"\n\s*\n", body):
        prose = prose_lines(p)
        if prose and len(sentences("\n".join(prose))) > MAX_PARAGRAPH_SENTENCES:
            n += 1
    return n


def lint(text, show=0, check_tables=True, domain=((), {})):
    safe, avoid = domain
    find_avoid = avoid_finder(avoid, safe)
    body = clean(text)
    cells = table_cells(strip_code(strip_frontmatter(text))) if check_tables else []
    sents = sentences(body)
    words = (sum(wc(s) for s in sents) + sum(wc(c) for c in cells)) or 1
    v = {}
    longs = sorted(((slen(s), s) for s in sents if slen(s) > MAX_INSTRUCTION_WORDS), reverse=True)
    v["long_sentence(>20w)"] = len(longs)
    v["semicolon"] = body.count(";")
    v["contraction"] = len(re.findall(CONTRACTION, body, re.I))
    v["passive_voice"] = len(re.findall(rf"\b{BE}\s+(?:\w+ed|{PP_IRREG})\b", body, re.I))
    v["ing_main_verb"] = len(re.findall(rf"\b{BE}\s+\w+ing\b", body, re.I))
    v["nominalization"] = len(re.findall(NOMINALIZATION, body, re.I))
    v["present_perfect"] = len(re.findall(PERFECT, body, re.I))
    v["latin_abbreviation"] = len(re.findall(LATIN, body, re.I))
    v["phrasal_verb"], ph = count_ci(body, PHRASAL, safe)
    v["banned_word"], bh = count_ci(body, BANNED, safe)
    v["british_spelling"], _ = count_ci(body, BRITISH, safe)
    v["this_without_noun"] = len(re.findall(BARE_THIS, body, re.I))
    v["marketing_adjective"], mh = count_ci(body, MARKETING, safe)
    v["modal_hedge"], _ = count_ci(body, MODAL_HEDGE, safe)
    dh = find_avoid(body)
    v["domain_avoid"] = len(dh)
    v["long_paragraph(>6s)"] = count_long_paragraphs(body)
    cf = cell_findings(cells, safe, avoid, find_avoid)
    v["table_cell_word_rule"] = len(cf)
    em = body.count("—") + body.count("–")
    total = sum(v.values())
    out = {
        "words": words, "sentences": len(sents), "table_cells": len(cells),
        "violations": v, "total": total,
        "total_per100w": round(total*100.0/words, SCORE_DECIMALS),
        "em_dash(not_counted)": em,
        "longest_sentence_words": (longs[0][0] if longs else max((slen(s) for s in sents), default=0)),
        "sample_marketing": list(dict.fromkeys(mh))[:SAMPLE_LIMIT],
        "sample_banned": list(dict.fromkeys(bh))[:SAMPLE_LIMIT],
        "sample_phrasal": list(dict.fromkeys(ph))[:SAMPLE_LIMIT],
    }
    if avoid:
        out["domain_replacements"] = {w: avoid[w] for w in dict.fromkeys(dh)}
    if show:
        out["worst_sentences"] = [{"words": n, "text": s[:SENTENCE_PREVIEW_CHARS]} for n, s in longs[:show]]
        out["table_cell_findings"] = cf[:show]
    elif cf:
        out["table_cell_findings"] = cf[:CELL_SUMMARY_LIMIT]
    return out


def parse_args(argv):
    """Read the command line. Raise ValueError with a clear message on a bad argument."""
    opts = {"show": 0, "rank": False, "limit": None, "files": [], "tables": True,
            "names": [], "glossaries": [], "help": False}
    converters = {"--show": int, "--max-per100w": float, "--domain": str, "--glossary": str}
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in converters:
            if i + 1 >= len(argv):
                raise ValueError(f"{a} needs a value")
            try:
                value = converters[a](argv[i + 1])
            except ValueError:
                raise ValueError(f"{a} needs a number, not {argv[i + 1]!r}") from None
            i += 1
            if a == "--show":
                opts["show"] = value
            elif a == "--max-per100w":
                opts["limit"] = value
            elif a == "--domain":
                opts["names"] = [n.strip() for n in value.split(",") if n.strip()]
            else:
                opts["glossaries"].append(value)
        elif a == "--rank":
            opts["rank"] = True
        elif a == "--skip-tables":
            opts["tables"] = False
        elif a in ("-h", "--help"):
            opts["help"] = True
        else:
            opts["files"].append(a)
        i += 1
    if opts["show"] < 0:
        raise ValueError("--show needs a number of 0 or more")
    return opts


def read_files(args):
    """Read each file one time. Return the texts by path, and a message for each bad path."""
    texts, problems = {}, []
    for arg in args:
        paths = [arg]
        if not os.path.exists(arg) and any(c in arg for c in "*?["):
            paths = [p for p in sorted(glob.glob(arg, recursive=True)) if not os.path.isdir(p)]
            if not paths:
                problems.append(f"{arg}: no files matched")
        for path in paths:
            if path in texts:
                continue
            try:
                texts[path] = read_text(path)
            except ValueError as e:
                problems.append(str(e))
    return texts, list(dict.fromkeys(problems))


def main():
    try:
        opts = parse_args(sys.argv[1:])
    except ValueError as e:
        print(f"ste_lint: {e}", file=sys.stderr); return EXIT_USAGE
    if opts["help"]:
        print(__doc__); return 0
    show, rank, limit, files = opts["show"], opts["rank"], opts["limit"], opts["files"]
    tables = opts["tables"]

    try:
        domain = load_domain(opts["names"], opts["glossaries"])
    except ValueError as e:
        print(f"cannot load dictionary: {e}", file=sys.stderr); return EXIT_USAGE

    if files:
        texts, problems = read_files(files)
    else:
        sys.stdin.reconfigure(encoding="utf-8", errors="strict")
        try:
            texts, problems = {"stdin": sys.stdin.read()}, []
        except UnicodeDecodeError:
            texts, problems = {}, ["stdin: not valid UTF-8"]
    if problems:
        for problem in problems:
            print(f"ste_lint: {problem}", file=sys.stderr)
        return EXIT_USAGE

    results = {f: lint(text, show, tables, domain) for f, text in texts.items()}
    if not files or (len(results) == 1 and (show or limit is not None)):
        print(json.dumps(*results.values(), indent=JSON_INDENT))
    elif show:
        # --show on several files: one JSON object, keyed by file path.
        print(json.dumps(results, indent=JSON_INDENT))
    else:
        rows = list(results.items())
        if rank:
            rows.sort(key=lambda x: -x[1]["total_per100w"])
        for f, r in rows:
            print(f"{os.path.basename(f)[:NAME_COLUMN_WIDTH]:{NAME_COLUMN_WIDTH}} words={r['words']:6d} total={r['total']:5d} "
                  f"per100w={r['total_per100w']:6.2f} longest={r['longest_sentence_words']:3d} "
                  f"cells={r['violations']['table_cell_word_rule']:3d} "
                  f"em_dash={r['em_dash(not_counted)']:3d}")

    above = {f: r["total_per100w"] for f, r in results.items() if limit is not None and r["total_per100w"] > limit}
    for f, score in above.items():
        print(f"FAIL {f}: {score} per100w > {limit}", file=sys.stderr)
    return 1 if above else 0


if __name__ == "__main__":
    sys.exit(main())
