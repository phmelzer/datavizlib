# Use Perception to Create Order

> **Work in progress:** This file has not yet been reviewed against the current
> template.

> People automatically group visual elements and complete implied structures.
> Design with those tendencies so the audience can see order without processing
> unnecessary decoration.

**Source:** *Storytelling with Data* by Cole Nussbaumer Knaflic — Chapter 3, "Clutter Is Your Enemy!"

---

## Why it matters

- The audience does not perceive every mark independently. People look for
  groups, relationships, complete shapes, and continuous paths.
- Gestalt principles describe how people create order from visual stimuli.
- Understanding these tendencies helps distinguish useful signal from structural
  clutter that the audience can infer without explicit marks.

## How to apply it

- Use **proximity** to group elements through spacing.
- Use **similarity** in color, shape, size, or orientation to show relationships.
- Use **enclosure** sparingly to distinguish groups such as actual and forecast
  values.
- Rely on **closure** when the audience can perceive a complete visual without a
  border or background.
- Use **continuity** to let alignment and whitespace establish a smooth path.
- Use **connection** when elements have a strong relationship, as in a line
  chart.
- Choose the lightest visual cue that makes the intended structure clear.

## Watch out for

- Different grouping cues have different strengths. Connection is often stronger
  than similarity, while enclosure can be stronger than connection.
- Thickness and darkness can unintentionally change the visual hierarchy.
- Do not imply a group or relationship that the data does not support.
- Removing explicit structure is only helpful when the implied structure remains
  understandable.

## Library implications

- Defaults should use spacing and alignment before adding borders or backgrounds.
- Styling APIs should make similarity, subtle enclosure, connection weight, and
  visual hierarchy deliberate choices.
- Examples should demonstrate how Gestalt principles can reduce clutter while
  preserving structure.

## Key takeaway

Use the way people naturally perceive groups, connections, and complete forms to
create clear structure with fewer visual elements.