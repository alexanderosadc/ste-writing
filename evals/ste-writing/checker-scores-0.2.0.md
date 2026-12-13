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
