<!-- ky-reader:start -->
<p><a href="../../../en/README.md">Overview</a> &nbsp;·&nbsp; <a href="../../docs/comparison.md">한국어</a> &nbsp;·&nbsp; <a href="../../../en/README.md">English overview</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=13%EC%B0%A8%2Fen%2Fdocs%2Fcomparison.md">Open explorer ↗</a></p>
<p><a href="#user-content-reading-level-1">Level 1 · Beginner</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-2">Level 2 · Explorer</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-3">Level 3 · Practitioner</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-4">Level 4 · Advanced</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-5">Level 5 · Expert</a></p>
<!-- ky-reader:end -->

# Revision 12 Source and Revision 13 Gateway

[한국어 · 13차](../../docs/comparison.md)

**Design follow-up:** Shared typography, themes and layout now apply; existing observed-data charts and controls are retained. [Changes and validation limits](design-followup.md).

**Live environment and published source**

The revision 13 publication includes patches to the revision 12 source: error reporting and training subprocess exit handling in `runtime/service.py`, permission-error retries in `runtime/storage.py`, and the addition of `tests/test_recovery.py`. The research process and its source digests remained unchanged during the observed dashboard replacement. The running worker did not receive these recovery patches.

| Scope | Retained | Added |
| :--- | :--- | :--- |
| **Research** | Revision 12 worker, inputs and evaluation policy | No performance change |
| **UI** | Shared typography/theme layout and original observed-data chart | Operations strip |
| **Safety boundary** | Existing user pause/STOP intent | Instance-bound controls and isolated recovery utility |

[Overview](../README.md) · [Details](details.md) · [한국어](../../docs/comparison.md)

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner

| Item | Revision 12 source | Revision 13 addition |
| :---: | :--- | :--- |
| **Screen** | Assets, training, data and trades | Operations strip on the same screen |
| **Address** | Read-only 8765 server | Same-address gateway applied |
| **Control** | Existing service and STOP behavior | Whole-service pause, same-process resume and confirmed stop |

This is not a stronger-model revision. Collection, training and paper decisions all pause without selling holdings.

Restart after exit is unsupported.

[Same-level explanation](reading-levels.md#user-content-reading-level-1) · [Revision 12, Korean](../../../12차/docs/12차_설명.md#user-content-reading-level-1) · [한국어](../../docs/comparison.md#user-content-reading-level-1)

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer

| Flow | Revision 12 owns | Revision 13 connects |
| :--- | :--- | :--- |
| **Quotes, research, account** | Original worker executes them | Read state; retain worker |
| **Fonts, themes, chart** | Static assets and real-data Three.js | Read and inject overlay; no copied asset code |
| **Collection** | Initial 30,000-row goal, then accumulation | Separate goal contribution from actual total |
| **Training wait** | Requires new holdout | Show reason without a fabricated ETA |

The observed total is 30,705 rows, above the initial goal. This means neither a completed 50GB archive nor improved model performance.

[Same-level explanation](reading-levels.md#user-content-reading-level-2) · [Revision 12, Korean](../../../12차/docs/12차_설명.md#user-content-reading-level-2) · [한국어](../../docs/comparison.md#user-content-reading-level-2)

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner

| Operation | Revision 12 basis | Revision 13 contract |
| :---: | :--- | :--- |
| **Reads** | Saved state and existing UI | Operations API polling one second after completion, nonoverlapping |
| **Controls** | Service and training child | Verified instance only; failure/staleness locks controls |
| **Stop** | Service observes STOP | Whole-scope dialog and explicit confirmation; no auto-retry |
| **Recovery** | Existing models and weights | Separate staged utility; no existing-weight restore claim |

The live switch replaced only the read-only 8765 server.

Research process identity, creation time and all revision 12 runtime/server SHA digests remained unchanged, preserving research code, inputs and user stop intent.

[Same-level explanation](reading-levels.md#user-content-reading-level-3) · [Revision 12, Korean](../../../12차/docs/12차_설명.md#user-content-reading-level-3) · [한국어](../../docs/comparison.md#user-content-reading-level-3)

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced

| Design | Preserved boundary | New handling |
| :--- | :--- | :--- |
| **Asset delivery** | Revision 12 web remains canonical | Inject only additional CSS/JS into HTML response |
| **State** | Research revision remains 12 | Separate dashboard_revision=13 and operations state |
| **Instance** | Original directory, command and writer | Creation time, descendant and request checks; F1–F8 rechecks PASS |
| **Recovery** | No import change to revision 12 training | Completed-fit/stage fingerprints and digests |

User pause/stop is never automatically cleared; only same-process resume is offered. No in-flight boosting recovery, automatic restart or forced liquidation is added.

[Same-level explanation](reading-levels.md#user-content-reading-level-4) · [Revision 12, Korean](../../../12차/docs/12차_설명.md#user-content-reading-level-4) · [한국어](../../docs/comparison.md#user-content-reading-level-4)

<div id="reading-level-5"></div>

## LEVEL 5 - Expert

| Evidence | Relation to revision 12 research | Revision 13 conclusion |
| :--- | :--- | :--- |
| **Recorded Python 30/30 and Node 14/14 passes** | Not a new strategy-return measurement | Functional checks at that time; later changes need review |
| **Real dummy controls** | Separate process instead of research worker | Pause/resume/stop and persisted pause tested |
| **Real GPU probe** | Synthetic input, not market holdout evaluation | Save completed fit, exit, new-process restore: 0 new fits, 1 reuse, matching predictions |
| **Deployment and approval** | Original research retained | Gateway applied; F1–F8 rechecks passed within stated scope |

No new return/accuracy ranking between revisions is made. Existing weights are not retroactively covered by the checkpoint contract.

[Same-level explanation](reading-levels.md#user-content-reading-level-5) · [Revision 12, Korean](../../../12차/docs/12차_설명.md#user-content-reading-level-5) · [한국어](../../docs/comparison.md#user-content-reading-level-5)

## Added, Modified and Removed

| Kind | Material | Scope |
| :--- | :--- | :--- |
| **Added** | `controls.py`, `gateway.py`, `checkpoints.py` | Control, delivery and isolated completed-fit reuse |
| **Added** | `switch_dashboard.py`, `web/operations.js`, `web/operations.css` | Restricted server-switch design and UI overlay |
| **Added** | `tests/`, `web/operations.test.cjs` | Unit, dummy-process and separate GPU-probe checks |
| **Added** | Revision 13 Korean/English README and three docs each | State, comparison and five full reading levels |
| **Original modification** | None required by the overlay design | Read revision 12 assets rather than copying their code |
| **Original removal** | None | Preserve research, inputs, models, account and STOP |

This is a component/behavior comparison, not an immutable byte-by-byte source diff or release manifest.

No new paper or PDF is introduced. Public documentation excludes raw data, weights, private paths and actual PIDs.

The documentation edit does not execute the switch, controls, commits or publication.

## Initial Review and Final Checks

Initial findings F1–F8 all passed independent rechecks after fixes. The additional F3 case now preserves unknown paused time as `None` and was rechecked. These results cover the reviewed cases, not a guarantee of complete correctness or 100% safety.

## Verified Live Scope

At 07:37 KST on December 3, 2026, actual IAB tab 1 verified control state `running`, `errors=[]`, paper cycles 950 → 955 and 30,705 accumulated rows. Research PID and creation time, plus all revision 12 runtime/server SHA digests, were unchanged across replacement. Actual dark/light PC screenshots were inspected. The stop dialog was opened and cancelled; no live pause/stop was sent. Actual actuation was tested only on a separate counter fixture. Responsive CSS structure was checked, but new narrow-viewport browser rendering was not verified.

Final Python 30/30 and Node 14/14 passed. Node 13/13 remains the earlier passing record.

A RED → GREEN display check was added for small positive observed rates not rounding to zero and one-decimal percentages.

Reloading actual 8765 served the updated JS without a backend restart.
