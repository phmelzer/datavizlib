# Documentation Knowledge System

## Purpose

The knowledge system turns source material, research, and practical experience
into reusable visualization and storytelling guidance organized by the
decisions it supports.

This makes durable judgment, reusable techniques, workflow checks, and
visualization-specific guidance easier to find, distinguish, and reuse. Where
relevant, the system also connects that knowledge to documentation, examples,
and design decisions in `datavizlib` while preserving context and attribution.

This README routes each idea to the appropriate knowledge type. Each category
README defines how that type is created and structured.

## Knowledge Types

| Category | Location | Retrieval question |
| --- | --- | --- |
| [Principles](principles/README.md) | `docs/principles/` | What approach should guide my judgment, why, and under what conditions? |
| [Patterns](patterns/README.md) | `docs/patterns/` | What reusable technique solves this design problem? |
| [Checklists](checklists/README.md) | `docs/checklists/` | What must I check at this workflow moment? |
| [Visualizations](visualizations/README.md) | `docs/visualizations/` | How should I choose and design a complete form of data communication? |

## Routing Knowledge

Route each idea using the retrieval questions above. One note may produce
entries in multiple knowledge types.

## Organizing Knowledge

- Split a note when it contains ideas with different retrieval purposes.
- Merge into an existing file when the new note strengthens an existing idea.
- Do not create a new file for a tiny fragment unless it is clearly reusable.
- Prefer one strong file with links over several thin files that repeat each
  other.
- Paraphrase source material in your own words; do not copy long passages.
- Keep each file focused on one retrievable principle, pattern, checklist,
  or visualization.
- Use source attribution when an idea comes from a book, article, talk, or
  course.
- Link related knowledge where it supports a specific point instead of
  duplicating the explanation.

## Templates

Use the category README together with its template:

- [Principle template](_templates/principle.md)
- [Pattern template](_templates/pattern.md)
- [Checklist template](_templates/checklist.md)
- [Visualization template](_templates/visualization.md)