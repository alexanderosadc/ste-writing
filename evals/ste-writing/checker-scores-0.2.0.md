# Checker scores for version 0.2.0

Step 7 of `PLAN.md` compares these scores with the scores from the changed checker.

- **Date:** 2026-12-13
- **Documents and checker:** both from commit `fdd76c3`

| Document | Words | Hits | Hits per 100 words |
|---|---|---|---|
| `README.md` | 839 | 10 | 1.19 |
| `docs/responsible-use.md` | 1154 | 11 | 0.95 |
| `skills/ste-writing/SKILL.md` | 2598 | 90 | 3.46 |
| `skills/ste-writing/references/checker-usage.md` | 44 | 1 | 2.27 |
| `skills/ste-writing/references/dictionary-parking.md` | 989 | 1 | 0.10 |
| `skills/ste-writing/references/dictionary-software.md` | 2792 | 12 | 0.43 |
| `skills/ste-writing/references/troubleshooting.md` | 82 | 0 | 0.00 |

`SKILL.md` has a high score because it quotes many wrong examples.

## Scores with the changed checker

These scores are for the same documents from `fdd76c3`, with the checker after Steps 3 to 7 and Step 11 of the plan.

| Document | Hits before | Hits after | Score before | Score after |
|---|---|---|---|---|
| `README.md` | 10 | 9 | 1.19 | 1.07 |
| `docs/responsible-use.md` | 11 | 11 | 0.95 | 0.95 |
| `skills/ste-writing/SKILL.md` | 90 | 88 | 3.46 | 3.39 |
| `skills/ste-writing/references/checker-usage.md` | 1 | 1 | 2.27 | 2.27 |
| `skills/ste-writing/references/dictionary-parking.md` | 1 | 1 | 0.10 | 0.10 |
| `skills/ste-writing/references/dictionary-software.md` | 12 | 12 | 0.43 | 0.43 |
| `skills/ste-writing/references/troubleshooting.md` | 0 | 0 | 0.00 | 0.00 |

The `0.2.0` checker and the changed checker also scored 550 other Markdown files of 100 words or more.

| Dictionaries | Median change | Largest decrease | Largest increase | Files with the same score | Files that moved above a limit | Files that moved below a limit |
|---|---|---|---|---|---|---|
| None | 0.00 | -0.89 | +0.34 | 514 | 0 | 1 |
| `software` | 0.00 | -0.89 | +2.08 | 492 | 4 | 0 |
| `software,parking` | 0.00 | -0.89 | +2.08 | 440 | 5 | 1 |

The limits 1.0 and 2.5 stay. Without a dictionary, no file moved above a limit. With a dictionary, the checker now finds plurals such as "configs" and "repos". All five files that moved above a limit have these plural hits.

A score can change for these reasons:

- A phrase across a line wrap now counts.
- A table cell now counts each hit, and it also has the rules for British spelling and "this".
- A glossary word to avoid now matches its regular plural.
- A passage that matches two rules now counts one time.
- Two separate paragraphs, list items, or cells no longer form a false match.

## Score the documents again

Run these commands from the root of the repository. They score the documents from `fdd76c3` with the checker in your working tree. Do not score the current documents, because their text can change.

```bash
checker="$PWD/skills/ste-writing/scripts/ste_lint.py"
docs="$(mktemp -d)"
git archive fdd76c3 | tar -x -C "$docs"
cd "$docs"
python3 "$checker" README.md docs/responsible-use.md \
  skills/ste-writing/SKILL.md skills/ste-writing/references/*.md
```
