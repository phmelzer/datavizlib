# Documentation Knowledge System

This docs section stores visualization knowledge by how it should be retrieved
later, not only by where it came from. Raw notes can contain several kinds of
knowledge; split or merge them according to the categories below.

## Categories

| Category | Location | Retrieval question |
| --- | --- | --- |
| Principles | `docs/principles/` | What approach should guide my judgment, why, and under what conditions? |
| Patterns | `docs/patterns/` | What reusable move solves this design problem? |
| Checklists | `docs/checklists/` | What should I remember while doing the work? |
| Chart and visual guidance | `docs/charts/` | How should I apply this to a specific visual form, chart type, or chart component? |
| Resource summaries | `docs/resources/` | What did this source contribute, and where did ideas come from? |
| Exercise reflections | `learning/` | What did I learn by practicing? |

## Routing Raw Notes

Use this decision path when converting raw notes:

1. If the note provides durable guidance for judgment in data visualization or
   storytelling, create or update a principle.
2. If the note describes a reusable design move, create or update a pattern.
3. If the note is procedural and useful during work, create or update a
   checklist.
4. If the note applies to a specific visual form, chart type, or chart
   component, create or update chart and visual guidance.
5. If the note mainly preserves what a source said, create or update a resource
   summary.
6. If the note comes from applying an idea in practice, store it as an exercise
   reflection under `learning/`.

One raw note may produce entries in multiple categories. Prefer updating an
existing file when the idea already has a home.

## Boundary Rules

Use these rules when a note could fit more than one category:

- If it guides **what approach to favor, why, and under what conditions**, it is
   a principle.
- If it explains **how to solve a recurring design problem**, it is a pattern.
- If it explains **what to remember at a workflow moment**, it is a checklist.
- If it explains **how to design a specific visual form, chart type, or
   component**, it is chart and visual guidance.
- If it explains **what a source said**, it is a resource summary.
- If it explains **what practice taught you**, it is an exercise reflection.

When in doubt, first store the idea where you expect to look for it later. Add
links to related categories instead of duplicating the same explanation.

## Naming Rules

- Use lowercase kebab-case file names.
- Name principles after the guidance they contain, for example
   `reduce-cognitive-load.md`.
- Name patterns after the design move, for example `direct-labeling.md`.
- Name checklists after the workflow moment, for example
   `before-building-a-chart.md`.
- Name chart and visual guidance after the visual form, chart type, or component,
  for example `simple-text.md`, `line-charts.md`, or `secondary-axes.md`.
- Name resource summaries with date, author, and title when useful for sorting,
   for example `2010-09-viegas-wattenberg-design-and-redesign.md`.

## Splitting Rules

- Split a raw note when it contains ideas with different retrieval purposes.
- Merge into an existing file when the new note strengthens an existing idea.
- Keep a resource summary even after extracting principles or patterns, so the
   source context is not lost.
- Do not create a new file for a tiny fragment unless it is clearly reusable.
- Prefer one strong file with links over several thin files that repeat each
   other.

## Shared Rules

- Paraphrase source material in original wording; do not copy long passages.
- Keep each file focused on one retrievable idea, technique, checklist, chart
  area, source, or exercise.
- Use source attribution when an idea comes from a book, article, talk, or
  course.
- Link related categories so knowledge can be retrieved from more than one
  angle.
- Capture implications for `datavizlib` when knowledge provides concrete,
  stable direction for code, defaults, documentation, examples, or workflows.

## Templates

Start new files from the templates in `docs/_templates/`:

- `principle.md`
- `pattern.md`
- `checklist.md`
- `chart-guidance.md`
- `resource-summary.md`
- `exercise-reflection.md`

## Current Assignments

Use `knowledge-map.md` to see how existing files are currently assigned and
which ideas are candidates to split into additional categories later.