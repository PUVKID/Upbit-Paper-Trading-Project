<!-- ky-reader:start -->
<p><a href="../../README.md">Overview</a> &nbsp;·&nbsp; <a href="../../../README.md">한국어 홈</a> &nbsp;·&nbsp; <a href="details.md">English</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=en%2F12%EC%B0%A8%2Fdocs%2Fdetails.md">Open explorer ↗</a></p>
<p><a href="#user-content-reading-level-1">Level 1 · Beginner</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-2">Level 2 · Explorer</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-3">Level 3 · Practitioner</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-4">Level 4 · Advanced</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-5">Level 5 · Expert</a></p>
<!-- ky-reader:end -->

# Revision 12 Details

Research completion, model approval, quote observation and continuous operation are different states.

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner · Account and status

[Previous: revision 11](../../docs/revisions/revision-11.md#user-content-reading-level-1) · [Next: revision 13](../../../13%EC%B0%A8/en/docs/reading-levels.md#user-content-reading-level-1) · [Same level in Korean](../../../12%EC%B0%A8/docs/12%EC%B0%A8_%EC%84%A4%EB%AA%85.md#user-content-reading-level-1)

[Same-level guide](../../docs/읽기안내/레벨1.md) · [Same-level comparison](comparison.md#user-content-reading-level-1)

| View | Meaning | Caution |
| :---: | :--- | :--- |
| **Assets** | Virtual equity, profit/loss and drawdown | Initial KRW 10 million is not real money |
| **Learning** | Completed candidates, total candidates and approval | Completed research may still be rejected |
| **Market/data** | Five quotes, accumulated rows and initial goal | A successful page request does not prove a running service |
| **Trades** | Buy, sell or hold reasons | Holds are neither fills nor an outage |

On December 2, 2026, completed candles and single actual-quote paper decisions were checked.

No model was approved, so the account held cash and had no fills. Continuous launch was blocked.

Stale observations are labelled rather than presented as live operation.

[Same-level comparison](comparison.md#user-content-reading-level-1)

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer · Independent flows

[Previous: revision 11](../../docs/revisions/revision-11.md#user-content-reading-level-2) · [Next: revision 13](../../../13%EC%B0%A8/en/docs/reading-levels.md#user-content-reading-level-2) · [Same level in Korean](../../../12%EC%B0%A8/docs/12%EC%B0%A8_%EC%84%A4%EB%AA%85.md#user-content-reading-level-2)

[Same-level guide](../../docs/읽기안내/레벨2.md) · [Same-level comparison](comparison.md#user-content-reading-level-2)

| Flow | Processing | Dependency |
| :---: | :--- | :--- |
| **Research** | Candles → causal features → GPU candidates → chronological evaluation | Waits for adequate unseen evaluation data |
| **Paper** | Public ticker → approved model and risk rules → virtual ledger | Designed to run separately from training |
| **Dashboard** | Saved status → non-overlapping one-second requests → tables/bars/chart | Does not issue orders or control workers |

The ticker loop uses a ten-second interval. Initial preparation targets 6,000 completed five-minute candles per coin, or 30,000 total. `rows` is actual accumulated data; `goal_rows` is the part contributing to the initial goal. New candles may increase total rows beyond that goal.

Features combine multiple lookback scales, including15/30/60-minute changes, from five-minute candles.

This is not a claim that new raw one-minute/15-minute feeds or a50GB external archive were integrated.

Each study trains new candidates from retained history; a single neural model is not continually growing in size.

[Same-level comparison](comparison.md#user-content-reading-level-2)

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner · Run and stop

[Previous: revision 11](../../docs/revisions/revision-11.md#user-content-reading-level-3) · [Next: revision 13](../../../13%EC%B0%A8/en/docs/reading-levels.md#user-content-reading-level-3) · [Same level in Korean](../../../12%EC%B0%A8/docs/12%EC%B0%A8_%EC%84%A4%EB%AA%85.md#user-content-reading-level-3)

[Same-level guide](../../docs/읽기안내/레벨3.md) · [Same-level comparison](comparison.md#user-content-reading-level-3)

Python3.12 and a compatible CUDA environment are required. Install `12차/requirements.txt` in a dedicated environment. The read-only dashboard runs independently with `python server.py --port 8765` from the revision12 folder.

| Command | Effect | Limit |
| :--- | :--- | :--- |
| `python -m runtime.service collect-once` | One public candle collection batch | Maximum200 candles per request, rate-limited |
| `python -m runtime.service train-once` | One study or an explicit data-wait state | No silent CPU-training fallback |
| `python -m runtime.service paper-once` | One actual-quote paper decision | `checked_once` is not continuous operation |
| `python -m runtime.service run` | Independent collector, trainer and paper loops | Continuous launch was blocked in this environment |

Account restoration occurs after exclusive writer-lock acquisition. A `work/runtime12/STOP` file requests shutdown. Do not delete a stale lock until its owner process is confirmed stopped; do not erase a ledger to make it look like a new account.

The server accepts only loopback hosts with the correct port and permitted Origin. It exposes no order, start, restart or account-mutation API.

Windows-native CUDA execution is distinct from Docker; Docker engine connectivity was not restored here.

[Same-level comparison](comparison.md#user-content-reading-level-3)

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced · Model and risk

[Previous: revision 11](../../docs/revisions/revision-11.md#user-content-reading-level-4) · [Next: revision 13](../../../13%EC%B0%A8/en/docs/reading-levels.md#user-content-reading-level-4) · [Same level in Korean](../../../12%EC%B0%A8/docs/12%EC%B0%A8_%EC%84%A4%EB%AA%85.md#user-content-reading-level-4)

[Same-level guide](../../docs/읽기안내/레벨4.md) · [Same-level comparison](comparison.md#user-content-reading-level-4)

| Item | Contract |
| :--- | :--- |
| **Target** | Close-to-close return12five-minute bars ahead, a60-minute horizon |
| **Features18** | Past1/3/6/12/36/72/192-bar changes; mean, volatility, range/body/volume and time |
| **Candidates** | CUDA hist XGBoost depths 3 and 5 × 256 and 512 trees, learning rate 0.03 |
| **Selection** | Four entry thresholds selected only on tune data |
| **Isolation** | Common timestamps, initially about 60/20/20, with a gap greater than 12 bars |
| **Repeated studies** | Prior test decisions and label tails excluded from train/tune; reserve test before observing it |
| **Promotion** | At least 20 closes, positive normal and exact double-cost returns, drawdown below 10%; compare incumbent on common data |

I/O and feature preparation use the CPU. CUDA build, warnings and actual booster device are checked for training.

A small dataset does not imply100% GPU utilization.

| Paper rule | Assumption |
| :--- | :--- |
| **Fees/slippage** | 0.05% each, on both entry and exit |
| **Per-coin budget** | At most10% of initial capital and10% of current equity, limited by cash |
| **Exits** | -2% stop, +3% take,60-minute horizon, risk halt |
| **Drawdown** | At 10% observed drawdown, block new entry; not a guaranteed maximum loss |
| **Freshness** | Ticker60seconds, completed signal candle650seconds |

Paper and validation use the same decision function and do not re-enter immediately after an exit in the same pass.

However, historical five-minute opens cannot reconstruct a live ten-second intrabar path.

Liquidity, gaps and actual fill quality are not verified by this simulation.

[Same-level comparison](comparison.md#user-content-reading-level-4)

<div id="reading-level-5"></div>

## LEVEL 5 - Expert · Evidence and limitations

[Previous: revision 11](../../docs/revisions/revision-11.md#user-content-reading-level-5) · [Next: revision 13](../../../13%EC%B0%A8/en/docs/reading-levels.md#user-content-reading-level-5) · [Same level in Korean](../../../12%EC%B0%A8/docs/12%EC%B0%A8_%EC%84%A4%EB%AA%85.md#user-content-reading-level-5)

[Same-level guide](../../docs/읽기안내/레벨5.md) · [Same-level comparison](comparison.md#user-content-reading-level-5)

| Evidence | Observed | Boundary |
| :--- | :--- | :--- |
| **GPU run** | `20261202T110749Z-455afd53`, cuda:0, four candidates,14,333training rows | Before independent-review repairs |
| **Retrospective evaluation before repairs** | 7,149 overlapping samples, 21 closes, +0.227861% return, 0.434988% drawdown | Simulated return and drawdown for this evaluation window |
| **Retrospective direction accuracy** | 49.895090% on the 7,149 overlapping samples | Prediction direction on that sample, distinct from trade win rate |
| **Old stress** | -0.192174%, accepted=false | Added price-cost approximation, not the repaired exact-rate stress |
| **Repaired tests** | 24backend and19UI logic; five reported defects checked after repair | Not long-run operational or profitability approval |
| **Rendering** | Bundled CSS/font, measured Three.js chart, two actual Rust theme-compiler calls | Not a Rust GPU engine; earlier27browser fixtures are not current live screenshots |
| **Operation** | Actual-quote single-cycle holds, KRW 10 million in virtual cash | Continuous launch/Docker unresolved; fills unverified |

The selected historical candidate used depth 3, 256 trees and threshold 0.0025. Its weight SHA-256 was `d28b69a1166ed2f1064f95d532321e18ffd7ada2a8ccdca2982a0fab69f5bf34`. The DMatrix device warning concerned prediction input, not proof of CPU training.

New approved models must match `shared_exit_v1` and their hashes. Prior evaluation timestamps are protected from `a-H` through `b+H`; exclusive study locks and pre-observation reservations prevent repeated tests after a crash. The consumed test was not reused to claim a repaired-strategy score.

Reproduction needs source, input candle hashes/timestamps, versions, driver, splits, thresholds, costs and model hashes.

Raw data, weights, ledger and private instructions are excluded from publication; these aggregate numbers are not sufficient for full reproduction.

Original JSON fractions and the pre-repair stage marker are preserved.

[Same-level comparison](comparison.md#user-content-reading-level-5)
