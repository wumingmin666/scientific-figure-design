# Phase 5 — Quality Assurance and Publication Delivery

## Goal

Verify the actual editable document and exports for scientific accuracy, visual quality, structural editability, publication compliance, and reproducibility before final acceptance.

## Validation inputs

Load the actual source document, rendered preview, exports, authoritative JSON models, `reconstruction-record.json`, publication profile, source assets, execution logs, and font/license information. A clean `figure-spec.json` or asset-search record does not prove a clean `.ai`, PDF, SVG, or PNG.

## Validation domains

### Scientific

Check entity coverage, labels, relation type and direction, formulas, units, signs, quantitative provenance, and correspondence between source data and plotted marks. Any fabricated or unsupported scientific claim is critical.

### Visual and accessibility

Check alignment, distribution, spacing, connector crossings, clipping, hierarchy, panel consistency, output-size legibility, color contrast, grayscale distinguishability, and color-vision robustness. Evaluate at intended publication dimensions.

### Vector structure and editability

Inspect layer names, object IDs, native text, grouped components, clipping masks, hidden objects, overset text, missing fonts/links, path complexity, full-canvas rasterization, stray objects, and whether placed rasters remain atomic and replaceable.

### Publication and provenance

Check dimensions, resolution, accepted formats, file-size limits, color mode/profile, font embedding/outlining policy, line-width minimums, AI disclosure, third-party licenses, and source traceability. Record access dates for external rules.

Cross-check every placed/adapted asset against its approved reconstruction record: source, original and derivative hashes, license/attribution, security review, actual-render evidence, local validation, and Huatu redraw provenance. An unresolved license, security, or editability review is major or critical according to its delivery impact.

### Export integrity

Open or parse every export independently. Compare page/artboard bounds, transparency, fonts, object coverage, raster resolution, and visual consistency across formats. Hash final artifacts.

## Severity and release rule

- `critical`: scientific falsehood, missing required content, corrupt/unopenable file, or deceptive editability claim. Blocks release.
- `major`: materially wrong relation/layout, unreadable publication-size text, missing font/link, severe clipping, or venue violation. Blocks release unless the user explicitly waives a waivable non-scientific issue.
- `minor`: polish defect that does not change meaning or compliance. Fix when practical; otherwise disclose.
- `info`: observation or recommendation.

Scientific critical issues cannot be waived into correctness. Unverified checks remain `not_run`, never `passed`.

## Repair loop

Create a transaction copy, apply only supported fixes, render again, rerun affected checks plus regression checks, and preserve the pre-fix artifact. Cap automatic retries at two for an unchanged failure. Scientific repairs require authoritative evidence or user confirmation.

## Delivery package

Include the editable source, requested exports, preview, source/asset manifest, publication profile, validation report, and reproducibility package when available. The delivery manifest must record versions, hashes, dimensions, color profile, fonts, placed rasters, provenance, disclosures, validation status, and every unverified item.

Present the package and validation summary, then request Gate C for exact artifact versions. Any post-acceptance modification expires Gate C.
