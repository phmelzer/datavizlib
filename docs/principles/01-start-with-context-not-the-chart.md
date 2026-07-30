# Start with Context, Not the Chart

> **Work in progress:** This file has not yet been reviewed against the current
> template.

> Effective data communication begins long before you open a charting tool.
> First understand the context — who you're talking to and what they need —
> then move from *exploring* the data to *explaining* it.

**Source:** *Storytelling with Data* by Cole Nussbaumer Knaflic — Chapter 1, "The Importance of Context"

---

## Why it matters

- Success in data visualization does not start with data visualization. It starts
  with understanding why communication is needed and who needs it.
- Exploratory analysis and explanatory analysis have different purposes:
  exploration helps you find what matters, while explanation helps the audience
  understand the few findings they need.
- Showing the audience every exploratory path makes them do work that should
  already have been done by the analyst.

## How to apply it

- Define the audience as specifically as possible. Avoid broad targets like
  "stakeholders" when different groups need different messages.
- Identify the decision maker when that helps narrow the audience.
- Consider the relationship with the audience: whether trust already exists,
  whether credibility must be established, and what common ground is available.
- Ask context questions before building:

- What background information is relevant or essential?
- Who is the audience or decision maker, and what do we know about them?
- What biases does the audience have that might make them supportive of, or
  resistant to, our message?
- What data is available that would strengthen our case? Is the audience already
  familiar with it, or is it new?
- Where are the risks — what factors could weaken our case, and do we need to
  address them proactively?
- What would a successful outcome look like?
- If you had only a single sentence (or a moment) to tell the audience what they
  need to know, what would you say?

## Watch out for

- Do not show exploratory work just because it was useful to you. Communicate the
  selected insights the audience needs.
- Do not optimize for a generic audience unless the communication genuinely has
  to serve one.
- Do not start chart design before the communication outcome is clear.

## Library implications

- Examples should include realistic audience and message context, not just chart
  mechanics.
- Documentation should distinguish exploratory plotting from explanatory chart
  construction.
- Chart APIs should support explicit titles, subtitles, and labels because these
  carry the explanatory context.

## Key takeaway

The chart is the last step, not the first. Understand why you're communicating
and to whom, distill the exploratory work down to the few "pearls" that matter,
and only then start to build.
