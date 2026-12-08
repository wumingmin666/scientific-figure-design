# Phase 1 — Discussion and Design

## Goal

Turn heterogeneous research material into a scientifically traceable content model and an approved visual design. The assistant should contribute design judgment, not merely restate the request.

## Required inputs

- intended use: paper, graphical abstract, presentation, poster, proposal, or other
- source material and its authority level
- target audience and reading distance
- target venue/style guide when applicable
- approximate placement size and aspect ratio
- desired editable/export formats

Derive what is safely derivable. Ask only questions that can materially change the scientific message, layout, production method, or compliance result.

## Procedure

1. Inventory supplied sources. Assign each a stable source ID, type, date/version, and authority level.
2. Extract entities, processes, stages, inputs, outputs, conditions, equations, quantitative results, and explicit/implicit relations into `scientific-content.json`.
3. Mark every uncertain interpretation. Distinguish `source_explicit`, `source_inferred`, `user_confirmed`, and `unknown`.
4. Cross-check terminology, directionality, signs, units, abbreviations, and repeated concepts. Resolve conflicts with the user or the most authoritative source; record the decision.
5. Identify the one sentence the reader should understand after viewing the figure. Rank primary, supporting, and optional content.
6. Research current venue constraints only when needed. Record source, access date, and whether the rule is mandatory or advisory.
7. Map content to visual language: topology, modules, panels, hierarchy, connectors, encodings, color roles, and annotation density.
8. Offer one default design direction and alternatives only when they expose a meaningful tradeoff. Explain why the default fits the scientific story and target use.
9. Compile `design-brief.json`, including global layout, design tokens, label policy, scientific lock, explicit design locks, and unresolved questions.

## Readiness gate

Gate A may be requested only when:

- the main scientific message and required entities/relations are defined;
- critical ambiguities are resolved or visibly deferred;
- the layout and reading order are concrete;
- target size, aspect ratio, style, color logic, typography policy, and label mode are defined;
- concept-generation constraints and prohibited elements are defined;
- the user can understand what will be generated without hidden assumptions.

Present a concise design summary and ask for explicit approval to generate concept images. Record exactly which content/design version Gate A covers.

## Regression rules

Return here when feedback changes the scientific story, required entities/relations, figure type, global panel structure, or publication purpose. Do not treat a scientific-content change as a cosmetic Phase 3 edit.
