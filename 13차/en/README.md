<!-- ky-reader:start -->
<p align="center"><a href="../../en/README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="README.md">한국어</a> &nbsp; · &nbsp; <a href="../../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=13%EC%B0%A8%2Fen%2FREADME.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Upbit 5-Coin Project · Revision 13

**Design follow-up:** Shared typography, themes and layout now apply; existing observed-data charts and controls are retained. [Changes and validation limits](docs/design-followup.md).

**Live environment and published source**

Against the public baseline, revision 12 changes `runtime/service.py` error reporting and training-child exit handling, `runtime/storage.py` permission-error retries, and `tests/test_recovery.py`. Statements below about retained worker identity and SHA digests describe the live research environment during the 8765 dashboard replacement. They do not claim that these published recovery fixes were restarted or deployed into the currently running worker.

| Area | Change | Current boundary |
| :--- | :--- | :--- |
| **Operations UI** | Progress, timing and controls at the existing `http://127.0.0.1:8765/` address | Applied at existing 8765; actual PC rendering verified |
| **Research** | Keep revision 12 collection, GPU research and spot-paper decisions | No model, input, evaluation-policy or performance change |
| **Controls** | Whole-service pause, same-process resume and confirmed stop | All three activities pause; no forced liquidation |
| **Recovery** | Save a completed GPU fit and restore it in a new process | Isolated utility staged; not wired into running revision 12 |
| **Review** | Recorded Python 30/30 and Node 14/14 checks passed | F1–F8 independent rechecks PASS; not an overall guarantee |

This revision adds an **operations layer**, not a replacement research system.

It retains the BTC, SOL, ETH, XRP and DOGE public-market feed and paper account; it submits no real orders.

It promises neither a strongest model nor 100% accuracy, profits or a loss ceiling.

[한국어](../README.md) · [Details](docs/details.md) · [Revision 12 comparison](docs/comparison.md)

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Verified Application

At 07:37 KST on December 3, 2026, actual IAB tab 1 verified control state `running`, `errors=[]`, paper cycles 950 → 955 and 30,705 accumulated rows. Research PID and creation time, plus all revision 12 runtime/server SHA digests, were unchanged across replacement. Actual dark/light PC screenshots were inspected. The stop dialog was opened and cancelled; no live pause/stop was sent. Actual actuation was tested only on a separate counter fixture. Responsive CSS structure was checked, but new narrow-viewport browser rendering was not verified.

Final Python 30/30 and Node 14/14 passed. Node 13/13 remains the earlier passing record.

A RED → GREEN display check was added for small positive observed rates not rounding to zero and one-decimal percentages.

Reloading actual 8765 served the updated JS without a backend restart.

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Reading Levels

| Level | Focus | Same-level comparison |
| :---: | :--- | :---: |
| <a id="reading-level-1"></a>[LEVEL 1 - Beginner](docs/reading-levels.md#reading-level-1) | What the display and pause mean | [Comparison](docs/comparison.md#reading-level-1) |
| <a id="reading-level-2"></a>[LEVEL 2 - Explorer](docs/reading-levels.md#reading-level-2) | How data, display and controls connect | [Comparison](docs/comparison.md#reading-level-2) |
| <a id="reading-level-3"></a>[LEVEL 3 - Practitioner](docs/reading-levels.md#reading-level-3) | Checking state and using controls | [Comparison](docs/comparison.md#reading-level-3) |
| <a id="reading-level-4"></a>[LEVEL 4 - Advanced](docs/reading-levels.md#reading-level-4) | Modules, transitions and failures | [Comparison](docs/comparison.md#reading-level-4) |
| <a id="reading-level-5"></a>[LEVEL 5 - Expert](docs/reading-levels.md#reading-level-5) | Tests, recovery conditions and evidence limits | [Comparison](docs/comparison.md#reading-level-5) |

<details>
<summary><strong>Collection, tests and remaining limits</strong></summary>

| Evidence | Observation | Interpretation |
| :--- | :--- | :--- |
| **Collection** | The record observed at 07:37 KST on December 3, 2026 contained 30,705 accumulated rows against a 30,000-row initial goal | Collection continues after the goal; not a completed 50GB archive |
| **Training** | Waiting for new evaluation data, 0 / 4 candidates complete | Previous holdout is not reused; no fixed waiting ETA |
| **Separate dummy process** | Counter stopped while paused, advanced after resume and exited on stop | Persisted pause survived controller reconstruction |
| **Separate real GPU probe** | Completed fit saved, then requested `os._exit(17)` (actual Windows exit -1073740791); a new restore-only process in the same revision 13 environment reported 0 new fits, 1 reused fit and matching predictions | Synthetic serialization test, not market accuracy |
| **Existing design** | Shared typography and light/dark layout applied; real-data Three.js chart retained | Operations polling schedules the next request one second after completion |
| **Public scope** | Component roles, aggregate results and limitations | No raw data, weights, account, token, private path or actual PID |

User pause and stop are never automatically overridden. Restart after process exit is unsupported. Existing revision 12 weights are not claimed to have been restored by the new checkpoint utility. The specified review cases, including backend PID protection, passed independent rechecks. Initial findings F1–F8 all passed independent rechecks after fixes. The additional F3 case now preserves unknown paused time as `None` and was rechecked. These results cover the reviewed cases, not a guarantee of complete correctness or 100% safety.

</details>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Revisions and Materials

| Revision | Role | Materials |
| :---: | :--- | :--- |
| **[12](../../12차/)** | Original research worker and dashboard assets | [Existing explanation, Korean](../../12차/docs/12차_설명.md) |
| **[13](../)** | Read original assets; add gateway and isolated checkpoint utility | [Details](docs/details.md) · [Changes](docs/comparison.md) |

This operations change introduces no new research paper or PDF.

Only the verified read-only 8765 server was replaced; the research worker and existing code and inputs were preserved.
