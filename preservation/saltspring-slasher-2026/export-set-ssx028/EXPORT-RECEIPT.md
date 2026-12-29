# SSX-028 — Preservation-set export receipt

Export assembled 2026-11-25 (CODE-ALL lane 4) from the waves 55-56 captures.

## Local export set (landed)

- Set location: `preservation/saltspring-slasher-2026/` in this repository
  (the parent tree of this directory).
- Set manifest: `preservation-manifest.sha256` in this directory — sha256 for
  every file in the set, paths relative to `preservation/saltspring-slasher-2026/`.
- Drive object table: `drive-object-table.csv` in this directory — one row per
  artifact, carried over from the Lane F assembly; its `drive_object_id`
  column is unfilled for every row (see gate below).

## Drive leg — BLOCKED-DRIVE-GATE

- Drive creates/uploads are connector-DENIED under the standing gate
  (re-proven 2026-11-25 ~18:40Z in the waves 55-56 lane briefs).
- Upload attempts made by this lane: **0** (stage, zero retries, per gate).
- Verified-on-Drive count: **0**. The SSX-028 acceptance (every artifact with
  a Drive object id and a matching sha256 on read-back; set count == verified
  count) cannot be met while the gate stands.
- Unblock: when the Drive gate lifts, upload every file listed in
  `preservation-manifest.sha256`, fill `drive_object_id` per row in
  `drive-object-table.csv`, read back each object, and record its sha256
  against the manifest value.
