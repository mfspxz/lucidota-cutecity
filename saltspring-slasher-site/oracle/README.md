# oracle/ — the deployed bundle is the reference oracle, never source

Read-only reference material for the rebuild. Nothing in this directory is
build input, and nothing here is ever edited, patched or treated as source.

- `worker-bundle/` — the deployed Worker bundle as captured under SSX-013
  (2026-11-25T22:34Z): `bundle-multipart.bin`, 1,503,231 bytes, sha256
  `e610df585a1d21907b83de950035b405041da14d29f1d6f64fca261f5f54ee57`, plus its
  script metadata and 8-part inventory. The SSX-023 hunt located no Worker
  source tree in the cutecity git history or the .backup-stage monorepo
  mirror, so this capture is the only recoverable copy of the running code.
- `live-snapshot/` — the SSX-014 full-response capture of
  https://saltspringslasher.cutecity.cc (2026-11-25T22:33Z): root document +
  all 9 root-referenced assets with per-response hashes in `manifest.json`.
  SSX-026 re-captured all 10 responses with 0 mismatches.

The rebuild reconciles against this oracle (SSX-026-style hash comparison);
it does not inherit from it. Canonical preservation copies also live in
`preservation/saltspring-slasher-2026/` under the SSX-027 rule.
