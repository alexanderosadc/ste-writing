# Checker options

Commands for `scripts/ste_lint.py`. Replace `<skill folder>` with the base directory of
the skill.

```bash
# One or more files: summary line per file
python3 "<skill folder>/scripts/ste_lint.py" path/to/doc.md

# Full detail as JSON: worst sentences and offending table cells
python3 "<skill folder>/scripts/ste_lint.py" --show 10 path/to/doc.md

# Every Markdown file under docs/, worst first
python3 "<skill folder>/scripts/ste_lint.py" --rank "docs/**/*.md"

# Prose only, ignore table cells
python3 "<skill folder>/scripts/ste_lint.py" --skip-tables path/to/doc.md

# Load one or more domain dictionaries from references/
python3 "<skill folder>/scripts/ste_lint.py" --domain software,parking path/to/doc.md

# Flag the words that a project glossary marks "avoid"
python3 "<skill folder>/scripts/ste_lint.py" --glossary docs/glossary.md path/to/doc.md

# Fail when the text is above a limit (useful in a review gate)
python3 "<skill folder>/scripts/ste_lint.py" --max-per100w 2.0 path/to/doc.md

# Short text from stdin, for example a tool description
echo "The file is deleted by the agent." | python3 "<skill folder>/scripts/ste_lint.py"
```

The checker uses these exit codes:

| Exit code | Meaning |
|---|---|
| 0 | The checker read all the files, and no file is above the `--max-per100w` limit |
| 1 | One or more files are above the `--max-per100w` limit. The message names each file |
| 2 | An argument is wrong, or the checker cannot read a file. The message names each bad path. The checker gives no scores |

A glossary file uses the table format of the files in `references/`: one row per
word with the columns Word, Type, Meaning, and Use instead. Mark a word to avoid
with the type `avoid`. Mark an approved word with the type `TN` (noun) or `TV`
(verb). Write each word in the singular, because the checker also finds its
regular plural.

You can repeat `--glossary`. The checker reads the `--domain` dictionaries first,
then each glossary in the order of the command line. If two files disagree about
a word, the last file wins.
