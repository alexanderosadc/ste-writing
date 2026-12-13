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
- If you find no problem, say so. Do not invent a problem.
