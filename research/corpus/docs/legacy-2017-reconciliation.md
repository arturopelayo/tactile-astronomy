# V5 — original 2017 engineering reconciliation

**Evidence baseline:** [72647a0b08c9](https://github.com/arturopelayo/tactile-astronomy/tree/72647a0b08c98e30542dc9cffdd8eff2322d3d2e), read 2 December 2026. Original `master` is not modified. This document describes static source and historical commit metadata, not a tested prototype or a current supported product.

## Scope and correction

Repository metadata formerly suggested size zero. The authenticated recursive tree proves 51 blobs (35 UTF-8 text files, six tracked Python bytecode files and ten audio files); the text files were retrieved, with targeted inspection of the generated binding and experimental scripts. The 19 linear commit records and changed-file inventories were retrieved. Full semantic diff-by-diff review of every historical version is still open. The separate [2016 BLE experiment](https://github.com/ii/iitactilesound/tree/031305afb2b047b57df365165a5d587535fd3b8d) remains a nonworking experiment in the final visible commit. Do not infer a direct fork or direct implementation ancestry. The current repo's `README.md` describes touch and sound learning. The 2017 source is evidence of engineering work, not evidence of educational efficacy, complete numbered generations, Alexa integration, or an as-built PCB.

## Runtime topology

![Source-grounded runtime](../diagrams/legacy-runtime.svg)

`start.sh` loads I2C and sound modules, refreshes library configuration and invokes `src/tactile.py`. The latter constructs EventHub, IOThread, MainThread, NFCThread and AudioThread; starts threads and enters a blocking evdev loop. Four threads are workers, not independent agents. `app.py` is only a Hello World script. EventHub uses per-subscriber queues keyed by namespace, attaches wall-clock time and dispatches to mailbox subscribers. Runtime uses Python 2 syntax and imports.

| Component | Actual observed behaviour | Evidence |
|---|---|---|
| NFC | Native libnfc wrapper, ISO14443A select/poll, convert UID bytes to hex, PN532 I2C configuration | [reader](https://github.com/arturopelayo/tactile-astronomy/blob/72647a0b08c98e30542dc9cffdd8eff2322d3d2e/src/lib/nfc/nfcreader.py), [thread](https://github.com/arturopelayo/tactile-astronomy/blob/72647a0b08c98e30542dc9cffdd8eff2322d3d2e/src/lib/nfc/nfcthread.py), [config](https://github.com/arturopelayo/tactile-astronomy/blob/72647a0b08c98e30542dc9cffdd8eff2322d3d2e/configs/libnfc_pn532_i2c.conf) |
| Main coordinator | Changed UID → local lookup → narration play if known; beep always; keyboard triggers pause, stop, audio and vibration | [main](https://github.com/arturopelayo/tactile-astronomy/blob/72647a0b08c98e30542dc9cffdd8eff2322d3d2e/src/tactile.py) |
| Event hub | Queue-based subscribe/emit and timestamps | [event hub](https://github.com/arturopelayo/tactile-astronomy/blob/72647a0b08c98e30542dc9cffdd8eff2322d3d2e/src/lib/eventhub.py) |
| Audio | Two voices (narration/system), play, pause toggle and stop; SoundFile reads; frame padding/mean mixing; ALSA stereo 44.1 kHz S16_LE | [audio thread](https://github.com/arturopelayo/tactile-astronomy/blob/72647a0b08c98e30542dc9cffdd8eff2322d3d2e/src/lib/audio/audiothread.py), [mixer](https://github.com/arturopelayo/tactile-astronomy/blob/72647a0b08c98e30542dc9cffdd8eff2322d3d2e/src/lib/audio/audiomixer.py), [file](https://github.com/arturopelayo/tactile-astronomy/blob/72647a0b08c98e30542dc9cffdd8eff2322d3d2e/src/lib/audio/audiofile.py) |
| Outputs | Timed GPIO outputs, expiry-based handling, MRAA; beep/vibration | [IO](https://github.com/arturopelayo/tactile-astronomy/blob/72647a0b08c98e30542dc9cffdd8eff2322d3d2e/src/lib/io/iothread.py), [driver](https://github.com/arturopelayo/tactile-astronomy/blob/72647a0b08c98e30542dc9cffdd8eff2322d3d2e/src/lib/io/outputs.py) |
| Resource lookup | Two hardcoded tag IDs map to local test audio; no database, registry, API client or lesson engine established | [main](https://github.com/arturopelayo/tactile-astronomy/blob/72647a0b08c98e30542dc9cffdd8eff2322d3d2e/src/tactile.py) |
| API design | Informal GET /ntag/<id>/ object metadata, A–D menus, narration prompts and add/link flow; not valid JSON or server implementation | [sketch](https://github.com/arturopelayo/tactile-astronomy/blob/72647a0b08c98e30542dc9cffdd8eff2322d3d2e/api/add.json) |
| Deployment | Resin templated Python 2.7 container, MRAA, libnfc, ALSA/BlueZ, unpinned packages; unsafe to deploy as-is | [template](https://github.com/arturopelayo/tactile-astronomy/blob/72647a0b08c98e30542dc9cffdd8eff2322d3d2e/Dockerfile.template), [startup](https://github.com/arturopelayo/tactile-astronomy/blob/72647a0b08c98e30542dc9cffdd8eff2322d3d2e/start.sh) |

## Event contracts

| Namespace | Producer | Subscriber | Payload / semantics |
|---|---|---|---|
| nfc.tagchange | NFCThread | MainThread | uid; emitted on a changed UID |
| audio.narration.play | MainThread and keyboard | AudioThread | path optionally replaces voice file |
| audio.narration.pause / stop | keyboard | AudioThread | pause toggles; stop rewinds |
| audio.system.play / pause / stop | No integrated emitter located | AudioThread | handlers registered, not established as triggered |
| io.beep | MainThread and keyboard | OutputIO | duration; timed on/off |
| io.vibration | keyboard | OutputIO | duration; timed on/off |

Every emitted event receives timestamp/namespace from EventHub. No explicit removal event, unknown-ID explanation, language selection, volume control, safety interlock, resource versioning, or queue backpressure is established. No persistence of learner information is claimed. Actual unit and hardware behaviour is unverified.

## Hardware and peripheral boundary

![Historical hardware dependency map](../diagrams/legacy-hardware.svg)

PN532 I2C and Linux device interfaces are configuration/code evidence. MRAA logical GPIO 12 and 16 are used for beep/vibration; **they are not a verified physical pinout or electrical specification**. July periphery scripts explore seven button inputs, two RGB LED groups, ADC over I2C and PWM. They are not imported into the integrated runtime. The ADC peripheral type, board revision, voltage/current limits, actuator circuit, power supply and enclosure must be recovered or independently engineered before power-on. No PCB CAD, Gerber, enclosure geometry or reader BOM is present in this tree. Ultrascope spreadsheets belong to the telescope, not this reader.

## Prototype chronology

![Commit chronology](../diagrams/legacy-chronology.svg)

- January 5–28: initial shell/container, audio and NFC dependencies/configuration.
- January 29: NFC, I/O, keyboard handlers and EventHub; January 31: audio output implementation.
- February 3, [first prototype commit](https://github.com/arturopelayo/tactile-astronomy/commit/546e2e055cd7ae1a87f0bcf333ef6c5a1631b5a6): source snapshot has beep on tag change and keyboard-controlled audio; no hardcoded tag-to-audio mapping in that snapshot.
- March 13, [before switch to periphery](https://github.com/arturopelayo/tactile-astronomy/commit/fa7d5a02e81cb5910e6ddd453f92892fd212ce97): changed-file inventory shows extensive source and manual experiment changes; final visible code has UID-to-file lookup. The earlier `audiostream.py` file at February snapshot is an unfinished sketch, not runtime.
- July 23: API sketch, four named astronomy audio examples and peripheral test code. August 1: README update.

Commit message “first prototype” does not uniquely map to team-reported prototype generations or the PCB. Recover as-built photos/board, logs, Alexa skill and actual educational content. See [commit inventory](../model/legacy-commit-inventory.csv).

## Technical debt and assurance boundary

| Finding | Risk / proposed acceptance |
|---|---|
| `NFC.read()` can return None; thread dereferences `.uid` | Static defect candidate; fake device sequence with removal, repeat and replacement; no error loop or missed reselect |
| Reader open occurs before loop exception handling; worker daemon threads lack coordinated shutdown | Supervised start/stop, bounded retries and explicit unavailable state |
| Same UID suppresses repeated events; removal not represented | Intentional reselection with tag absent/present contract; verify no accidental repeated audio |
| Namespace bus uses wall time and shared message dictionary, unbounded queues | Immutable typed events, monotonic timers, bounded queues and cancellation; deterministic tests |
| GPIO expiry polling at 100 ms and beep duration 100 ms | Bench verify pulse delivery; expiry and stop bounded; electrical safety review |
| Audio assumes fixed stereo/rate; decoder returns source frame layout; mixer int16 accumulation | Validate mono/stereo, 22/44/48 kHz, clipping/overflow, EOF, overlapping voices; normalise sample format |
| Playback errors not handled at worker boundary | Explicit unavailable narration, interruption/stop, offline fallback; no silent worker death |
| Python 2, unpinned dependencies and old deployment template | New isolated, supported Python runtime; pinned dependency lock and SBOM; no execution of legacy deployment |
| MRAA version variable mismatch in Dockerfile; insecure root SSH configuration | No credential reuse; remove defaults in future replacement; modern least privilege and build reproducibility |
| Tracked `.pyc` and historical commercial music fixtures | Do not redistribute or use as new test content; rights review and synthetic test audio; history preserved |
| Incomplete PWM example syntax / missing time import; manual NFC example imports `nfc` | Treat as exploratory source; replace with hardware-mocked, deterministic tests |
| API sketch is not valid JSON; no authoritative content schema or rights | Versioned, tested manifest with resource IDs, hashes, language, attribution, scientific source, unknown/stale state |

These are static review findings and candidate failure modes; no legacy source was executed, installed, or modified, and no electrical or learner tests have been performed. Do not expose the obsolete deployment to a network. Review source and asset licensing separately; absence of a root licence file in the pinned tree is not a permission grant. Preserve history rather than deleting media or rewriting commits.

## Mapping forward

![Proposed modernisation](../diagrams/legacy-modernisation.svg)

Preserve event-driven separation and nonvisual controls. Compare modern hardware adapters; use an offline package resolver and typed events, not hardcoded IDs. A valid content package must bind an object type to versioned scientific representations, rights, language, activities and assessment. Narration and optional AI remain separate. Define deliberate object selection, manual alternative, accessible status and no-network operation. A simulated reader and synthetic audio can verify contracts before electronics. The proposed lunar learning experience is a hypothesis, not an approved final product. See [traceability and test gates](legacy-requirements-and-gaps.md).
