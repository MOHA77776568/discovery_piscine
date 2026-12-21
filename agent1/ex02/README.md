# Agentic 1x0 — Exercise 02: First Card in Code

This README builds on the Exercise 01 notes. The Exercise 01 format tests come first, and the Exercise 02 results are at the end.

---

# Exercise 01: Format as a Constraint

Candidate profile used for all 3 tests, sent as the user message:

```
Name: Sophie Bernard
Experience: 3 years as customer support manager
Skills: conflict resolution, CRM tools, English (fluent)
Education: Bachelor in Business Administration
```

AI tool used: Claude.ai Project (project instructions = system prompt). Only the system prompt changed between the tests, and each format was run in a new conversation.

## Format Tests

### Format A — Labeled fields (ATS-friendly)

System prompt:

```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

Result:
> PROFILE: Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor's degree in Business Administration.
>
> STRENGTHS: Her conflict resolution skills, experience with CRM tools and fluent English suit customer-facing leadership roles well.
>
> WATCH OUT: Her CV doesn't say how big a team she managed, which CRM platforms she has used, or what results she achieved, such as CSAT scores or resolution times.

### Format B — Bullet list

System prompt:

```
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.
```

Result:
> * Sophie Bernard has 3 years of experience as a customer support manager, so she fits mid-level support or team-lead roles.
> * Her conflict resolution skills suit customer-facing jobs where she would handle escalations and complaints.
> * Her experience with CRM tools means she could get up to speed quickly in roles built around Salesforce, HubSpot, Zendesk or similar platforms.
> * Her fluent English qualifies her for international or English-speaking client accounts.
> * Her Bachelor in Business Administration fits operations, account management or customer success roles.
> * Good matches include Customer Success Manager, Support Team Lead, Client Relations Manager and Customer Experience Specialist.
> * Her profile doesn't say how many people she has managed, which matters for leadership roles.
> * Her profile also has no metrics such as CSAT scores, response times or retention rates, so ask her for them.
> * In the interview, ask which CRM tools she has used and how much of each.
> * Find out if she speaks other languages, since that would open more international roles.
> * Ask her to describe a tough customer escalation and how she resolved it.
> * Overall, she is a strong candidate for a first-round interview for mid-level customer-facing roles.

### Format C — One-line verdict

System prompt:

```
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.
```

Result:
> SHORTLIST: Sophie Bernard has three years as a customer support manager, skills in conflict resolution and CRM tools, fluent English and a business degree, which makes her a strong candidate for customer-facing or support leadership roles.

### What I noticed

- **Format A** followed the rules exactly: three fields, one sentence each, nothing outside them. The WATCH OUT field made the AI name what is missing (team size, which CRM tools, results) instead of guessing.
- **Format B** respected "one sentence per bullet", but nothing limited the number of bullets, so it produced 12. It mixed strengths, gaps, interview questions and an overall opinion with no labels, and it named CRM tools (Salesforce, HubSpot, Zendesk) that are not in the profile.
- **Format C** respected the one-sentence rule and gave a clear decision, but it lost information: there is no place for gaps, so nothing tells the committee what to check.

### My recommendation

I recommend Format A (labeled fields), because every summary has the same three fields in the same order, so the committee can compare candidates side by side and an ATS can extract each field by its name. It is also the only format that forces the AI to point out missing information, while the bullet list grows and invents details, and the one-line verdict drops too much.

---

# Exercise 02: First Card in Code

Result of `python profile.py` for the first candidate in `candidates.txt` (the card shown in `index.html`):

```
NAME: Sophie Bernard
ROLE: Customer Support Manager
SKILLS:
- Conflict resolution
- Team coordination
- CRM tools (Zendesk, HubSpot)
VERDICT: Strong support leadership experience, ready for a more strategic role.
```

Note: the base script used the Groq model `llama-3.3-70b-versatile`, which Groq no longer serves (HTTP 404, `model_not_found`). I switched `GROQ_MODEL` to `openai/gpt-oss-120b` and raised `MAX_TOKENS` to 2000, because this model's reasoning counts toward the token limit.

## User Prompt Template

In `article.py`, `USER_PROMPT` was one fixed text about one event, so the script could only ever produce one article. `USER_PROMPT_TEMPLATE` has a `{candidate_profile}` placeholder that the script fills with each candidate's profile before sending the request, so the same system prompt and the same request can be reused for every candidate, and every card comes back in the same format.
