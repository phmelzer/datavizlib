# Secondary Axes

> **Work in progress:** This file has not yet been reviewed against the current
> template.

## Scope

Secondary axes add another vertical scale, often on the right side of a chart,
so two differently scaled or differently measured series can share one x-axis.

## Use when

- Two series with different units must be shown against the same x-axis.
- The relationship between the series is central and cannot be shown more
  clearly another way.

## Avoid when

- The audience has to spend time figuring out which series belongs to which
  axis.
- A secondary axis would imply a relationship that may not exist.
- Separate vertically aligned charts would be easier to read.

## Design guidance

- Avoid right-hand y-axes by default.
- Prefer labeling the secondary-axis data directly when feasible.
- Consider splitting the graph into vertically stacked charts that share the
  same x-axis and keep both y-axes on the left.
- Be careful when plotting two datasets against one axis because proximity can
  imply a relationship.

## Library behavior

- `datavizlib` should treat secondary axes as an advanced option, not a default.
- Examples should show clearer alternatives such as direct labels or aligned
  small multiples.

## Examples to add

- Dual-axis chart redesigned as two aligned charts.
- Directly labeled secondary measure without a right-hand axis.

## Related knowledge

- Principles:
  `knowledge/principles/choose-the-simplest-effective-communication-form.md`,
  `knowledge/principles/wip-reduce-cognitive-load.md`
- Techniques: `knowledge/techniques/label-values-directly.md`
- Checklists: `knowledge/checklists/wip-choosing-an-effective-visual.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."