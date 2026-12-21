# SKILLS.md — HR Recruiter

<!--
    New file for a new role. The journalist SKILLS.md lives in agent0/
    and must not be overwritten: it is needed again in the next project.
-->

## Chosen Approach

<!--
    2 to 3 sentences, written after running Test A and Test B (see README.md):
    - What did the system prompt change in the output?
    - Why does that matter when the same summary format has to be repeated across 47 profiles?
-->
Without a system prompt, the AI decides the format by itself, and it decides differently every time: the same request about Alice Martin gave three long Markdown summaries with different sections and extra interview advice. With a system prompt that fixes the role, the length (3 sentences), the format (plain text) and what to leave out, all three runs came back in the same structure. When the same summary has to be produced for 47 candidates, the rules must live in the system prompt, written once, so the user prompt only carries the candidate's data and every output stays consistent and readable by an ATS.

## Chosen Format

<!--
    Written after the 3 format tests (see README.md):
    - The exact system prompt you would use from now on.
    - One sentence explaining why you chose it.
-->

System prompt I will use going forward:

```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

Why: fixed field names in a fixed order give the same structure for every candidate, which the committee can compare at a glance and an ATS can parse by label, and the WATCH OUT field makes gaps visible instead of hiding them.

## First Card Prompts

System prompt used in profile.py:

```
You are an HR recruiter at a tech company that uses ATS software.
You turn raw candidate profiles into short, structured profile cards.

Always respond using exactly these fields, in this order, each on its own line:
NAME: [the candidate's full name]
ROLE: [current or last job title]
SKILLS:
- [skill]
- [skill]
- [skill]
VERDICT: [one sentence recruiter verdict]

Rules:
- SKILLS has 3 bullet points maximum, each a few words long.
- Use only information found in the profile. Never invent names, tools, numbers or skills.
- Write in plain text. No Markdown: no bold, no headings, no asterisks.
- Never add greetings, explanations or any text before or after the fields.
```

User prompt template used in profile.py:

```
Here is the candidate profile to turn into a profile card:

{candidate_profile}

Write the card using the exact fields and rules from your instructions.
```

Without the system prompt, the AI would choose its own layout, as it did in Test A of Exercise 00: a long Markdown summary with headings, bold text and extra advice, so the script would show raw asterisks in the card and every candidate would look different. It would also have no limit on the number of skills and nothing stopping it from adding tools or details that are not in the profile.

## Robustness Rules

1. **Tell the AI what to do when data is missing.** A prompt written for complete profiles breaks on the first empty one: the AI either leaves a gap in the format or invents something to fill it. Give it an exact fallback, such as "Not provided" in every field and a fixed verdict sentence, so even an empty profile comes back in the same shape.
2. **Fix the structure with numbers and order, not just labels.** Say exactly how many fields, bullets or sentences you want and what goes in each one, in which order. Then the format holds for a very short profile and a very long one, and it still holds when you are not allowed to use labels.
3. **Forbid everything you do not want, and keep it to the facts.** Write the limits down: no Markdown, no greetings, no text before or after the answer, and nothing that is not in the profile. Anything you leave open, the AI decides by itself, and it decides differently for each candidate.
