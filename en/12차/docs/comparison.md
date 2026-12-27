<!-- ky-reader:start -->
<p><a href="../../README.md">Overview</a> &nbsp;·&nbsp; <a href="../../../README.md">한국어 홈</a> &nbsp;·&nbsp; <a href="comparison.md">English</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=en%2F12%EC%B0%A8%2Fdocs%2Fcomparison.md">Open explorer ↗</a></p>
<p><a href="#user-content-reading-level-1">Level 1 · Beginner</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-2">Level 2 · Explorer</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-3">Level 3 · Practitioner</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-4">Level 4 · Advanced</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-5">Level 5 · Expert</a></p>
<!-- ky-reader:end -->

# Revision 11 vs 12

**The datasets, targets and periods differ.**

Accuracy and return figures are not directly comparable rankings. Revision11 is preserved.

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner · Purpose

[Same-level guide](../../docs/읽기안내/레벨1.md) · [Same-level details](details.md#user-content-reading-level-1)

| Area | Revision11 | Revision12 |
| :---: | :--- | :--- |
| **Research** | Pretrained-model comparison | New CUDA return-regression candidates |
| **UI** | Earlier status viewer | Assets, learning, data and trade views |
| **Approval** | Previous model not adopted | First new candidate also rejected; held cash |

[Same-level details](details.md#user-content-reading-level-1)

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer · Data and state

[Same-level guide](../../docs/읽기안내/레벨2.md) · [Same-level details](details.md#user-content-reading-level-2)

| Area | Preserved11 | New12 |
| :---: | :--- | :--- |
| **Data** | Prior research and ledgers | 30,000completed five-minute candles checked |
| **Account** | Original STOP and history | Independent KRW10M virtual account, actual-quote holds |
| **State** | Historical observations | Request time, service time, research and approval separated |
| **Operation** | Earlier pause preserved | Continuous-launch and Docker failures disclosed |

[Same-level details](details.md#user-content-reading-level-2)

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner · Boundaries

[Same-level guide](../../docs/읽기안내/레벨3.md) · [Same-level details](details.md#user-content-reading-level-3)

| Area | Change | Limit |
| :---: | :--- | :--- |
| **Entry points** | `server.py`, `runtime.service` | No automatic revision11/container restart |
| **Storage** | Separate `work/runtime12` | No deletion of original account, weights or STOP |
| **Account** | Restore after lock, persistent decision keys | Verify owner before clearing a stale lock |
| **HTTP** | Loopback Host/Origin checks | No order or worker-control API |

[Same-level details](details.md#user-content-reading-level-3)

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced · Validation

[Same-level guide](../../docs/읽기안내/레벨4.md) · [Same-level details](details.md#user-content-reading-level-4)

| Area | Revision11 | Repaired12 |
| :--- | :--- | :--- |
| **Model** | Fixed TimesFM-2.5-200m comparison, zero fit calls | Four actual CUDA XGBoost fits |
| **Target** | Pretrained forecast comparison | 60-minute return above estimated costs |
| **Repeated tests** | Earlier research contract | Protect prior decisions and label tails; reserve new tests |
| **Exits/costs** | Earlier evaluation/operation rules | Shared stop/take/horizon/risk decisions; exact double-rate costs |
| **Approval** | No previous promotion | First candidate rejected; new strategy score unverified |

[Same-level details](details.md#user-content-reading-level-4)

<div id="reading-level-5"></div>

## LEVEL 5 - Expert · Evidence

[Same-level guide](../../docs/읽기안내/레벨5.md) · [Same-level details](details.md#user-content-reading-level-5)

| Evidence | Meaning | Limit |
| :--- | :--- | :--- |
| **Previous ten GPU studies** | Historical11records preserved | Different data, targets and periods |
| **First12GPU result** | Cost-stress failure, accepted=false | Pre-repair result, not final strategy performance |
| **24backend/19UI tests** | Functional and safety regression evidence | Not live profit or long-term operation |
| **Same-quote replay** | Matching paper/evaluation decision fills | Does not reconstruct ten-second paths from five-minute bars |
| **Full source comparison** | Comments, whitespace and binary hashes | Separate from execution evidence |

[Full comparison](../../../12차/전체비교.md) · [Same-level details](details.md#user-content-reading-level-5)
