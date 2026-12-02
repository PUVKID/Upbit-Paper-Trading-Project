# Revision 11 vs 12

The datasets, targets and periods differ. Accuracy and return figures are not directly comparable rankings. Revision11 is preserved.

<a id="reading-level-1"></a>
<details><summary>LEVEL 1 - Beginner · Purpose</summary>

| Area | Revision11 | Revision12 |
|---|---|---|
| Research | Pretrained-model comparison | New CUDA return-regression candidates |
| UI | Earlier status viewer | Assets, learning, data and trade views |
| Approval | Previous model not adopted | First new candidate also rejected; held cash |

[Same-level details](details.md#user-content-reading-level-1)
</details>

<a id="reading-level-2"></a>
<details><summary>LEVEL 2 - Explorer · Data and state</summary>

| Area | Preserved11 | New12 |
|---|---|---|
| Data | Prior research and ledgers |30,000completed five-minute candles checked |
| Account | Original STOP and history | Independent KRW10M virtual account, actual-quote holds |
| State | Historical observations | Request time, service time, research and approval separated |
| Operation | Earlier pause preserved | Continuous-launch and Docker failures disclosed |

[Same-level details](details.md#user-content-reading-level-2)
</details>

<a id="reading-level-3"></a>
<details><summary>LEVEL 3 - Practitioner · Boundaries</summary>

| Area | Change | Limit |
|---|---|---|
| Entry points | `server.py`, `runtime.service` | No automatic revision11/container restart |
| Storage | Separate `work/runtime12` | No deletion of original account, weights or STOP |
| Account | Restore after lock, persistent decision keys | Verify owner before clearing a stale lock |
| HTTP | Loopback Host/Origin checks | No order or worker-control API |

[Same-level details](details.md#user-content-reading-level-3)
</details>

<a id="reading-level-4"></a>
<details><summary>LEVEL 4 - Advanced · Validation</summary>

| Area | Revision11 | Repaired12 |
|---|---|---|
| Model | Fixed TimesFM-2.5-200m comparison, zero fit calls | Four actual CUDA XGBoost fits |
| Target | Pretrained forecast comparison |60-minute return above estimated costs |
| Repeated tests | Earlier research contract | Protect prior decisions and label tails; reserve new tests |
| Exits/costs | Earlier evaluation/operation rules | Shared stop/take/horizon/risk decisions; exact double-rate costs |
| Approval | No previous promotion | First candidate rejected; new strategy score unverified |

[Same-level details](details.md#user-content-reading-level-4)
</details>

<a id="reading-level-5"></a>
<details><summary>LEVEL 5 - Expert · Evidence</summary>

| Evidence | Meaning | Limit |
|---|---|---|
| Previous ten GPU studies | Historical11records preserved | Different data, targets and periods |
| First12GPU result | Cost-stress failure, accepted=false | Pre-repair result, not final strategy performance |
|24backend/19UI tests | Functional and safety regression evidence | Not live profit or long-term operation |
| Same-quote replay | Matching paper/evaluation decision fills | Does not reconstruct ten-second paths from five-minute bars |
| Full source comparison | Comments, whitespace and binary hashes | Separate from execution evidence |

[Full comparison](../../../12차/전체비교.md) · [Same-level details](details.md#user-content-reading-level-5)
</details>
