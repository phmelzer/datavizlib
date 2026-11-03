# Treat Communication as Part of Analytical Work

> Because audiences often encounter only the communication of an analysis and
> tools cannot determine what they need to understand, prefer treating
> communication as part of analytical work when findings will be shared.

---

## Reason

- Audiences encounter analysis through its final communication, which shapes
  whether its findings can inform them.
- A graphing tool can display data, but only the communicator knows the relevant
  context and story.
- Effective communication requires skills beyond analytical correctness and
  tool proficiency.

## Approach

Judge audience-facing analytical work by both the soundness of its analysis and
the effectiveness of its communication. Treat a tool-generated visual as an
intermediate result until it conveys the relevant context and meaning.

## Applicability

Apply whenever analytical findings are intended for another person, across
roles, industries, and tools. Analytical rigor and tool fluency remain
necessary; communication complements rather than compensates for either.

## Illustrations

After finding that ticket intake exceeds processing capacity, an analyst
preparing a staffing request does not treat the monthly tracking chart as
finished. For the managers making the decision, the analyst should favor a view that
foregrounds the capacity gap and request for two hires.

## Implications for `datavizlib`

`datavizlib` should use defaults to reduce mechanical formatting work without
presenting default output as finished communication. Its APIs should let users
supply audience-specific context and emphasis while leaving the message under
their control.

## Sources

- Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Introduction.
