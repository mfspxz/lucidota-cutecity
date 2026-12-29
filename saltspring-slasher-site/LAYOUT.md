# SSX-096 — Rebuild source-layout definition: Salt Spring Slasher event site

Status: DEFINITION (this item defines the layout; it does not create the tree or deploy anything).
Defined 2026-11-25 by Lane F (waves 55-56) against the live snapshot captured 2026-11-25T22:32:59Z.

## Governing rule

The deployed Worker bundle is the **reference oracle**, never source. It is stored read-only under `oracle/` and is never edited, patched, or treated as the build input. The rebuild is seeded from recovered artifacts (live snapshot, content records, GIS packs) and must reconcile against the oracle (SSX-026-style hash comparison), not inherit from it.

## Proposed source tree: `saltspring-slasher-site/`

```
saltspring-slasher-site/
  oracle/                       # READ-ONLY reference: captured deployed bundle + live snapshot
    worker-bundle/              #   Lane E SSX-013 capture (bundle + its sha256 record)
    live-snapshot/              #   Lane E SSX-014 capture; Lane F stand-in capture:
                                #   lane-F-evidence/root-2026-11-25.html (sha256 254ee059…)
                                #   + lane-F-evidence/assets/ (9 files, hashed)
  content/                      # As-deployed content records + their future source form
    sections/                   #   one file per long-scroll section, in SLW-005 order:
      now.md                    #   #now    THE WEEKEND ROLL
      wall.md                   #   #wall   sponsor sticker wall (names as served)
      map.md                    #   #map    THE REAL ISLAND
      bring.md                  #   #bring  WHAT TO BRING      (record: SSX-072)
      ferries.md                #   #ferries FERRY LOGISTICS   (record: SSX-074)
      bass.md                   #   #bass   MACK WACEY INVITATIONAL (record: SSX-076)
      safety.md                 #   #safety HEALTH + SAFETY    (record: SSX-078)
    claims/                     #   extracted claim lists (ferry claims for Theme J,
                                #   tournament claims for the input-pack audit)
  assets/
    images/                     # poster (slasher-15-poster.jpg), sheep, bass — as served,
                                #   each with sha256 in assets/MANIFEST.sha256
    sponsors/                   # individual sponsor logos IF/WHEN recovered under
                                #   SSX-057 inventory (currently: none recovered —
                                #   sponsors are served only as poster marks + wall text)
  map-data/
    gis/                        # Salt Spring GIS inputs: event points (Hill, camping,
                                #   tournament site, skatepark), ferry terminals;
                                #   seeded from ~/workspace/gis (crates/saltspring,
                                #   packs/saltspring-demo-z10-12.gispack) by reference,
                                #   not by copying the bundle's baked coordinates
  src/                          # rebuild application source (framework code only —
                                #   no content, no assets inlined)
  build/
    scripts/                    # build + snapshot + verify scripts (deterministic;
                                #   snapshot-before-deploy is build step 0, see SSX-108)
    wrangler.toml               # Worker config for the REBUILD only (staging + prod
                                #   environments named separately)
  registers/                    # programme registers the build consumes: sponsor asset
                                #   register (SSX-068), input-state summary (SSX-051) —
                                #   cited by version, never edited by the build
  MANIFEST.sha256               # every seeded artifact with sha256 (preservation set, SSX-028)
```

## Where each thing lives (acceptance mapping)

- **Content** → `content/sections/` (one file per served section; the four Lane F verbatim records are the seed for bring/ferries/bass/safety).
- **Assets** → `assets/images/` (served binaries, hashed) and `assets/sponsors/` (per-logo records, empty until SSX-057 recovery lands).
- **Map data** → `map-data/gis/` (GIS packs/crates by reference; coordinates verified per Theme H items, not scraped from the bundle).
- **Build scripts** → `build/scripts/` with Worker config at `build/wrangler.toml`.
- **Deployed bundle** → `oracle/worker-bundle/`, read-only reference oracle; **never edited as if it were source**.

## Seed inventory (what exists today, 2026-11-25)

| Seed | Source | State |
|---|---|---|
| Live root document + 9 assets, hashed | Lane F capture, `lane-F-evidence/` | IN HAND |
| 4 verbatim section records (SSX-072/074/076/078) | Lane F, `lane-F-evidence/record-SSX-*.md` | IN HAND |
| Sponsor wall served set (21 names + poster) | Lane F SSX-060 reconciliation | IN HAND |
| Worker bundle capture | Lane E SSX-013 | LANDED during this lane: `../evidence-E/ssx013/bundle-multipart.bin`, 1,503,231 bytes, sha256 `e610df585a1d21907b83de950035b405041da14d29f1d6f64fca261f5f54ee57`, captured 2026-11-25T22:34Z (cited by path; Lane E files not edited) |
| Full live snapshot set | Lane E SSX-014 | LANDED during this lane: `../evidence-E/ssx014/` (manifest sha256 `ecd5cfe2aeae657ad3ec067d4798271c23b0e72792624f962d656d70103f479c`); its root sha256 is byte-identical to Lane F's own capture — the two captures cross-verify. Lane E SSX-026 re-capture: 10 compared, 0 mismatches |
| Sponsor logo inventory | SSX-057 (Theme D) | no inventory file located in the estate at definition time |
| GIS packs/crates | `~/workspace/gis/` | present on disk |
