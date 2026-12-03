# Competency questions — executable graph baseline

These are queries over explicit qualified edges in v0.3.0, not inferred operational facts. The companion validator checks data integrity, not scientific truth or efficacy.

| Question | Explicit answer from current graph | Qualification |
|---|---|---|
| Is astronomy the entire platform? | `TE contains TA` | Documented intent; TA is a programme. |
| Which astronomy experiences are modelled? | `TA contains` lunar surface, phases, planetary scale, gravity wells, orbit/alignment, spacecraft, cosmic microwave background, Matariki (8 experiences). | All eight are proposed, not claimed delivered. |
| What does a lunar experience address? | `L-MOON addresses LO-MOON, AN-ORIENT, AN-OFFLINE`; uses representation, object, package and reader; has an activity and assessment. | Proposed outcome and access needs; tests not executed with learners. |
| Where would lunar geometry come from? | `REP-MOON derivedFrom SRC-LUNAR`; `uses TRANS-MOON`; `hasRights RIGHTS-MOON`. | Candidate dataset and pending rights; no permission or geometry certified. |
| Can offline use be declared validated? | `TEST-OFFLINE assesses AN-OFFLINE`; test status `proposed`. | No; actual execution and user evaluation required. |
| Is HTX a partner? | `ORG-HTX consideredFor O-14`, status `candidate`. | No commitment or contact inferred. |
| What supports the Te Mahuki distinction? | `C-P02 about TE-MAHUKI`, `cites PUB-01`. | Historical owner report, not proof of incubator funding. |
| What supports public historical assertions? | Nine `Claim` nodes, qualified source relationships and review scope. | Claims are not unconditional triples. |
| Can the graph reveal restricted evidence? | Public projection has only public nodes/edges and public evidence sources. | Validator checks graph projection and private locator patterns; disclosure review still necessary. |

Implementation: filter JSON nodes by ID and edges by `(subject,predicate)`; include status and source_ids in every query result. In RDF, query `te:QualifiedRelation` within the named graph rather than unqualified direct predicates. Missing evidence must return unknown, never false by default. The restricted graph can be queried only in the authorised private environment.

## V5 engineering competency questions

1. Does the graph distinguish the 2016 BLE experiment and 2017 NFC prototype by time and source? Yes, `precedes` is qualified chronology, not direct inheritance.
2. Does NFC emit the tag-change event, and does MainThread subscribe? Static source evidence: yes.
3. Does the audio system channel have a producer? No integrated producer established; subscriptions must not imply emission.
4. Does the API sketch establish a functioning endpoint? No, claim C-P20 records sketch status.
5. Does `hasExperiment` assert a passing test? No; status is observed artefact.
6. Do proposed replacements imply current operation? No, `candidateReplacement` edges remain proposed.
