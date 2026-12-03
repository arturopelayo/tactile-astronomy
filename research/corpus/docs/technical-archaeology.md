# Technical archaeology and reproducibility

Checkpoint: 2 December 2026. Public-source evidence and proposed validation; not a declaration that historical software is operational.

## Recovered public software evidence

The historical [ii/iitactilesound](https://github.com/ii/iitactilesound) repository remains discoverable. GitHub metadata identifies a small public repository on `master`. Its [package.json](https://github.com/ii/iitactilesound/blob/master/package.json) was retrieved, blob `7401572f5b4719c3048c3ca525b803b6d21007df`.

| Manifest field | Observed value | Interpretation |
|---|---|---|
| Package | `tactile-sound-node` version `1.0.0` | Historical Node.js prototype |
| Description | Simple Tactile Sound server on resin.io | Embedded deployment intent |
| Main / start | `server.js` / `node server.js` | Declared execution path, not verified working |
| Dependency | `bleacon` `^0.4.0` | BLE beacon interaction dependency |
| Test | Echoes no test specified and exits 1 | No automated test suite established by this manifest |
| Licence | `ISC` in package metadata | Historical package declaration; does not establish rights for all project assets |

`README.md`, `LICENSE` and `server.js` returned 404 on the default ref when requested via the authenticated connector. This is not proof that those files never existed. The V4 tree/branch/commit inspection below resolves the visible source inventory. Recover alternate implementation artefacts with the original team. No code was run or modified. Do not run obsolete dependencies on a production machine.

## Architecture recovery vs contemporary proposal

```mermaid
flowchart LR
    A[Historical object and BLE beacon] --> B[Historical embedded reader]
    B --> C[Node.js package manifest]
    C -. unresolved entry point .-> D[Historical audio playback]
    A --> E[Proposed replaceable identification adapter]
    E --> F[Versioned local object registry]
    F --> G[Accessible audio and lesson activity]
    G --> H[Optional grounded AI]
```

The upper path represents a partially recovered historical concept. The lower path is a proposed replacement architecture, not recovered source code.

## Recovery and engineering acceptance gates

1. Obtain a read-only, commit-pinned snapshot of the historical repository and inventory every file, reference and contributor. Check repository history before concluding an asset is absent.
2. Recover PCB, electronics, enclosure and bills of materials from owner-authorised archives; do not invent missing schematics or inferred prototype capabilities.
3. Document hardware variants, exact identifiers, audio triggers, operating system and software dependencies; distinguish intended features from demonstrations.
4. Reproduce the smallest original interaction in an isolated environment, with network disabled unless required. Record the setup, logs, failures and reproducible build steps; audit dependency security before reuse.
5. Compare BLE, passive NFC/RFID and tactile physical identifiers against the same accessibility and offline acceptance tests. Avoid assuming an upgrade must use a larger compute platform.
6. Test unknown identifier, duplicate identifier, absent network, unavailable narration, corrupted package, language selection, power interruption, multiple objects and erroneous AI answers. Keep manual tactile/audio alternatives available.
7. Validate independent use with blind and low-vision co-designers before claiming usability or educational benefit. Document rights and attribution before redistributing source, models or media.

## Open research assets

- [NASA 3D resources](https://nasa3d.arc.nasa.gov/)
- [Printable cosmological models research, DOI 10.1088/0143-0807/38/1/015601](https://doi.org/10.1088/0143-0807/38/1/015601)
- [Zenodo record 60215](https://zenodo.org/record/60215) and [247391](https://zenodo.org/record/247391)
- [Microsoft Research Project Zanzibar](https://www.microsoft.com/en-us/research/publication/project-zanzibar-portable-flexible-tangible-interaction-platform/)

These are candidate historical research references. Verify current availability, content, scientific provenance and licence individually; none is asserted to be a project-owned asset.

## V4 — pinned source archaeology

Inspected `master` at `031305afb2b047b57df365165a5d587535fd3b8d` on 2 December 2026. The API reported one branch, five commits (20 August–2 September 2016), and a complete five-file tree. The final visible commit message describes the BLE code as not working.

| File | Observed content / limit |
|---|---|
| `Readme.org` | Setup notes for Raspberry Pi/resin.io; different Git remote name is a lead, not proof of another repo. |
| `Dockerfile.template` | Old templated base, npm installation, `npm start`; standalone `sudo apt-get` line is not a valid Dockerfile instruction. ALSA installation commented out. |
| `bleacon.js` | Advertising, scanning and discovery logging; no mapping of objects to content, audio playback, or learner interface. |
| `package.json` | `node server.js` start points at a file absent in the pinned tree; no test implementation, dependency lock or separate licence file. |
| `.gitignore` | Ignores local IDE and dependency directory. |

**Conclusion:** the visible code is a BLE experiment, not a reproducible complete tactile-learning service. Static examination only: no execution, installs or hardware test. Later prototypes are distinct and require separate source evidence.

[Source inventory and recovery boundary](../diagrams/repository-recovery.svg). The diagram shows the known repository and the unresolved gap to other historical hardware and firmware.

Recovery contract: ask for original repository clones, PCB schematic and board revision, firmware, enclosure geometry, power and audio path, device logs, test recordings and content packages. Hash exact source exports, retain provenance, distinguish design files from as-built artefacts, and verify contributor rights before public distribution. Do not access obsolete service remotes or install obsolete software merely to reproduce the demo.

## V5 — separate 2017 source recovery

Access to the original [2017 source](https://github.com/arturopelayo/tactile-astronomy/tree/72647a0b08c98e30542dc9cffdd8eff2322d3d2e) was restored. The previous unresolved gap is partly closed: a pinned tree and 19 commits now establish substantial event-driven Python NFC/audio source. The 2016 BLE experiment remains separately documented; do not overwrite its negative evidence. See [full source-grounded engineering reconciliation](legacy-2017-reconciliation.md) and [requirements/gaps](legacy-requirements-and-gaps.md). No hardware, firmware generation mapping, integrated Alexa or educational results are certified.
