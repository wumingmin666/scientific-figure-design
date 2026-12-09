# Data Model and State Machine

## Core models

The nine JSON models are intentionally non-overlapping authorities:

| Model | Owns | Must not own |
|---|---|---|
| Project State | workflow phase, approvals, active versions, staleness, artifact index | scientific facts or precise geometry |
| Scientific Content | terms, entities, relations, claims, formulas, source provenance | visual layout |
| Design Brief | approved visual structure, hierarchy, style, locks | duplicate scientific definitions |
| Generation Spec | prompt regions, references, generation mode, concept checks | independent design decisions |
| Revision | feedback interpretation, change plan, lineage, diffs | canonical current design |
| Reconstruction Record | Phase 4 object inventory, bounded asset search/review, Huatu drawing handoff, Illustrator render evidence | canonical scientific facts or exact vector geometry |
| Figure Spec | artboards, coordinates, objects, layers, connectors, assets, export profiles | inferred scientific truth |
| Publication Profile | venue/output constraints and evidence | figure content |
| Validation Report | executed checks, evidence, issues, release decision | intended but unexecuted checks |

The Illustrator document is the authority for the actual editable object state after execution; `figure-spec.json` is the reproducible intended state. Differences must be reported, not silently reconciled.

## Dependency graph

`scientific-content` and `publication-profile` feed `design-brief`; those feed `generation-spec`; the approved concept and frozen Design Brief feed the Phase 4 `reconstruction-record`; the record's approved assets plus all upstream models feed `figure-spec`; actual source/exports plus all authorities feed `validation-report`. `project-state` indexes versions and marks downstream models stale.

When a source version changes, traverse this graph and set dependent entries to `stale`. Do not mutate an approved historical version in place.

## States

Allowed primary states:

1. `phase_1_discussion`
2. `awaiting_gate_a`
3. `phase_2_generation`
4. `phase_3_refinement`
5. `awaiting_gate_b`
6. `phase_4_reconstruction`
7. `phase_5_validation`
8. `awaiting_gate_c`
9. `complete`
10. `blocked`

Transitions requiring explicit approval: `awaiting_gate_a → phase_2_generation`, `awaiting_gate_b → phase_4_reconstruction`, and `awaiting_gate_c → complete`. A failed or rejected gate returns to its preceding active phase.

## Stable IDs

- sources: `SRC-###`
- scientific entities: `SCI-###`
- scientific relations: `REL-###`
- claims/equations: `CLM-###`, `EQ-###`
- visual objects: `OBJ-###`, `TXT-###`, `IMG-###`
- connectors: `CONN-###`
- reconstruction inventory/assets/candidates: `INV-###`, `ASSET-###`, `CAND-###`
- revisions/issues/checks: `REV-###`, `ISS-###`, `CHK-###`

IDs are never reassigned. Deleted objects remain in history with a tombstone or removed-version record.

## Approval invalidation

Use a materiality test: would the protected action or artifact be different if the new information had been known? If yes, expire the gate. Always expire downstream gates when an upstream gate expires. Record the change ID and reason.

## Project layout

```text
figure-project/
├── project-state.json
├── models/
│   ├── scientific-content.json
│   ├── design-brief.json
│   ├── generation-spec.json
│   ├── revision.json
│   ├── reconstruction-record.json
│   ├── figure-spec.json
│   ├── publication-profile.json
│   └── validation-report.json
├── sources/
├── concepts/
├── reconstruction/
├── exports/
├── logs/
└── delivery/
```

Keep paths project-relative in models. Use SHA-256 hashes for immutable approval and delivery scope when practical.
