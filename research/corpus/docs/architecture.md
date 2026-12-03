# Service and technical architecture

Reconstructed architecture and proposed component contracts, not an original historical diagram or implemented specification.

## Service architecture
```mermaid
flowchart TD
 A[Human potential and universal design] --> B[Tactile Education]
 B --> C[Scientific and cultural knowledge]
 C --> D[Capture and source provenance]
 D --> E[Curate and pedagogically transform]
 E --> F[Open digital resource repository]
 F --> G[Distributed digital manufacturing]
 F --> H[Accessible narration and learning guidance]
 G --> I[Physical objects and tangible interfaces]
 H --> I
 I --> J[Tactile Astronomy flagship]
 J --> K[Schools museums libraries homes]
 K --> L[Participatory evaluation]
 L --> E
```

## Interaction sequence
```mermaid
sequenceDiagram
 actor Learner
 participant Object as Tactile object
 participant Reader as Local reader
 participant Registry as Verified resource registry
 participant Guide as Accessible learning guide
 Learner->>Object: Explore shape and texture
 Object->>Reader: Present identifier
 Reader->>Registry: Resolve identifier and version
 Registry-->>Reader: Verified content manifest
 Reader->>Guide: Select language and access mode
 Guide-->>Learner: Audio and interaction prompts
 Learner->>Guide: Ask question or choose activity
 Guide-->>Learner: Grounded answer or explicit uncertainty
```
Essential identification, narration and activities must work offline through versioned integrity-checked content packages. AI is optional and must not invent scientific claims or override curated content.

## Knowledge architecture
```mermaid
erDiagram
 SOURCE_DATASET ||--o{ REPRESENTATION : informs
 REPRESENTATION ||--o{ FABRICATION_PROFILE : supports
 REPRESENTATION ||--o{ LEARNING_OBJECT : contextualises
 LEARNING_OBJECT ||--o{ CONTENT_VARIANT : has
 LEARNING_OBJECT }o--o{ LEARNING_OUTCOME : addresses
 LEARNING_OBJECT ||--o{ INTERACTION_EVENT : supports
 LEARNING_OUTCOME ||--o{ EVALUATION_RESULT : assessed_by
 SOURCE_DATASET ||--o{ RIGHTS_RECORD : governed_by
```
Every resource needs stable IDs, version, source URI, attribution, rights, scale and coordinate systems where appropriate, transformation history, uncertainty, accessibility constraints, manufacturing profile, language and learning objectives. Explicitly label vertical exaggeration, nonliteral renderings and artist interpretations.

| Decision | Options | Evaluation |
|---|---|---|
| Identification | NFC/RFID, BLE, passive physical key | Recognition, discoverability, cost |
| Compute | Microcontroller, SBC, phone | Offline operation, power, maintenance |
| Audio | Local recording, TTS, optional grounded AI | Intelligibility, privacy, graceful failure |
| Fabrication | FDM, resin, CNC | Durability, safety, tactile legibility, repeatability |
| Distribution | Versioned package, API, mirror | Provenance, low bandwidth, rights |
| Interaction | Object detection, tactile controls, speech | Independent use with target participants |

No cameras, microphones, learner identifiers or telemetry by default; obtain consent for research. No licensing claim until rights are resolved. No educational effectiveness claim before evaluation.
