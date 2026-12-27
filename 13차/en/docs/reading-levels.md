<!-- ky-reader:start -->
<p><a href="../../../en/README.md">Overview</a> &nbsp;·&nbsp; <a href="../../docs/reading-levels.md">한국어</a> &nbsp;·&nbsp; <a href="../../../en/README.md">English overview</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=13%EC%B0%A8%2Fen%2Fdocs%2Freading-levels.md">Open explorer ↗</a></p>
<p><a href="#user-content-reading-level-1">Level 1 · Beginner</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-2">Level 2 · Explorer</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-3">Level 3 · Practitioner</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-4">Level 4 · Advanced</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-5">Level 5 · Expert</a></p>
<!-- ky-reader:end -->

# Revision 13 Reading Levels

[한국어 · 13차](../../docs/reading-levels.md)

**Design follow-up:** Shared typography, themes and layout now apply; existing observed-data charts and controls are retained. [Changes and validation limits](design-followup.md).

**Live environment and published source**

The revision 13 publication includes patches to the revision 12 source: error reporting and training subprocess exit handling in `runtime/service.py`, permission-error retries in `runtime/storage.py`, and the addition of `tests/test_recovery.py`. The research process and its source digests remained unchanged during the observed dashboard replacement. The running worker did not receive these recovery patches.

| Level | Focus |
| :---: | :--- |
| **[LEVEL 1 - Beginner](#user-content-reading-level-1)** | Understand the screen |
| **[LEVEL 2 - Explorer](#user-content-reading-level-2)** | Follow the flows |
| **[LEVEL 3 - Practitioner](#user-content-reading-level-3)** | Operate and check |
| **[LEVEL 4 - Advanced](#user-content-reading-level-4)** | Inspect the architecture |
| **[LEVEL 5 - Expert](#user-content-reading-level-5)** | Audit evidence |

Each level explains the same operations change from a different starting point.

At 07:37 KST on December 3, 2026, actual IAB tab 1 verified control state `running`, `errors=[]`, paper cycles 950 → 955 and 30,705 accumulated rows. Research PID and creation time, plus all revision 12 runtime/server SHA digests, were unchanged across replacement. Actual dark/light PC screenshots were inspected. The stop dialog was opened and cancelled; no live pause/stop was sent. Actual actuation was tested only on a separate counter fixture. Responsive CSS structure was checked, but new narrow-viewport browser rendering was not verified.

Final Python 30/30 and Node 14/14 passed. Node 13/13 remains the earlier passing record.

A RED → GREEN display check was added for small positive observed rates not rounding to zero and one-decimal percentages.

Reloading actual 8765 served the updated JS without a backend restart.

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner

[Previous: revision 12](../../../en/12%EC%B0%A8/docs/details.md#user-content-reading-level-1) · [Same level in Korean](../../../13%EC%B0%A8/docs/reading-levels.md#user-content-reading-level-1)

| Item | What the display tells you | Caution |
| :--- | :--- | :--- |
| **Assets and prices** | Existing BTC, SOL, ETH, XRP and DOGE paper-account screen | Not a real-order screen |
| **Collection** | Initial 30,000-row preparation goal and growing total | Observed total 30,705; not a 50GB archive |
| **Training** | Completed candidates and waiting for new evaluation data | 0 / 4 is neither a fault nor 0% accuracy |
| **Time** | Estimated duration and KST end time only with evidence | Waiting has no fixed ETA or performance guarantee |
| **Pause** | Collection, training and paper decisions all pause | No forced sale of holdings |
| **Resume and stop** | Continue the same task or request its exit | No fresh start after exit |

Revision 13 adds operations information to revision 12. A gateway is the small server connecting the display and saved state, designed to retain address 8765.

It reads the Three.js chart drawn from real observations; the design follow-up refines typography and light/dark layout.

The gateway is now applied at the same 8765 address, replacing only the old read-only server.

The screen reads again one second after the previous read finishes. Failed or old state locks buttons and makes timing unknown.

The stop dialog explains that collection and account decisions also stop. Prices can change while paused, but simulated risk decisions do not continue.

User pause and stop are never cleared automatically.

A checkpoint saves completed learning for later loading. A separate dummy task tested pause, resume, stop and persisted pause.

A separate real GPU saved a completed fit, exited abruptly and loaded it in a new process with 0 new fits, 1 reused fit and matching predictions.

Synthetic numbers test saving, not market forecasting. This is not connected to running revision 12, and existing weights have not been shown to restore under it.

Recorded Python 30/30 and Node 14/14 passes are functional checks. The initial resume/stop failure paths were fixed and F1–F8 passed independent rechecks.

Live activation and PC rendering were verified, without guaranteeing every possible condition.

No raw data, weights, accounts, private paths or actual PIDs are published. There is no new paper or PDF.

[Project at this level](../README.md#user-content-reading-level-1) · [Details](details.md#user-content-reading-level-1) · [Comparison](comparison.md#user-content-reading-level-1) · [Revision 12 at this level, Korean](../../../12차/docs/12차_설명.md#user-content-reading-level-1) · [한국어](../../docs/reading-levels.md#user-content-reading-level-1)

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer

[Previous: revision 12](../../../en/12%EC%B0%A8/docs/details.md#user-content-reading-level-2) · [Same level in Korean](../../../13%EC%B0%A8/docs/reading-levels.md#user-content-reading-level-2)

| Flow | Input → processing → output | Boundary |
| :--- | :--- | :--- |
| **Existing research** | Completed candles → GPU candidates and unused test → paper decisions | Keep revision 12 worker, inputs and policy |
| **Page delivery** | Revision 12 static assets → gateway injection → operations strip | Do not duplicate original UI code |
| **Observation** | State records → progress, rate and time → nonoverlapping polling | Polling interval is not collection interval |
| **Commands** | Button → instance/token/confirmation checks → whole-service control | Reading status does not issue resume |
| **Isolated recovery** | Completed model, preprocessing and conditions → save → verified reuse | Outside running research |

The initial 30,000 rows mean 6,000 per coin. Total `rows` and initial-goal `goal_rows` are separate, so a 100% initial bar can coexist with 30,705 observed total rows. Collection does not finish at that goal. Training's 0 / 4 counts candidates, not boosting iterations or accuracy. A new holdout is evaluation data not used for selection; previous tests are not recycled.

ETA needs a finite denominator and at least three advancing observations within the same task.

Continuous collection, paper decisions and waiting for new data have no overall end time.

The display formats KST, durations and storage while applying shared typography and theme layout and retaining the Three.js chart.

Failed or stale responses restrict controls and timing.

Pause covers all three activities. Resume requires the same process; stop uses a confirmation dialog.

Neither forced liquidation nor restart after exit is offered. Persisted intent prevents controller reconstruction from automatically clearing pause.

The gateway is active at 8765 and the revision 12 research worker was retained.

The recorded Python 30/30 and Node 14/14 checks, separate dummy-process controls/pause persistence, and separate GPU completed-fit save/exit/reload with 0 new fits, 1 reuse and matching predictions are different evidence.

The last is synthetic serialization, not market accuracy. No existing revision 12 checkpoint restoration, model improvement or full security approval is claimed.

Initial F1–F8 findings covering partial resume, stop persistence, leftover locks, replacement and checkpoint input consistency passed independent rechecks after fixes.

Evidence remains limited to the checked scope. Raw data, weights, private paths and actual PIDs are excluded; no paper or PDF is added.

[Project at this level](../README.md#user-content-reading-level-2) · [Details](details.md#user-content-reading-level-2) · [Comparison](comparison.md#user-content-reading-level-2) · [Revision 12 at this level, Korean](../../../12차/docs/12차_설명.md#user-content-reading-level-2) · [한국어](../../docs/reading-levels.md#user-content-reading-level-2)

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner

[Previous: revision 12](../../../en/12%EC%B0%A8/docs/details.md#user-content-reading-level-3) · [Same level in Korean](../../../13%EC%B0%A8/docs/reading-levels.md#user-content-reading-level-3)

| Step | Check | Decision |
| ---: | :--- | :--- |
| **1** | Revision 12 state time and gateway activation | An open 8765 page alone does not prove revision 13 is active |
| **2** | Initial goal versus total, and training state | Distinguish 30,000 goal rows from 30,705 observed total |
| **3** | Freshness and enabled controls | Failed reads or responses older than 10 seconds lock controls |
| **4** | Pause scope | Collection, training and paper decisions all stop |
| **5** | Resume or confirmed stop | Same-instance resume only; no restart after stop |
| **6** | Refresh after uncertain responses | Never automatically retry commands or clear user intent |

Activation replaced only the verified read-only 8765 server. Research process identity, creation time and revision 12 runtime/server SHA digests remained unchanged.

This documentation task did not start or stop any server or worker, or alter existing code, inputs, account or STOP.

Shared typography and theme layout are applied; theme selection and the real-data Three.js chart remain.

Operations polling schedules after completion plus one second and times out after eight seconds.

A changed target while the stop dialog is open blocks confirmation. Resume only applies to the same paused process.

Stop can lose unfinished learning; it does not force sales, and risk decisions also pause.

Waiting for new evaluation samples at 0 / 4 candidates has no end ETA.

Read a duration range and KST end estimate only when at least three advancing observations support a finite task.

Do not confuse candidates with boosting rounds, or current MB/GB/TB with a completed 50GB collection.

Recorded commands from the revision 13 root are `python -B -X utf8 -m unittest discover -s tests -p 'test_*.py' -v`, finally 30 checks (earlier 15 and 18 passes retained as history), and `node --test web/operations.test.cjs`, finally 14 checks (previously 13 passes), both exit 0. These were not rerun by the documentation editor. Separate dummy-process pause/resume/stop and persisted pause were tested. The real-GPU probe saved a completed fit and requested `os._exit(17)` (actual Windows abnormal exit -1073740791), then restored in a new restore-only process in the same revision 13 environment with exit 0, 0 new fits, 1 reuse and matching predictions. Synthetic data do not establish market performance or recovery of running revision 12.

Checkpoints remain staged and are not integrated into revision 12.

Initial resume, rollback, stop-persistence, leftover-lock, replacement and checkpoint-input findings passed F1–F8 independent rechecks; this is distinct from live service actuation.

Raw data, weights, ledger, tokens, private paths and actual PIDs are not public. No new paper, PDF, profit or accuracy guarantee is provided.

[Project at this level](../README.md#user-content-reading-level-3) · [Details](details.md#user-content-reading-level-3) · [Comparison](comparison.md#user-content-reading-level-3) · [Revision 12 at this level, Korean](../../../12차/docs/12차_설명.md#user-content-reading-level-3) · [한국어](../../docs/reading-levels.md#user-content-reading-level-3)

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced

[Previous: revision 12](../../../en/12%EC%B0%A8/docs/details.md#user-content-reading-level-4) · [Same level in Korean](../../../13%EC%B0%A8/docs/reading-levels.md#user-content-reading-level-4)

| Boundary | Design | Failure handling or trade-off |
| :--- | :--- | :--- |
| **Original assets** | Read revision 12 files; inject operations CSS/JS into response HTML | Avoid divergence from a copied UI |
| **State delivery** | Separate existing status from operations API | Distinguish worker revision from dashboard revision |
| **Target control** | Bind directory, command, writer lock and creation time | PID and descendant checks passed the specified independent rechecks |
| **UI races** | Generation numbers, pending state, captured dialog target | Prevent late reads overwriting command results |
| **Persistence** | Atomic control intent and completed-checkpoint updates | Saved state is not proof of service restoration |

Revision 12 runs collection, training supervision and paper decisions as service threads and launches a training child.

Therefore revision 13 controls the entire service and verified training descendants, not an imaginary training-only thread.

Pause/resume is a same-instance transition; stop confirms, records STOP and requests shutdown.

User intent is not automatically cancelled. Forced liquidation and restart are outside scope.

The gateway restricts loopback Host/Origin, JSON fields and body size, and checks token, instance and request ID.

Failed reads, old operations responses and pending controls disable UI actions; uncertain commands are not automatically resent.

Polling schedules one second after completion. The real-data Three.js chart is preserved by reading assets; typography and theme layout use the shared follow-up styles.

Activation replaced only the read-only 8765 server, retaining the research worker.

Initial collection contribution and total are separate. The observed 30,705 rows support continuing collection, not a completed 50GB archive.

Training waits for new holdout samples at 0 / 4, without an invented ETA. Rate estimation discards samples after run changes, regressions or inactive states.

It does not average across pause or relabel candidates as boosting rounds.

Checkpoint conditions cover input, split, configuration, seed, preprocessing, code and runtime; completed UBJ and stage digests are validated.

Reusing only completed fits simplifies recovery but loses unfinished computation.

The separate GPU save/exit/new-process check reported 0 new fits, 1 reuse and matching predictions on synthetic inputs.

The staged utility is not integrated into revision 12, nor retroactively applied to existing weights.

Recorded Python 30/30 and Node 14/14 checks and isolated dummy control/pause-persistence tests do not establish unlimited security approval or market performance. F1–F8 fixes for partial transitions, persistence, leftover locks, replacement identity, stage fingerprints and mutable input passed independent rechecks. Unknown paused time in F3 is retained as `None`. Research model and evaluation policy remain unchanged, with no profit guarantee. No raw data, weights, private paths or actual PIDs are published; no paper or PDF is added.

[Project at this level](../README.md#user-content-reading-level-4) · [Details](details.md#user-content-reading-level-4) · [Comparison](comparison.md#user-content-reading-level-4) · [Revision 12 at this level, Korean](../../../12차/docs/12차_설명.md#user-content-reading-level-4) · [한국어](../../docs/reading-levels.md#user-content-reading-level-4)

<div id="reading-level-5"></div>

## LEVEL 5 - Expert

[Previous: revision 12](../../../en/12%EC%B0%A8/docs/details.md#user-content-reading-level-5) · [Same level in Korean](../../../13%EC%B0%A8/docs/reading-levels.md#user-content-reading-level-5)

| Evidence class | Protocol or value | Supported conclusion |
| :--- | :--- | :--- |
| **Python record** | Final 30 / 30, exit 0; controls, HTTP, ETA, checkpoints and real dummy process | Functional regression evidence at that point, not approval of later changes |
| **Node record** | Final 14 / 14, exit 0; mock DOM, state, nonoverlap and dialog | Not full rendering/accessibility approval or live deployment |
| **Real dummy process** | Counter frozen → resumed growth → stop exit 0; reconstructed controller stayed paused | Isolated verification without controlling research worker |
| **GPU save** | Synthetic float32 input 1,024 × 18, seed 1303, CUDA hist, 16 trees, depth 3 | Completed fit and UBJ serialization |
| **GPU restore** | Requested `os._exit(17)` after save; actual Windows abnormal exit -1073740791; new process exit 0, 0 new fits and 1 reuse | First 8 predictions match within absolute tolerance 1e-8 |
| **State observation** | Initial 30,000 / 30,000, total 30,705; waiting_new_data 0 / 4 | Ongoing collection and new-holdout wait, not a performance measurement |

The GPU probe reloads a completed model and compares predictions for identical input.

Its declared test indices are not used as an independent market evaluation in this serialization probe.

It therefore provides no holdout accuracy, returns or generalization result.

Saved model, preprocessing and stage outputs are checked through content digests and completion records/pointers.

Changed input arrays, split, configuration, seed, preprocessing, code, libraries or GPU runtime do not qualify as reuse of the same fit.

This contract belongs only to the isolated `checkpoints.py` test path. Running revision 12 does not import it, and the gateway reports staged state with unknown counters. Existing revision 12 weights are not completion records under this new contract; unfinished boosting is not recoverable. There is no new performance result from changed models, training inputs or evaluation policy, and no profit, 100% accuracy or loss-ceiling guarantee.

The operations API uses observed candidate/row units.

At least three advancing samples support a median rate and interval for finite tasks; waiting, continuous collection and paper decisions have no overall ETA.

Distinguish the server's 30-second task-time threshold from the UI's 10-second response threshold.

Completion-plus-one-second polling, eight-second request limits and generation numbers address nonoverlap and late responses.

The real-data Three.js chart is retained while typography and theme layout use the shared follow-up styles.

The specified instance, command, persisted-intent and PID-protection cases passed independent rechecks after F1–F8 fixes.

Whole-service pause includes collection, training, paper decisions and verified training descendants; resume targets only the same process.

Stop is not forced liquidation, and restart after exit is unsupported. Automatic monitoring must not override user pause/stop.

Actual activation replaced only the read-only 8765 server and retained the revision 12 research worker, with unchanged process creation time and runtime/server SHA digests.

Initial findings F1–F8 all passed independent rechecks after fixes. The additional F3 case now preserves unknown paused time as `None` and was rechecked. These results cover the reviewed cases, not a guarantee of complete correctness or 100% safety.

Public materials contain component roles, aggregate checks and limits.

Raw data, weights, accounts, logs, tokens, private paths and actual PIDs are excluded, so these documents do not claim complete environment reproducibility.

There is no new paper or PDF.

[Project at this level](../README.md#user-content-reading-level-5) · [Details](details.md#user-content-reading-level-5) · [Comparison](comparison.md#user-content-reading-level-5) · [Revision 12 at this level, Korean](../../../12차/docs/12차_설명.md#user-content-reading-level-5) · [한국어](../../docs/reading-levels.md#user-content-reading-level-5)
