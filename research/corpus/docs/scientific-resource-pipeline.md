# Scientific and cultural resource pipeline

**Status:** proposed technical specification. The historical project referred to NASA/ESA assets, volumetric capture, museum cataloguing and downloadable models. Modern formats and verification processes below are recommendations, not installed infrastructure.

![Resource lifecycle from source through validation and reuse](../diagrams/resource-lifecycle.svg)

Text equivalent: acquire a source and record rights; preserve an immutable original; classify the representation; transform for teaching/tactile use; create manufacturing profiles and accessible content; review scientific, cultural, accessibility and fabrication quality; issue a versioned package; collect feedback and update or withdraw it.

## 1. Source families

1. Scientific measurements: planetary elevation, meshes, imaging, instrument data, catalogues or derived datasets.
2. Engineering models: spacecraft, telescopes, rovers, mechanisms and parts; check source and functional simplification.
3. Museum/GLAM collections: digitised artefacts, scans and metadata. Respect collection access, cultural restrictions and separate rights in the object, scan and description.
4. Educator-authored didactic models: intentionally simplified or exaggerated analogues, supported by learning intent and review.
5. Artist renderings and multisensory interpretations: identify as interpretation; never present as direct measurement.
6. Indigenous and community knowledge: governed with appropriate custodians; local authority and permission take priority over a generic open-release preference.

## 2. Capture and transformation contract

Record source identifier/URI, custodian, acquisition date, dataset release/version, coordinate reference frame, units, spatial coverage, measurement uncertainty, attribution and rights. Preserve source bits and digest where permitted; do not mirror restricted content. For a transformed representation, record tool/version, parameters, mesh simplification, scaling, vertical exaggeration, orientation, interpolation, any invented texture, and known limitations. Maintain a derivation chain so users can reproduce or audit the representation.

Candidate formats: original format for preservation; glTF/GLB or appropriate exchange format for interactive assets; STEP for editable mechanical CAD where available; 3MF or STL with explicit units and manufacturing manifest where suitable. STL alone lacks rich metadata and may not carry units, rights, material or semantics. Do not confuse DICOM-inspired metadata principles with use of medical DICOM as the actual astronomy file format. Evaluate each format against tooling, interoperability, accessibility and licence.

## 3. Tactile transformation

Start from intended concept, not highest mesh resolution. Establish orientation and reference frame, identify meaningful features, decide which must be distinguishable, separate or enlarge regions as needed, and record why changes were made. Use a legend that can be accessed without vision. Check contrast for low-vision users when appropriate. Verify tactile thresholds with participants rather than relying on universal numeric assumptions. Compare with simpler tactile diagrams or audio. Avoid features that create sharp edges, fragility or confusion. Do not silently discard scientific uncertainty.

## 4. Fabrication profiles

A profile specifies process, printer/tool class, units, material, orientation, slicing or toolpath settings, minimum feature assumptions, assembly steps, postprocessing, QA checks, expected dimensions/tolerance, safe handling, inspection, cleaning and end-of-life or replacement. For each profile, record actual fabrication run and test result separately from planned design. Offer accessible text instructions and diagrams with descriptions. Do not assert a file is printable merely because it opens in a mesh viewer.

## 5. Content and release

Content variants include accessible text, narration/transcript, Braille-ready source where appropriate, image descriptions, activity prompts, teacher guide, assessment and localisation metadata. Each statement should resolve to an approved source or documented interpretation. Packaging must keep the content version bound to the object and representation version. Include language fallback, offline resources, manifest digest, rights notices and known limitations.

Release state: draft → scientific/cultural review → access review → fabrication verification → educational pilot → approved release → superseded/withdrawn. Each gate has a responsible reviewer, date, scope and evidence; revisions can invalidate prior checks. Withdrawal includes a reason, replacement if available, and learner-facing safe behaviour. Avoid deleting provenance.
