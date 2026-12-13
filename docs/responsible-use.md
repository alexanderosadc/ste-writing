# Responsible use of ste-writing

This document tells you how to use the `ste-writing` skill with care. It uses the
risk method of ISO/IEC 23894:2023 (clause 6) and the terms of ISO/IEC 22989:2022
(see "References"). It does not claim
conformance with these standards, with ISO/IEC 42001, or with the OECD AI
Principles. Check each ISO term against your own copy of the standard.

## Scope

The skill is a tool for authors. It gives no legal advice. EU AI Act Article
50(4) puts the disclosure duty on the deployer who publishes text on matters of
public interest. The article lets a deployer omit the disclosure when a person reviewed the text
and holds editorial responsibility for its publication. The publisher decides
whether this applies. The duty does not fall on the skill. Most internal
documents are out of scope. If you publish text for the public, you decide whether you must
disclose the use of AI. Read the Commission guidelines and ask your legal adviser.

## Data handling

- The checker `ste_lint.py` runs on your machine. It imports only the Python
  standard library, and a test enforces this. It sends no text anywhere.
- The AI system that rewrites your text is a different matter. The AI provider of
  your model receives the text. Read the terms of that provider first.
- Do not give the AI system confidential text, personal data, or secrets, unless
  your organization allows it for that provider.
- Keep private names, links, paths, ticket IDs, and work steps out of shared
  word lists and examples. Write your own definitions for common terms.
- Do not paste the ASD-STE100 dictionary into the skill. It is copyrighted.

## Model validation

You are the AI user. You validate the AI system for your own use. The skill does
not validate the model for you.

1. Run the cases in `evals/ste-writing/` when you change the model, the skill, or
   the harness.
2. Run each case 3 times or more. A single run is a quick look, not a result.
3. Compare the skill with the bare model. If the bare model gives the same result,
   the skill adds nothing.
4. Keep the results with the model name and the date.

## Quality assurance

Use all four checks. Each check finds different errors.

| Check | Who does it | What it finds |
|---|---|---|
| Checker score | `ste_lint.py` | Form errors that a machine can count. It is a heuristic. |
| Hand check in `SKILL.md` | The agent | B1 reading level, unexplained terms, changes in meaning, and private details in public text |
| Change list | The agent | Each change to an obligation, a condition, a number, or doubt, and groups of other repeated changes. Only "checker" rules are verified. Ask for the complete list if you must check each change. |
| Human review | A person | Wrong meaning, wrong facts, text that fits the reader |

The first three checks do not replace the fourth. A person stays accountable for
the text. If the agent changes text after a person approved it, the agent must
say that the text needs a new review.

## Safe and unsafe workflows

| Safe | Unsafe |
|---|---|
| Write a draft with the skill. A person reads the draft and the source text together. | Publish the draft without a person reading it. |
| Give the agent your own glossary. Check the result with `--glossary`. | Let the agent choose its own names for your product terms. |
| Rewrite text for a tool description, then test the tool. | Trust a clean score as proof of correct meaning. |
| Add the disclosure line when your policy asks for it. | Write "STE compliant" or "reviewed" on a text that nobody reviewed. |
| Send a new review request after each change to approved text. | Fix a checker hit in approved text and keep the old approval. |
| Keep confidential text out of the prompt. | Paste secrets to get a better rewrite. |

## Risk table

The table follows the ISO/IEC 23894 steps: risk identification (6.4.2), risk
analysis (6.4.3), risk evaluation (6.4.4), and risk treatment (6.5). The ratings
are the first judgment of the author. Review them for your own use. Likelihood
(L) and consequence (C) are low, medium, or high.

| ID | Risk | Cause in the AI system | Effect on stakeholders | Rating (likelihood, consequence) | Treatment | Residual risk |
|---|---|---|---|---|---|---|
| R1 | Wrong meaning | A shorter sentence loses a condition, a limit, or a number | A reader acts on a wrong instruction | M, H | "Keep the meaning" rules. Human review against the source. Meaning cases in the evals. | M. Only a person can find all cases. |
| R2 | A hedge becomes stronger | The model turns "it is possible that it failed" into "it failed" | A reader believes a fact that nobody knows | M, M | Hand check in `SKILL.md`. Eval case for a hedge. Human review. | L to M |
| R3 | An added fact | The model adds a cause, a number, or a name | A reader trusts an invented claim | M, H | Rule "add no fact". Eval case. Human review of each new claim. | M |
| R4 | Term drift | The model calls one object by two names | A reader thinks that there are two objects | M, M | Rule "one name". The `--glossary` check. Eval case. | L |
| R5 | Confidential text leaves your control | You give the text to the AI provider | The organization loses control of the text | L to M, H | Data handling rules above. A check of the provider terms. No secrets in prompts. | L if you follow the rules |
| R6 | A false "compliant" claim | The agent or the author writes that the text is "STE compliant" or reviewed | A reader trusts a claim that nobody checked | M, M | "Claims" rule in `SKILL.md`. The README wording. Eval cases. | L |

Monitoring and review (6.6): run the evals again when the model changes. Record each failed
case as a new risk or as a change to a rating (6.7). Tell the users of the skill when a
rating changes.

## Disclosure line

The skill adds no disclosure line by default. Ask the agent for the line when your
policy needs it. The line is "Drafted with AI assistance." It goes at the top of
the text, in plain text. The line does not say whether Article 50(4) applies to
you, and it does not say that a person reviewed the text.

## References

- ASD-STE100 Simplified Technical English, Issue 9, 15 January 2025. Free from
  <https://www.asd-ste100.org>. It inspired the rules of this skill.
- STEMG, "ASD-STE100 Simplified Technical English and Artificial Intelligence
  (AI)", white paper, June 2026. Publication page:
  <https://www.asd-europe.org/news-media/publications/asd-position-papers/asd-ste100-simplified-technical-english-and-artificial-intelligence-ai/>.
- European Commission, Guidelines on the transparency obligations in Article 50
  of Regulation (EU) 2024/1689, C(2026) 7702 final of 5 November 2026. Official
  Journal: C/2026/6005. The guidelines are not binding.
- ISO/IEC 23894:2023, Artificial intelligence, Guidance on risk management.
  Clause 6 holds the process. It applies ISO 31000:2018 and takes its terms from
  ISO/IEC 22989:2022 and ISO Guide 73:2009.
- ISO/IEC 22989:2022, Artificial intelligence concepts and terminology. This
  document uses the stakeholder roles AI provider (5.19.2), AI producer (5.19.3),
  and AI user (5.19.4.2).
- OECD, Recommendation of the Council on Artificial Intelligence, as revised in
  2024 (OECD/LEGAL/0449). The disclosure line and the human review rules support
  principle 1.3 (transparency and explainability) and principle 1.5
  (accountability). They do not make a claim of compliance.
