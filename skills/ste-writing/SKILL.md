---
name: ste-writing
description: 'Write, edit, or review prose in B1 English with Simplified Technical English rules. Use for requirements, READMEs, error messages, and tool descriptions.'
license: MIT
allowed-tools: Read, Bash(python3 *ste_lint.py*)
metadata:
  author: Alex Osadcenco
  tags: [writing, documentation, plain-language, controlled-english, linter]
---

# ste-writing

## Purpose

Write for readers at CEFR level B1. Use common words, simple grammar, and
active voice. Give each sentence one main idea. Use this level in both modes
and in short replies.

Write for a reader who is new to the product, unless the user names another
reader. If the user names an expert reader, do not explain the basic terms of
that field.

Keep the technical terms that readers need. If a term is new to the reader,
explain it in simple words the first time you use it. For example, "A service
sends a message called a heartbeat at regular times to show that it still runs."
Keep exact names, conditions, numbers, and any doubt in the source.

Only the source can define a product term, because a guess can be wrong. If the
source does not define it, ask the user or mark the gap. For example, write
"[Definition needed: Night Mode]". Use only facts from the source in your
examples.

## Where the rules apply

Apply the rules to prose. Prose includes paragraphs, bullet points,
requirement statements, acceptance criteria, and table cell text. It also
includes diagram labels, review comments, error messages, and tool
descriptions.

Do not apply the rules to:

- Code, JSON, YAML, queue names, file paths, and command syntax.
- Mermaid block syntax (shapes, arrows). The diagram **labels** still follow
  the word rules.
- Quoted text from a source document. Quote it exactly, then explain it with these rules.
- Glossary entries that define a term.
- Creative or marketing copy, where voice is the point.

## Keep private information out of public text

Keep private company and product names, internal links, repository paths,
ticket IDs, and private work steps out of public text and shared examples.
This rule also applies to change lists. If a source contains private details,
leave them out of public examples. Use common terms and write your own examples
and definitions. Do not copy internal documents into the skill or its word lists.

## Four tasks

| Task | What you do |
|---|---|
| Write | Write new text from the facts that the user gives. |
| Rewrite | Improve the text and keep its meaning. |
| Review | Report the problems and the suggested corrections. Do not change a file. |
| Review and fix | Correct the problems, then report the changes. |

If the user asks for a review, a check, or feedback and does not ask for a
correction, the task is "Review". Read `references/review-and-reporting.md`
before you write the report.

## Two modes

| Mode | Where to use it | What it means |
|---|---|---|
| **Strict** | Requirement statements, acceptance criteria, edge cases, procedures, safety instructions, error messages, tool descriptions, operator instructions | Every rule below, both length caps, one instruction per sentence |
| **Flavored** | Overviews, journeys, research reports, rationale, risk notes, backlog notes, READMEs | B1 words and grammar, sentence limits, active voice, plain verbs, no semicolons, no contractions. You can vary common words. Keep technical names consistent. |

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
| aforementioned | this (with a noun), or repeat the name |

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
- For a software text, read `references/dictionary-software.md`. For a parking
  text, read `references/dictionary-parking.md`. Use each listed word only with
  its type and meaning in that field. Replace each "avoid" word unless the
  project glossary requires it.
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
  completed", not "the job has completed". Write "it is possible that the
  request failed", not "the request may have failed". If the simple past changes
  the meaning, change the sentence structure. Write "the team started to use
  this server in 2019 and still uses it", not "the team has used this server
  since 2019".
- Active voice with a named actor. Write "the operator stops the service".
  Do not write "the service is stopped".
- Passive voice is allowed only in descriptive text when the actor is unknown.
  An example is "the account was locked at 02:00". Instructions are always
  active.
- Use a verb for an action. Write "analyze the log". Do not write "perform an
  analysis of the log". Do not write "provide support for". Write "support".
- No stacked auxiliaries. Do not write "it may be possible to help improve".
  Write "it is possible that the change helps to improve X".
- Use an `-ing` word only as part of a technical noun ("the logging level").
  Write "the system checks", not "the system is checking". Write "before you
  start the server", not "before starting the server".
- No phrasal verbs: spin up, reach out, dive into, kick off, roll out,
  ramp up, circle back, drill down. Use start, contact, examine, start the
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
- Keep "that" after a verb such as "make sure", "show", and "recommend". Write
  "make sure that the valve is open".
- Use gender-neutral words for people. Write "the operator", not "he".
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

1. Start with a signal word. Use **WARNING** for a risk of injury or death.
   Use **CAUTION** for a risk of damage to objects, for example equipment, a
   service, or data.
2. Give a clear command or condition.
3. Say what the risk is, or what can occur.

Example: "CAUTION: Make a backup before you run the migration. The migration
deletes the old tables. You cannot recover them."

### Keep the meaning

A short rewrite that changes the claim is a wrong rewrite. Meaning has priority
over every style rule and over the checker score. If a style rule changes the
meaning, change the sentence structure. If that does not help, break the style
rule.

- Keep the type of each statement. "Must" gives an obligation, "should" gives a
  recommendation, and "may" gives permission. "Can" shows an ability, and "must
  not" gives a prohibition. An imperative gives an obligation, so do not use it
  for a recommendation.
- Keep each limit exact. "3 or more" is not "more than 3".
- Use "may" only for permission. For doubt, write "it is possible that". For a
  prohibition, write "must not", not "may not". If the source does not show
  which meaning of "may" is correct, keep "may" and ask the user.
- Keep the strength of every hedge. "The request may have failed" becomes "It
  is possible that the request failed". It does not become "the request
  failed", because the author did not know that.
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

- Give information gradually: general first, then detail. Repeat the key word
  of a topic in each related sentence, so the reader follows one thread.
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

## Short replies

Apply this section to chat replies, status lines, and review comments. The
rules above already keep a saved document short. This section removes the
extra words that a reader does not need.

- Give the answer first. Then give the reason. Then give the next step.
- Do not write a greeting, an apology, a recap, or an offer of more help.
- Do not write a sentence that says what you will do. Do it.
- Do not use the filler words "just", "really", "basically", "actually", and
  "simply".
- Keep the subject, the verb, and the articles. Do not write fragments to save
  words.
- Copy code, commands, paths, numbers, IDs, and error text exactly.
- For a tool run with many steps, write one line before the run. Write one
  line for each phase change and one line with the result. Write no text
  between routine tool calls.
- A reply of fewer than three sentences needs no checker run.

Write these in full: a safety instruction, a security warning, a question to
the user, the change list, and the human review notice.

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

## Examples

A rewrite keeps the meaning and changes only the form.

```text
Before: The cache must be cleared prior to the deployment.
After:  Clear the cache before the deployment.

Before: Contact the release manager if the build fails.
After:  If the build fails, contact the release manager.

Before: Users may experience delays when the application processes more than 100 files.
After:  If the app processes more than 100 files, it is possible that users need to wait longer.
```

## Before you deliver text

1. Run the checker. Fix each hit that has no reason to stay. See "Hits that
   can stay".
2. Check by hand what the checker cannot see:
   - Words or grammar that a B1 reader may find hard. Split complex sentences
     and explain any new technical term in words the reader knows.
   - Private details in public text, examples, or the change list.
   - A hedge, an obligation, or a limit that changed, or a fact added. Restore
     the source meaning.
   - A word used as two parts of speech, or a noun cluster of more than three
     nouns.
   - A dropped article or subject, or "this" without a noun.
   - Two names for one object.
   - A note that holds an instruction.
   - A risk of injury, or of damage to equipment, a service, or data, with no WARNING or CAUTION.
   - A wrong word in a Mermaid label.
3. If the score is above 2.5, examine every hit again before you deliver the
   text.
4. Tell the user the final score that the checker shows. Do not subtract the
   hits that stay. Name each hit that stays, and give its reason.

### Hits that can stay

A hit can stay only for one of these reasons:

- The sentence is descriptive and has 25 words or fewer. The checker flags every
  sentence over 20 words.
- The passive voice is in descriptive text, and the actor is unknown.
- The text is a quote.
- The project glossary requires the term.
- The checker matched text that does not break the rule. For example, it flags
  "the light is red" as passive voice.
- A correction changes the meaning.

If the user or the project sets a limit with `--max-per100w`, these reasons do
not change the limit. If the text is above that limit, tell the user that the
text fails the check.

## Prerequisites

- Python 3. The checker needs no other package.
- A shell that runs `python3`.

## Scripts

| Script | Use | Input | Output |
|---|---|---|---|
| `scripts/ste_lint.py` | Counts rule breaks per 100 words | Markdown or plain text, from files or stdin | One summary line per file, or JSON with `--show` |

## Run the checker

The checker is `scripts/ste_lint.py` in the folder of this skill. In the
commands below, `<skill folder>` is the base directory that the host reports for
this skill. Use the full path, because the working directory is not the skill
folder. The checker needs Python 3 and no packages. It ignores YAML
frontmatter, code blocks, Mermaid blocks, inline code, and HTML comments. Table
rows leave the sentence and paragraph checks, then the cell text returns for the
word checks.

```bash
python3 "<skill folder>/scripts/ste_lint.py" path/to/doc.md
```

For software text, add `--domain software`. For parking text, add
`--domain parking`. For both fields, use `--domain software,parking`.

For all options, read `references/checker-usage.md`. The options are `--show`,
`--rank`, `--skip-tables`, `--domain`, `--glossary`, `--max-per100w`, and input
from stdin.

Read the `total_per100w` number. It is violations per 100 words.

| Score | Meaning |
|---|---|
| 0.0 – 1.0 | Low rule-break rate |
| 1.0 – 2.5 | Acceptable for a first draft. Fix the long sentences |
| Above 2.5 | Examine every hit again. Fix each hit that has no reason to stay |

## Troubleshooting

For a checker error or an unexpected score, read `references/troubleshooting.md`.

## Limitations

- The checker finds form errors only. It cannot measure a CEFR level or tell
  if a rewrite changed the meaning. Mark B1 changes as "agent" in the change list.
- The skill interprets a subset of the ASD-STE100 rules in its own way.
  It does not check text against the full standard.
- The word lists cover English only.

## Change list

When you rewrite existing text, end the reply with a list. For each change, give
the old text, the new text, and the rule. Name a rule that the checker counts by
its checker name, and mark it "checker". Describe any other rule in a few words,
and mark it "agent". The checker verified a "checker" rule. An "agent" rule is
your own claim. Keep the list out of the document. For new text, give
only the checker score and the hits that stay.

## Human review

Your output is a draft. A person stays accountable for the text. The checker
score and your own checks are not human review.

- Tell the user that a person must review the text before it is published or
  used for a decision.
- Do not write that a person reviewed or approved the text, unless the user says
  so in this session.
- Do not say whether a review removes a duty to disclose the use of AI. The
  publisher decides.

## Late edits

A person approved the text when the user says so, or when the document has an
approved status. If you change that text afterward, even to fix a checker hit,
say: "This text changed after approval. It needs a new review." List each
changed passage, so the reviewer reads only what changed.

## Claims

Do not say that a text or this skill is compliant with a standard, a law, or a
certification, because nobody has assessed it against them. If the user asks,
say that the skill applies its own interpretation of a subset of rules and that
the checker finds form errors only.

## Disclosure line

When the user or the project instructions ask for a disclosure line, put this
line first in the text, as plain text and not in a comment:

> Drafted with AI assistance.

Give no legal advice. If the user asks whether a disclosure is required, say
that the publisher decides.
