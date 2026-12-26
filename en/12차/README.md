# Upbit 5-Coin Project · Revision 12

<!-- portfolio-doc-nav:start -->

[Project overview](../README.md) · [한국어](../../12%EC%B0%A8/README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Upbit-Paper-Trading-Project&view=doc&file=en%2F12%EC%B0%A8%2FREADME.md)

[LEVEL 1](../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md) · [LEVEL 2](../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md) · [LEVEL 3](../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md) · [LEVEL 4](../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md) · [LEVEL 5](../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md)

<!-- portfolio-doc-nav:end -->

Public-quote GPU research and an isolated KRW10 million spot-paper account for BTC, SOL, ETH, XRP and DOGE.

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
| **LEVEL 1 - Beginner** | [Account and status](docs/details.md#user-content-reading-level-1) | [Purpose](docs/comparison.md#user-content-reading-level-1) |
| **LEVEL 2 - Explorer** | [Data flows](docs/details.md#user-content-reading-level-2) | [Architecture](docs/comparison.md#user-content-reading-level-2) |
| **LEVEL 3 - Practitioner** | [Operation](docs/details.md#user-content-reading-level-3) | [Boundaries](docs/comparison.md#user-content-reading-level-3) |
| **LEVEL 4 - Advanced** | [Model and risk](docs/details.md#user-content-reading-level-4) | [Validation](docs/comparison.md#user-content-reading-level-4) |
| **LEVEL 5 - Expert** | [Evidence and limits](docs/details.md#user-content-reading-level-5) | [Reproducibility](docs/comparison.md#user-content-reading-level-5) |

[Korean](../../12차/README.md) · [Full source comparison](../../12차/전체비교.md)

This English documentation covers revision12, not every historical guide. Earlier results and STOP files are preserved.

Raw data, weights, ledgers, logs and private instructions are not published.
