# Diagram catalogue

All views are reconstructed or proposed, not original historical drawings. Editable Graphviz DOT source and SVG renderings live in `diagrams/`; Markdown descriptions provide an equivalent nonvisual reading path. Mermaid sequences remain in the architecture documents. Review rendered layouts and accessible equivalents with actual screen-reader users; successful Graphviz rendering does not demonstrate accessibility compliance.

| Diagram | Purpose | Nonvisual equivalent |
|---|---|---|
| [Platform architecture](../diagrams/platform-architecture.svg) | Layers from purpose to delivery, governance and feedback | [Platform systems](platform-systems.md) |
| [Service blueprint](../diagrams/service-blueprint.svg) | Frontstage/backstage journey and handoffs | [Service blueprint](service-blueprint.md) |
| [Resource lifecycle](../diagrams/resource-lifecycle.svg) | Source, transformation, rights, QA and release | [Scientific pipeline](scientific-resource-pipeline.md) |
| [Learning cycle](../diagrams/learning-cycle.svg) | Outcome/activity/evidence relationship | [Learning framework](learning-framework.md) |
| [Ontology](../diagrams/ontology.svg) | Semantic entities and relationships | [Ontology](ontology.md) |
| [Evidence graph](../diagrams/evidence-graph.svg) | Qualified historical claims and counterclaims | [Ontology](ontology.md) |
| [Prototype lineage](../diagrams/prototype-lineage.svg) | Public reported milestones vs proposed development | [Historical positioning](history.md), [technical archaeology](technical-archaeology.md) |
| [Interaction](../diagrams/interaction.svg) | Object ID, offline resolution, fallback and optional AI | [Platform systems](platform-systems.md) |
| [Opportunity map](../diagrams/opportunities.svg) | Candidate applications across scope and domains | [Opportunity register](opportunity-register.md) |
| [Release gates](../diagrams/release-gates.svg) | Quality, rights, scientific and access checks | [Governance](governance-and-assurance.md) |
| [Roadmap](../diagrams/roadmap.svg) | Dependency and sequencing | [Detailed roadmap](roadmap-detailed.md) |
| [Delivery ecosystem](../diagrams/delivery-ecosystem.svg) | Local manufacture, kit fulfilment and feedback | [Service blueprint](service-blueprint.md) |
| [Agent workflow](../diagrams/agent-workflow.svg) | Six proposed workstream responsibilities | [Governance](governance-and-assurance.md) |

Do not expose private graph renderings, source locators or private relationship maps in the public repository. The graph files and textual equivalents should remain the source of truth for machine-assisted analysis, not image pixels.

## V4 addition

[Repository recovery boundary](../diagrams/repository-recovery.svg) — text equivalent and verified static findings in [technical archaeology](technical-archaeology.md). The historical code, unresolved later assets and proposed replacement are separate.

## V5 engineering views (static evidence and proposed development)

| Diagram | Text equivalent / reading guide |
|---|---|
| [Runtime](../diagrams/legacy-runtime.svg) | Startup launches the worker threads; NFC change reaches MainThread via EventHub; lookup leads to audio and beep. API sketch has no runtime edge. |
| [Hardware](../diagrams/legacy-hardware.svg) | Linux device interfaces feed NFC, audio and GPIO; periphery scripts remain separate; PCB, BOM and CAD unresolved. |
| [Chronology](../diagrams/legacy-chronology.svg) | 2016 BLE experiment precedes January–August 2017 commits; mapping to later reported hardware generations remains open. |
| [Capabilities](../diagrams/legacy-capabilities.svg) | Observed code and manual experiment files do not certify operation; tests, bench and learning evaluation are separate gates. |
| [Requirements](../diagrams/legacy-traceability.svg) | Access, science and offline needs map to historical artefacts and proposed acceptance tests before a pilot. |
| [Modernisation](../diagrams/legacy-modernisation.svg) | Each historical component maps to a candidate replacement and future tests, not a chosen implementation. |
