# Tactile Education ontology and knowledge graph v0.1

**Status:** proposed conceptual model plus executable draft schema and seed graph. It is not a claim of a deployed graph service, an accepted formal ontology, or comprehensive historical evidence. Namespace IRIs are provisional identifiers in `urn:te:`; choose a persistent governed namespace before publishing a stable ontology.

![Ontology domain model](../diagrams/ontology.svg)

Text equivalent: a platform contains programmes; programmes contain learning experiences; experiences address outcomes and use learning objects; objects reference representations derived from source datasets; fabrication profiles produce instances, interaction identifiers bind approved content variants, and evaluation records assess outcomes. Claims and evidence qualify historical assertions rather than silently flattening them into facts.

## 1. Ontological commitments

Separate **physical thing**, **digital representation**, **meaning**, **educational purpose**, **manufacturing recipe**, **runtime interaction**, **evidence** and **historical assertion**. Distinguish a physical instance from a class/design and from a digital model. Distinguish scientific measurements from a source document and from claims about it. Distinguish organisation, actor role, proposed relationship, commitment and observed fulfilment. Every historically contingent relationship must have time, status and provenance; no inference from contact to partnership, from a proposal to implementation, or from file availability to licensing.

## 2. Classes and their boundaries

| Family | Classes | Boundary |
|---|---|---|
| Strategy | Platform, Programme, Principle, Opportunity | Intent and opportunity are not deployed services |
| People and places | Actor, Organisation, Site, Role | Do not put sensitive personal data or learner identity in public graph |
| Education | LearningExperience, LearningOutcome, Activity, Assessment, AccessNeed, ContentVariant | Access need expresses a functional requirement, not diagnosis |
| Knowledge | ScientificSource, CulturalSource, Representation, Transformation, RightsRecord | Source vs derived representation vs interpretation |
| Fabrication | FabricationProfile, PhysicalObjectType, PhysicalInstance, Component, Prototype, FabricationRun | BOM/plan is not evidence of assembly; instance is separate from design |
| Interaction | Identifier, Reader, InteractionEvent, ContentPackage | Binding may be version-specific, device-independent where possible |
| Assurance | Review, Evaluation, Decision, Requirement, Test, EvidenceSource, Claim | Review/test scopes and outcomes are evidence, not generic endorsements |
| Relations | Relationship, Commitment, Event | Invitations, discussions, agreement, delivery, refusal and dispute must remain distinguishable |

The executable seed vocabulary is intentionally smaller than this conceptual catalogue; extend via versioned changes, not ad hoc labels. See `model/ontology.ttl`, `model/graph-schema.json`, `model/graph.json`, `model/graph.jsonld`, `model/competency-questions.md`, and `scripts/validate_graph.py`.

## 3. Relation semantics

| Predicate | Meaning |
|---|---|
| contains | Parent programme/experience/architecture composition |
| embodies | Principle guiding platform or programme |
| addresses | Learning experience targets an outcome or access need |
| uses | Experience uses a resource/representation/interaction component |
| derivedFrom | Representation derives from a documented source |
| specifies | Profile specifies a manufacture or runtime contract |
| binds | Identifier binds an object design to content through a versioned manifest |
| assesses | Evaluation/assessment targets a learning outcome |
| requires | Requirement/dependency that must be satisfied before release |
| enables | Proposed capability enabling a service or opportunity, not proof of causal effect |
| cites | Claim references a source with locator/scope |
| about | Claim is about a subject; does not assert a naked fact |
| contradicts | Two claims are materially incompatible or require reconciliation |
| supersedes | Newer version or decision replaces earlier scope explicitly |
| consideredFor | Opportunity or prospective collaboration, no agreement implied |

## 4. Evidence and status

Every assertion has a unique claim ID, statement, subject, predicate or topical relation, object where meaningful, source IDs, valid/event time, recorded time, status, confidence rationale, review scope, privacy class and unresolved questions. Distinguish statuses: public owner report; independently reported/observed; primary attachment describes proposal; recorded agreement with conditions; self-reported delivery; explicit refusal; disputed; unknown; proposed new design. Confidence is about support for the exact claim, not importance. A source can support one claim and contradict another. A later report is not automatically authoritative over earlier primary evidence.

![Qualified claim and evidence graph](../diagrams/evidence-graph.svg)

Text equivalent: a subject/object relationship is represented by a claim node containing status and time. It links to one or more sources, possible counterclaims and review decisions; a public projection excludes private claims and source locators.

## 5. Data interchange and competency questions

The JSON graph stores node and edge records, stable IDs, relationship status, citations and scope. JSON-LD maps these records into a graph with reified assertion edges. The Turtle vocabulary declares classes and properties; use a governed RDF/OWL profile after reviewing semantics. Use PROV-O, Dublin Core, SKOS, schema.org or educational metadata standards only after explicit compatibility mapping; no formal conformance is claimed. Version the model and migrations, preserve aliases, and validate dangling edges, visibility, allowed statuses, source IDs, uniqueness and domain/range rules. Use named graphs or equivalent restricted views for private evidence; do not assume graph filters alone constitute access control.

Competency questions: Which learning outcomes can an object support? Which source and transformations produced this representation? What rights permit local manufacture? Which proposed capability is distinct from historical implementation? Which evidence supports or challenges a claim? What changes invalidate a validation? Which opportunities share a technical dependency? Which objects can run offline? Which actor's contribution is evidenced versus proposed?

## 6. Extensibility and stewardship

Reserve versioned IDs, aliases and translations; maintain concept definitions and examples/non-examples. Record when relations are not transitive. A merge must retain original identifiers and provenance; a split must identify affected assertions and downstream resources. No automatic equivalence between colloquial project labels, a software package and an entire platform. Preserve historical variants such as Tactile Astronomy, Tactile Education, Tactile Sound and Digital Manufacturing-as-a-Service without treating them as identical. Add new ontology classes when real use cases require them and test competency questions against actual data.

## V4 evidence delta

The executable graph is v0.4.0; all V3 IDs and relationship tuples are preserved. The class/predicate/status vocabulary remains unchanged (40/25/18). Public view: 149 nodes and 233 qualified relations. New historical source claims qualify, rather than overwrite, earlier manifest and audio claims. A pinned repository artefact is a distinct Prototype entity. No implementation equivalence inferred.

## V5 engineering extension (0.5.0)

Keep all 40 classes and 18 statuses. Add six qualified predicates: `dependsOn` (Component → Component), `emits` and `subscribesTo` (Component → InteractionEvent), `hasExperiment` (Component/Prototype → Test), `informs` (Component/Prototype/Test → Capability/Requirement), `candidateReplacement` (Component → Component). `hasExperiment` is existence of a script, **not** an executed test. `informs` is design evidence, not satisfaction of a requirement. `candidateReplacement` is proposed and not an implementation. Preserve all V4 graph records and IDs; public projection is exact. Update schema, JSON-LD, TTL and CSV together. No raw inference of partner, functioning prototype or learning outcome. The historical event names describe code contracts, not logs of individual learner events.
