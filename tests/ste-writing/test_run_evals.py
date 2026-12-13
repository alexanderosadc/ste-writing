import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "evals/ste-writing/run_evals.py"
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("run_evals", SCRIPT)
run_evals = importlib.util.module_from_spec(spec)
spec.loader.exec_module(run_evals)

CASE = {"id": "a", "prompt": "p", "expected_output": "e", "assertions": ["Keeps 5.", "Runs it."],
        "assertion_types": ["meaning", "house rule"], "checks": [{"type": "output_contains", "text": "5"}],
        "check_types": ["meaning"]}


class RunEvalsTest(unittest.TestCase):
    def test_each_case_has_types_and_files(self):
        cases = json.loads((SCRIPT.parent / "evals.json").read_text(encoding="utf-8"))["evals"]
        self.assertEqual(len(run_evals.select(cases, [])), len({c["id"] for c in cases}))
        for case in cases:
            for name in case.get("files", []):
                self.assertTrue((SCRIPT.parent / name).is_file(), name)

    def test_wrong_types_and_unknown_cases_stop_the_run(self):
        for case in ({**CASE, "assertion_types": ["meaning"]}, {**CASE, "check_types": ["other"]}):
            with self.assertRaises(SystemExit):
                run_evals.select([case], [])
        with self.assertRaises(SystemExit):
            run_evals.select([CASE], ["b"])

    def test_stage_puts_the_cases_in_the_skill_without_the_types(self):
        with tempfile.TemporaryDirectory() as folder:
            skill = run_evals.stage("HEAD", [CASE, {**CASE, "id": "b", "files": ["files/glossary.md"]}], folder)
            self.assertTrue((skill / "SKILL.md").is_file())
            self.assertTrue((skill / "evals/files/glossary.md").is_file())
            entries = json.loads((skill / "evals/evals.json").read_text(encoding="utf-8"))["evals"]
            self.assertEqual([e["files"] for e in entries], [[], ["files/glossary.md"]])
            self.assertFalse([k for e in entries for k in e if k.endswith("_types")])

    def test_report_counts_each_type_and_condition(self):
        with tempfile.TemporaryDirectory() as folder:
            run = Path(folder) / "run-1"

            def trial(condition, name, results, direct, score=1.0):
                path = run / "codex" / condition / "trials" / name
                path.mkdir(parents=True)
                (path / "reward.json").write_text(json.dumps({
                    "entry_id": "a", "agent": "codex", "model": "m", "details": {"behavior_check": {
                        "score": score, "results": results,
                        "declarative_checks": {"results": [{"passed": direct}]}}}}), encoding="utf-8")

            trial("with-skill", "t1", [{"step": 1, "passed": True}, {"step": 2, "passed": False, "reason": "no run"}], True)
            trial("with-skill", "t2", [], None, score=None)
            trial("without-skill", "t1", [{"step": 1, "passed": False, "reason": "lost 5"}, {"step": 2, "passed": None}], None)
            (run / "run_config.json").write_text(json.dumps(
                {"judge": {"model": "j"}, "evaluated_source": {"revision": "abc"}}), encoding="utf-8")
            (run / "result.json").write_text(json.dumps({"evaluated_at": "2026-12-13"}), encoding="utf-8")
            text = run_evals.report([run], [CASE])
        for part in ("revision: `abc`", "agent: `codex`", "model: `m`", "judge: `j`", "date: `2026-12-13`",
                     "with-skill: attempts without a score: 1: a",
                     "| run-1 | with-skill | meaning | 2 | 0 | 0 | 100% |",
                     "| run-1 | with-skill | house rule | 0 | 1 | 0 | 0% |",
                     "| run-1 | without-skill | meaning | 0 | 1 | 1 | 0% |",
                     "| run-1 | without-skill | house rule | 0 | 0 | 1 | no result |",
                     "`a`: Runs it. Reason: no run"):
            self.assertIn(part, text)


if __name__ == "__main__":
    unittest.main()
