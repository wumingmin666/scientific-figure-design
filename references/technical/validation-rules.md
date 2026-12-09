# Validation Rules

## Check result vocabulary

Every check has `status`: `passed`, `failed`, `warning`, `not_run`, or `not_applicable`. `not_run` requires a reason and may never be summarized as passed. Attach observable evidence: object IDs, paths, counts, rendered crops, parsed metadata, or source references.

## Severity

| Severity | Meaning | Release effect |
|---|---|---|
| critical | false science, missing core content, corruption, or deceptive editability | always blocks |
| major | material visual/structural/compliance defect | blocks unless a non-scientific issue is explicitly waived |
| minor | polish or low-impact defect | disclose; fix when practical |
| info | observation | no block |

## Required hard checks

1. Every required `SCI-*` and `REL-*` maps to an actual visual object or is explicitly excluded with rationale.
2. Relation direction and labels match the Scientific Content Model.
3. Data-bound graphics identify source data and deterministic generation method.
4. Editable source opens, contains named layers/objects, and is not a single flattened full-canvas raster.
5. Text is readable at target size and not overset/clipped.
6. Placed assets resolve and include provenance/license metadata.
7. Every complex icon has a current reconstruction record; any freeicon candidate stayed within the search budget, was actually rendered, and passed semantic, structural, style, license, security, editability, and local-context checks.
8. Every `figure-spec.json` asset links to an approved reconstruction asset record; adapted originals and approved derivatives remain separately versioned.
9. Huatu drawing used the frozen design and approved asset IDs, and typography matches per-object approved alignment rather than a global centering rule.
10. Requested exports open independently and match artboard bounds.
11. Publication constraints with `required=true` pass or are explicitly reported as blocking.
12. Delivery artifacts have hashes and version identifiers.
13. Adapter and Illustrator claims match observed evidence; overlay/diff/local checks are `not_run` when no actual Illustrator export exists.

## Scoring

An optional score may summarize non-blocking quality but cannot override hard gates. Calculate scores only from checks that actually ran and state coverage. A 100 score with unrun checks is invalid.

## Waivers

A waiver records the exact issue, rationale, approver, date, and affected artifact hash. Scientific falsity, fabricated data, corrupt files, and false editability claims are non-waivable. A waiver does not change a failed check to passed.

## Repair transaction

Copy the current artifact to a versioned recovery location, apply minimal object-level changes, rerun the failed check and relevant regressions, and preserve before/after evidence. Never use flattening as a repair for structural defects.
