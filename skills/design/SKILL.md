---
name: design
description: "The user's own design procedure: caller usage first, types and signatures, design it twice, red flags, prototype instead of debating. Load before building a new module, service, endpoint, shared component, or any change with more than one plausible structure, and for 'where should this live'."
---

# Design

Most changes need none of this. Use it when the change crosses function boundaries, moves ownership, or could take several shapes. A one-file change with an obvious approach goes straight to code: say so and move on.

**Assume the next contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that compiles.** Prefer the design where a change that looks right from one file is right for the whole repo.

1. **Know what you're changing.** Read the systems the change touches. If it moves ownership or layering, find out why the current shape exists (`investigate`).
2. **Write the caller's usage first:** two or three realistic call sites. Derive the types from that usage. When the sketch and the usage disagree, fix the sketch.
3. **Sketch data structures, then signatures** with unimplemented bodies. A reader should trace data from input to output by reading the types alone. If an access pattern needs "a map or cache later", the structure is wrong.
4. **Design it twice.** Sketch two structurally different whole shapes, even when the first looks good enough. Prefer the one that hides more complexity behind a smaller public surface. If tracing a flow takes more than three files, flatten it.
5. **Screen both against the red flags** below.
6. **Prototype instead of debating.** If running something would answer an open question, name the decision, build the smallest throwaway script that settles it, and say the artifact is throwaway. Don't ask reviewers to attack an abstract plan: they invent risks that never happen.
7. **Proceed to implementation.** In the reply, state the shape, the tradeoff you accepted, and one alternative you rejected. Record it with `decision-log` only when a later change will depend on it.

## Red flags

- **Shallow module.** The interface is as complex as the implementation.
- **Information leakage.** Wire, ORM, or transport types appear on the public API.
- **Temporal decomposition.** Modules named after steps (load, validate, transform, save) that repeat the same domain rules. Execution order is not ownership.
- **Pass-through method.** A layer that only forwards.
- **Split ownership.** Two places own one piece of state.
- **Two ways to do one task.** Agents copy whichever they find first, so both keep gaining callers.
- **Importable internals.** The wrong import compiles.
- **Hand-synced list.** Two lists that must be kept in step by hand. Derive one from the other, or make the build fail when they disagree.

## Scrap and redesign when you see

- The same workaround shape in unrelated places.
- Unrelated edge cases that all need special branches.
- Types that need `any`, casts, or optional fields that are always set.
- A lock reflex where the sketch said nothing was shared.
- Callers that must know internal rules.

A few edge cases don't condemn a design. When you redesign, the new sketch should be smaller than the old one before it grows.
