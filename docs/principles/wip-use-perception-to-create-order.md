# Use Perception to Create Order

> Because people automatically infer groups, relationships, and complete
> structures from visual cues, prefer arranging those cues so the intended
> organization is perceived without unnecessary explicit structure when
> designing data communication.

---

## Reason

- People do not perceive every mark independently. They look for groups,
  relationships, continuous paths, and complete forms.
- Proximity, similarity, enclosure, connection, continuity, and closure can
  communicate structure before an audience reads any explanation.
- Perceptual cues differ in strength and can reinforce or conflict with one
  another.
- When the intended organization is already perceptible, additional borders,
  fills, or labels may repeat structure while competing with the data.

## Approach

Arrange visual elements so the relationships people are likely to perceive
match the relationships the communication intends to express. Prefer the
weakest cue that makes the organization reliable, make simultaneous cues agree,
and add explicit structure when perception alone would leave the relationship
ambiguous.

Concrete applications live in [Group Related Elements Visually][grouping] and
[Remove Redundant Structure][removing].

[grouping]: ../techniques/wip-group-related-elements-visually.md
[removing]: ../techniques/wip-remove-redundant-structure.md

## Applicability

Apply this principle when arranging or evaluating groups, sequences,
connections, and boundaries in charts, tables, dashboards, and other visual
communication.

- A perceptual relationship should reflect a meaningful relationship in the
  information. Do not imply groups or connections the data does not support.
- The strength of a cue should match the importance of the relationship; heavy
  enclosure or connection can create unintended emphasis.
- Different audiences and viewing conditions may perceive subtle cues
  differently. Retain explicit structure when the implied structure is not
  reliable enough.
- Do not rely on color similarity alone when color-vision differences or display
  conditions could hide the grouping.
- Reducing explicit structure is useful only while accurate interpretation
  remains possible.

## Illustrations

- A table can use alignment and spacing to establish row and column groups. If
  those cues remain clear, a full grid may add visual weight without adding
  useful structure.

## Implications for `datavizlib`

Defaults should favor spacing and alignment before borders or backgrounds when
those cues communicate structure reliably. Styling controls should allow users
to coordinate similarity, enclosure, connection weight, and explicit structure
without assuming that one grouping is correct for every context.

Examples should demonstrate how perceptual organization can create hierarchy
and reduce redundant structure while preserving accurate interpretation.

## Sources

- Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 3: "Clutter
  Is Your Enemy!"