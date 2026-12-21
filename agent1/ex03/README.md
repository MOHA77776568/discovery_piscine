# Agentic 1x0 — Exercise 03: Three Profiles, One Format

`profile.py` runs all 3 candidates from `candidates.txt` through two system prompts (6 API calls) and writes both sets of cards into `index.html`: a **Labeled Format** section and a **Plain Prose Format** section.

Note: like in Exercise 02, the base script used the Groq model `llama-3.3-70b-versatile`, which Groq no longer serves. I switched `GROQ_MODEL` to `openai/gpt-oss-120b` and raised `MAX_TOKENS` to 2000, because this model's reasoning counts toward the token limit. I also used the `style.css` from the base project's `ex03/` folder, because it styles the two section titles.

## Format Robustness

### Which candidate broke my format and what happened

Before writing the new prompts, I ran my Exercise 02 system prompt on candidates 2 and 3.

- **Candidate 2 (Dr. Amina Osei)** has the longest profile, but the format held: 3 skills, one-sentence verdict, no extra text.
- **Candidate 3 (all fields "unknown")** broke the format. The Exercise 02 prompt said nothing about missing data, so the AI improvised:

```
NAME: Unknown
ROLE: Unknown
SKILLS:
VERDICT: Insufficient information to assess suitability.
```

The SKILLS section came back empty, with no bullet at all, so this card no longer had the same shape as the others, and the wording ("Unknown", "Insufficient information...") was the AI's own choice, which could change on the next run.

### How I handled the incomplete profile

I added two rules to the labeled prompt: every missing or unknown value keeps its field and says "Not provided" (with one "- Not provided" bullet when there are no skills), and a profile too incomplete to judge gets a fixed verdict. Result for candidate 3:

```
NAME: Not provided
ROLE: Not provided
SKILLS:
- Not provided
VERDICT: Incomplete profile: request a full CV before review.
```

Now all 3 cards have the same 4 fields, the AI invents nothing, and the verdict tells the committee what to do next.

### How I adapted my system prompt for the prose version

Without labels, the field names can no longer hold the structure, so the prose prompt holds it with a fixed sentence plan: exactly 3 sentences in one paragraph, always in the same order (1: name, role and experience; 2: up to 3 key skills; 3: verdict). It explicitly forbids field names, bullet points, numbered lists and line breaks. The missing-data rule was rewritten as sentences: say plainly that the information was not provided, and use a fixed third sentence for an incomplete profile. Results:

> **Candidate 1:** Sophie Bernard is a Customer Support Manager with 3 years of experience. Key skills include conflict resolution, team coordination, and proficiency with CRM tools such as Zendesk and HubSpot. She appears well-suited for a role with increased strategic responsibility and should be considered for further interview.

> **Candidate 2:** Dr. Amina Osei is currently a Hospital Operations Director with 15 years of experience in healthcare management. Key skills include leadership, budget management, and crisis coordination. The candidate appears highly qualified for senior management or consulting roles in healthcare, especially given her extensive leadership and transformation experience.

> **Candidate 3:** The candidate's name, current role, and years of experience were not provided. No skills were provided. The profile is incomplete, so a full CV should be requested before review.

The same information as the labeled cards comes back in the same 3-sentence shape for all 3 candidates, including the empty one.
