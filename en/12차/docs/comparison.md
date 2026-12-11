<!-- ky-reader:start -->
<p align="center"><a href="../../README.md"><img src="../../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../../README.md">한국어 홈</a> &nbsp; · &nbsp; <a href="comparison.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=en%2F12%EC%B0%A8%2Fdocs%2Fcomparison.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Revision 11 vs 12

**The datasets, targets and periods differ.**

Accuracy and return figures are not directly comparable rankings. Revision11 is preserved.

<a id="reading-level-1"></a>

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner · Purpose

[Same-level guide](../../docs/읽기안내/레벨1.md) · [Same-level details](details.md#reading-level-1)

| Area | Revision11 | Revision12 |
| :---: | :--- | :--- |
| **Research** | Pretrained-model comparison | New CUDA return-regression candidates |
| **UI** | Earlier status viewer | Assets, learning, data and trade views |
| **Approval** | Previous model not adopted | First new candidate also rejected; held cash |

[Same-level details](details.md#reading-level-1)


<a id="reading-level-2"></a>

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer · Data and state

[Same-level guide](../../docs/읽기안내/레벨2.md) · [Same-level details](details.md#reading-level-2)

| Area | Preserved11 | New12 |
| :---: | :--- | :--- |
| **Data** | Prior research and ledgers | 30,000completed five-minute candles checked |
| **Account** | Original STOP and history | Independent KRW10M virtual account, actual-quote holds |
| **State** | Historical observations | Request time, service time, research and approval separated |
| **Operation** | Earlier pause preserved | Continuous-launch and Docker failures disclosed |

[Same-level details](details.md#reading-level-2)


<a id="reading-level-3"></a>

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner · Boundaries

[Same-level guide](../../docs/읽기안내/레벨3.md) · [Same-level details](details.md#reading-level-3)

| Area | Change | Limit |
| :---: | :--- | :--- |
| **Entry points** | `server.py`, `runtime.service` | No automatic revision11/container restart |
| **Storage** | Separate `work/runtime12` | No deletion of original account, weights or STOP |
| **Account** | Restore after lock, persistent decision keys | Verify owner before clearing a stale lock |
| **HTTP** | Loopback Host/Origin checks | No order or worker-control API |

[Same-level details](details.md#reading-level-3)


<a id="reading-level-4"></a>

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced · Validation

[Same-level guide](../../docs/읽기안내/레벨4.md) · [Same-level details](details.md#reading-level-4)

| Area | Revision11 | Repaired12 |
| :--- | :--- | :--- |
| **Model** | Fixed TimesFM-2.5-200m comparison, zero fit calls | Four actual CUDA XGBoost fits |
| **Target** | Pretrained forecast comparison | 60-minute return above estimated costs |
| **Repeated tests** | Earlier research contract | Protect prior decisions and label tails; reserve new tests |
| **Exits/costs** | Earlier evaluation/operation rules | Shared stop/take/horizon/risk decisions; exact double-rate costs |
| **Approval** | No previous promotion | First candidate rejected; new strategy score unverified |

[Same-level details](details.md#reading-level-4)


<a id="reading-level-5"></a>

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert · Evidence

[Same-level guide](../../docs/읽기안내/레벨5.md) · [Same-level details](details.md#reading-level-5)

| Evidence | Meaning | Limit |
| :--- | :--- | :--- |
| **Previous ten GPU studies** | Historical11records preserved | Different data, targets and periods |
| **First12GPU result** | Cost-stress failure, accepted=false | Pre-repair result, not final strategy performance |
| **24backend/19UI tests** | Functional and safety regression evidence | Not live profit or long-term operation |
| **Same-quote replay** | Matching paper/evaluation decision fills | Does not reconstruct ten-second paths from five-minute bars |
| **Full source comparison** | Comments, whitespace and binary hashes | Separate from execution evidence |

[Full comparison](../../../12차/전체비교.md) · [Same-level details](details.md#reading-level-5)

