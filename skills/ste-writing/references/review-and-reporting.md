# Review and reporting

## Review report

Use this section when the user asks for a review and not for a correction. The
user wants to judge each correction before the document changes. For this reason,
do not change the document, and do not write a corrected copy.

1. Run the checker with `--show 1000`. Use the line and the column of each item
   in `findings`.
2. Do the hand checks from "Before you deliver text" in `SKILL.md`.
3. Report each problem in a table with these columns:

   | Location | Problem | Impact | Suggested correction |
   |---|---|---|---|
   | Line 4, column 8 | A ticket ID in public text (agent) | Readers outside the team see a private detail | Delete the ID |
   | Line 9, column 1 | "Utilize" is a `banned_word` (checker) | The word is hard for a B1 reader | "Use" |

4. Put the problems in this order: meaning, privacy, safety, then all other
   problems in document order.
5. After the table, give the checker score. Name each hit that can stay, and give
   its reason.

Rules for the table:

- If the text has no line numbers, quote the first words of the sentence as the
  location.
- Mark each problem "checker" or "agent". The checker verified a "checker"
  problem. An "agent" problem is your own judgment.
- Do not repeat a private detail. Give its type and its location.
- A suggested correction keeps the meaning. If the meaning is not clear, write a
  question to the user as the suggested correction.
- If the same word problem occurs more than one time, use one row and give all
  its locations.
- If you find no problem, say so. Do not invent a problem.

## Change list

Use this section after you change existing text. The list helps a person find the
changes that can affect the meaning. Put the list in the reply and not in the
document.

1. List separately each change to the words that give an obligation, a
   recommendation, a permission, a prohibition, a condition, a number, or doubt.
   For example, "is required to" became "must". Give the old sentence, the new
   sentence, and the rule.
2. Put all other changes in groups. One group has the same correction for the same
   rule. Give the count and one example:

   | Change | Rule | Count | Example |
   |---|---|---|---|
   | "utilize" to "use" | `banned_word` (checker) | 14 | "Utilize the cache" became "Use the cache" |
   | Passive voice to active voice | `passive_voice` (checker) | 3 | "The job is stopped" became "The operator stops the job" |

3. If a group has more than one change, tell the user that they can ask for the
   complete list. If the user asks for it, list each change separately.

Rules for the list:

- Name a rule that the checker counts by its checker name, and mark it
  "checker". Describe any other rule in a few words, and mark it "agent". The
  checker verified a "checker" rule. An "agent" rule is your own claim.
- If a person approved the text before you changed it, do not use groups. List
  each change, because the reviewer must check each one.
- Do not repeat a private detail. Write, for example, "removed a ticket ID".

## Late edits

A person approved the text when the user says so, or when the document has an
approved status. If you change that text afterward, even to fix a checker hit,
say: "This text changed after approval. It needs a new review." List each
changed passage, so the reviewer reads only what changed.

## Claims

If the user asks for a claim that the text is compliant, do not write it. Say
that the skill applies its own interpretation of a subset of rules and that the
checker finds form errors only. Nobody has assessed the text against a standard,
a law, or a certification.

## Disclosure line

When the user or the project instructions ask for a disclosure line, put this
line first in the text, as plain text and not in a comment:

> Drafted with AI assistance.

Give no legal advice. If the user asks whether a disclosure is required, say
that the publisher decides.
