# Governance, quality assurance and release controls

**Status:** proposed governance for historical recovery and a future platform. A successful structure check is not scientific, educational, accessibility or safety validation.

## 1. Data boundaries

- Public repository: public-source history, generalised design principles, candidate architecture, source links, non-confidential ontology and seed graph, test scripts and diagrams. No private email IDs, contact lists, signed documents, account details, unlicensed source files or private attachment contents.
- Owner-controlled restricted research store: message ledgers, source locators, original proposal/attachment inventory, evidence claims, conflicting accounts, contributor/rights review and private progress records. Share only on explicit authorisation, applying least privilege.
- Participant data: separate consent-controlled storage with minimum necessary information, retention and withdrawal procedure; not ordinary Git history. Do not make data public by pushing a branch in a public repository.

## 2. Governance roles and gates

Owner defines direction and authorises publication/partnership commitments. Accessibility co-designers and educators contribute requirement and acceptance decisions. Scientific/cultural reviewers validate representation and interpretation. Engineering reviewers validate safety, fabrication and runtime. Archive steward maintains provenance/rights. Independent assurance tests claims and regression. Reviewers must be able to disagree and record unresolved concerns.

![Governance release gates](../diagrams/release-gates.svg)

Text equivalent: recover evidence; determine rights; establish co-design requirements; verify source and representation; test fabrication and accessibility; pilot educational outcome; review approval; publish a version or return for repair. A failure or missing gate blocks release. Withdrawal can occur after release when new evidence demands it.

## 3. Evidence quality

Use primary documents to establish what was actually written or agreed; do not treat wording in a proposal as implementation. Historical interviews are evidence of what was reported, not independent performance tests. Preserve dates, scope and contradiction. Record negative findings (declines, missing dependencies, failed tests, unresolved legal/licence questions) and independent observations. Distinguish facts, opinions, hypotheses, proposals and owner decisions. Do not repeat outdated demographic statistics or first-of-kind assertions without independent evidence.

## 4. Acceptance matrix

| Gate | Positive test | Negative test / release blocker |
|---|---|---|
| Source | Every representation traceable to source and transformations | Missing source, mislabelled artistic model or hidden scale distortion |
| Rights | Resource-specific licence/permission and attribution | Unknown rights, incompatible terms, unapproved sensitive cultural knowledge |
| Fabrication | Reproducible output and QA with verified profile | Broken geometry, unsafe parts/materials, unsupported printer or no QA |
| Access | Independent start/orient/stop/replay/fallback with participant feedback | Visual-only critical step or compulsory online account |
| Runtime | Valid known ID resolves to approved offline content | Unknown, duplicate, stale or withdrawn ID resolves silently to wrong content |
| AI | Optional response cites approved content and recognises uncertainty | Unverified fact, prompt injection, unsolicited personal data collection |
| Learning | Outcome-linked accessible task and baseline comparison | No relevant outcome or misleading performance/impact claim |
| Privacy | Consent and minimised data; separate protected evidence | Identifiable child record, raw private evidence in public files |
| Release | Manifest version/digest, review scope, rollback and withdrawal route | Stale review after content change, missing reviewer, broken version binding |
| Archive | Exact message ID, source status, date and qualification | Duplicate IDs, unsupported partnership claim, claim without source |

Targets and pass thresholds need co-design approval and context-specific rationale. No pilot should proceed until safety, privacy and consent gates are established. Never claim certification unless an appropriate authority actually certifies it.

## 5. Engineering process

Small reviewable changes; trace requirement → decision → implementation → test → evidence. Use unique workstream ownership and non-overlapping branches. Keep raw evidence out of public branch history. Append a change log, risk register and decision records; use versioned releases and immutable artefact digests where feasible. Verify a commit via readback, not simply success response. Preserve rollback paths and original source files. Do not change repository visibility or licences without authority.

## 6. Agent continuity

Six proposed leads: archival engineering; history and strategy; technical archaeology; education/accessibility; relationships/rights; synthesis and assurance. Use actual supported independent agents, not simulated agent counts. Each workstream owns defined files and acceptance criteria. A coordinator reconciles contradictions, merges accepted outputs and records incomplete work. No automated external communications or irreversible publication without owner approval.
