# Nano GM combat-art audit — 2026-12-12

## Scope and result

Entity worked: Nano GM / Regente del Eclipse Dorado. This is an audit-only delivery. No production asset passed the visual/technical gate.

| Metric | This run |
|---|---:|
| New asset files integrated | 0 |
| Existing asset files replaced | 0 |
| Unique animation frames integrated | 0 |
| Generated sources | 1 |
| Accepted | 0 |
| Rejected | 1 |
| Generated pending validation | 0 |

Candidate inspected: `regal_chibi_warrior_sprite_sheet.png`, 1254×1254 RGBA. Pillow measured 565,956 partially transparent pixels, 1,006,234 fully transparent pixels and 326 fully opaque pixels. It fails the Art Bible's binary-alpha requirement (0/255) and no exact 4×4 cell geometry can be verified. It was not integrated and is not counted as frames.

## Canon and implementation cross-check

- `docs/ART_BIBLE.md` §2 specifies four directions (down/right/up plus mirrored left), 1px outline, 2–3 tones, compact palette and binary alpha.
- `docs/founders/ART_BRIEFS.md` specifies Nano GM's dark curls, black tattoos on both arms, short dark tunic with restrained gold, no clinical clothing, and wings outside the body atlas. The Eclipse skin requires a low matte-gold crown, eclipse ring and gold tattoo inlays.
- `assets/sprites/champions/nano_gm/codex-v2/meta.json` defines 112 frames in 8 columns and 28 animation sets; it declares `embeddedWings: true`.
- `js/champions/ascension/render.js` checks the selected pack's `embeddedWings` flag and draws procedural wings only when that flag is false.

This is a real contract conflict: the art brief says wings are separate, while current metadata can suppress the separate procedural layer. Do not flip the flag alone: the current atlas must first be replaced by a verified body-only atlas, and the wing layer's anatomical side/color mapping must be tested in all directions. The requested right-violet/left-gold mapping is not proven by the inspected code excerpt; the current renderer names the light wing as left and dark wing as right, with colors sourced from the active skin profile.

## Missing/defect accounting

Per entity, the historical skin queue remains 7 authored-left clips and 6 single-cell idle/hit clips in the existing production record. Important qualification: both Art Bible §2 and the common brief convention explicitly allow left as a mirror, so the seven mirrored clips are not automatically missing under the base game convention. They become a defect only if the specific skin is approved to require independently authored left-facing animation. The six single-cell clips remain a verified animation-quality defect against the four-frame brief.

Before → after this run: 7 → 7 conditional authored-left clips; 6 → 6 single-cell clips. No change.

Global missing assets and frames remain unknown because the inventory scope is incomplete. No global total is published.

## Inventory and completion state

The repository summary records 3,254 tracked media files, 43 heroes, 113 skins, 104 enemy types and 154 atlas packs checked. These are registry/probe counts, not counts of complete or approved art. The inventory explicitly remains incomplete; dynamic paths, universal cosmetic combinations, mode-specific branches and full summon/transformation/projectile/prop/UI classification remain open.

Fully audited heroes: 0. Base-hero historical completion: Nano GM only; this does not mean the skin, VFX or transformation is fully complete. Enemies fully artistically approved: 0. Enemy runtime samples recorded: 104, which is not an artistic PASS.

## Tests

- Fetched and cross-read Art Bible, Art Brief, manifest, inventory summary, Nano GM metadata and ascension renderer from main.
- Inspected generated candidate dimensions and alpha histogram with Pillow.
- Not run: engine build, roster visual test, browser combat render, mobile/device test, multiplayer test, deployment verification.

## Next action

Continue Nano GM only: produce a compliant body-only skin atlas using the 43 approved codex sheets as visual references; run alpha/grid/pivot/frame-edge checks; resolve wing side/color mapping and migrate metadata/loader atomically; then validate actual combat. Do not advance to Ilkan until Nano GM's outstanding skin/VFX/transform work is closed.

## Repository state

Manifest updated in main. Delivery log and this report are recorded by the following commits.
