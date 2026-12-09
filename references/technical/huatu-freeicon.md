# Huatu and freeicon in Phase 4

This reference defines the Phase 4 contract. Huatu supplies analysis and reconstruction discipline; freeicon supplies bounded candidate discovery. Neither is evidence that Illustrator rendered the document.

## Compatibility and configuration boundary

Use `adapters/external-tools.lock.json` as the tested compatibility snapshot. At integration time the documented Huatu workflow was v1.1.0 and the connected freeicon MCP reported v0.1.4. Prefer those exact versions for reproducible setup. If a different version is already connected, inspect its available capabilities and record the observed version; do not downgrade, reinstall, or replace user configuration without explicit authority.

Do not run an unpinned `npx -y` command, edit a global MCP configuration, create credentials, or initiate iconfont/Openverse login merely to follow this workflow. Use an already connected compatible tool when available. If freeicon is unavailable, skip network search and move to Huatu custom redraw; if Huatu is unavailable, retain the same inventory, bbox, typography, rendering, and verification requirements and disclose the missing workflow dependency.

## 1. Analysis-only object inventory

Run Huatu in analysis-only mode against the exact frozen concept covered by Gate B. This pass must not draw, write output artwork, modify the concept, or launch Illustrator.

Record:

- semantic structure and reading order;
- text as confirmed, inferred, or unresolved, preserving punctuation and scientific notation;
- canvas and every visible object's reference-space bbox;
- geometry, z-order, occlusion, symmetry, connector attachment, and repeated-component relationships;
- each object's semantic, structural, style, typography, and editability requirements;
- whether an element is a simple native shape, text, connector, data-bound chart, complex icon, placed raster, or decoration.

Do not convert uncertainty into an icon search query. Resolve scientifically meaningful uncertainty from `scientific-content.json`, the source material, or the user.

## 2. Candidate-search budget

Search only complex icons that are not better reconstructed as simple native geometry.

1. Round 1 uses the primary semantic term plus the required visual metaphor/style.
2. Round 2 changes a meaningful dimension—synonym/metaphor, structure, or a justified source family—not merely word order.
3. Round 3 is exceptional. Its record must contain a non-empty novel-search rationale explaining what new direction was not attempted in rounds 1–2.

The hard maximum is three rounds per icon. Every freeicon search attempt counts, including retries after errors, query reformulations, pagination used as another candidate attempt, and switching sources. Stop immediately when a suitable candidate passes review. Also stop when no novel direction remains; do not consume the nominal budget mechanically.

Use `i_search_all`/`i_download` for ordinary multi-source SVG icons. Authentication-gated sources are optional and require separate user authority before login or credential changes. AI generation inside freeicon is not the fallback for this workflow: when search fails, Huatu custom redraw is the controlled fallback.

## 3. Candidate render and review

Download a serious candidate into a project-local, versioned asset path, preserve its source ID/URL and reported license, sanitize SVG through the available security validator, and render the actual file. Review the rendered result at intended size and in local context. A candidate is approvable only when all required domains have observable evidence:

| Domain | Required decision |
|---|---|
| semantic | depicts the approved scientific role without a misleading metaphor |
| structural | silhouette, subparts, orientation, and bbox occupancy fit the frozen design |
| style | stroke/fill, corner language, detail density, and palette can match the design tokens |
| license | license and attribution obligations are known and compatible with delivery |
| security | SVG/file has no scripts, event handlers, external active content, or unsafe references |
| editability | Illustrator import/expansion behavior is acceptable for the promised source quality |

`unknown`, `not_run`, or an unresolved failure in license, security, or editability prevents approval. Record attribution text when required.

## 4. Adapt or redraw

Adapt only a near match whose semantic and structural core is already correct. Allowed changes may include bounded recolor, stroke normalization, simplification, crop/viewBox cleanup, or small geometry correction. Save a new version; never overwrite the downloaded original. Rerender and repeat every review domain affected by the change, including security and license/provenance.

If no candidate passes, or the required change would amount to redesign, stop searching and use Huatu custom redraw from the frozen object requirements. Custom redraw must still be rendered and reviewed for semantic fidelity, structure, style, security, and editability, with provenance marked as custom rather than third-party.

## 5. Local validation and drawing handoff

Place the approved/adapted/redrawn asset in its target bbox with neighboring objects. Check scale, whitespace, visual weight, alignment, contrast, occlusion, and consistency at intended output size. Approve the asset record only after this local-context check.

Then freeze the approved asset-record IDs with the frozen Design Brief and enter Huatu drawing mode. User typography and the frozen design are authoritative. Never apply Huatu's global-centering fallback across the document. Set alignment per text object; visually center only objects explicitly designed as centered, after applying the final font, weight, size, tracking, and leading. Preserve approved left/right alignment, vertical text, and path text.

Use the existing Illustrator adapter selection and fallback boundaries. Huatu does not replace the connected/native/bundled-MCP/manual route. After actual Illustrator rendering, compare its exported preview with the frozen concept using overlay and diff, then inspect local regions for all sourced/custom assets and scientifically or typographically critical areas. Record unrun checks honestly before handing off to Phase 5.
