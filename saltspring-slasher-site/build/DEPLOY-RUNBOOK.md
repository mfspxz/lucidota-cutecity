# SSX-108 — Deploy plan / runbook: rebuilt Salt Spring Slasher site

Status: PLAN ONLY. Executing this runbook is a separate gated item — this document authorises nothing and no step below was executed by Lane F. No deploy was performed; the live site and Worker were not modified.
Prepared 2026-11-25 by Lane F (waves 55-56). Current live state of record: root document sha256 `254ee059a25cb077a91932133874f9df9aa372f350fd43e1746c842282d0fa79` (23,232 bytes, captured 2026-11-25T22:32:59Z).

## Principles

1. **Snapshot before any deploy step.** No deploy command runs until Step 0 completes and its hashes are recorded. The current deploy is the only copy of the old site.
2. **Staging-first.** The rebuild deploys to a staging hostname first and is verified there; production is touched only after staging passes.
3. **Bundle-preserving rollback.** The rollback target is the Theme B captured Worker bundle (Lane E SSX-013). Rollback = re-deploy the captured bundle / re-point the route, never an in-place edit of the live Worker.

## Step 0 — SNAPSHOT (mandatory, before any deploy step)

0.1 Capture the deployed Worker bundle via the Cloudflare API script-content path (the SSX-013 procedure) → record sha256 + byte size; a size mismatch against the recorded ~1.5 MB is drift, reported, not silently accepted.
0.2 Capture the full live-response snapshot (SSX-014 procedure): root document + every referenced asset, each with status, content type, sha256; manifest count must equal reference count, misses listed by URL.
0.3 Verify bundle + snapshot against the live site (SSX-026 procedure); any per-asset mismatch spawns a drift record before proceeding.
0.4 Confirm the snapshot set is in the preservation set (SSX-028) with local sha256 manifest complete. (Drive upload is currently gate-blocked — see SSX-028 outcome; the runbook executor must re-check that gate at execution time, not assume it.)

## Step 1 — Preconditions

1.1 Rebuild source tree exists per the SSX-096 layout; `oracle/` untouched (bundle never edited as source).
1.2 Rebuild output reconciled against the oracle: served-section text matches the as-deployed content records (SSX-072/074/076/078) or every difference is a named, intended change.
1.3 Sponsor display audited against the poster rule (SSX-066) on the staging build.

## Step 2 — Staging deploy (Cloudflare)

2.1 From `build/` in the source tree: `wrangler deploy --env staging` (staging environment defined in `build/wrangler.toml`, separate Worker name, e.g. `saltspring-slasher-2026-staging`).
2.2 Confirm the staging Worker is live on its `*.workers.dev` hostname or staging route; record the deployment id and timestamp from the Wrangler output / Cloudflare dashboard (Workers & Pages → saltspring-slasher-2026-staging → Deployments).
2.3 Run the SSX-014 snapshot procedure against the staging hostname; diff per-asset hashes and section text against the oracle snapshot from Step 0. Differences must be exactly the intended-change list from 1.2 — anything else stops the runbook.

## Step 3 — Production deploy (Cloudflare) — SEPARATE GATE

3.1 Re-run Step 0 if more than 24h has passed since the snapshot, or if any drift was recorded.
3.2 `wrangler deploy --env production` for Worker `saltspring-slasher-2026` (the Worker serving route `saltspringslasher.cutecity.cc/*` / the custom domain on the cutecity.cc zone).
3.3 Record: deployment id, timestamp, deployed bundle sha256 (script-content read-back via the SSX-013 path), and the route/custom-domain binding as shown in the dashboard (Worker → Settings → Domains & Routes).
3.4 Post-deploy snapshot of production (SSX-014 procedure); per-asset comparison against the staging snapshot from 2.3 — counts equal, hashes equal, or the mismatch list becomes a drift record and Step 4 is armed.

## Step 4 — Rollback (bundle-preserving)

Trigger: any production verification failure in 3.4, or organiser instruction.
4.1 Re-deploy the Step 0 captured bundle unchanged: `wrangler deploy` from the preserved bundle artifact (or restore the prior deployment in the dashboard: Workers & Pages → saltspring-slasher-2026 → Deployments → Rollback to the pre-deploy version).
4.2 Re-snapshot production and verify per-asset hashes equal the Step 0 snapshot exactly.
4.3 File the rollback as a drift/incident record naming the failed deployment id; the failed rebuild stays in the source tree for diagnosis — the live site is never patched in place.

## Explicitly out of scope for this runbook

- DNS changes on the cutecity.cc zone (none are needed: the custom domain binding already points at the Worker).
- Any edit to the captured bundle, the live Worker, or live content outside a Step 3 deploy.
- Drive upload of the preservation set (gated separately, SSX-028).
