# Phase 3 — Review and Iterative Refinement

## Goal

Apply user feedback precisely while protecting scientific truth and already accepted design decisions.

## Feedback interpretation

Classify each request as scientific content, structure, layout, style, color, typography, local element, or global redesign. Convert vague feedback into observable properties, but confirm interpretations that can materially alter meaning.

Positive feedback creates preservation evidence. Negative feedback defines a change target. Neither automatically authorizes formal reconstruction.

## Protection hierarchy

1. **Scientific Lock:** exact entities, relations, directions, terms, formulas, units, and provenance. It can change only through a source-backed or user-confirmed scientific update.
2. **Explicit Design Lock:** properties the user explicitly accepted, stored at object/property granularity.
3. **Implicit Preservation:** elements outside the requested change and its necessary dependency region.

When a requested change conflicts with a lock, identify the conflict, explain the consequence, and request a decision. Never silently break a stronger lock.

## Revision plan

Before editing, create `revision.json` with:

- base version and requested change IDs;
- target objects/regions and intended property changes;
- preserved objects/properties;
- allowed dependent adjustments;
- scientific constraints and acceptance criteria;
- selected strategy: local edit, regional regeneration, deterministic redraw, or global regeneration;
- expected approval invalidations.

Use the narrowest strategy that can produce a coherent result. Global regeneration requires a stated reason.

## Difference check

Compare base and result at four levels:

- scientific: entities, relations, labels, direction, signs, quantities;
- structural: modules, panel topology, reading order;
- visual: palette, typography, style, hierarchy;
- regional: target changed as requested; preserved regions did not drift materially.

Record intended changes, necessary dependent changes, and unintended changes. Reject or repair a revision with an unapproved scientific change.

## Versioning and freeze

Keep immutable versions and lineage. A branch or rollback does not delete history. On concept acceptance, mark the chosen version `frozen_candidate`, resolve or disclose remaining uncertainties, and produce a reconstruction handoff that references exact versions/hashes.

Request Gate B with an explicit question: whether the user authorizes formal editable reconstruction of the identified frozen concept. Record the response. “Satisfied,” “final draft,” or similar language is not Gate B unless it explicitly covers reconstruction.

## Regression rules

- Scientific-story changes return to Phase 1 and expire Gate A/B/C.
- A new concept direction returns to Phase 2 and expires Gate B/C.
- Local design changes remain in Phase 3 and expire Gate B/C if they change the frozen concept.
