# Tables

> **Tables** present detailed values in labeled rows and columns, supporting
> exact lookup and comparison through reading.

---

## Use when

- The audience needs to read and interpret exact values rather than perceive a
  visual pattern.
- Different members of a mixed audience need to locate different rows or
  values.
- Multiple measures with different units need to share one display.
- The medium allows readers to inspect the information at their own pace, as in
  a report or reference.

## Prefer another form when

- The audience must listen to a speaker during a live presentation; reading a
  table would divide attention between the speaker and the displayed content.

## Design guidance

- Let the table structure recede so labels and values take center stage.
- Use whitespace to separate elements where possible.
- Add borders only where they improve legibility; keep them light and neutral
  rather than using heavy rules or shading.

## Implications for `datavizlib`

- A dedicated table abstraction is not a current priority while `datavizlib`
  remains focused on chart construction, but it may become appropriate in the
  future.
- If table support is added, its defaults should emphasize data through
  whitespace and restrained borders.

## Sources

- Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."