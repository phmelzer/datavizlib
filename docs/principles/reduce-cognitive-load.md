# Reduce Cognitive Load

> Because audience attention is limited, prefer removing or de-emphasizing
> elements that do not support the intended message within data visualizations
> and stories, while accounting for the context needed for correct
> interpretation.

---

## Reason

- Cognitive load is the mental effort required to take in and learn new
  information.
- The audience has finite processing capacity, and every element on a page or
  screen consumes some of it.
- Clutter and excessive visual elements compete with the intended insight for
  that attention.
- Perceived cognitive load matters as much as actual complexity. An audience may
  decide almost immediately that a visual looks too difficult to understand.
- The goal is not minimalism for its own sake; it is to use the audience's
  processing power for the information that matters.

## Approach

Use the audience's limited attention for information that supports the intended
message. Remove or soften elements that do not help the audience understand it,
then use emphasis deliberately to show where attention belongs.

## Scope

- Apply this principle when creating or evaluating data visualizations and data
  stories, regardless of chart type or medium.
- Use it to judge whether content, visual elements, and styling help the audience
  understand the intended message.

## Limits

- Do not remove context that the audience needs to interpret the chart correctly.
- Do not make the chart visually empty if emphasis, labels, or annotations are
  needed to carry the message.
- Do not optimize a numerical ratio mechanically. What matters is the audience's
  ability and willingness to understand the communication.
- A clean chart still needs a clear takeaway.

## Examples of application

- Remove visual elements that do not add informative value.
- Consider whether each element adds enough information value to justify its
  presence.
- Use the signal-to-noise or data-ink ratio as a prompt: strengthen the signal
  and reduce noise that does not improve understanding.
- Use color intentionally and sparingly.
- De-emphasize supporting elements such as gridlines and axes.
- Reduce competing focal points.
- Prefer direct labeling over detached legends when it improves readability.
- Use whitespace to organize information.
- Emphasize data over decoration.

## Library implications

- Defaults should keep non-data elements restrained.
- Chart classes should make direct labels, annotations, and emphasis easy to add.
- Examples should demonstrate removing clutter as part of the communication
  process, not as cosmetic cleanup.
- Documentation should compare default visuals with revised versions that reduce
  perceived cognitive load.
- Do not remove elements automatically when their value depends on the audience,
  message, or context.

## Sources

- [*Storytelling with Data*, Chapter 3: "Clutter Is Your Enemy!"](../resources/books/storytelling-with-data-chapter-03-clutter-is-your-enemy.md)
  by Cole Nussbaumer Knaflic
