<!-- ky-reader:start -->
<p align="center"><a href="../../../en/README.md"><img src="../../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="details.md">한국어</a> &nbsp; · &nbsp; <a href="../../../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=13%EC%B0%A8%2Fen%2Fdocs%2Fdetails.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Revision 13 Details

**Design follow-up:** Shared typography, themes and layout now apply; existing observed-data charts and controls are retained. [Changes and validation limits](design-followup.md).

**Live environment and published source**

Against the public baseline, revision 12 changes `runtime/service.py` error reporting and training-child exit handling, `runtime/storage.py` permission-error retries, and `tests/test_recovery.py`. Statements below about retained worker identity and SHA digests describe the live research environment during the 8765 dashboard replacement. They do not claim that these published recovery fixes were restarted or deployed into the currently running worker.

| Component | Actual role | Not its role |
| :--- | :--- | :--- |
| `gateway.py` | Read revision 12 state and static assets; serve operations API and overlay | Start research, change models or duplicate original assets |
| `controls.py` | Bind a target instance, persist intent, pause/resume/stop | Control arbitrary PIDs, auto-resume or restart after exit |
| `checkpoints.py` | Validate conditions and digests of completed fits and stage artifacts | Integrate into running revision 12 or restore unfinished boosting |
| `web/operations.js`, `operations.css` | Add operations strip, progress, timing and stop dialog | Replace the research worker, control API or observed-data chart |
| `switch_dashboard.py` | Replaced only the verified old read-only 8765 server | Not executed or deployed by this documentation task |

[Overview](../README.md) · [한국어](../../docs/details.md)  
[LEVEL 1](reading-levels.md#reading-level-1) · [LEVEL 2](reading-levels.md#reading-level-2) · [LEVEL 3](reading-levels.md#reading-level-3) · [LEVEL 4](reading-levels.md#reading-level-4) · [LEVEL 5](reading-levels.md#reading-level-5)

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## State and Timing

| Display | Calculation or condition | Limit |
| :--- | :--- | :--- |
| **Training** | Completed / total candidates | Not boosting-round progress |
| **Collection** | `goal_rows / target_rows`, plus separate accumulated `rows` | Initial readiness, not completion of continuous collection |
| **ETA** | Finite task, at least 3 advancing observations in the same run, median positive rate | Unknown while waiting, stopped, failed or past the initial collection goal |
| **Estimated end** | Observed-rate estimate in KST / Asia/Seoul | Not a deadline promise |
| **Storage** | Current data-file byte sum, formatted as MB/GB/TB | Not target capacity or learned knowledge |
| **Paused time** | Persisted duration plus current pause interval | Pre-pause rate samples do not carry through resume |

The collection record timestamped 07:37 KST on December 3, 2026 contained 30,705 total rows and 30,000 / 30,000 initial-goal rows.

Collection continues. Training waits for new holdout samples: evaluation data not used to select candidates.

No end time is invented for that wait.

Operations polling schedules the next request one second after completion, without overlap.

Read and control requests time out after 8 seconds. A failed read or an operations response older than 10 seconds locks controls and makes ETA unknown.

The server's 30-second task-observation threshold and the UI's 10-second operations-response threshold serve different purposes.

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Control Contract

| Action | Scope | Important distinction |
| :--- | :--- | :--- |
| **Pause** | Entire collection/training/paper-decision service and verified training descendants | Not training-only pause with account decisions continuing |
| **Resume** | The same paused process instance | Not a fresh launch after exit |
| **Stop** | Explicit confirmation, persisted STOP intent and shutdown request | Not guaranteed instantaneous exit or forced liquidation |
| **Changed state or uncertain response** | Refresh state and restrict actions | No automatic command retry or automatic clearing of user intent |

Target binding checks working directory, command, writer lock and creation time. Unrecognized descendants and changed instances are intended to be refused.

Exact loopback Host/Origin, token, instance, request ID and stop confirmation are checked.

The specified F1–F8 review cases, including PID protection, passed independent rechecks after fixes; this does not guarantee safety in every situation.

A user stop is never overridden by auto-resume. Market prices can move while paused; risk decisions and simulated exits also pause.

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Recovery and Tests

| Evidence | Recorded result | Not established |
| :--- | :--- | :--- |
| **Python suite** | Final 30 / 30, exit 0 | Approval of all subsequent changes or long-running operation |
| **Node suite** | Final 14 / 14, exit 0 | Real-browser rendering or deployment |
| **Separate real dummy process** | Counter unchanged while paused, increased after resume, stop exited 0 | Controls exercised against the actual research worker |
| **Persisted pause** | Controller reconstruction retained paused state | Restoration of a terminated research process |
| **Separate real GPU probe** | Completed fit saved → requested os._exit(17), actual Windows exit -1073740791 → same-environment new restore-only process: exit 0, 0 new fits, 1 reuse, matching predictions | Market accuracy; this uses synthetic inputs |

Recorded commands, from the revision 13 root, were `python -B -X utf8 -m unittest discover -s tests -p 'test_*.py' -v` and `node --test web/operations.test.cjs`. They were not rerun by the documentation editor. The final supplied results are Python 30/30 and Node 14/14, both exit 0, distinct from any direct rerun by the documentation editor.

The utility fingerprints input shape/dtype/digests, split, configuration, seed, preprocessing, code and Python/XGBoost/GPU runtime. It saves the completed UBJ model, preprocessing and stage-artifact digests, then atomically updates completion records and pointers. Changed conditions select separate results; damaged or incomplete records are rejected. Only completed fits are reusable, not in-flight boosting rounds. The gateway currently reports checkpoint state `staged` and leaves revision 12 new-fit/reuse counts unknown.

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Initial Findings and Resolution

| Initial finding | Problem | Final check |
| :---: | :--- | :--- |
| **F1** | Persisting running before resume completed | Fixed; independent recheck PASS |
| **F2** | Rollback error skipped remaining targets | Fixed; independent recheck PASS |
| **F3** | Interruption before pause persistence and leftover command lock | Fixed; independent recheck PASS; unknown paused time retained as `None` and rechecked |
| **F4** | Partial failure between STOP and intent persistence | Fixed; independent recheck PASS |
| **F5** | Reuse accepted with empty stage fingerprints | Fixed; independent recheck PASS |
| **F6** | Mutable input changed after fingerprinting | Fixed; independent recheck PASS |
| **F7** | Missing rollback when replacement launch failed | Fixed; independent recheck PASS |
| **F8** | Readiness response insufficiently bound to new server ownership | Fixed; independent recheck PASS |

These eight findings initially blocked application. All passed independent verification after fixes and are not current unresolved failures.

Preserve Python initially 15 → subsequently 18 → finally 30 passing tests, and Node previously 13 → finally 14.

The intermediate ETA failure followed by repair and passing recheck remains history rather than being erased by final success.

This is evidence for specified cases, not complete correctness or a 100% guarantee.

Final Python 30/30 and Node 14/14 passed. Node 13/13 remains the earlier passing record.

A RED → GREEN display check was added for small positive observed rates not rounding to zero and one-decimal percentages.

Reloading actual 8765 served the updated JS without a backend restart.

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## GPU Save and Restore History

| Stage | Actual result | Interpretation |
| :--- | :--- | :--- |
| **Earlier cross-environment attempt** | Changed runtime fingerprint, including DLL path, correctly missed old cache; the old probe then performed a new synthetic fit and failed because stage output was missing | Cache refusal was correct; unintended training in a restore-intended path was a separate failure |
| **Final-code save** | Completed GPU fit, preprocessing and stage artifacts saved; 1 new fit | Completed saving is separate from process exit |
| **Intentional exit** | Requested `os._exit(17)`; actual Windows abnormal exit -1073740791 | Not recorded as clean exit 17 or a clean-exit PASS |
| New process in the same revision 13 environment | Restore-only exit 0, 0 new fits, 1 reuse, `prediction_match=true` | Synthetic serialization consistency, not market accuracy |
| **Restore-only guard** | `reuse_only` refuses missing matching completed records before model creation | Restore failure cannot silently become a new fit |

Strict restoration requires matching input, split, configuration, seed, preprocessing, code and runtime fingerprints, including DLL path, plus complete model/stage records and digest validation.

A changed environment is not claimed to restore the old cache. Failure history is retained; the new contract does not retroactively cover existing revision 12 weights.

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Actual Application and Remaining Limits

**The gateway was applied at the existing 8765 address, replacing only the old read-only server.**

Existing source, inputs, STOP, account and models were not reset; the research worker remained in revision 12.

At 07:37 KST on December 3, 2026, actual IAB tab 1 verified control state `running`, `errors=[]`, paper cycles 950 → 955 and 30,705 accumulated rows. Research PID and creation time, plus all revision 12 runtime/server SHA digests, were unchanged across replacement. Actual dark/light PC screenshots were inspected. The stop dialog was opened and cancelled; no live pause/stop was sent. Actual actuation was tested only on a separate counter fixture. Responsive CSS structure was checked, but new narrow-viewport browser rendering was not verified.

The checkpoint utility is still not wired into revision 12 training. Restart after a terminated PID remains unsupported.

This application adds neither real orders nor a new model-performance experiment.

The documentation editor incorporated supplied final activation and independent-verification facts without rerunning the tests or switch.

This is not a remote-publication claim.

Raw data, weights, accounts, logs, private paths, actual PIDs and private instructions are excluded.

There is no new paper or PDF.

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Level-Specific Details

<a id="reading-level-1"></a>

### LEVEL 1 - Beginner

**Collection counts and remaining time mean different things.**

Whole-service pause also pauses account decisions but sells no assets.

[Complete same-level explanation](reading-levels.md#reading-level-1) · [Same-level comparison](comparison.md#reading-level-1)

<a id="reading-level-2"></a>

### LEVEL 2 - Explorer

**The gateway reads revision 12 state and the operations strip displays it.**

The recovery utility remains outside that execution path.

[Complete same-level explanation](reading-levels.md#reading-level-2) · [Same-level comparison](comparison.md#reading-level-2)

<a id="reading-level-3"></a>

### LEVEL 3 - Practitioner

**Check observation freshness and the target before acting.**

Resume cannot restart a service after stop.

[Complete same-level explanation](reading-levels.md#reading-level-3) · [Same-level comparison](comparison.md#reading-level-3)

<a id="reading-level-4"></a>

### LEVEL 4 - Advanced

**Handle display/command races, changed instances and stale responses separately.**

Passing independent rechecks does not establish guarantees outside their scope.

[Complete same-level explanation](reading-levels.md#reading-level-4) · [Same-level comparison](comparison.md#reading-level-4)

<a id="reading-level-5"></a>

### LEVEL 5 - Expert

**Evaluate unit tests, the separate process test, synthetic GPU serialization and deployment as distinct evidence classes.**

Fit reuse does not establish market performance.

[Complete same-level explanation](reading-levels.md#reading-level-5) · [Same-level comparison](comparison.md#reading-level-5)
