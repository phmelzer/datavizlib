# Order Categories Intentionally

> For **a categorical comparison whose important values are easy to find**,
> **use a meaningful natural sequence, or sort by value so the category the
> audience should encounter first appears first**, because **category order
> gives viewers a structure for interpreting and comparing the data**.

---

## Outcome

A categorical display whose sequence helps the audience find the important
categories and make the intended comparison.

The recurring problem is retaining a default or arbitrary order that makes the
audience search for what matters or mentally reconstruct a meaningful
sequence.

## Action

First determine whether the categories have a meaningful natural sequence,
such as age groups or chronology. If so, preserve that sequence.

If no natural order exists, identify which end of the comparison matters most.
Put the largest category first and sort the rest in descending order, or put
the smallest first and sort the rest in ascending order. Position the first
category where the audience will encounter it first.

## Rationale

Viewers encounter categories in sequence, typically beginning at the upper
left. The first position therefore receives early attention.

A natural sequence provides a familiar structure. When none exists, ordering
by value makes the ranking visible and puts the important end of the comparison
first instead of requiring the audience to reconstruct it.

## Illustrations

- Keep age groups such as under 10, 10-19, 20-29, and 30-39 in their natural
  numerical sequence.
- In a horizontal bar chart where the largest value matters most, place it at
  the top and order the rest from largest to smallest. If the smallest matters
  most, place it at the top and reverse the order.

## Limits and failure modes

When categories have a meaningful natural sequence, sorting them by value
breaks the structure the audience expects. Preserve the natural order and
emphasize the important category another way.

When a display contains multiple series whose values imply different rankings,
no single category order makes every comparison easy. Identify the primary
comparison and order for it; use emphasis or a separate view for secondary
comparisons.

## Implications for `datavizlib`

Categorical charts should preserve user-supplied category order and support
explicit ascending, descending, and custom ordering. The library should not
reorder categories automatically because natural sequence and comparison
priority depend on context.

## Sources

- Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."
