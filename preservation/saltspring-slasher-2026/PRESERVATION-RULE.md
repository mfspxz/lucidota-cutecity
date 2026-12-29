# Salt Spring Slasher preservation rule (SSX-027)

Rule filed 2026-11-25 by factory Lane E (waves 55-56). **No rebuild work on the Salt Spring Slasher site begins until the artifact set below is preserved in BOTH destinations.** This is a precondition, not a guideline: the SSX-023 hunt (2026-11-25) proved the deployed Worker has no source tree in the cutecity git history or the .backup-stage monorepo mirror, so the captured bundle is the only recoverable copy of the running code.

## The artifact set

1. **The captured Worker bundle** (SSX-013, 2026-11-25T22:34Z): `bundle-multipart.bin`, 1,503,231 bytes, sha256 e610df585a1d21907b83de950035b405041da14d29f1d6f64fca261f5f54ee57, plus its script metadata (etag 8c0230e2145fdd3a3054b3887e9c11ee47323c897f2c6877b21d3a1b083aa767) and 8-part inventory. Currently at `~/workspace/factory-takeover-2026-11-24/scratch-w55-56/evidence-E/ssx013/`.
2. **The live snapshot** (SSX-014, 2026-11-25T22:33Z): root document + all 9 root-referenced assets, each with status, content type and sha256; manifest sha256 ecd5cfe2aeae657ad3ec067d4798271c23b0e72792624f962d656d70103f479c. Currently at `~/workspace/factory-takeover-2026-11-24/scratch-w55-56/evidence-E/ssx014/`. SSX-026 verified this snapshot against the live site with 0 mismatches.
3. **The extracted registers**: the SSX board extract (`~/workspace/notion-board/extract/rows_ssx.jsonl`, 199 rows) and the live-site section transcriptions/registers produced under the SSX programme (Lane F's transcription set, waves 55-56).
4. **The hunt record** (SSX-023): `evidence-E/ssx023/hunt-record.md` — the negative source hunt with its coverage, so no future lane re-hunts blind or assumes a source tree exists.

## The two destinations

- **Git**: the artifact set committed to a git repository under a `preservation/saltspring-slasher-2026/` path, committed as-found (no edits, no recompression), with the sha256 values above recorded in the commit-adjacent manifest.
- **Drive**: the same artifact set uploaded to the board's Drive preservation folder, verified by listing + hash comparison after upload.

## Current state (honest, 2026-11-25)
Neither destination is yet satisfied: the artifacts sit in factory scratch only. The Drive half is additionally behind the standing Drive create/upload gate (BLOCKED-DRIVE-GATE, re-proven 2026-11-25). Until both halves land and verify, **the precondition is UNMET and Theme F rebuild work does not start** — that is the rule working as intended, not a waiver request.

## Who cites this rule
Theme F build items cite this rule as a precondition: SSX-096 (rebuild source-layout, seeded from recovered artifacts), SSX-109 (rollback rehearsal to the captured bundle), SSX-184 (deploy the rebuilt site through the Theme F runbook), SSX-069 (post-rebuild register re-verification). Any future Slasher rebuild, redeploy, or rollback item inherits the citation.
