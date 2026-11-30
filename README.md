# ste-writing

`ste-writing` is an agent skill. It makes an agent write prose in ASD-STE100
Simplified Technical English (STE). STE uses one word for one meaning, short
sentences, and active voice. It also includes `ste_lint.py`, a checker that counts rule
breaks per 100 words.

Use it for documents (PRD, architecture document, README, changelog, user
guide) and for text that an agent reads (tool description, error message,
system prompt).

## Install

Replace `OWNER` with the GitHub owner of this repository.

### Claude Code (plugin)

```bash
claude plugin marketplace add OWNER/ste-agent
```

```bash
claude plugin install ste-writing@ste-agent
```

### Codex

```bash
npx skills add OWNER/ste-agent --skill ste-writing -a codex
```

### Antigravity

```bash
npx skills add OWNER/ste-agent --skill ste-writing -a antigravity
```

Add `-g` to install the skill for your user and not only for the current
project.

## Use the checker

The checker needs Python 3 and no packages.

```bash
python3 skills/ste-writing/scripts/ste_lint.py --show 10 docs/guide.md
```

Add `--domain software` or `--domain parking` to load a dictionary from
`references/`. A score from 0.0 to 1.0 per 100 words is clean STE. A score above 2.5 means
that you must rewrite the prose. `SKILL.md` gives all the options.

## Repository layout

| Path | Contents |
|---|---|
| `skills/ste-writing/` | The skill: `SKILL.md` and `scripts/ste_lint.py` |
| `skills/ste-writing/references/` | The software and parking dictionaries of technical nouns, technical verbs, and words to avoid |
| `.claude-plugin/` | The Claude Code plugin and marketplace manifests |
| `tests/ste-writing/` | Tests for the checker |
| `evals/ste-writing/` | Trigger queries and eval cases |

## License

MIT. See `LICENSE`. `ste_lint.py` contains portions of an MIT-licensed
checker by Ege Çelebi. See `NOTICE`.
