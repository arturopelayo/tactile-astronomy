# Research and development roadmap

All workstreams are proposed, not completed implementations.

| Workstream | Deliverable | Acceptance |
|---|---|---|
| WS01 Historical recovery | Chronology, proposals, prototype inventory, evidence ledger | Complete in-scope corpus; duplicates and omissions reconciled |
| WS02 Instructional design and accessibility | Co-design protocol, learning objectives, task analysis | Review by blind/low-vision learners and educators |
| WS03 Scientific content | Curated astronomy datasets and representations | Domain expert review, attribution, transformations, scale and uncertainty |
| WS04 Tangible hardware | Reader, IDs, enclosure, BOM | Repeatable offline identification, safety, repairability |
| WS05 Knowledge and software | Schema, packages, local playback, optional grounded AI | Provenance validation, multilingual content, offline fallback, negative tests |
| WS06 Distribution and collaboration | Manufacturing profiles, deployment model, HTX brief | Independent fabrication, documented costs, owner-approved outreach |

```mermaid
flowchart LR
 A[Recover evidence] --> B[Co-design and learning requirements]
 B --> C[Select demonstrator]
 C --> D[Scientific tactile representation]
 C --> E[Hardware and content registry]
 D --> F[Integrated offline prototype]
 E --> F
 F --> G[Independent accessibility and learning evaluation]
 G --> H[Repair and retest]
 H --> I[Reproducibility and rights]
 I --> J[Owner review and collaboration]
```

Provisional first demonstrator: whole-Moon orientation object, crater-region detail and explicitly scaled comparison. Validate scientific provenance, tactile discriminability, orientation cues, language, audio prompts, recognition and durability. More detail is not necessarily better.

Evaluate independent task completion, navigation errors, accurate concept explanation, retention where appropriate, learner preference, teacher preparation time, manufacturing repeatability, cost per kit and documentation accessibility. Compare existing accessible resources; compensate co-designers; record negative findings. Establish consent and ethical review where required.

Maintain reviewable branches, decision log, evidence register, rights register, test manifest and append-only progress log. No outreach or publication beyond owner approval. No private data in public Git history.
