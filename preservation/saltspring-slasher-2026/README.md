# Salt Spring Slasher — preservation set (saltspring-slasher-2026)

The git half of the SSX-027 preservation rule (`PRESERVATION-RULE.md` in this
directory). Assembled 2026-11-25 from the factory waves 55-56 captures
(Lane E: SSX-013/014/023/026; Lane F: SSX-028/060/072/074/076/078) and
committed as-found — no edits, no recompression.

## Contents

| Path | Order | What it is |
|---|---|---|
| `PRESERVATION-RULE.md` | SSX-027 | The preservation rule: artifact set + both destinations (git + Drive); Theme F items SSX-096, SSX-109, SSX-184, SSX-069 cite it as a precondition |
| `worker-bundle/` | SSX-013 (set member) | Captured deployed Worker bundle `bundle-multipart.bin` — 1,503,231 bytes, sha256 `e610df585a1d21907b83de950035b405041da14d29f1d6f64fca261f5f54ee57` — plus script metadata, 8-part inventory, capture timestamp and the capture script |
| `live-snapshot/` | SSX-014 | Full-response capture of https://saltspringslasher.cutecity.cc (2026-11-25T22:33Z): root document + all 9 root-referenced assets, each with status, content type and sha256 in `manifest.json` (manifest sha256 `ecd5cfe2aeae657ad3ec067d4798271c23b0e72792624f962d656d70103f479c`); misses: none |
| `drift-check-ssx026/` | SSX-026 | Re-capture comparison against the SSX-014 snapshot: 10 compared, 0 mismatches — no drift record spawned |
| `hunt-record-ssx023.md` | SSX-023 | Worker-source hunt record (negative result, with coverage): cutecity git history + .backup-stage monorepo mirror searched by path and content marker; no source tree located — not claimed as proof of global absence |
| `registers/rows_ssx.jsonl` | SSX-027 (set member) | Extracted SSX board register, 199 rows |
| `content-records/` | SSX-072/074/076/078 | As-deployed content records + verbatim section texts (bring, ferries, bass, safety + now, wall, map, top), the extraction script and the Lane F root capture the sections were extracted from (root sha256 `254ee059a25cb077a91932133874f9df9aa372f350fd43e1746c842282d0fa79`) |
| `sponsor-reconciliation-ssx060.md` | SSX-060 | Served sponsor assets vs recovered inventory, differences listed both ways |
| `export-set-ssx028/` | SSX-028 | Export receipt, sha256 manifest of this set, and the Drive object-id table — Drive leg BLOCKED-DRIVE-GATE (see receipt) |

## State

- Git destination: this tree (committed on the cutecity repo's principal branch).
- Drive destination: BLOCKED-DRIVE-GATE — Drive creates/uploads are
  connector-denied; zero upload attempts made. The SSX-027 precondition is
  therefore met on the git half only until the Drive leg lands.
