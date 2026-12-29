# SSX-023 hunt record — Worker source in cutecity git history + .backup-stage monorepo mirror
Hunt executed 2026-11-25 ~22:36-22:40Z by Lane E.

## Refs and paths searched
1. `~/workspace/cutecity` (git repo; HEAD 7f80ebcf895571334088e9131f0beb0e42281d7b, 9 commits, refs: master + remotes/origin/master)
   - Path hunt: `git log --all --name-only` — every path ever committed, matched against `slasher|saltspring` (case-insensitive).
   - Content hunt: `git log --all -S` for each marker below; `git grep -il slasher HEAD`.
   - Worker-shape hunt: all-history path list matched against `wrangler|worker|\.js$|package\.json`.
2. `~/workspace/full-send/.backup-stage/monorepo/` (plain mirror tree, not a git repo — verified `git rev-parse` fails in both monorepo/ and monorepo/cutecity/)
   - `monorepo/cutecity/` subtree: filename hunt (`wrangler*`, `package.json`), content grep for `saltspring-slasher-2026`, directory listing of `staging/saltspringslasher/` and `voice-pass/saltspringslasher/`.
   - `monorepo/gis/` saltspring paths: `crates/saltspring`, `crates/saltspring_data`, `mirrors/bcgn_saltspring_bbox.json`, `sites/saltspring/` (identified, see below).
3. Also checked and excluded: `~/workspace/cutecity-git`, `~/workspace/cutecity-production`, `~/workspace/apploop-wiring/cutecity-git` — none is a git repository (cutecity-git holds build-repo.py/publish.sh/lucidota only).

## Markers used
`saltspring-slasher-2026` (Worker name), `saltspringslasher` (fused subdomain form), `Salt Spring Slasher` (canonical name), path fragments `slasher`, `saltspring`, plus Worker-shape markers `wrangler`, `package.json`, `*.js` paths.

## Results
- cutecity git history: marker hits ONLY in planning/inventory documents, all in initial snapshot commit b53022b4f5dbfb2a7fdb8c2c843a1c99a8eab68a ("initial snapshot 2026-10-09 — prior history unrecovered") and still at HEAD: BUILD-PLAN-2026-10-07.md, LAUNCH-CHECKLIST.md, NETWORK-MAP-2026-10-07.md, SHIP-REPORT-2026-10-07.md, STAGING.md, VOICE-PASS.md, launch-check.py, staging/saltspringslasher/CONTENT-PLAN.md, voice-pass/saltspringslasher/CONTENT-PLAN.md, voice-pass/saltspringslasher/manifest.json. **Zero** `.js`, `package.json`, or wrangler paths in any commit. No Worker source tree.
- .backup-stage monorepo/cutecity: mirrors the same document set; `saltspring-slasher-2026` occurs only in NETWORK-MAP-2026-10-07.md (line 28: subdomain row naming the worker; line 64: workers.dev 1042 note). No wrangler config, no package.json, no JS app tree anywhere under monorepo/cutecity.
- monorepo/gis saltspring material is the separate GIS applet, NOT the website Worker: `sites/saltspring/index.html` title "Saltspring Slasher GIS" + data dir; Rust crates `saltspring` / `saltspring_data`; bbox mirror JSON.
- NETWORK-MAP context (Oct 7, 2026): the subdomain already served title "Salt Spring Slasher 15 — Aug 22–23, 2026" from the `saltspring-slasher-2026` worker at map time — the Worker existed before the cutecity repo's initial snapshot and was never committed to it.

## Verdict (ternary)
NEGATIVE within the searched coverage — recorded as coverage, not proof of global absence. No source tree was located, so the preserve-as-found step has nothing to act on. Consequence: the SSX-013 captured bundle (1,503,231 bytes, sha256 e610df585a1d21907b83de950035b405041da14d29f1d6f64fca261f5f54ee57) is currently the ONLY recoverable copy of the deployed Worker code — the backup gap SSX-013's Evidence flagged is confirmed real.
