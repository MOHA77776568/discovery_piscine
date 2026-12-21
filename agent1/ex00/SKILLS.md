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
