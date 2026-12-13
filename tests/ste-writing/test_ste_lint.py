import ast
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "skills/ste-writing/scripts/ste_lint.py"
# Do not write a __pycache__ folder into the skill folder. A scanner flags it.
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("ste_lint", SCRIPT)
ste_lint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ste_lint)


def v(text):
    return ste_lint.lint(text)["violations"]


def run(*args, stdin=None):
    return subprocess.run([sys.executable, str(SCRIPT), *args],
                          input=stdin, capture_output=True, text=True)


class SteLintTest(unittest.TestCase):
    def test_clean_text_has_no_violations(self):
        r = ste_lint.lint("The operator restarts the service. The system shows the status.")
        self.assertEqual(r["total"], 0)

    def test_each_rule_fires(self):
        self.assertEqual(v("Open the file; read line 3.")["semicolon"], 1)
        self.assertEqual(v("The tool doesn't run.")["contraction"], 1)
        self.assertEqual(v("The file is deleted by the agent.")["passive_voice"], 1)
        self.assertEqual(v("The system is checking the queue.")["ing_main_verb"], 1)
        self.assertGreaterEqual(v("Perform an analysis of the log.")["nominalization"], 1)
        self.assertEqual(v("Spin up the server.")["phrasal_verb"], 1)
        self.assertEqual(v("Utilize the cache.")["banned_word"], 1)
        self.assertEqual(v("A seamless install.")["marketing_adjective"], 1)
        self.assertEqual(v("It is important to note that the job stops.")["modal_hedge"], 1)
        self.assertEqual(v(" ".join(["word"] * 21) + ".")["long_sentence(>20w)"], 1)

    def test_every_word_in_the_replacement_table_is_banned(self):
        self.assertEqual(v("Regarding the file, read it.")["banned_word"], 1)
        self.assertEqual(v("Concerning the file, read it.")["banned_word"], 1)

    def test_possessive_is_not_a_contraction(self):
        self.assertEqual(v("The operator's screen shows the job.")["contraction"], 0)

    def test_domain_noun_is_not_flagged(self):
        text = "Python has a first-class function type."
        self.assertEqual(v(text)["marketing_adjective"], 1)
        soft = ste_lint.load_domain(["software"])
        self.assertEqual(ste_lint.lint(text, domain=soft)["violations"]["marketing_adjective"], 0)

    def test_domain_avoid_word_reports_replacement(self):
        park = ste_lint.load_domain(["parking"])
        r = ste_lint.lint("The car park has 400 spaces.", domain=park)
        self.assertEqual(r["violations"]["domain_avoid"], 1)
        self.assertEqual(r["domain_replacements"], {"car park": "parking facility"})
        clean = ste_lint.lint("The parking facility has 400 spaces.", domain=park)
        self.assertEqual(clean["violations"]["domain_avoid"], 0)

    def test_dictionaries_load_with_one_type_per_word(self):
        for name in ("software", "parking"):
            safe, avoid = ste_lint.load_domain([name])
            # Count source rows too. A duplicate avoid key disappears in a dict.
            path = Path(ste_lint.REF_DIR) / f"dictionary-{name}.md"
            rows = [line for line in path.read_text(encoding="utf-8").splitlines()
                    if line.lstrip().startswith("|")][2:]
            self.assertEqual(len(rows), len(safe) + len(avoid), name)
            self.assertGreater(len(safe), 30)
            self.assertGreater(len(avoid), 10)
            self.assertEqual(len(safe), len(set(safe)), name)
            self.assertFalse(set(safe) & set(avoid), name)

    def test_software_terms_and_replacements(self):
        software = ste_lint.load_domain(["software"])
        terms = {"microservice", "dead letter queue", "foreign key", "health check",
                 "audit log", "unit test", "environment variable", "synchronize"}
        self.assertTrue(terms.issubset(software[0]))
        text = "The async request runs a DB query after the DB migration."
        self.assertEqual(v(text)["domain_avoid"], 0)
        result = ste_lint.lint(text, domain=software)
        self.assertEqual(result["domain_replacements"], {
            "async request": "asynchronous request",
            "db query": "database query",
            "db migration": "database migration",
        })
        clean = "The asynchronous request runs a database query after the database migration."
        self.assertEqual(ste_lint.lint(clean, domain=software)["total"], 0)

    def test_combined_domains_keep_both_sets_of_rules(self):
        text = "The DB query lists each car park."
        result = run("--domain", "software,parking", "--show", "5", stdin=text)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["domain_replacements"],
                         {"db query": "database query", "car park": "parking facility"})
        domain = ste_lint.load_domain(["software", "parking"])
        self.assertFalse(set(domain[0]) & set(domain[1]))
        clean = "The audit log shows who changed the fee for each parking facility."
        self.assertEqual(ste_lint.lint(clean, domain=domain)["total"], 0)

    def test_unknown_domain_exits_2(self):
        self.assertEqual(run("--domain", "nope", stdin="x").returncode, 2)

    def test_bad_arguments_exit_2_with_a_message(self):
        for args in (["--show"], ["--show", "x"], ["--show", "-1"],
                     ["--max-per100w", "high"], ["--domain"]):
            p = run(*args, stdin="x")
            self.assertEqual(p.returncode, 2, args)
            self.assertIn("ste_lint:", p.stderr, args)

    def test_long_paragraph_counts_prose_but_not_list_items(self):
        prose = " ".join(f"The operator starts job {n}." for n in range(7))
        self.assertEqual(v(prose)["long_paragraph(>6s)"], 1)
        items = "\n".join(f"- The operator starts job {n}." for n in range(7))
        self.assertEqual(v(items)["long_paragraph(>6s)"], 0)

    def test_code_frontmatter_and_em_dash_are_not_counted(self):
        text = "---\ntitle: x; y\n---\n\n```\nx; y\n```\n\nOperator — restarts services.\n"
        r = ste_lint.lint(text)
        self.assertEqual(r["violations"]["semicolon"], 0)
        self.assertEqual(r["em_dash(not_counted)"], 1)
        self.assertEqual(r["total"], 0)

    def test_table_cells_get_word_rules_only(self):
        text = "| Step | Action |\n|---|---|\n| 1 | The service is restarted |\n"
        self.assertEqual(ste_lint.lint(text)["violations"]["table_cell_word_rule"], 1)
        self.assertEqual(ste_lint.lint(text, check_tables=False)["total"], 0)

    def test_max_per100w_gate_fails(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "doc.md"
            f.write_text("Utilize the seamless cache; it doesn't work.\n")
            self.assertEqual(run("--max-per100w", "1.0", str(f)).returncode, 1)

    def test_max_per100w_gate_fails_on_stdin(self):
        p = run("--max-per100w", "0.5", stdin="Utilize the seamless cache; it doesn't work.")
        self.assertEqual(p.returncode, 1)

    def test_glossary_flags_avoid_word_and_reports_name(self):
        with tempfile.TemporaryDirectory() as d:
            g = Path(d) / "terms.md"
            g.write_text("| Word | Type | Meaning | Use instead |\n|---|---|---|---|\n"
                         "| user | TN | A person who uses the tool | — |\n"
                         "| customer | avoid | | user |\n")
            domain = ste_lint.load_domain([], [str(g)])
            r = ste_lint.lint("The customer opens the report.", domain=domain)
            self.assertEqual(r["violations"]["domain_avoid"], 1)
            self.assertEqual(r["domain_replacements"], {"customer": "user"})
            self.assertEqual(run("--glossary", str(g), stdin="The user opens the report.").returncode, 0)
            self.assertEqual(run("--glossary", str(g) + ".missing", stdin="x").returncode, 2)

    def lint_with(self, text, *glossaries, names=()):
        """Lint the text with glossaries. A glossary maps a word to its replacement, or to None if approved."""
        with tempfile.TemporaryDirectory() as d:
            paths = []
            for i, words in enumerate(glossaries):
                path = Path(d) / f"{i}.md"
                path.write_text("".join(f"| {w} | avoid | | {use} |\n" if use else f"| {w} | TN | A term | — |\n"
                                        for w, use in words.items()), encoding="utf-8")
                paths.append(str(path))
            return ste_lint.lint(text, show=9, domain=ste_lint.load_domain(list(names), paths))

    def assert_hits(self, count, text, *glossaries, names=()):
        """The same words give the same number of glossary hits in a paragraph and in a table cell."""
        prose = self.lint_with(text, *glossaries, names=names)
        self.assertEqual(prose["violations"]["domain_avoid"], count, text)
        cells = self.lint_with(f"| {text} |\n", *glossaries, names=names)["table_cell_findings"]
        self.assertEqual(sum(f["rule"] == "domain avoid word" for f in cells), count, text)

    def test_last_glossary_wins(self):
        approve, avoid = {"customer": None}, {"customer": "user"}
        text = "The customer opens the report."
        self.assert_hits(0, text, avoid, approve)
        self.assert_hits(1, text, approve, avoid)
        # The order on the command line decides.
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d) / "a.md", Path(d) / "b.md"
            a.write_text("| customer | TN | A buyer | — |\n", encoding="utf-8")
            b.write_text("| customer | avoid | | user |\n", encoding="utf-8")
            for first, last, count in ((a, b, 1), (b, a, 0)):
                p = run("--glossary", str(first), "--glossary", str(last), stdin=text)
                self.assertEqual(json.loads(p.stdout)["violations"]["domain_avoid"], count)

    def test_last_glossary_gives_the_replacement(self):
        r = self.lint_with("The customer pays.", {"customer": "user"}, {"customer": "buyer"})
        self.assertEqual(r["domain_replacements"], {"customer": "buyer"})

    def test_avoid_removes_an_earlier_approval(self):
        text = "A robust install."
        self.assertEqual(self.lint_with(text, {"robust": None})["total"], 0)
        banned = self.lint_with(text, {"robust": None}, {"robust": "stable"})
        self.assertEqual((banned["total"], banned["violations"]["domain_avoid"]), (1, 1))

    def test_glossary_wins_over_a_bundled_dictionary(self):
        text = "The car park has 400 spaces."
        self.assert_hits(1, text, names=["parking"])
        self.assert_hits(0, text, {"car park": None}, names=["parking"])
        # An approved phrase also wins over a bundled "avoid" word inside it.
        self.assert_hits(0, "The car park pass costs 5 euros.", {"car park pass": None}, names=["parking"])
        # The bundled dictionary approves "parking facility".
        self.assert_hits(1, "The parking facility is open.", {"facility": "site"}, names=["parking"])

    def test_avoid_word_matches_its_regular_plural(self):
        glossary = {"customer": "user", "box": "container", "query": "request"}
        for one, many in (("customer", "customers"), ("box", "boxes"), ("query", "queries")):
            self.assert_hits(1, f"The {one} list.", glossary)
            self.assert_hits(1, f"The {many} list.", glossary)
        self.assertEqual(self.lint_with("The customers pay.", glossary)["domain_replacements"], {"customer": "user"})
        # "-es" is a plural only after some letters: "wipes" is not the plural of "wip".
        self.assert_hits(0, "The script wipes the disk.", names=["software"])
        self.assert_hits(1, "The batches stop.", {"batch": "group"})
        self.assert_hits(0, "The customers list.", {"customer": "user"}, {"customer": None})
        self.assert_hits(0, "The customers list.", {"customers": "users"}, {"customer": None})

    def test_singular_and_plural_rows_count_one_time(self):
        self.assert_hits(2, "The customer sees the customers.", {"customer": "user", "customers": "users"})

    def test_show_with_several_files_prints_one_json_object(self):
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d) / "a.md", Path(d) / "b.md"
            a.write_text("The operator starts the service.\n")
            b.write_text("The operator stops the service.\n")
            p = run("--show", "3", str(a), str(b))
            self.assertEqual(p.returncode, 0)
            self.assertEqual(set(json.loads(p.stdout)), {str(a), str(b)})

    def test_limit_gives_the_same_decision_in_both_formats(self):
        with tempfile.TemporaryDirectory() as d:
            good, bad = Path(d) / "good.md", Path(d) / "bad.md"
            good.write_text("The operator starts the service.\n", encoding="utf-8")
            bad.write_text("Utilize the cache now please.\n", encoding="utf-8")  # 1 hit in 5 words: 20.0
            for files in ([good], [bad], [good, bad], [bad, good]):
                for limit, above in (("19.99", True), ("20.0", False), ("20.01", False)):
                    code = 1 if above and bad in files else 0
                    for show in ([], ["--show", "3"]):
                        p = run(*show, "--max-per100w", limit, *map(str, files))
                        self.assertEqual(p.returncode, code, (files, limit, show))
                        self.assertEqual(str(bad) in p.stderr, bool(code), (files, limit, show))
                        self.assertNotIn(str(good), p.stderr)

    def test_bad_input_files_exit_2_and_give_no_scores(self):
        with tempfile.TemporaryDirectory() as d:
            good, latin, folder = Path(d) / "good.md", Path(d) / "latin.md", Path(d) / "folder"
            good.write_text("The operator starts the service.\n", encoding="utf-8")
            latin.write_bytes("caf\u00e9".encode("latin-1"))
            folder.mkdir()
            bad = [str(latin), str(folder), str(Path(d) / "missing.md"), str(Path(d) / "*.txt")]
            for show in ([], ["--show", "3"]):
                for paths in (*([b] for b in bad), bad):
                    p = run(*show, str(good), *paths)
                    self.assertEqual((p.returncode, p.stdout), (2, ""), paths)
                    self.assertNotIn("Traceback", p.stderr)
                    for path in paths:
                        self.assertIn(path, p.stderr)
            p = run("--glossary", str(latin), str(good))
            self.assertEqual(p.returncode, 2)
            self.assertIn(str(latin), p.stderr)
        p = subprocess.run([sys.executable, "-X", "utf8", str(SCRIPT)], input=b"caf\xe9", capture_output=True)
        self.assertEqual((p.returncode, p.stdout), (2, b""))

    def test_wildcard_skips_folders_and_reads_each_file_once(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "folder").mkdir()
            for name in ("a.md", "b[1].md"):
                (Path(d) / name).write_text("The operator starts the service.\n", encoding="utf-8")
            p = run(str(Path(d) / "*"), str(Path(d) / "a.md"))
            self.assertEqual((p.returncode, len(p.stdout.splitlines())), (0, 2), p.stderr)
            # A name with a bracket is a file, not only a wildcard.
            self.assertEqual(run(str(Path(d) / "b[1].md")).returncode, 0)

    # One text for each word rule. The table check and the prose check share these rules.
    WORD_RULES = {
        "contraction": "The tool doesn't run",
        "passive_voice": "The file is deleted",
        "ing_main_verb": "The system is checking the queue",
        "nominalization": "Make use of the log",
        "present_perfect": "The job has completed",
        "latin_abbreviation": "Use a short name, e.g. NTP",
        "phrasal_verb": "Spin up the server",
        "banned_word": "Stop the job in order to save power",
        "british_spelling": "The behaviour changed",
        "this_without_noun": "If you do this, the cover breaks",
        "marketing_adjective": "A seamless setup",
        "modal_hedge": "It is important to note that the job stops",
        "domain_avoid": "The season ticket costs 5 euros",
    }

    def found(self, text, names=("parking",)):
        """Return the findings as (rule, term, line, column)."""
        r = ste_lint.lint(text, show=999, domain=ste_lint.load_domain(list(names)))
        self.assertEqual((len(r["findings"]), r["findings_total"]), (r["total"], r["total"]), text)
        return [(f["rule"], f["term"], f["line"], f["column"]) for f in r["findings"]]

    def test_whitespace_does_not_change_the_findings(self):
        for rule, text in self.WORD_RULES.items():
            expected = [f[:2] for f in self.found(text)]
            self.assertEqual([f[0] for f in expected], [rule], text)
            for gap in ("\n", "  ", "\t", " \n  "):
                got = self.found(text.replace(" ", gap))
                self.assertEqual([f[:2] for f in got], expected, (gap, text))
            item = self.found("- " + text.replace(" ", "\n  "))
            self.assertEqual([f[:2] for f in item], expected, text)

    def test_separate_elements_never_form_a_match(self):
        for first, last in (("The job is", "running now"), ("Stop it in order", "to save power"),
                            ("The file is", "deleted files stay"), ("The job has", "completed jobs stay")):
            for text in (f"{first}\n\n{last}", f"# {first}\n{last}", f"- {first}\n- {last}",
                         f"1. {first}\n2. {last}", f"| {first} | {last} |", f"| {first} |\n| {last} |",
                         f"{first}\n| {last} |", f"{first}\n```\ncode\n```\n{last}",
                         f"{first} `code` {last}", f"{first} <!-- note --> {last}"):
                self.assertEqual(self.found(text), [], text)

    def test_tables_and_paragraphs_give_the_same_word_findings(self):
        for rule, text in self.WORD_RULES.items():
            twice = f"{text}. {text}."
            prose, cell = self.found(twice), self.found(f"| {twice} |")
            self.assertEqual([f[0] for f in prose], [rule, rule], text)
            self.assertEqual([f[:2] for f in cell], [f[:2] for f in prose], text)
            # The cell text starts at column 3.
            self.assertEqual([f[3] for f in cell], [f[3] + 2 for f in prose], text)
        r = ste_lint.lint("| The behaviour changed. | The file is deleted; the job is stopped |")
        self.assertEqual((r["total"], r["violations"]["table_cell_word_rule"]), (3, 3))
        self.assertEqual({f["rule"] for f in r["table_cell_findings"]}, {"british spelling", "passive voice"})

    def test_no_passage_counts_two_times(self):
        self.assertEqual(self.found("It is important to note that the job stops."),
                         [("modal_hedge", "It is important to note", 1, 1)])
        self.assertEqual([f[0] for f in self.found("The utilization of the disk is high.")], ["nominalization"])
        self.assertEqual([f[0] for f in self.found("The report was provided on Monday.")], ["passive_voice"])
        # The glossary finding stays, because it has the project replacement.
        for word, text in (("leverage", "Leverage the cache."), ("utilize", "The operator utilizes the cache."),
                           ("behaviour", "The behaviour changed.")):
            r = self.lint_with(text, {word: "project word"})
            self.assertEqual([(f["rule"], f["suggestion"]) for f in r["findings"]], [("domain_avoid", "project word")])

    def test_approved_word_does_not_hide_a_longer_banned_phrase(self):
        r = self.lint_with("Stop the job in the event that it fails.", {"event": None})
        self.assertEqual(r["violations"]["banned_word"], 1)

    def test_findings_have_the_position_in_the_original_text(self):
        text = ("---\ntitle: utilize\n---\n\n<!-- utilize -->\n# Utilize the cache\n\n"
                "```\nutilize; x\n```\n\nRun `utilize` now; utilize it in\norder to wait. \u0130 utilize.\n\n"
                "| `a` | Utilize utilize |\n")
        self.assertEqual(self.found(text), [
            ("banned_word", "Utilize", 6, 3),
            ("semicolon", ";", 12, 18),
            ("banned_word", "utilize", 12, 20),
            ("banned_word", "in order to", 12, 31),
            ("banned_word", "utilize", 13, 18),
            ("banned_word", "Utilize", 15, 9),
            ("banned_word", "utilize", 15, 17)])

    def test_sentence_and_paragraph_findings_have_a_position(self):
        long = " ".join(["word"] * 21) + "."
        self.assertEqual([(f[0], *f[2:]) for f in self.found(f"# Title\n\n- Stop it. W{long}")],
                         [("long_sentence(>20w)", 3, 12)])
        prose = "\n".join(f"The operator starts job {n}." for n in range(7))
        self.assertEqual([(f[0], *f[2:]) for f in self.found(f"# Title\n\n{prose}\n")],
                         [("long_paragraph(>6s)", 3, 1)])

    def test_show_limits_the_findings_but_not_the_total(self):
        r = ste_lint.lint("Utilize it. Utilize it. Utilize it.", show=2)
        self.assertEqual((len(r["findings"]), r["findings_total"]), (2, 3))
        self.assertNotIn("findings", ste_lint.lint("Utilize it."))

    def test_suggestions_match_the_table_in_the_skill(self):
        def suggestion(text):
            return ste_lint.lint(text, show=1)["findings"][0].get("suggestion")
        self.assertEqual(suggestion("Utilize the cache."), "Use")
        self.assertEqual(suggestion("The job utilizes the cache."), "uses")
        self.assertIsNone(suggestion("The aforementioned job stops."))
        skill = (SCRIPT.parents[1] / "SKILL.md").read_text(encoding="utf-8")
        rows = skill.split("| Do not write | Write |\n|---|---|\n")[1].split("\n\n")[0].splitlines()
        self.assertGreater(len(rows), 10)
        for row in rows:
            words, use = (c.strip() for c in row.strip("|").split("|"))
            for word in words.split(", "):
                found = ste_lint.lint(word, show=1)["findings"]
                self.assertEqual(len(found), 1, word)
                self.assertTrue(use.startswith(found[0].get("suggestion", "")), word)

    def test_present_perfect_fires_with_no_hedge_exception(self):
        self.assertEqual(v("The job has completed.")["present_perfect"], 1)
        self.assertEqual(v("We had sent the report.")["present_perfect"], 1)
        self.assertEqual(v("The request may have failed.")["present_perfect"], 1)
        self.assertEqual(v("It is possible that the request failed.")["present_perfect"], 0)

    def test_british_spelling_fires(self):
        self.assertEqual(v("The behaviour of the organisation changed.")["british_spelling"], 2)
        self.assertEqual(v("The behavior of the organization changed.")["british_spelling"], 0)

    def test_this_without_noun_fires(self):
        self.assertEqual(v("The cover is locked. This can cause damage.")["this_without_noun"], 1)
        self.assertEqual(v("If you do this, the cover breaks.")["this_without_noun"], 1)
        self.assertEqual(v("This error can cause damage.")["this_without_noun"], 0)

    def test_latin_abbreviation_fires(self):
        self.assertEqual(v("Use a short name, e.g. the NTP server.")["latin_abbreviation"], 1)
        self.assertEqual(v("Add logs, metrics, etc.")["latin_abbreviation"], 1)

    def test_parentheses_count_as_one_word(self):
        words = " ".join(["word"] * 18)
        self.assertEqual(v(f"{words} (one two three four five six).")["long_sentence(>20w)"], 0)
        self.assertEqual(v(f"{words} one two three four five six.")["long_sentence(>20w)"], 1)

    def test_wrapped_line_joins_its_sentence(self):
        words = " ".join(["word"] * 11)
        self.assertEqual(v(f"{words}\n{words}.")["long_sentence(>20w)"], 1)

    def test_wrapped_bullets_are_not_a_long_paragraph(self):
        text = "\n".join(f"- Item {i} starts here.\n  It wraps here." for i in range(8))
        self.assertEqual(v(text)["long_paragraph(>6s)"], 0)

    def test_checker_imports_no_network_module(self):
        # README says the checker runs locally and sends no text anywhere.
        tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
        imported = {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import)
                    for a in n.names}
        imported |= {n.module.split(".")[0] for n in ast.walk(tree)
                     if isinstance(n, ast.ImportFrom) and n.module}
        self.assertEqual(imported, {"re", "sys", "json", "glob", "os"})


if __name__ == "__main__":
    unittest.main()
