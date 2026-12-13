#!/usr/bin/env python3
"""Run the ste-writing eval cases on one version of the skill, and report each assertion type.

SkillEvaluator reads only <skill>/evals/evals.json, and this repository keeps the cases outside
the skill. This script copies the skill and the cases from git to a temporary folder, and starts
SkillEvaluator there. It needs SkillEvaluator, Docker, and a configured model provider.

    # Show the plan and the command, and start nothing
    python3 evals/ste-writing/run_evals.py --dry-run
    # Run all cases on the last commit, with and without the skill
    python3 evals/ste-writing/run_evals.py
    # Run all cases on version 0.2.0, only with the skill
    python3 evals/ste-writing/run_evals.py --revision fdd76c3 --no-baseline
    # Run two cases one time
    python3 evals/ste-writing/run_evals.py --attempts 1 --cases ste-writing-b1-readme,ste-writing-may-doubt
    # Compare finished runs
    python3 evals/ste-writing/run_evals.py --report RUN_FOLDER [RUN_FOLDER ...]

The options after "--" go to SkillEvaluator, for example: -- --model MODEL
"""
import argparse
import io
import json
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL, CASES = "skills/ste-writing", "evals/ste-writing"
RESULTS = ROOT / ".eval-results/ste-writing"
TYPES = ("meaning", "privacy", "house rule")


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, capture_output=True).stdout


def check_types(case):
    """Stop if an assertion or a check has no type, because the report then gives wrong numbers."""
    for items, types in (("assertions", "assertion_types"), ("checks", "check_types")):
        if len(case.get(items, [])) != len(case.get(types, [])) or not set(case.get(types, [])) <= set(TYPES):
            raise SystemExit(f"{case['id']}: {types} does not agree with {items}")


def select(cases, ids):
    """Return the cases with these ids, or all cases."""
    unknown = set(ids) - {c["id"] for c in cases}
    if unknown:
        raise SystemExit(f"unknown case: {', '.join(sorted(unknown))}")
    chosen = [c for c in cases if not ids or c["id"] in ids]
    for case in chosen:
        check_types(case)
    return chosen


def stage(revision, cases, folder):
    """Put the skill from one revision and the cases in a folder. Return the skill folder."""
    def export(rev, path):
        with tarfile.open(fileobj=io.BytesIO(git("archive", rev, path))) as tar:
            tar.extractall(folder, filter="data")
    export(revision, SKILL)
    export("HEAD", f"{CASES}/files")
    skill = Path(folder) / SKILL
    (skill / "evals").mkdir()
    (Path(folder) / CASES / "files").rename(skill / "evals/files")
    # The judge must not see the types. A case with no "files" list would get all test files.
    entries = [{"files": [], **{k: v for k, v in c.items() if not k.endswith("_types")}} for c in cases]
    (skill / "evals/evals.json").write_text(
        json.dumps({"skill_name": skill.name, "evals": entries}, indent=2), encoding="utf-8")
    return skill


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def read_run(run, cases):
    """Return the metadata of one run, and the result of each assertion for each condition."""
    config = read_json(run / "run_config.json")
    info = {"run": run.name, "date": read_json(run / "result.json").get("evaluated_at"),
            "revision": (config.get("evaluated_source") or {}).get("revision"),
            "agent": None, "model": None, "judge": (config.get("judge") or {}).get("model")}
    by_id, conditions = {c["id"]: c for c in cases}, {}
    for trial in sorted(p for p in run.rglob("trials/*") if p.is_dir()):
        rows, unscored = conditions.setdefault(trial.parents[1].name, ([], []))
        data = read_json(trial / "reward.json")
        info["agent"] = info["agent"] or data.get("agent")
        info["model"] = info["model"] or data.get("model")
        case = by_id.get(data.get("entry_id"))
        behavior = (data.get("details") or {}).get("behavior_check") or {}
        if not case or (trial / "failure.json").exists() or behavior.get("score") is None:
            unscored.append(data.get("entry_id") or trial.name)
            continue
        judged = {r["step"]: r for r in behavior["results"] if "step" in r}
        direct = (behavior.get("declarative_checks") or {}).get("results", [])
        for n, (text, kind) in enumerate(zip(case["assertions"], case["assertion_types"]), 1):
            answer = judged.get(n, {})
            rows.append((kind, answer.get("passed"), case["id"], text, answer.get("reason")))
        for check, kind, answer in zip(case.get("checks", []), case.get("check_types", []), direct):
            rows.append((kind, answer.get("passed"), case["id"], f"check {check}.", answer.get("reason")))
    return info, conditions


def report(runs, cases):
    """Return a Markdown report. "Not checked" means that the judge or the check gave no answer."""
    out, failures = ["# ste-writing eval report", ""], []
    table = ["| Run | Condition | Type | Passed | Failed | Not checked | Pass rate |",
             "|---|---|---|---|---|---|---|"]
    for run in runs:
        info, conditions = read_run(Path(run), cases)
        out.append("- " + ", ".join(f"{k}: `{v}`" for k, v in info.items()))
        for condition, (rows, unscored) in sorted(conditions.items()):
            names = f": {', '.join(unscored)}" if unscored else ""
            out.append(f"  - {condition}: attempts without a score: {len(unscored)}{names}")
            for kind in TYPES:
                got = [r[1] for r in rows if r[0] == kind]
                passed, failed = got.count(True), got.count(False)
                rate = f"{passed / (passed + failed):.0%}" if passed + failed else "no result"
                table.append(f"| {info['run']} | {condition} | {kind} | {passed} | {failed} | {got.count(None)} | {rate} |")
            failures += [f"- {info['run']}, {condition}, {kind}, `{case}`: {text} Reason: {reason}"
                         for kind, ok, case, text, reason in rows if ok is False]
    return "\n".join([*out, "", *table, "", "## Failures", "", *(failures or ["None."]), ""])


def main():
    own, extra = sys.argv[1:], []
    if "--" in own:
        own, extra = own[:own.index("--")], own[own.index("--") + 1:]
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--revision", default="HEAD", help="git revision of the skill")
    ap.add_argument("--cases", default="", help="case ids with commas between them. Default: all cases")
    ap.add_argument("--attempts", type=int, default=3, help="attempts for each case and condition")
    ap.add_argument("--agent", default="codex")
    ap.add_argument("--no-baseline", action="store_true", help="do not run the cases without the skill")
    ap.add_argument("--dry-run", action="store_true", help="show the command, and start nothing")
    ap.add_argument("--report", nargs="+", metavar="RUN_FOLDER", help="report finished runs, and start nothing")
    a = ap.parse_args(own)

    all_cases = json.loads(git("show", f"HEAD:{CASES}/evals.json"))["evals"]
    if a.report:
        print(report(a.report, all_cases))
        return 0
    if not a.dry_run and git("status", "--porcelain", "--", SKILL, CASES):
        raise SystemExit("Commit the changes to the skill and the cases first. The report names a commit.")
    cases = select(all_cases, [i for i in a.cases.split(",") if i])
    revision = git("rev-parse", "--verify", f"{a.revision}^{{commit}}").decode().strip()
    total = len(cases) * a.attempts * (1 if a.no_baseline else 2)
    with tempfile.TemporaryDirectory() as folder:
        skill = stage(revision, cases, folder)
        command = ["skillevaluator", "evaluate", str(skill), "--agents", a.agent, "--n-attempts", str(a.attempts),
                   "--no-stop-on-pass", "--max-attempts-total", str(total), "--evaluated-source-revision", revision,
                   "--results-dir", str(RESULTS), *(["--skip-baseline"] if a.no_baseline else []), *extra]
        print(f"{len(cases)} cases, {total} agent runs\n{' '.join(command)}", flush=True)
        if a.dry_run:
            return 0
        before = set(RESULTS.rglob("run_config.json"))
        code = subprocess.run(command).returncode
    for config in sorted(set(RESULTS.rglob("run_config.json")) - before):
        if not config.parent.is_symlink():
            path = RESULTS / f"{config.parent.name}-report.md"
            path.write_text(report([config.parent], all_cases), encoding="utf-8")
            print(f"run: {config.parent}\nreport: {path}")
    return code


if __name__ == "__main__":
    sys.exit(main())
