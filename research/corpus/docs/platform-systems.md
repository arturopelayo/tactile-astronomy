# Platform systems, interfaces and deployment architecture

**Status:** proposed modular architecture for Tactile Education 2.0. No hardware implementation or production service is claimed.

![Layered platform architecture](../diagrams/platform-architecture.svg)

Text equivalent: human purpose and learning requirements govern content; a resource and provenance layer supports fabrication and content packages; distribution sends files or physical kits; devices identify objects and provide deterministic local interaction; optional AI operates above verified content; evidence and feedback flow into review.

## 1. Bounded contexts

| Context | Owns | Input | Output / interface | Failure behaviour |
|---|---|---|---|---|
| Evidence archive | Historical sources and assertions | Authorised sources | Evidence records, restricted/public visibility | Missing evidence stays unknown |
| Knowledge registry | Stable resource identity and versions | Reviewed metadata | Versioned manifests and graph relations | Reject unresolved IDs or unsupported licence |
| Representation pipeline | Derivation and transformation | Scientific/cultural source | Reproducible representation | Quarantine invalid/unsupported asset |
| Learning design | Outcomes, lesson, assessment and variants | Needs, source, objects | Versioned lesson manifest | Provide alternate modality or state unavailable |
| Fabrication | Process profiles and run QA | Model and profile | Verified physical instance and ID | Fail inspection; repair/reprint |
| Distribution | Package, local mirror, kit and fulfilment | Released resource | Offline bundle or physical kit | Queue/retry; do not substitute silently |
| Interaction | Object identification and learner controls | Tag/physical cue, manifest | Deterministic content event | Explicit unknown/ambiguous identifier, retry |
| Optional AI | Contextual questions and explanation | Approved resource content | Grounded response with source and uncertainty | Use curated offline content; abstain when unsupported |
| Evaluation | Consent, observations and evidence of learning | Voluntary session data | Aggregated outcomes and improvement backlog | Minimise collection; no high-stakes auto-score |
| Governance | Rights, quality gates, access, security | Review decisions | Approval/withdrawal records | Deny release when required gate missing |

## 2. Minimal device design

A physical learning object has a versioned object ID, tactile orientation, robust enclosure/shape, optional passive tag and human-readable accessible fallback. A reader resolves one intentional selection, verifies compatible content locally, announces identification and allows replay, stop and volume adjustment without needing sight. Choose whether the reader is a dedicated low-cost device, an accessible phone or a shared tablet after co-design. Compare passive NFC/RFID, BLE, tactile mechanical identifiers and printed codes with nonvisual access constraints. Avoid assuming every learner can scan a visual QR code independently.

Design for mechanical robustness, safe materials, cleaning, power and battery safety, repair, component availability, safe volume and accessible error feedback. Electronics must not be necessary to explore the basic physical concept. No exposed batteries or hazardous small parts in children's kits without an appropriate safety review. A single component failure should not block an entire lesson.

## 3. Manifest and identifier contract

```
resource_id: stable opaque ID
resource_version: immutable released version
representation_id/version: scientific or didactic asset binding
object_type_id: physical type; instance_id optional and non-personal
profile_id/version: fabrication process and QA expectations
content_variants: language, modality, checksum, rights, source references
learning_outcomes: versioned outcome IDs
review_status: separate scientific, cultural, accessibility, fabrication, educational gates
release_digest: integrity; signature if a trusted signing system is established
```

Do not embed private learner or contact identifiers in tags, object IDs or manifests. An unrecognised tag cannot trigger arbitrary URLs or commands. Resolve against a local allowlist. A stale tag with a withdrawn resource must produce an accessible warning and safe alternative; it must not quietly fetch an unrelated replacement. Support deterministic content versions, offline fallback and documented migration.

## 4. Interaction sequence

```mermaid
sequenceDiagram
  actor L as Learner
  participant R as Reader
  participant M as Local manifest
  participant C as Curated content
  participant A as Optional AI
  L->>R: Deliberately select object
  R->>M: Resolve identifier and version
  alt unknown or invalid object
    M-->>R: No safe binding
    R-->>L: Accessible retry or alternate route
  else valid local binding
    M-->>R: Approved content and modalities
    R->>C: Retrieve local content
    C-->>L: Identify, orient, explain, invite activity
    opt learner opts into optional question service
      L->>A: Ask question
      A->>C: Retrieve approved sources
      A-->>L: Grounded answer or explicit uncertainty
    end
  end
```

## 5. Knowledge and AI layer

Retrieval should filter by rights, resource version, audience/age suitability, locale and approval status before selecting material. Answers must distinguish source facts, simplified representation and analogy. If evidence is missing, say so and route to educator/curator. Do not generate arbitrary fabrication or science instructions as if approved. Do not record voice by default. Optional cloud processing requires clear consent, minimised data, deletion policy and a local alternative. Prompt injection in retrieved documents must never override approved controls; treat retrieved content as data. An AI component may not make access, grade, eligibility or sensitive learner decisions autonomously.

## 6. Deployment modes and resilience

Local-first baseline: a downloadable lesson pack, simple offline reader or accessible playback device, printed/manual fallback. Shared school/museum hub: local mirror with controlled updates, maintenance logs and optional connected services. Distributed repository: metadata index and content versioning with portable exports, not a mandatory central dependency. Use open interfaces and avoid committing to one hardware supplier or model provider prematurely. Maintain checksums, backups, restoration drills and rollback instructions. Security and privacy threat model precede pilot use.

## 7. Technology decision records

| ADR | Proposed choice | Alternatives | Evidence before acceptance |
|---|---|---|---|
| ADR-01 | Offline core | Cloud-only | Demonstrate full essential lesson without internet |
| ADR-02 | Intentional selection, passive ID candidate | BLE proximity, buttons, mechanical cue | Participant comparison, no false triggers, cost and repair data |
| ADR-03 | Versioned resource manifests | Direct tag-to-URL | Stale/missing/withdrawn resource tests |
| ADR-04 | Curated deterministic content | AI-first response | Baseline independent use; AI improves specific need without factual regressions |
| ADR-05 | Provenance and graph exports | Unstructured asset folder | Trace source, derivation, rights and review from every released object |
| ADR-06 | Portable fabrication profiles | One printer/slicer | Reproducibility on at least two appropriate fabrication paths, or documented restriction |
| ADR-07 | Minimal collection | Continuous telemetry | Privacy assessment, consented data protocol, accessible opt-out |

No ADR is accepted until reviewed by the owner and relevant co-design/scientific/technical participants.

## V5 architecture reconciliation

The recovered Python implementation predates the proposed platform. Its actual event bus and separate reader/audio/output workers inform the modern reader adapter, immutable event core, offline package resolver and audio/feedback services. The historical API file is a design sketch only; do not assume existing service endpoints. Modernisation must test deliberate selection, unknown/removal/reselection, audio controls and secure deployment. See [engineering reconciliation](legacy-2017-reconciliation.md) and [modernisation graph](../diagrams/legacy-modernisation.svg).
