# Choose the Simplest Effective Visual

> **Work in progress:** This file has not yet been reviewed against the current
> template.

> Use a graph only when it helps the audience interpret the numbers. When text
> or a table communicates more directly, choose that instead.

**Source:** *Storytelling with Data* by Cole Nussbaumer Knaflic — Chapter 2, "Choosing an Effective Visual"

---

## Why it matters

- Having numbers does not automatically mean a graph is needed.
- A graph can weaken a message when it makes one or two important numbers feel
  smaller, less direct, or harder to interpret.
- The right visual form depends on the audience's task: reading exact values,
  finding a row of interest, comparing categories, or seeing a relationship.
- Less familiar visuals can create a learning curve that competes with the
  message.

## How to apply it

- Use simple text when there are only one or two key numbers to communicate.
- Use a table when the audience needs exact values, mixed units, or row-level
  lookup.
- Use a graph when visual encoding helps the audience see patterns,
  relationships, trends, or comparisons faster than reading would.
- Let the communication need choose the visual form, not the existence of data.
- If a less familiar visual is necessary, make it especially accessible and easy
  to interpret.
- Test important visuals with someone else by asking where they focus, what they
  see, what they observe, and what questions they have.

## Watch out for

- Do not put a single number into a chart just to make the communication feel
  more analytical.
- Do not use a table in a live presentation when the audience needs to keep
  listening to the spoken point.
- Do not choose a graph type whose visual implication does not match the data,
  such as connecting unrelated categories with a line.
- Avoid chart types that rely on weak perceptual comparisons, such as area,
  angle, arc length, or distorted 3D perspective, unless they clearly serve the
  message better than simpler alternatives.

## Library implications

- `datavizlib` documentation should acknowledge when not to use a chart.
- Examples should describe why a visual form was chosen, not only how to build
  it.
- Chart-specific docs should make the intended interpretation task explicit.
- Documentation should prefer familiar, readable visuals and explain extra care
  needed for less familiar chart types.

## Key takeaway

The best visual is the one that makes the audience's interpretation easier; if a
graph does not help, use text or a table instead.