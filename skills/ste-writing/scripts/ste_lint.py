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
    separately against the same WORD rules as prose. Use --skip-tables to turn
    this off.
  - Adds --show, --rank, --skip-tables and --max-per100w.
  - Adds present perfect and Latin abbreviation checks. Text in parentheses
    counts as one word for the sentence-length rule.
  - Adds --domain, which loads a dictionary from references/.
  - Adds checks for British spelling and "this" with no noun.
  - Adds --glossary, which loads a project glossary in the same table format.
    The last glossary wins over the dictionaries and the earlier glossaries.
  - Reports the line and the column of each rule break with --show. A wrapped
    line does not change the result, and no passage counts two times.
  - The em dash is reported but is NOT counted as a violation. STE does not
    ban it, and documents use it as a definition marker.

Usage:
    python3 ste_lint.py FILE [FILE ...]        # one summary line per file
    python3 ste_lint.py --show 10 FILE         # JSON detail: the first 10 findings with
                                               # their positions, and the worst sentences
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
# The replacement agrees with the word table in SKILL.md. None: no single replacement fits.
BANNED = {"begin": "start", "begins": "starts", "commence": "start", "commences": "starts",
    "initiate": "start", "initiates": "starts", "originate": None,
    "utilize": "use", "utilizes": "uses", "utilizing": "using",
    "leverage": "use", "leverages": "uses", "leveraging": "using", "facilitate": "help", "facilitates": "helps",
    "ensure": "make sure", "ensures": "makes sure", "ensuring": "making sure", "prior to": "before",
    "subsequent to": "after", "obtain": "get", "obtains": "gets", "acquire": "get", "acquires": "gets",
    "demonstrate": "show", "demonstrates": "shows", "regarding": "about", "concerning": "about",
    "additionally": "also", "furthermore": "also", "moreover": "also", "comprehensive": "full",
    "comprehensively": None, "utilization": None, "aforementioned": None, "henceforth": None, "therein": None,
    "whilst": None, "amongst": None, "numerous": "many", "myriad": None, "plethora": None,
    "in order to": "to", "a variety of": "many", "in the event that": None, "due to the fact that": "because"}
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
TERM_PREVIEW_CHARS = 60       # sentence text kept in a finding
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


def term_pattern(term, plural=True):
    """Return a pattern that matches a whole term, with any whitespace between its words."""
    body = r"\s+".join(map(re.escape, term.split()))
    if plural:
        ending = "(?:s|es)?" if re.search(r"(?:[sxzo]|[cs]h)$", term) else "s?"
        ies = f"|{body[:-1]}ies" if re.search(r"[^aeiou\W]y$", term) else ""
        body = f"(?:{body}{ending}{ies})"
    return rf"(?<![a-z]){body}(?![a-z])"


def any_of(patterns):
    """Compile one pattern with one group for each alternative. No alternative: it never matches."""
    return re.compile("|".join(f"({p})" for p in patterns) or r"(?!)", re.I)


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


def term_finder(safe, avoid):
    """Return a function that finds the listed and the avoid words in a text.

    The longest term matches first, so an approved phrase hides a listed word
    inside it. The rows of a dictionary or glossary win over the built-in lists.
    """
    project = any_of(map(term_pattern, [*safe, *avoid]))
    terms = {w: (rule, term_pattern(w, plural=False)) for rule, words in WORD_LISTS.items()
             for w in words if not project.fullmatch(w)}
    terms.update((w, ("domain_avoid", term_pattern(w))) for w in avoid)
    flagged = any_of(pattern for _, pattern in terms.values())
    for w in safe:
        if w not in terms and flagged.search(w):
            terms[w] = (None, term_pattern(w))
    order = sorted(terms, key=len, reverse=True)
    pattern = any_of(terms[w][1] for w in order)

    def find(text):
        hits = ((m, order[m.lastindex - 1]) for m in pattern.finditer(text))
        return [(m.start(), m.end(), terms[w][0], w) for m, w in hits if terms[w][0]]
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

NOMINALIZATION = (r"\b(?:perform(?:s|ed)?|conduct(?:s|ed)?|provide(?:s|d)?|"
                  r"carry\s+out|carries\s+out|makes?\s+use\s+of)\b|\b\w{4,}(?:tion|ment|ance|ence)\s+of\b")


# The rule names are the keys of "violations". The same rules apply to prose and to table cells.
WORD_LISTS = {"phrasal_verb": PHRASAL, "banned_word": BANNED, "british_spelling": BRITISH,
              "marketing_adjective": MARKETING, "modal_hedge": MODAL_HEDGE}
WORD_PATTERNS = {rule: re.compile(pattern, re.I) for rule, pattern in (
    ("contraction", CONTRACTION),
    ("passive_voice", rf"\b{BE}\s+(?:\w+ed|{PP_IRREG})\b"),
    ("ing_main_verb", rf"\b{BE}\s+\w+ing\b"),
    ("nominalization", NOMINALIZATION),
    ("present_perfect", PERFECT),
    ("latin_abbreviation", LATIN),
    ("this_without_noun", BARE_THIS))}

# The rule names in "table_cell_findings". Scripts of users can read them, so they stay.
CELL_RULE_NAMES = {"banned_word": "banned word", "marketing_adjective": "marketing adjective",
                   "modal_hedge": "hedge opener", "phrasal_verb": "phrasal verb",
                   "domain_avoid": "domain avoid word", "passive_voice": "passive voice",
                   "ing_main_verb": "-ing main verb", "nominalization": "nominalization",
                   "present_perfect": "present perfect", "latin_abbreviation": "latin abbreviation",
                   "contraction": "contraction", "british_spelling": "british spelling",
                   "this_without_noun": "this without noun"}

GAP = "\0"  # replaces each ignored character. It is not a space, so no phrase matches across it.
IGNORED = [re.compile(pattern, re.S) for pattern in (
    r"\A---\r?\n.*?\r?\n(?:---|\.\.\.)(?:\r?\n|\Z)",  # YAML frontmatter is metadata, not prose
    r"<!--.*?-->",
    r"```.*?```",
    r"~~~.*?~~~",
    r"`[^`\n]*(?:\n(?![ \t]*(?:\||\n|\Z))[^`\n]*)*`")]   # inline code stays in one block


def mask(text):
    """Replace ignored text with GAP. The length and the line breaks stay, so each position stays correct."""
    for pattern in IGNORED:
        text = pattern.sub(lambda m: re.sub(r"[^\n]", GAP, m.group()), text)
    return text


def plain(text):
    """Show each ignored character as a space."""
    return text.replace(GAP, " ")


def lines(text):
    """Yield the position and the text of each line."""
    pos = 0
    for line in text.split("\n"):
        yield pos, line
        pos += len(line) + 1


def is_table_row(line):
    return line.lstrip(" \t").startswith("|")


def prose_blocks(text):
    """Return the start and the end of each heading, list item, and paragraph.

    A wrapped line belongs to the block before it. A blank line, a table row,
    or a line of ignored text ends a block.
    """
    out, is_open = [], False
    for pos, line in lines(text):
        line = plain(line)
        if not line.strip() or is_table_row(line):
            is_open = False
            continue
        if is_open and not LIST_LINE.match(line):
            out[-1][1] = pos + len(line)
        else:
            out.append([pos, pos + len(line)])
            is_open = not line.strip().startswith("#")
    return out


def table_cells(text):
    """Return the start and the end of each table cell that has prose.

    Cell text follows the WORD rules. It does not follow the sentence-length or
    paragraph rules, because a cell is a fragment, not a sentence. Separator
    rows, empty cells, and cells with no real word (numbers, FR ids, status
    emoji) are dropped.
    """
    return [(pos + m.start(), pos + m.end()) for pos, line in lines(text) if is_table_row(line)
            for m in re.finditer(r"[^|]+", line) if re.search(r"[A-Za-z]{3,}", m.group())]


def word_findings(text, find_terms):
    """Apply the word rules to one block. Return (start, end, rule, term) for each rule break.

    No passage counts two times. If one match is inside another, the glossary
    match stays, because it has the project replacement. If there is no glossary
    match, the longest match stays.
    """
    found = find_terms(text) + [(m.start(), m.end(), rule, m.group())
                                for rule, pattern in WORD_PATTERNS.items() for m in pattern.finditer(text)]
    found.sort(key=lambda f: (f[2] != "domain_avoid", f[0] - f[1], f[0]))
    kept = []
    for f in found:
        if not any(k[0] <= f[0] and f[1] <= k[1] or f[0] <= k[0] and k[1] <= f[1] for k in kept):
            kept.append(f)
    return kept


def sentences(block):
    """Split one block into sentences. Return the position and the text of each sentence."""
    start = re.match(r"\s*(?:#{1,6}\s*)?(?:(?:[-*+]|\d+[.)])\s+)?(?:>\s?)?", block).end()
    out = []
    for m in re.finditer(r"(?<=[.!?:])\s+(?=[A-Z0-9\"'\-])|\Z", block):
        sentence = block[start:m.start()]
        if sentence.strip():
            out.append((start + len(sentence) - len(sentence.lstrip()), " ".join(sentence.split())))
        start = max(start, m.end())
    return out


def wc(s):
    return len([w for w in re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-/]*", s)])


def slen(s):
    """Sentence length for the word limit. Text in parentheses is one word."""
    return wc(re.sub(r"\([^()]*\)", " x ", s))


def long_paragraphs(text):
    """Return the position of each paragraph with more than MAX_PARAGRAPH_SENTENCES sentences.

    A list item is not prose, and a line that continues it (indented under it)
    is not prose.
    """
    out, prose, in_list = [], [], False
    for pos, line in (*lines(plain(text)), (len(text), "")):
        if not line.strip() or is_table_row(line):
            if len(sentences("\n".join(ln for _, ln in prose))) > MAX_PARAGRAPH_SENTENCES:
                out.append(prose[0][0])
            prose, in_list = [], False
        elif LIST_LINE.match(line):
            in_list = True
        elif not (in_list and line[:1] in " \t"):
            in_list = False
            prose.append((pos + len(line) - len(line.lstrip()), line))
    return out


def suggestion(rule, key, term, avoid):
    """Return the replacement for a word, or None."""
    if rule == "domain_avoid":
        return avoid[key]
    use = BANNED.get(key) if rule == "banned_word" else None
    return use[0].upper() + use[1:] if use and term[0].isupper() else use


def lint(text, show=0, check_tables=True, domain=((), {})):
    safe, avoid = domain
    find_terms = term_finder(safe, avoid)
    body = mask(text)
    blocks = prose_blocks(body)
    cells = table_cells(body) if check_tables else []

    def squash(start, end):
        return " ".join(plain(body[start:end]).split())

    # One finding: position, rule, term, key in the word lists, and the cell or None.
    found, sents = [], []
    for start, end in blocks:
        block = body[start:end]
        found += [(start + a, rule, squash(start + a, start + b), key, None)
                  for a, b, rule, key in word_findings(block, find_terms)]
        found += [(start + m.start(), "semicolon", ";", None, None) for m in re.finditer(";", block)]
        sents += [(start + a, sentence) for a, sentence in sentences(plain(block))]
    cf = [(start + a, rule, squash(start + a, start + b), key, squash(start, end)) for start, end in cells
          for a, b, rule, key in word_findings(body[start:end], find_terms)]
    cf.sort(key=lambda f: f[0])
    longs = sorted(((slen(s), s, pos) for pos, s in sents if slen(s) > MAX_INSTRUCTION_WORDS), reverse=True)
    found += [(pos, "long_sentence(>20w)", s[:TERM_PREVIEW_CHARS], None, None) for _, s, pos in longs]
    found += [(pos, "long_paragraph(>6s)", plain(body[pos:]).split("\n")[0][:TERM_PREVIEW_CHARS], None, None)
              for pos in long_paragraphs(body)]

    words = (sum(wc(s) for _, s in sents) + sum(wc(body[a:b]) for a, b in cells)) or 1
    v = {rule: sum(f[1] == rule for f in found) for rule in (
        "long_sentence(>20w)", "semicolon", "contraction", "passive_voice", "ing_main_verb", "nominalization",
        "present_perfect", "latin_abbreviation", "phrasal_verb", "banned_word", "british_spelling",
        "this_without_noun", "marketing_adjective", "modal_hedge", "domain_avoid", "long_paragraph(>6s)")}
    v["table_cell_word_rule"] = len(cf)
    total = sum(v.values())

    def keys(rule):
        return list(dict.fromkeys(f[3] for f in sorted(found, key=lambda f: f[0]) if f[1] == rule))

    out = {
        "words": words, "sentences": len(sents), "table_cells": len(cells),
        "violations": v, "total": total,
        "total_per100w": round(total*100.0/words, SCORE_DECIMALS),
        "em_dash(not_counted)": sum(len(re.findall("[—–]", body[a:b])) for a, b in blocks),
        "longest_sentence_words": max((slen(s) for _, s in sents), default=0),
        "sample_marketing": keys("marketing_adjective")[:SAMPLE_LIMIT],
        "sample_banned": keys("banned_word")[:SAMPLE_LIMIT],
        "sample_phrasal": keys("phrasal_verb")[:SAMPLE_LIMIT],
    }
    if avoid:
        out["domain_replacements"] = {w: avoid[w] for w in keys("domain_avoid")}
    if show:
        out["worst_sentences"] = [{"words": n, "text": s[:SENTENCE_PREVIEW_CHARS]} for n, s, _ in longs[:show]]
    if show or cf:
        out["table_cell_findings"] = [
            {"rule": CELL_RULE_NAMES[rule], "term": key,
             **({"use_instead": avoid[key]} if rule == "domain_avoid" else {}), "cell": cell[:CELL_PREVIEW_CHARS]}
            for _, rule, _, key, cell in cf[:show or CELL_SUMMARY_LIMIT]]
    if show:
        out["findings_total"] = total
        out["findings"] = []
        for pos, rule, term, key, _ in sorted(found + cf, key=lambda f: (f[0], f[1]))[:show]:
            # The line and the column start at 1.
            finding = {"rule": rule, "term": term, "line": text.count("\n", 0, pos) + 1,
                       "column": pos - text.rfind("\n", 0, pos)}
            use = suggestion(rule, key, term, avoid)
            if use:
                finding["suggestion"] = use
            out["findings"].append(finding)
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
