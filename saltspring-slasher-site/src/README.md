# src/ — rebuild application source

Home of the rebuilt event site's framework code (SSX-096 layout). Content
lives in `content/`, assets in `assets/`, map data in `map-data/` — no
content and no assets are inlined here.

Nothing is seeded into `src/` yet: the rebuild's framework code is written
against the SSX-096 layout and reconciled against `oracle/` (the deployed
bundle, read-only reference) when the Theme F build items run. The
precondition for that work is the SSX-027 preservation rule — see
`preservation/saltspring-slasher-2026/PRESERVATION-RULE.md` (git half landed;
Drive half BLOCKED-DRIVE-GATE).
