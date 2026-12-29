# map-data/gis/ — Salt Spring GIS inputs, seeded by reference

Per the SSX-096 layout, GIS material is seeded **by reference** from the GIS
estate (`~/workspace/gis`), not copied from the deployed bundle's baked
coordinates. Coordinates are verified per Theme H items.

| Referenced artifact | Estate path | sha256 / note |
|---|---|---|
| Salt Spring demo tile pack (z10-12) | `~/workspace/gis/packs/saltspring-demo-z10-12.gispack` | `41ab255fc5e3297cc631dd2764c01537c97c88853092d697e548fbf958acf6ae` (1,787,904 bytes) |
| BCGN Salt Spring bounding box | `~/workspace/gis/mirrors/bcgn_saltspring_bbox.json` | `bb3a88084e3c0190439360261c8aa08dc4ffde40f4f005ecfb36b5ccd4b6ef52` |
| Salt Spring data crate | `~/workspace/gis/crates/saltspring/` + `~/workspace/gis/crates/saltspring_data/` | estate crates, cited by path |
| Salt Spring site data | `~/workspace/gis/sites/saltspring/` | estate site tree, cited by path |

Event points the map build consumes (per the layout definition): the Hill,
camping, the tournament site (St. Mary Lake), the skatepark, and the ferry
terminals (Fulford, Vesuvius, Long Harbour) — sourced from the GIS estate
above, never scraped from the bundle.
