# SSX-060 — Sponsor assets served by the live site, reconciled against the recovered inventory

Capture: live snapshot 2026-11-25T22:32:59Z, root sha256 `254ee059a25cb077a91932133874f9df9aa372f350fd43e1746c842282d0fa79` (`lane-F-evidence/root-2026-11-25.html`).

## A. Sponsor assets SERVED by the live site (complete served set)

Served sponsor-bearing assets are exactly two:

1. **The poster image** — `/assets/slasher-15-poster.jpg`, 153,666 bytes, sha256 `c4de2c40737f3142bf503554d35bccbcb0d9b41494c148bbf227bf297afadffe`. Served in section `#top` with alt text "Official Salt Spring Slasher 15 poster with complete sponsor wall" — i.e. the poster is the carrier of the sponsor marks; no sponsor mark is served as a separate file.
2. **The sticker-wall name list** — section `#wall` ("THE STICKER WALL // FROM THE POSTER" / "WHO PUT WHEELS ON THE HILL"), verbatim text in `lane-F-evidence/section-wall.txt` (sha256 `4464de2844e35e44b2a0cf42c9c7fa03e07ccbbd6945c4ac353064a01f9d6366`). The 21 sponsor names served, in served order:

| # | Sponsor name as served |
|---|---|
| 1 | BASIN |
| 2 | North Island Roofing |
| 3 | Baifo |
| 4 | Free Brake |
| 5 | Max's Mom |
| 6 | Pabst Blue Ribbon |
| 7 | Flatspot Longboards |
| 8 | Earthwing |
| 9 | Zealous Bearings |
| 10 | Sector 9 |
| 11 | The Ohio Wheel Co. |
| 12 | Anchor Moon |
| 13 | Dark Matter |
| 14 | Elsser Excavation |
| 15 | PARKtek |
| 16 | Vegetative Skate |
| 17 | Predator / Bonus Run Wheels |
| 18 | Beefcake Skate — Habba Board Co. |
| 19 | Becker Grip Soles |
| 20 | Downs Construction Ltd. |
| 21 | Prototyping |

Also served in `#wall` under SPECIAL THANKS (not sponsor rows): Mark Hughes · the Elsser Family · Sarah the Delineator Queen · the residents of Juniper Road.

**Standalone sponsor logo files served: 0.** The full served asset set of the root document is 9 files (3 images, 5 JS, 1 CSS — all in `lane-F-evidence/assets/`, hashed in the SSX-028 manifest); none is a per-sponsor logo.

## B. Recovered inventory (the other side of the reconciliation)

The inventory this item reconciles against is the SSX-057 sponsor-logo inventory (one record per logo: source, format, dimensions, sha256), itself gated on SSX-055 (recovery of the approved poster from Drive / mail attachments / served assets) and SSX-056 (poster mark checklist).

INVENTORY-STATE: **No recovered sponsor-logo inventory exists in the estate record.** Coverage of the search: (1) SSX-055/056/057 — the recovery and inventory items that would produce it — are still QUEUED (T4) in `QUEUE-ACCELERATED.md`, ~4,100 queue lines behind this item; (2) a grep for `SSX-057` across all factory part files, scratch dirs and `DISPOSITIONS.md` returned zero hits — the item has never been executed or dispositioned; (3) no poster/logo/sponsor asset files exist under `~/workspace/cutecity/` or `~/workspace/notion-board/`; (4) the programme record (`notion-board/EXPANSION-SLASHER.md`) names only the asset *classes* from SLW-003/004 (approved sponsor poster; sponsor logos + placement commitments) as inputs to be recovered — it carries no per-logo inventory rows. The recovered inventory side of this reconciliation is therefore EMPTY (0 records), and that emptiness is itself the recorded state, not a gap this item fills by inference.

## C. Differences (both ways — none silently resolved)

**Served but not inventoried (21 + 1):** every served sponsor name has no inventory record, because the inventory has 0 records —
all 21 sticker-wall names (BASIN; North Island Roofing; Baifo; Free Brake; Max's Mom; Pabst Blue Ribbon; Flatspot Longboards; Earthwing; Zealous Bearings; Sector 9; The Ohio Wheel Co.; Anchor Moon; Dark Matter; Elsser Excavation; PARKtek; Vegetative Skate; Predator / Bonus Run Wheels; Beefcake Skate — Habba Board Co.; Becker Grip Soles; Downs Construction Ltd.; Prototyping) plus the poster image itself (`/assets/slasher-15-poster.jpg`, sha256 `c4de2c40…`), which is served but has no SSX-055 recovered-copy record and no designated-approved-copy record.

**Inventoried but not served (0):** none — with an empty inventory there is nothing on the inventory side to be missing from the served set. This is stated as a consequence of the empty inventory, NOT as a verification that the served set is complete.

**Class-level finding:** SSX-060's acceptance presupposes a recovered inventory produced by SSX-055→057, but the queue orders SSX-060 (T3, wave 56) ahead of its own input items (T4, later queue positions). The reconciliation is therefore one-sided by construction in this wave: the served side is fully extracted and hashed; the inventory side cannot be populated until SSX-055/056/057 run. No difference above is resolved, inferred, or back-filled from the poster's appearance (per SSX-062's rule, absence is recorded, not filled).
