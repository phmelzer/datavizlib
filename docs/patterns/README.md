# Patterns

Patterns are reusable solutions to recurring visualization problems. They
answer: **What technique can I reuse here?**

Use a pattern when the knowledge describes a practical technique that can be
applied across multiple charts or examples.

## Belongs Here

- Direct labeling instead of detached legends.
- Muting context data and emphasizing the important series.
- Ordering categories by value or story logic.
- Using annotations to make the takeaway explicit.
- Removing or softening non-essential visual elements.

## Does Not Belong Here

- The deeper belief behind the technique; use `docs/principles/`.
- A checklist of steps; use `docs/checklists/`.
- Advice limited to one visualization form; use `docs/visualizations/`.
- Notes that only restate a source; extract reusable knowledge instead.

## File Structure

Every pattern follows this structure:

1. Title
2. Problem it solves
3. When to use it
4. How to apply it
5. Example situations
6. Limits and failure modes
7. Library implications
8. Related knowledge

Use `docs/_templates/pattern.md` for new files.