# Changelog

## 0.3.0

This version adds a review task and a shorter change list.

### Added

- The skill has four tasks: write, rewrite, review, and review and fix. For a review, the agent reports the problems and does not change a file.
- A review gives the location, the problem, the impact, and the suggested correction. Meaning and privacy problems come first.
- The agent writes for a reader who is new to the product, unless you name another reader.
- If the source does not define a product term, the agent asks you or marks the gap. It does not make a definition.

### Changed

- The change list puts repeated corrections in groups with a count and one example. Before, it gave each change. Ask for the complete list if you need it.
- The change list gives each change to an obligation, a condition, a number, or doubt separately. If a person approved the text before the change, the list gives every change.

## 0.2.2

This version makes the checker `ste_lint.py` more reliable.

### Check before you update

- **Missing files:** a command that names a missing file now fails with exit code 2. Before, the checker ignored the file. The same rule applies to a wildcard with no match, a folder, and a file that is not UTF-8.
- **Score limit:** with `--show` and more than one file, the exit code is now 1 if a file is above the `--max-per100w` limit. Before, it was 0.
- **Scores:** the score of a text can change although the text did not change. If you use a strict `--max-per100w` limit, run the checker on your documents before you update.

### Score changes

Version 0.2.0 and version 0.2.2 scored the same 550 Markdown files.

| Dictionaries | Median change | Largest decrease | Largest increase | Files that moved above 1.0 or 2.5 |
|---|---|---|---|---|
| None | 0.00 | -0.89 | +0.34 | 0 |
| `software` | 0.00 | -0.89 | +2.08 | 4 |
| `software,parking` | 0.00 | -0.89 | +2.08 | 5 |

These scores are for the documents of this repository in version 0.2.0:

| Document | Score before | Score after |
|---|---|---|
| `README.md` | 1.19 | 1.07 |
| `docs/responsible-use.md` | 0.95 | 0.95 |
| `skills/ste-writing/SKILL.md` | 3.46 | 3.39 |
| `references/checker-usage.md` | 2.27 | 2.27 |
| `references/dictionary-parking.md` | 0.10 | 0.10 |
| `references/dictionary-software.md` | 0.43 | 0.43 |
| `references/troubleshooting.md` | 0.00 | 0.00 |

The limits 1.0 and 2.5 did not change.

### Added

- `--show` gives a `findings` list with the rule, the term, the line, and the column of each hit. Some hits also have a suggestion.
- The checker names every file that it cannot read and every file above the limit.

### Changed

- A phrase now matches across a line wrap. It does not match across separate paragraphs, list items, table cells, or inline code.
- Table cells have the same word rules as paragraphs, and each hit counts.
- A passage that matches two rules counts one time.

## 0.2.1

This version protects the meaning of a text and the terms of a project.

### Added

- Meaning has priority over every style rule and over the checker score.
- The skill keeps the type of each obligation, recommendation, permission, ability, and prohibition. It also keeps each limit exact.
- The skill uses "may" only for permission. If the meaning of "may" is not clear, the agent asks the user.

### Changed

- A checker hit can stay only for a reason from a closed list in `SKILL.md`. A score above 2.5 means that the agent examines every hit again.
- The last glossary wins over the bundled dictionaries and the earlier glossaries.
- A glossary word to avoid also matches its regular plural.

### Fixed

- Some recommended texts in `SKILL.md` removed doubt, or the checker flagged them.

## 0.2.0

- The skill has a B1 reading level target and a privacy rule.
