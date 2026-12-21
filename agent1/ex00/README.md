# Agentic 1x0 — Exercise 00: Two Layers, One AI

Candidate profile used for both tests:

```
Name: Alice Martin
Experience: 5 years in marketing
Skills: SEO, copywriting, project management
```

AI tool used: Claude.ai (a normal chat for Test A, a Project with project instructions for Test B). Each test was one conversation, with the same message sent 3 times in a row.

## System Prompt Observations

### Test A — everything in one message

No system prompt. Sent as a single user message:

```
You are an HR recruiter. Summarize this candidate:
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
```

**Run 1:**
> **Candidate summary: Alice Martin**
>
> Alice is a marketing professional with **5 years of experience**. Her skills cover both creative and organizational work:
>
> - **SEO:** can improve organic visibility and search performance
> - **Copywriting:** writes persuasive content and brand messaging
> - **Project management:** can coordinate campaigns, timelines and stakeholders
>
> **Fit:** She looks like a strong mid-level candidate for content marketing, digital marketing or campaign management roles. Her mix of SEO and copywriting fits content-led growth work, and her project management experience suggests she could own projects end to end.
>
> **To ask in the interview:**
> - Which industries has she worked in, and how big were the teams?
> - Can she show measurable results, such as traffic growth, rankings or conversion rates?
> - Which SEO and project management tools does she use (for example Ahrefs, SEMrush, Asana, Jira)?
> - Has she led people, or has she worked as an individual contributor?

**Run 2 (same message again):**
> **Candidate summary: Alice Martin**
>
> Alice is a marketing professional with 5 years of experience. Her skills cover SEO, copywriting and project management, so she can handle both content and coordination work. That makes her a good fit for content marketing, digital marketing or marketing coordinator roles, especially where one person needs to own campaigns from start to finish.
>
> **Strengths**
> - She has mid-level experience and should be able to work independently.
> - She brings technical SEO skills along with creative writing skills.
> - Her project management experience suggests she can run campaigns and work with other teams.
>
> **Gaps to explore in the interview**
> - What industries she has worked in, and whether her work was B2B or B2C
> - Measurable results, such as traffic growth, conversion rates and campaign ROI
> - Which tools she uses (for example Google Analytics, SEMrush, HubSpot or Asana)
> - Whether she has managed people or only projects
> - How much paid media, social media or analytics work she has done
>
> **Initial assessment:** She's a solid mid-level candidate for content and SEO marketing roles. Her CV doesn't include specific results, so ask for concrete metrics in the interview before you decide on seniority or salary.

**Run 3 (same message again):**
> **Candidate summary: Alice Martin**
>
> Alice is a marketing professional with **5 years of experience**. Her skills cover both creative and operational work:
>
> - **SEO:** she can drive organic visibility and work from search data.
> - **Copywriting:** she writes content and messaging herself.
> - **Project management:** she can coordinate campaigns and deliver on time.
>
> **Fit:** She looks like a good match for mid-level roles such as Content Marketing Specialist, SEO/Content Manager, or Digital Marketing Coordinator. Her mix of writing and SEO suits content-led growth teams especially well.
>
> **To ask about in screening:**
> - What industries she has worked in, and whether her work was B2B or B2C
> - Measurable results, such as traffic growth, rankings or conversion gains
> - Which tools she uses, such as Google Analytics, SEMrush/Ahrefs, CMS platforms or PM tools
> - Whether she has led people or worked mainly as an individual contributor
> - Paid media and social experience, which is missing from her profile
>
> **Overall:** She's a solid mid-level candidate with a well-rounded content and SEO background. She's worth a phone screen to check her results and how much she has led.

### Test B — system prompt first, then user message

System prompt (set in the tool's system / project instructions field, in a fresh conversation):

```
You are an HR recruiter at a tech company that uses ATS software.
You write concise, structured candidate summaries.
Respond in plain text, 3 sentences maximum.
Never add greetings, opinions, or extra commentary.
```

User message:

```
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
Write a summary.
```

**Run 1:**
> Alice Martin is a marketing professional with 5 years of experience. Her core skills include SEO, copywriting, and project management. She is a fit for marketing roles that need both content creation and project coordination.

**Run 2 (same message again):**
> Alice Martin is a marketing professional with 5 years of experience. Her core skills include SEO, copywriting, and project management. She brings a mix of technical marketing and content creation, along with the ability to manage projects.

**Run 3 (same message again):**
> Alice Martin is a marketing professional with 5 years of experience. Her core skills are SEO, copywriting, and project management. She brings a mix of technical search optimization, content creation, and organizational ability to marketing roles.

### What I noticed

**Test A (no system prompt):**
- Every run was long, with Markdown headings, bold text and bullet lists, even though I only asked for a summary.
- The structure changed from run to run. The sections had different names ("To ask in the interview", "Gaps to explore in the interview", "To ask about in screening") and the closing part changed too ("Fit", "Initial assessment", "Overall").
- The AI added things nobody asked for: interview questions, salary advice, and tool names (Ahrefs, HubSpot, Asana) that are not in the profile.
- A human can read it, but an ATS could not parse it, because the same information is never in the same place or under the same label.

**Test B (with system prompt):**
- Every run was exactly 3 sentences of plain text, with no greetings, headings or Markdown.
- The 3 runs follow the same pattern: sentence 1 gives name and experience, sentence 2 lists the skills, sentence 3 describes the fit. Only the wording of the last sentence changes a little.
- No extra commentary and no invented information: everything comes from the profile.

**Conclusion:** the profile and the request were the same in both tests. The only difference was the fixed rules in the system prompt, and that was enough to turn unpredictable output into a repeatable format.
