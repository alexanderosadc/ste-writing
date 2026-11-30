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
has the same problem. It cannot ask the author what a sentence means. STE text
is at about CEFR level B1.

## Where the rules apply

Apply the rules to prose. Prose includes paragraphs, bullet points,
requirement statements, acceptance criteria, and table cell text. It also
includes diagram labels, review comments, error messages, and tool
descriptions.

Do not apply the rules to:

- Code, JSON, YAML, queue names, file paths, and command syntax.
- Mermaid block syntax (shapes, arrows). The diagram **labels** still follow
  the word rules.
- Quoted text from a source document. Quote it exactly, then explain it in STE.
- Glossary entries that define a term.
- Creative or marketing copy, where voice is the point.

## Two modes

| Mode | Where to use it | What it means |
|---|---|---|
| **Strict** | Requirement statements, acceptance criteria, edge cases, procedures, safety instructions, error messages, tool descriptions, operator instructions | Every rule below, both length caps, one instruction per sentence |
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
- Give each word one part of speech. A word that is a noun stays a noun. Write
  "apply oil to the valve", not "oil the valve". Write "send the file by
  email", not "email the file".
- Do not use a verb as a noun. Write "the deployment failed", not "the deploy
  failed". Write "install the package", not "do the install".
- No marketing adjectives: seamless, robust, powerful, cutting-edge, effortless,
  world-class, next-generation, revolutionary, best-in-class, enterprise-grade,
  state-of-the-art, game-changing.
- No hedge openers: "it is important to note that", "it should be noted that",
  "it is worth noting that". Delete them and state the fact.
- No Latin abbreviations. Write "for example", not `e.g.`. Write "that is",
  not `i.e.`. Write the full list, or "and other items", not `etc.`
- Keep domain nouns. Words such as rate limit, rollback, load balancer,
  idempotency key, and grace period are correct technical nouns. STE keeps
  technical nouns. It removes vague verbs and decoration.
- For a software text, read `references/dictionary-software.md`. For a parking
  text, read `references/dictionary-parking.md`. Use each listed word only with
  its type and meaning, and replace each "avoid" word.
- Choose a technical noun that is short and clear. Do not use slang or team
  jargon as a technical noun. Write "the production server", not "the prod
  box".
- American spelling. Write "behavior", not "behaviour". Write "organization",
  not "organisation".

### Noun clusters

- Put a maximum of three nouns in a row. Do not write "database connection pool
  timeout setting". Write "the timeout setting for the database connection
  pool".
- If a technical noun has more than three words, write it in full one time.
  Then use a short name, for example "Network Time Protocol server (NTP
  server)".
- Use a hyphen to join words that work together as one modifier: "read-only
  file", "two-factor authentication".

### Verbs

- Use only these verb forms: infinitive, imperative, simple present, simple
  past, and simple future. You can also use the past participle as an
  adjective ("the installed package").
- Do not use the present perfect or the past perfect. Write "the job
  completed", not "the job has completed". The one exception is a hedge: "may
  have failed" stays (see "Keep the meaning").
- Active voice with a named actor. Write "the operator stops the service".
  Do not write "the service is stopped".
- Passive voice is allowed only in descriptive text when the actor is unknown.
  An example is "the account was locked at 02:00". Instructions are always
  active.
- Use a verb for an action. Write "analyze the log". Do not write "perform an
  analysis of the log". Do not write "provide support for". Write "support".
- No stacked auxiliaries. Do not write "it may be possible to help improve".
  Write "this improves X".
- Use an `-ing` word only as part of a technical noun ("the logging level").
  Write "the system checks", not "the system is checking". Write "before you
  start the server", not "before starting the server".
- No phrasal verbs: spin up, reach out, dive into, kick off, roll out,
  ramp up, circle back, drill down. Use start, contact, examine, begin the
  rollout, increase, return to, examine in detail.

### Sentences

- Maximum 20 words for an instruction or a requirement. Maximum 25 words for a
  descriptive sentence.
- A hyphenated word counts as one word. Text in parentheses counts as one
  word. The colon at the end of a list lead-in ends a sentence.
- Do not drop words to make a sentence shorter. Keep the subject, the verb, and
  the article. Write "If you do not back up a file, you lose it". Do not write
  "files not backed up will be lost".
- No contractions. Write "does not", not "doesn't".
- Use articles: a, an, the, this, these. Put a noun after "this" and "these".
  Write "this error", not "this".
- Use connecting words, such as "then", "but", "because", and "for this
  reason", to link short sentences about one topic.
- If a word swap does not make the sentence clear, change the sentence
  structure.

### Instructions

- One instruction per sentence. Put two actions in one sentence only when they
  occur at the same time: "Hold the button and turn the key."
- Write instructions in the imperative.
- Put the condition before the command, and put a comma after the condition.
  Write "If the build fails, contact the release manager." Do not write
  "Contact the release manager if the build fails."
- A note gives information only. Do not put an instruction in a note.
- For steps, use a numbered vertical list. One action per item.

### Safety instructions

Put a safety instruction before the step that has the risk.

1. Start with a signal word. Use **WARNING** for a risk to people, a security
   risk, or a permanent loss of data. Use **CAUTION** for a risk of damage to
   equipment, to a service, or to data that you can recover.
2. Give a clear command or condition.
3. Say what the risk is, or what can occur.

Example: "WARNING: Make a backup before you run the migration. The migration
deletes the old tables. You cannot recover them."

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
- Parentheses are allowed.
- The em dash (—) is allowed as a definition marker, for example
  "Operator — starts and stops services". Do not use it to join two full sentences.
  Use a period there.

### Paragraphs

- One topic per paragraph. Maximum six sentences per paragraph.
- Start a paragraph with a sentence that gives its topic.
- Prefer a table or a vertical list over a long paragraph.

### Table cells

A table cell is a fragment, not a sentence. The sentence-length rule and the
paragraph rule do not apply to it. Every **word** rule still applies:

- Active voice with a named actor. Write "The operator stops the service".
  Do not write "The service is stopped".
- No banned words, no marketing adjectives, no hedge openers, no phrasal verbs,
  no Latin abbreviations.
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

1. Any sentence over the word limit? Split it.
2. Any semicolon, contraction, or Latin abbreviation? Replace it.
3. Any passive voice with a known actor, or any passive in an instruction?
   Make it active.
4. Any present perfect, `-ing` main verb, nominalization, or phrasal verb?
   Replace it with a simple tense or a plain verb.
5. Any word used as two parts of speech, or a noun cluster of more than three
   nouns? Rewrite it.
6. Same object named two ways? Pick one name.
7. Any marketing adjective, hedge opener, or "this" without a noun? Fix it.
8. Any dropped article or subject? Put it back.
9. Any paragraph over six sentences? Split it.
10. Any risk to people, security, or data without a WARNING or CAUTION? Add it.
11. Any hedge made stronger, or any fact added? Restore the source meaning.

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

# Load one or more domain dictionaries from references/
python3 scripts/ste_lint.py --domain software,parking path/to/doc.md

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

The checker checks the **form** of the text. It cannot find a wrong
requirement, an invented persona, or a paragraph with no meaning. A clean
score on a hollow document is still a hollow document. Review the content
separately.

The checker does not see these rules. Check them yourself:

- Hedges and added facts.
- Parts of speech and noun clusters.
- Dropped words, and "this" without a noun.
- Notes with instructions, and safety instructions.
- Labels in a Mermaid diagram.

## Source

ASD-STE100 Issue 9 (January 2025). This skill applies the
rules that do not need the STE dictionary. The STE dictionary of approved words
is copyrighted. For this reason, this skill uses a principle in its place.
Choose the plainest common word, and use it the same way every time. Request
the standard free from https://asd-ste100.org. Do not paste its dictionary.
