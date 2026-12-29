# saltspring-slasher-site/ — rebuild source tree (SSX-096)

Created 2026-11-25 per the SSX-096 source-layout definition (`LAYOUT.md` in
this directory), seeded from the recovered artifacts of the waves 55-56
preservation captures. The SSX-108 deploy plan for this tree is
`build/DEPLOY-RUNBOOK.md` (plan only — executing it is a separate gated item).

## Layout

| Path | Holds |
|---|---|
| `oracle/worker-bundle/` | The deployed Worker bundle as captured (SSX-013) — **read-only reference oracle, never edited as if it were source** |
| `oracle/live-snapshot/` | The SSX-014 live capture: root document + 9 assets + `manifest.json` |
| `content/sections/` | One file per served section, in served order: `now.md`, `wall.md`, `map.md`, `bring.md`, `ferries.md`, `bass.md`, `safety.md` — seeded with the verbatim as-deployed text |
| `content/records/` | The as-deployed content records SSX-072/074/076/078 the section seeds cite |
| `content/claims/` | Extracted claim lists: ferry claims for Theme J (SSX-074), tournament claims for the input-pack audit (SSX-076) |
| `assets/images/` | Served image binaries as captured (poster, bass, sheep), hashed in `assets/images/MANIFEST.sha256` |
| `assets/sponsors/` | Per-logo sponsor records — none recovered yet (see the README there) |
| `map-data/gis/` | GIS inputs seeded by reference from `~/workspace/gis` (see `REFERENCES.md`) |
| `src/` | Rebuild application source (framework code only) — not yet seeded |
| `build/scripts/` | Deterministic tooling: `capture_bundle.py` (SSX-013 bundle capture), `extract_sections.py` (verbatim section extraction) |
| `build/wrangler.toml` | Worker config for the rebuild only (staging + production environments) |
| `build/DEPLOY-RUNBOOK.md` | SSX-108 deploy plan: snapshot-first, staging-first, bundle-preserving rollback |
| `registers/` | Programme registers the build consumes, cited by version |
| `MANIFEST.sha256` | sha256 for every seeded file in this tree |

## Governing rule

SSX-027 preservation rule (`preservation/saltspring-slasher-2026/PRESERVATION-RULE.md`):
no rebuild work begins until the preservation set is in git and Drive. The
git half is landed; the Drive half is BLOCKED-DRIVE-GATE. This tree is the
layout + seed landing — it is not a deploy, and the live site and Worker are
untouched.
