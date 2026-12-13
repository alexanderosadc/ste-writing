# ste-writing improvement roadmap

## Summary

This plan has 14 steps: the 13 approved improvements and a new Step 0. The goal is to make `ste-writing` easier for new readers to understand, more reliable when it rewrites technical documents, and more consistent when it checks text.

The steps keep their original numbers, but this document lists them in the order of the work. Step 11 is now in Phase 2, because it changes the same code as Steps 6 and 7. Mark a step with ✅ only when its acceptance criteria pass.

All live evaluation runs are in Step 13, at the end of the plan. Python tests can prove Steps 3, 4, 5, 6, 7, and 11 before that. Steps 1, 2, 8, 9, 10, and 12 also need an evaluation, so they stay open until Step 13.

| Phase | Steps, in order | Version |
|---|---|---|
| 0. Prepare the measurements | ✅ 0 | None. It describes `0.2.0`. |
| 1. Protect meaning and terminology | 1, 2, ✅ 3 | `0.2.1` |
| 2. Improve checker reliability | ✅ 4, ✅ 5, ✅ 6, ✅ 7, ✅ 11 | `0.2.2` |
| 3. Improve writing and review workflows | 8, 9, 10 | `0.3.0` |
| 4. Reduce loaded text and validate behavior | 12, 13 | `0.4.0` |

## Phase 0 — Prepare the measurements

### ✅ Step 0. Prepare the cases and save the checker scores

**Why:** The final evaluation needs correct cases. Step 7 needs the checker scores from before the checker changes. No live run is necessary for this step. Version `0.2.0` stays in git at commit `fdd76c3`, so Step 13 can still measure it.

**Changes**
- Correct the glossary case. The prompt uses `input/glossary.md`, and the assertion used `files/glossary.md`. The runner puts the file in `input/`.
- Give each assertion a type in `assertion_types`, and each direct check a type in `check_types`. The lists use the same order as `assertions` and `checks`. SkillEvaluator permits only text in `assertions` and no extra fields in `checks`.
- Use these three types:
  - "meaning": the facts of the source and the request of the user.
  - "privacy": private details stay out of the response.
  - "house rule": a style, format, or process rule of this skill, such as a run of `ste_lint.py`.
- Split each assertion that mixes two types.
- Save the checker score of seven documents from commit `fdd76c3` in `evals/ste-writing/checker-scores-0.2.0.md`. Step 7 uses these scores.

**Acceptance criteria:** Each assertion and each check has one type. The SkillEvaluator loader reads all 20 cases without an error. The saved scores name the commit and the command that repeats them.

## Phase 1 — Protect meaning and terminology

### Step 1. Preserve meaning during rewrites

**Why:** Simplifying a sentence can accidentally change a requirement, promise, or condition.

**Changes**
- Correct the "No stacked auxiliaries" example in `SKILL.md`. It changes "it may be possible to help improve" to "this improves X", which removes the doubt.
- Preserve obligations, recommendations, permissions, capabilities, prohibitions, and numeric boundaries.
- Give meaning preservation priority over every style rule. This includes the rule that bans the perfect tenses "with no exception".
- Separate the two meanings of "may". It can give permission, or it can show doubt. If the source does not show which meaning is correct, ask the user.
- Correct the phrasal verb advice. It recommends "begin the rollout", but the checker flags "begin". Write "start the rollout".

**Acceptance criteria:** Evaluation cases confirm that `must`, `should`, negations, and numeric boundaries keep their original meaning. One case tests "may" as permission, and one case tests "may" as doubt. The checker flags no replacement that `SKILL.md` recommends.

### Step 2. Allow justified score exceptions

**Why:** The checker can flag correct sentences, especially in short documents.

**Changes**
- Treat a score above 2.5 as a reason for additional review.
- Allow delivery only when every remaining hit has a reason from this closed list:
  - The sentence is descriptive and has 25 words or fewer.
  - The passive voice is in descriptive text, and the actor is unknown.
  - The text is a quote.
  - The project glossary requires the term.
  - The checker matched text that does not break the rule.
  - A correction changes the meaning.
- Fix every hit that has no reason from the list.
- Name each remaining hit and its reason in the reply.
- Report the actual checker score without adjustments.
- Keep explicitly requested CLI limits strict.
- Update `README.md`, which says that a score above 2.5 means "you must rewrite the prose".

**Acceptance criteria:** Correct passive sentences and permitted descriptive sentences survive review. Genuine violations are corrected. Each remaining hit has a reason from the list.

### ✅ Step 3. Give project glossaries priority

**Why:** Documentation must use the terminology readers see in the product. At this time, a glossary cannot approve a term that an earlier list marks as `avoid`, in any order.

**Changes**
- Apply bundled dictionaries first.
- Apply project glossaries afterward, in command-line order.
- Let the last glossary override earlier definitions. An approved term removes an earlier `avoid` entry, and an `avoid` entry removes an earlier approved term.
- Apply the same precedence to paragraphs and tables.
- Match regular plurals of `avoid` terms. A glossary that marks "customer" as `avoid` must also flag "customers". Approved terms already match their plurals.

**Acceptance criteria:** Project terminology always wins over bundled terminology. Reversing conflicting glossary arguments reverses the result. The singular and the plural of an `avoid` term give equivalent findings.

## Phase 2 — Improve checker reliability

Steps 6, 7, and 11 use one shared findings function. Build it in Step 6, so that nobody writes the same code three times.

### ✅ Step 4. Fix multiple-file score enforcement

**Why:** With `--show` and more than one file, the checker exits with code `0` when a file is above the limit.

**Changes**
- Evaluate each file once.
- Use the same results for summary and JSON output.
- Return exit code `1` when any file exceeds the explicit limit.

**Acceptance criteria:** Both output formats return identical decisions for files below, at, and above the limit.

### ✅ Step 5. Detect missing and unreadable input files

**Why:** Silently skipping a missing document can give a false impression that every document passed.

**Changes**
- Validate every requested file and wildcard before scoring.
- Report all missing paths, unmatched wildcards, and paths that are directories.
- Report each file that is not valid UTF-8. At this time, such a file stops the checker with a traceback and exit code `1`. That code also means "above the limit".
- Return exit code `2` for all these errors, and give no scores.

**Acceptance criteria:** A batch that contains a valid input and one of these errors exits with code `2` in both output formats. The message names every path that has an error.

### ✅ Step 6. Handle wrapped phrases correctly

**Why:** Markdown formatting should not change which writing violations the checker detects. At this time, the checker misses "in order to" across a line wrap. It also reports a false match between "is" and "running" in two separate paragraphs.

**Changes**
- Replace ignored text, such as code blocks and comments, with a filler character of the same length. Keep the line breaks. The filler is not a space, so a phrase cannot match across inline code. The original positions then stay correct for Step 11.
- Build one function that applies the word rules to one text block and returns findings with positions.
- Treat ordinary line wraps, tabs, and repeated spaces as equivalent during phrase matching.
- Preserve boundaries between paragraphs, headings, list items, code, and table cells.
- Keep the original document unchanged.

**Acceptance criteria:** Equivalent phrases produce identical findings regardless of ordinary whitespace. Separate document elements never form artificial matches.

### ✅ Step 7. Apply consistent table checks

**Why:** Technical requirements frequently appear in tables and need the same vocabulary checks as paragraphs. At this time, a text with 4 hits in a paragraph can give 1 hit in a table cell.

**Changes**
- Use the shared findings function for prose and for table cells.
- Include the British spelling rule and the "this" rule, which the table check does not have.
- Count every occurrence of each violation.
- Count each passage one time when two rules match the same words. At this time, "it is important to note" counts as `banned_word` and as `modal_hedge`. A word in both the banned list and a glossary also counts two times. Keep the glossary finding, because it has the project replacement.
- Preserve table exceptions for semicolons, sentence length, and paragraph length.
- Preserve `--skip-tables`.
- Score the fixed documents from Step 0 again. Steps 3, 6, and 7 change the score of text that did not change. Keep or change the 1.0 and 2.5 limits, and give the reason.
- Put the score change in the release notes, because users can have their own `--max-per100w` limits.

**Acceptance criteria:** Identical wording produces equivalent word-rule findings in paragraphs and tables. No passage counts two times. The release notes show the scores before and after the change.

### ✅ Step 11. Add line and column numbers

**Why:** Readers and agents need to locate violations quickly in large documents.

**Changes**

Extend the existing `--show` JSON output with a `findings` array.

```json
{
  "findings_total": 1,
  "findings": [
    {
      "rule": "banned_word",
      "term": "Utilize",
      "line": 12,
      "column": 5,
      "suggestion": "Use"
    }
  ]
}
```

- Use one-based line and column numbers.
- Take the positions from the shared findings function in Step 6.
- Use one set of rule names in `findings`: the names in `violations`. At this time, table findings use other names, such as `banned word`.
- Include every counted rule. Long sentences, long paragraphs, and semicolons also need a location.
- Add a replacement to each banned word that has one in the `SKILL.md` table. Match the capital letter and the verb form of the original. If there is no replacement, leave out `suggestion`.
- Preserve existing JSON fields and command-line options.
- Sort the findings in document order. Apply the `--show` limit to the list, and give the full count in `findings_total`.

**Acceptance criteria:** Locations remain accurate for repeated words, wrapped phrases, table cells, and documents containing ignored code blocks. Without the limit, the number of findings is equal to `total`.

## Phase 3 — Improve writing and review workflows

Steps 9 and 10 write their text directly in a new file, `references/review-and-reporting.md`. Step 12 then does not move it again.

### Step 8. Write for new readers by default

**Why:** Readers may understand the industry while remaining unfamiliar with a particular product or technical concept.

`SKILL.md` already has the B1 target for both writing modes and short replies. It also has the rules to explain new terms and to keep exact names. This step adds only what is missing.

**Changes**
- Add this rule: "Write for a reader who is new to the product, unless the user names another reader."
- Add this rule: "If the source does not define a product term, ask the user or mark the gap. Do not make a definition."
- Use simple examples based on supplied facts.

**Example**

> The tool creates a snapshot. A snapshot records the state of your files at one point in time.

**Acceptance criteria:** Technical documents remain accurate and understandable without prior product knowledge. One case has a term that the source does not define, and the agent adds no invented definition. One case names an expert reader, and the agent does not explain basic terms.

### Step 9. Introduce a dedicated review workflow

**Why:** Users need the opportunity to evaluate proposed corrections before their documents change.

| Task | Behavior |
|---|---|
| Write | Create new text from supplied facts. |
| Rewrite | Improve existing text while preserving meaning. |
| Review | Report findings and suggested corrections without editing files. |
| Review and fix | Apply corrections and report the changes. |

A review will identify the location, problem, impact, and suggested correction. Meaning and privacy issues take priority. Use the locations from Step 11.

**Changes**
- Add the task table to `SKILL.md`, and put the report format in `references/review-and-reporting.md`.
- Add review-only requests to `triggers.json`. Other installed skills also answer to "review", so also add requests that must not start this skill.
- Run the trigger test for the old and new versions in Step 13.

**Acceptance criteria:** Review-only requests leave source files unchanged. Explicit editing requests apply the corrections. The trigger results are not worse than before the change.

### Step 10. Group repeated changes

**Why:** Long change lists make important corrections difficult to find.

**Changes**
- Group repeated corrections by default.
- Include the occurrence count and a representative example.
- Keep the "checker" or "agent" mark on each group.
- Report changes involving obligations, conditions, numbers, and uncertainty individually.
- Provide the complete change list on request.
- Preserve individual change reporting for previously approved documents.
- Protect private information throughout the report.
- Update `README.md` and `docs/responsible-use.md`. Both say that the agent lists each change.
- Add the first evaluation case for a change list. No current case tests one.

**Acceptance criteria:** Repeated corrections appear in one group. Important changes remain individually visible.

## Phase 4 — Reduce loaded text and validate behavior

### Step 12. Load only the text that a task needs

**Why:** The agent must process guidance that may be unrelated to the current task. The largest file is `dictionary-software.md`, with about 4,900 tokens. `SKILL.md` has about 4,100 tokens.

**Changes**
- Stop the instruction to read a full dictionary for each text. Use `--domain` to report the words to avoid, and search the dictionary for single terms.
- Move "Change list", "Late edits", "Claims", and "Disclosure line" to `references/review-and-reporting.md`. Keep one line in `SKILL.md` that says when to read the file. Keep in `SKILL.md` the rule that forbids a false "compliant" or "reviewed" claim.
- Keep the writing rules in `SKILL.md`, because every task needs them.
- Keep the requirements and safety sections in `SKILL.md`. They have about 100 and 80 words, so a separate file costs more than it saves.

**Structure**

```text
ste-writing/
├── SKILL.md
├── references/
│   ├── review-and-reporting.md   (new)
│   ├── dictionary-software.md
│   ├── dictionary-parking.md
│   ├── checker-usage.md
│   └── troubleshooting.md
└── scripts/
    └── ste_lint.py
```

Keep the following core instructions in `SKILL.md`.

- Purpose and scope
- B1 English for new readers
- Meaning preservation and privacy
- Task and writing mode selection
- All writing rules, with requirements, safety instructions, and table cells
- Short replies
- Checker execution and score interpretation
- Human review requirements
- Instructions for loading relevant references

**Acceptance criteria:** Every reference is accessible from the packaged skill. Short replies, requirements, procedures, and reviews continue to follow their applicable rules. A software text loads fewer tokens than with `0.3.0`, and the evaluation results are not worse than with `0.2.0`.

### Step 13. Expand and run behavioral evaluations

**Why:** Passing Python tests cannot demonstrate that the agent preserves meaning or follows the intended workflow.

**Changes**
- Update the existing 20 evaluation cases where a step changed the expected behavior.
- Make sure that each approved behavior has an evaluation case. Add each case in the step that changes the behavior, not at the end.
- Evaluate rewritten documents and change reports separately.
- Apply privacy checks to the entire response.
- Include combined scenarios covering several improvements.

**Evaluation setup**
- Use the script `evals/ste-writing/run_evals.py`. It copies one version of the skill to a temporary folder. It puts `evals.json` and `files/` from `evals/ste-writing/` in that copy as `evals/`. SkillEvaluator reads only `<skill>/evals/evals.json`. The repository keeps the cases outside the skill, so that they do not ship with it.
- The script stops if `assertions` and `assertion_types`, or `checks` and `check_types`, have different lengths.
- Choose the agent, the model, and the judge model. Write them in the report. The readiness check passed on 2026-12-13 with `codex` as the agent and a free Nvidia model as the provider. No live run is complete yet.
- Use the same cases, agent, and models for `0.2.0` and for the new version.
- The script adds an empty `files` list to each case that has no `files` list. Without it, SkillEvaluator copies all test files into that case.

**Evaluation method**

Run 3 cases one time first. Compare the decisions of the judge with the transcripts. If they do not agree, choose another judge model.

Then run every case three times in each of these conditions:

1. With the new version of the skill.
2. With version `0.2.0` from commit `fdd76c3`.
3. Without the skill.

Use the installed SkillEvaluator Tier 3 runner. Set `--n-attempts 3` and `--no-stop-on-pass`. Use `--compare-to` to compare the new version with the `0.2.0` run.

The file has 32 cases. Three conditions and three attempts for each case need 288 runs. The script sets `--max-attempts-total` to the number of planned runs.

Run the trigger test for Step 9 with the `bmad-eval` skill. Use `triggers.json` with version `0.2.0` and with the new version.

Report the "meaning" and "privacy" results separately from the "house rule" results. Without the skill, the agent cannot know the house rules, so these results make the improvement look larger than it is.

Record the following information.

- Agent, model, judge model, and evaluation date
- Skill revision
- Pass rate with and without the skill, for each type of assertion
- Individual failures
- Meaning and privacy violations
- Improvement over the run without the skill
- Change from the `0.2.0` results

**Acceptance criteria:** All deterministic regression tests pass. One command runs all cases from a clean checkout. The evaluation report identifies improvements, remaining failures, and any behavior that became worse than in `0.2.0`.

## Delivery rules

Each milestone will update the relevant instructions, documentation, tests, and plugin metadata. Existing checker interfaces remain compatible except for the approved corrections to exit behavior and violation counts.

The version numbers are proposed defaults. Automated meaning comparisons, readability statistics, and additional dictionaries remain potential future improvements.

**Roadmap status on 2026-12-13 — 14 steps planned, 7 implemented. Steps 1, 2, 8, 9, 10, and 12 are written and wait for the evaluation in Step 13.**
