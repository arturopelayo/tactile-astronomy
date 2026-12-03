# V5 requirements traceability and closure queue

Every row is a proposed acceptance gate, not a passing result. Historical code presence is not verification of learner outcomes. Priorities are analyst recommendations pending owner review.

| ID | Access or system requirement | Historical code evidence | Proposed verification and acceptance |
|---|---|---|---|
| TE-R01 | Deliberate nonvisual selection | PN532 / changed UID / beep | Fake input: insert, remove, reinsert, unknown, duplicate, two tags; explicit status and no unintended replay |
| TE-R02 | Independent accessible control | evdev pause/stop, beep/vibration | Test with co-designers; discoverable tactile controls; pause/resume/stop without sight |
| TE-R03 | Narration intelligibility | Two voices, local audio, ALSA | Synthetic mono/stereo/rate fixtures; bounded volume, no clipping, replay/stop, spoken status |
| TE-R04 | Offline essential content | Two local test mappings | Valid versioned offline package; missing/invalid hash, stale tag, absent network, manual alternative |
| TE-R05 | Reliable and safe hardware | MRAA timed outputs; peripheral scripts | Fake driver first; independently verify board, power and electrical bounds; safe shutdown and fault response |
| TE-R06 | Scientific and educational meaning | Astronomy audio filenames and API sketch | Source-data rights, transformations/scale and scientist review; learner outcome, activity and assessment; do not assume filenames are accurate |
| TE-R07 | Local manufacture | Physical objects implied by project, no reader CAD/BOM in pinned source | Repeatable independently fabricated object, tactile discriminability, material durability, repair and accessible build guidance |
| TE-R08 | Privacy and consent | Local UID lookup; no learner registry demonstrated | Resource IDs only; minimise logging; explicit participant/media consent; no default recording/telemetry |
| TE-R09 | Secure repeatable software | Legacy template and unpinned dependencies | Supported environment and lock; SBOM, least privilege; no default passwords; simulated CI before bench |
| TE-R10 | Rights and attribution | No separate root licence; third-party samples; generated bindings | Verify contributor, code, audio and data rights; synthetic fixtures for new tests; no redistribution of unlicensed assets |
| TE-R11 | Service sustainability | API authoring sketch and prior service model | Educator/maker workflow, resource curation, cost and accessibility validation; record actual outcomes |
| TE-R12 | Grounded AI optionality | No AI integration established in this source | Core experience works without AI; bounded answers from approved sources, uncertainty and safe fallback |

## Closure register

| Priority | Gap | What closes it |
|---|---|---|
| P0 | Exact later PCB/firmware/CAD and prototype revision mapping | Recover original source/exports, as-built photo, revision and contributor confirmation; record hashes and rights |
| P0 | Legacy security and dependency debt | Isolated read-only source, no old container deployment; design supported replacement and run synthetic tests |
| P0 | Software and media rights | Owner/contributor and asset-level rights review; distinguish source access from licence |
| P1 | Historical runtime and demonstration evidence | Review logs, original video, device/board records and independent accounts; avoid equating code with operation |
| P1 | Scientific resource and teaching materials | Recover original lesson audio, tactile models, datasets, lesson plans and teacher feedback; verify scientific fidelity/rights |
| P1 | Actual educational outcome and co-design | Consent-aware evidence of learner outcomes; new protocol and independent evaluation; no unsupported claims |
| P1 | Complete semantic archive | Adjudicate relevant candidate correspondence, attachments and contradictory commitments; preserve private source graph |
| P1 | Repository history | Review all version diffs beyond changed-file inventories, investigate original local clones and distinct repos; no destructive rewrite |
| P2 | Platform prototype | Implement offline package resolver + simulated identification + safe narration; instrument acceptance with independent tests |
| P2 | Economics and HTX | Model local kit/service and maintenance costs, examine prospective collaborators only after evidence/rights review; draft only |

## Engineering handover gates

Keep original runtime unchanged. Develop on separate branches with small reviewable changes. No automatic legacy Docker build, hardware access, external API call, music playback, or installation. First implement pure test doubles and contracts. A real hardware pilot needs verified board and qualified electrical review; a learner pilot needs scientific and participatory review, appropriate consent and accessible materials. Retain both successful and failed test results. Every open gap must be assigned or explicitly deferred; do not invent percentages.
