# Reduce Cognitive Load

> Because audience attention is limited, prefer removing or de-emphasizing
> elements that do not support the intended message in data visualizations and
> stories, provided the context needed for correct interpretation remains.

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

## Applicability

Apply this principle when creating or evaluating data visualizations and data
stories, regardless of chart type or medium. Use it to judge whether content,
visual elements, and styling help the audience understand the intended message.

- Its goal is not visual reduction for its own sake.
- Preserve the context needed for correct interpretation, as well as any
  emphasis, labels, or annotations needed to carry the message.
- Do not optimize a numerical ratio mechanically. What matters is the
  audience's ability and willingness to understand the communication.
- A clean chart still needs a clear takeaway.

## Illustrations

- Adding a direct label can reduce cognitive load even though it adds another
  element, because it may remove the harder task of matching data to a legend.

## Implications for `datavizlib`

`datavizlib` should favor restrained defaults and make visual hierarchy,
de-emphasis, direct labeling, and annotation easy to control.

It should support informed judgment rather than automatically remove elements
whose value depends on the audience, message, or context. Documentation and
examples should make these trade-offs visible.

## Sources

- [*Storytelling with Data*, Chapter 3: "Clutter Is Your Enemy!"](../resources/books/storytelling-with-data-chapter-03-clutter-is-your-enemy.md)
  by Cole Nussbaumer Knaflic
