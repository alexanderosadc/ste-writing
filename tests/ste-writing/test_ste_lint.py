import importlib.util
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "skills/ste-writing/scripts/ste_lint.py"
spec = importlib.util.spec_from_file_location("ste_lint", SCRIPT)
ste_lint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ste_lint)


def v(text):
    return ste_lint.lint(text)["violations"]


def test_clean_text_has_no_violations():
    r = ste_lint.lint("The operator restarts the service. The system shows the status.")
    assert r["total"] == 0


def test_each_rule_fires():
    assert v("Open the file; read line 3.")["semicolon"] == 1
    assert v("The tool doesn't run.")["contraction"] == 1
    assert v("The file is deleted by the agent.")["passive_voice"] == 1
    assert v("The system is checking the queue.")["ing_main_verb"] == 1
    assert v("Perform an analysis of the log.")["nominalization"] >= 1
    assert v("Spin up the server.")["phrasal_verb"] == 1
    assert v("Utilize the cache.")["banned_word"] == 1
    assert v("A seamless install.")["marketing_adjective"] == 1
    assert v("It is important to note that the job stops.")["modal_hedge"] == 1
    assert v(" ".join(["word"] * 21) + ".")["long_sentence(>20w)"] == 1


def test_possessive_is_not_a_contraction():
    assert v("The operator's screen shows the job.")["contraction"] == 0


def test_domain_noun_is_not_flagged():
    text = "Python has a first-class function type."
    assert v(text)["marketing_adjective"] == 1
    soft = ste_lint.load_domain(["software"])
    assert ste_lint.lint(text, domain=soft)["violations"]["marketing_adjective"] == 0


def test_domain_avoid_word_reports_replacement():
    park = ste_lint.load_domain(["parking"])
    r = ste_lint.lint("The car park has 400 spaces.", domain=park)
    assert r["violations"]["domain_avoid"] == 1
    assert r["domain_replacements"] == {"car park": "parking facility"}
    assert ste_lint.lint("The parking facility has 400 spaces.", domain=park)["violations"]["domain_avoid"] == 0


def test_dictionaries_load_with_one_type_per_word():
    for name in ("software", "parking"):
        safe, avoid = ste_lint.load_domain([name])
        assert len(safe) > 30 and len(avoid) > 10
        assert len(safe) == len(set(safe)), name
        assert not set(safe) & set(avoid), name


def test_unknown_domain_exits_2():
    p = subprocess.run([sys.executable, str(SCRIPT), "--domain", "nope"],
                       input="x", capture_output=True, text=True)
    assert p.returncode == 2


def test_code_frontmatter_and_em_dash_are_not_counted():
    text = "---\ntitle: x; y\n---\n\n```\nx; y\n```\n\nOperator — restarts services.\n"
    r = ste_lint.lint(text)
    assert r["violations"]["semicolon"] == 0
    assert r["em_dash(not_counted)"] == 1
    assert r["total"] == 0


def test_table_cells_get_word_rules_only():
    text = "| Step | Action |\n|---|---|\n| 1 | The service is restarted |\n"
    r = ste_lint.lint(text)
    assert r["violations"]["table_cell_word_rule"] == 1
    assert ste_lint.lint(text, check_tables=False)["total"] == 0


def test_max_per100w_gate_fails(tmp_path):
    f = tmp_path / "doc.md"
    f.write_text("Utilize the seamless cache; it doesn't work.\n")
    p = subprocess.run([sys.executable, str(SCRIPT), "--max-per100w", "1.0", str(f)],
                       capture_output=True, text=True)
    assert p.returncode == 1


def test_present_perfect_fires_but_hedge_does_not():
    assert v("The job has completed.")["present_perfect"] == 1
    assert v("We had sent the report.")["present_perfect"] == 1
    assert v("The request may have failed.")["present_perfect"] == 0


def test_latin_abbreviation_fires():
    assert v("Use a short name, e.g. the NTP server.")["latin_abbreviation"] == 1
    assert v("Add logs, metrics, etc.")["latin_abbreviation"] == 1


def test_parentheses_count_as_one_word():
    words = " ".join(["word"] * 18)
    assert v(f"{words} (one two three four five six).")["long_sentence(>20w)"] == 0
    assert v(f"{words} one two three four five six.")["long_sentence(>20w)"] == 1


def test_wrapped_line_joins_its_sentence():
    words = " ".join(["word"] * 11)
    assert v(f"{words}\n{words}.")["long_sentence(>20w)"] == 1


def test_wrapped_bullets_are_not_a_long_paragraph():
    text = "\n".join(f"- Item {i} starts here.\n  It wraps here." for i in range(8))
    assert v(text)["long_paragraph(>6s)"] == 0
