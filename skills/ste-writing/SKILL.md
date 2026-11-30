---
name: ste-writing
description: Writes and rewrites prose in ASD-STE100 Simplified Technical English. Use this skill whenever you write, draft, edit, or review a document of any kind — PRD, requirement, architecture document, UX specification, research report, release plan, backlog, story, review report, README, changelog, or user guide. Also use it for text that an agent or a program reads without a human to resolve ambiguity — a tool description, an error message, a system prompt, an inter-agent instruction, or a status report. Use it when the user asks for plain English, simple English, B1 English, Simplified Technical English, a plain-language rewrite, clearer docs, or text that does not sound like AI. Not for code, JSON, queue names, Mermaid syntax, or creative and marketing copy.
license: MIT
---

# ste-writing

Write prose in ASD-STE100 Simplified Technical English (STE). STE is a
controlled writing standard. It uses one word for one meaning, short
sentences, and active voice. Aircraft manuals use it so that non-native readers
understand the text on the first read. An agent that reads a tool description
or an error message has the same problem: it cannot ask the author what a
sentence means. STE text is at about CEFR level B1.

## Where the rules apply

Apply the rules to prose: paragraphs, bullet points, requirement statements,
acceptance criteria, table cell text, diagram labels, review comments, error
messages, and tool descriptions.

Do not apply the rules to:

- Code, JSON, YAML, queue names, file paths, and command syntax.
- Mermaid block syntax (node shapes, arrows). The node **labels** still follow
  the word rules.
- Quoted text from a source document. Quote it exactly, then explain it in STE.
- Glossary entries that define a term.
- Creative or marketing copy, where voice is the point.

## Two modes

| Mode | Where to use it | What it means |
|---|---|---|
| **Strict** | Requirement statements, acceptance criteria, edge cases, procedures, error messages, tool descriptions, operator instructions | Every rule below, both length caps, one instruction per sentence |
| **Flavored** | Overviews, journeys, research reports, rationale, risk notes, backlog notes, READMEs | Sentence length, active voice, plain verbs, no semicolons, no contractions. Full vocabulary range is allowed |

## Rules

### Words

- One name for one thing. If the project has a glossary, use its name. Do not
  call the same object a "user", a "customer", and an "account holder" in the
  same document.
- Use the short common word:

| Do not write | Write |
|---|---|
| begin, commence, initiate | start |
| utilize, leverage | use |
| facilitate | help |
| ensure | make sure |
| prior to | before |
| subsequent to | after |
| regarding, concerning | about |
| obtain, acquire | get |
| demonstrate | show |
| additionally, furthermore, moreover | also |
| in order to | to |
| due to the fact that | because |
| a variety of, numerous, a plethora of | many, or the exact number |
| comprehensive | full, or say what it covers |
| aforementioned | this, or repeat the name |

- Give each word one meaning. "Fall" means to move down. It does not mean to
  decrease. "Clear" means to remove. It does not mean easy to understand.
- No marketing adjectives: seamless, robust, powerful, cutting-edge, effortless,
  world-class, next-generation, revolutionary, best-in-class, enterprise-grade,
  state-of-the-art, game-changing.
- No hedge openers: "it is important to note that", "it should be noted that",
  "it is worth noting that". Delete them and state the fact.
- Keep domain nouns. Words such as rate limit, rollback, load balancer,
  idempotency key, and grace period are correct technical nouns. STE keeps
  technical nouns. It removes vague verbs and decoration.
- American spelling. Write "behavior", not "behaviour". Write "organization",
  not "organisation".

### Verbs

- Active voice with a named actor. Write "the operator restarts the service".
  Do not write "the service is restarted".
- Passive voice is allowed only when the actor is unknown or does not matter,
  for example "the log file is rotated every night".
- Use a verb for an action. Write "analyze the log". Do not write "perform an
  analysis of the log". Do not write "provide support for". Write "support".
- No stacked auxiliaries. Do not write "it may be possible to help improve".
  Write "this improves X".
- No `-ing` main verb when a simple tense works. Write "the system checks".
  Do not write "the system is checking".
- No phrasal verbs: spin up, reach out, dive into, kick off, roll out,
  ramp up, circle back, drill down. Use start, contact, examine, begin the
  rollout, increase, return to, examine in detail.

### Sentences

- One instruction per sentence.
- Maximum 20 words for an instruction or a requirement. Maximum 25 words for a
  descriptive sentence.
- No contractions. Write "does not", not "doesn't".
- Use articles: a, an, the, this, these.
- Put the condition before the command. Write "If the build fails, contact the
  release manager." Do not write "Contact the release manager if the build
  fails."

### Keep the meaning

A short rewrite that changes the claim is a wrong rewrite.

- Keep the strength of every hedge. "The request may have failed" stays "may
  have failed". It does not become "the request failed", because the author
  did not know that.
- Do not add a cause, a number, or a fact that the source does not state.
- If a shorter sentence loses a condition, a scope limit, or a number, keep
  the longer sentence.
- If the source text is empty of meaning, say so. A clean rewrite of a hollow
  paragraph is still hollow.

### Punctuation

- No semicolons. Write two sentences.
- The em dash (—) is allowed as a definition marker, for example
  "Operator — restarts services". Do not use it to join two full sentences.
  Use a period there.

### Structure

- One topic per paragraph. Maximum six sentences per paragraph.
- For steps, use a numbered vertical list. One action per item. Imperative form.
- Prefer a table or a list over a long paragraph.

### Table cells

A table cell is a fragment, not a sentence. The sentence-length rule and the
paragraph rule do not apply to it. Every **word** rule still applies:

- Active voice with a named actor. Write "The operator restarts the service".
  Do not write "The service is restarted".
- No banned words, no marketing adjectives, no hedge openers, no phrasal verbs.
- Plain verbs, not nominalizations. Write "where the server is", not "the
  location of the server".
- No contractions.
- A semicolon is allowed inside a cell, because it separates list items there.

The checker applies these rules to cell text. See `table_cell_word_rule` in the
output.

## Writing a requirement

Use this shape for every functional and non-functional requirement:

> **[Actor] [modal] [action] [object] [condition].**

Good:

- "The operator can cancel a job from the dashboard."
- "The system shows the total fee before the user pays."
- "If the server is offline, the portal shows the last known status."

Bad, and the reason:

- "It is important to note that comprehensive session management functionality
  should be facilitated by the system in order to ensure that operators are
  able to effectively handle sessions." — hedge opener, three banned words,
  passive voice, 30 words, no concrete action.

## Self-lint before you deliver text

Check every point. Fix the text before you show it to the user.

1. Any sentence over 20 words? Split it.
2. Any semicolon? Replace it with a period.
3. Any contraction? Expand it.
4. Any passive voice with a known actor? Make it active.
5. Any `-ing` main verb, nominalization ("perform an analysis"), or phrasal
   verb ("spin up")? Replace it with a plain verb.
6. Same object named two ways? Pick one name.
7. Any marketing adjective or hedge opener? Delete it.
8. Any paragraph over six sentences? Split it.
9. Any hedge made stronger, or any fact added? Restore the source meaning.

## Run the checker

The checker is `scripts/ste_lint.py` in the folder of this skill. It needs
Python 3 and no packages. It counts the rule breaks that a machine can see.
It ignores YAML frontmatter, code blocks, Mermaid blocks, inline code, and HTML
comments. Table rows leave the sentence and paragraph checks, then the cell text
returns for the word checks.

```bash
# One or more files: summary line per file
python3 scripts/ste_lint.py path/to/doc.md

# Full detail as JSON: worst sentences and offending table cells
python3 scripts/ste_lint.py --show 10 path/to/doc.md

# Every Markdown file under docs/, worst first
python3 scripts/ste_lint.py --rank "docs/**/*.md"

# Prose only, ignore table cells
python3 scripts/ste_lint.py --skip-tables path/to/doc.md

# Fail when the text is above a limit (useful in a review gate)
python3 scripts/ste_lint.py --max-per100w 2.0 path/to/doc.md

# Short text from stdin, for example a tool description
echo "The file is deleted by the agent." | python3 scripts/ste_lint.py
```

Read the `total_per100w` number. It is violations per 100 words.

| Score | Meaning |
|---|---|
| 0.0 – 1.0 | Clean STE |
| 1.0 – 2.5 | Acceptable for a first draft. Fix the long sentences |
| Above 2.5 | Rewrite the prose |

## What the checker cannot do

The checker checks the **form** of the text. It cannot tell you that a
requirement is wrong, that a persona is invented, or that a paragraph is
empty of meaning. A clean score on a hollow document is still a hollow
document. Review the content separately.

It does not check hedges or added facts. Do the "Keep the meaning" check
yourself. It also cannot read a Mermaid diagram. Apply the word rules to node
labels yourself.

## Source

ASD-STE100 is free to request from https://asd-ste100.org. Its dictionary is
copyrighted. Do not paste it.
