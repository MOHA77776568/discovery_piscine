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
