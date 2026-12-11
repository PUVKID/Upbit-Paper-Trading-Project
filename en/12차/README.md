<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../12%EC%B0%A8/README.md">한국어</a> &nbsp; · &nbsp; <a href="README.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=en%2F12%EC%B0%A8%2FREADME.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Upbit 5-Coin Project · Revision 12

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>


**Public-quote GPU research and an isolated KRW10 million spot-paper account for BTC, SOL, ETH, XRP and DOGE.**

There are no real orders, private API keys or Telegram integration.

| Area | Implementation | Observed limits |
| :--- | :--- | :--- |
| **Data** | Completed five-minute candles, deduplication and incremental collection | 6,000 per coin, 30,000 total; not a completed 50GB archive |
| **Training** | Four CUDA XGBoost return-regression candidates | First run predates the independent-review repairs |
| **Validation** | Chronological isolation, protected labels, shared exits and exact double-cost rates | Repaired strategy profitability is not yet tested |
| **Paper account** | Fees, slippage, stop/take, exposure, drawdown and writer locks | Actual-quote single-cycle checks held cash; no approved model or fills |
| **Dashboard** | Astryx styling, Nanum Gothic700, saved light/dark theme and measured chart | 19 UI-logic tests; earlier 27 isolated browser checks are not current live screenshots |
| **Operation** | Independent collection, research and paper workers | Continuous launch was blocked; Docker connectivity remains unresolved |

The pre-repair candidate returned +0.227861%, with 0.434988% drawdown, 21 retrospective closes and -0.192174% approximate cost stress. It was rejected. Directional accuracy was 49.895090% on 7,149 overlapping samples, not trade win rate. These are not live profits or repaired-strategy results. See the [raw summary](../../12차/실험결과.json).

The repaired implementation passed 24 backend and 19 UI-logic tests; the five independently reported defects were checked after repair.

This does not establish future profitability, 100% accuracy or a guaranteed loss limit.

| Level | Details | Comparison |
| :---: | :--- | :--- |
| **LEVEL 1 - Beginner** | [Account and status](docs/details.md#reading-level-1) | [Purpose](docs/comparison.md#reading-level-1) |
| **LEVEL 2 - Explorer** | [Data flows](docs/details.md#reading-level-2) | [Architecture](docs/comparison.md#reading-level-2) |
| **LEVEL 3 - Practitioner** | [Operation](docs/details.md#reading-level-3) | [Boundaries](docs/comparison.md#reading-level-3) |
| **LEVEL 4 - Advanced** | [Model and risk](docs/details.md#reading-level-4) | [Validation](docs/comparison.md#reading-level-4) |
| **LEVEL 5 - Expert** | [Evidence and limits](docs/details.md#reading-level-5) | [Reproducibility](docs/comparison.md#reading-level-5) |

[Korean](../../12차/README.md) · [Full source comparison](../../12차/전체비교.md)

This English documentation covers revision12, not every historical guide. Earlier results and STOP files are preserved.

Raw data, weights, ledgers, logs and private instructions are not published.
