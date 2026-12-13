# ste-writing

`ste-writing` helps an agent write in B1 English. It uses common words, short
sentences, and active voice. It also includes `ste_lint.py`,
a checker that counts rule breaks per 100 words.

This is an open-source pet project. It is inspired by ASD-STE100 Issue 9
(a trademark of ASD), but it is my own interpretation of that standard and not
the standard itself. ASD and the STEMG do not endorse it. The skill does not
contain the standard's dictionary.

Use it for documents (PRD, architecture document, README, changelog, user
guide) and for text that an agent reads (tool description, error message,
system prompt).

## What the skill does

Both modes and short replies aim for CEFR level B1. The agent keeps the
technical terms you need and explains unfamiliar terms on first use.
The checker cannot measure the CEFR level of a text.

Strict mode applies all the rules to requirements, procedures, error messages,
and tool descriptions. Flavored mode lets the agent vary common words in
overviews and reports. It keeps the same technical names and sentence limits.

The last column shows who checks the rule. A name in code is a count that
`ste_lint.py` reports. "Agent" means that the agent applies the rule and nothing
verifies it.

| Area | Rule | Checked by |
|---|---|---|
| Reading level | Aim for B1. Use simple grammar and one main idea per sentence. | Agent |
| Words | Use the short common word (`use`, not `utilize`) | `banned_word` |
| Words | No marketing adjective | `marketing_adjective` |
| Words | No hedge opener, for example "it is important to note" | `modal_hedge` |
| Words | No Latin abbreviation | `latin_abbreviation` |
| Words | American spelling | `british_spelling` |
| Words | Use one name for one thing | `domain_avoid` with `--glossary`, else agent |
| Words | Give each word one meaning and one part of speech | Agent |
| Verbs | Use simple tenses only, with no perfect tense | `present_perfect` |
| Verbs | Use an `-ing` word only in a technical noun | `ing_main_verb` |
| Verbs | Use active voice with a named actor | `passive_voice` (it also flags correct passives) |
| Verbs | Use a verb for an action, not a noun phrase | `nominalization` |
| Verbs | No phrasal verb | `phrasal_verb` |
| Sentences | Write at most 20 words in an instruction | `long_sentence(>20w)` |
| Sentences | No contraction | `contraction` |
| Sentences | No semicolon | `semicolon` |
| Sentences | Keep the article and the subject | Agent |
| Sentences | Use "this" with a noun | `this_without_noun` |
| Instructions | Write one instruction in a sentence, in the imperative | Agent |
| Instructions | Put the condition before the command | Agent |
| Noun groups | Put at most three nouns in a row | Agent |
| Paragraphs | Write at most six sentences in a paragraph | `long_paragraph(>6s)` |
| Paragraphs | Write one topic in a paragraph | Agent |
| Tables | Apply the word rules to cell text | `table_cell_word_rule` |
| Safety | Put a WARNING (injury or death) or a CAUTION (damage) before the risky step | Agent |
| Meaning | Keep each hedge, each condition, and each number. Add no fact. | Agent |

The skill follows its own rules. It does not apply the approved-word
list of the standard, and it covers only part of the standard's other rules. The
optional `--domain` word lists are project lists.

Example:

```text
Before: It is important to note that the session may have been terminated.
After:  It is possible that the session ended.
```

The agent runs `ste_lint.py` on the result and fixes the hits. A hit can stay
only for a reason from a closed list, and the agent tells you the reason.

When the agent changes existing text, it gives a change list. The list has each
change to an obligation, a condition, a number, or doubt. Other repeated changes
are in groups with a count and an example. You can ask for the complete list. The
list says if the checker or the agent checked each rule. The checker finds form
errors only, so a person must read the result.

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
`references/`. Use `--domain software,parking` to load both. The software list
covers topics such as messages, databases, access, and tests.
Add `--glossary FILE` to flag the words that your own glossary
marks "avoid". A score from 0.0 to 1.0 per 100 words is a low rule-break rate. A
score above 2.5 means that you must examine every hit again. Fix each hit that has
no reason to stay. "Hits that can stay" in `SKILL.md` lists the reasons. The checker is a
heuristic: a low score does not mean that the text is correct. `SKILL.md` gives all the
options.

## Repository layout

| Path | Contents |
|---|---|
| `skills/ste-writing/` | The skill: `SKILL.md` and `scripts/ste_lint.py` |
| `skills/ste-writing/references/` | The software and parking word lists, the format of reviews and change lists, and help for the checker |
| `docs/` | `responsible-use.md`: data handling, validation, quality assurance, and risks |
| `.claude-plugin/` | The Claude Code plugin and marketplace manifests |
| `tests/ste-writing/` | Tests for the checker |
| `evals/ste-writing/` | Trigger queries and eval cases |

## Scope and limits

- The output is a draft. A person stays accountable for the text. The checker
  score is not a human review.
- The skill does not claim that a text complies with any standard, law, or
  certification, including ISO/IEC 42001 and the OECD AI Principles.
- EU AI Act Article 50(4) puts the disclosure duty on the deployer who publishes
  text on matters of public interest, not on this skill. The skill gives no
  legal advice. Most internal documents are out of scope.
- The skill adds no disclosure line by default. Ask for one, and the agent adds
  "Drafted with AI assistance." at the top of the text.
- The checker runs on your machine. It imports only the Python standard library
  and sends no text anywhere. The agent that rewrites your text is a different
  matter: its model provider receives the text, under the terms of your setup.

Read `docs/responsible-use.md` for data handling, model validation, quality
assurance, and the risk table.

## License

MIT. See `LICENSE`. `ste_lint.py` contains portions of an MIT-licensed
checker by Ege Çelebi. See `NOTICE`.
