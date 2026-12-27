<!-- portfolio-doc-nav:start -->

[Project overview](../README.md) · [한국어](../../docs/REVISION_INDEX.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Upbit-Paper-Trading-Project&view=doc&file=en%2Fdocs%2FREVISION_INDEX.md)

[English](REVISION_INDEX.md) · [LEVEL 1](%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md) · [LEVEL 2](%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md) · [LEVEL 3](%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md) · [LEVEL 4](%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md) · [LEVEL 5](%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md)

<!-- portfolio-doc-nav:end -->

# Revision index · English navigation

This index pairs English reading guides with Korean project records. The [Korean index](../../docs/REVISION_INDEX.md) also links to source folders and comparisons.

<!-- revision12-pending:start -->

## Early public records

The early entries cover a preservation guide, the public baseline, dated research conditions and an early partial snapshot.

| Record | English reading guide | Korean record |
| --- | --- | --- |
| Local revisions 1 and 2 | [Local preservation scope for revisions 1 and 2](revisions/local-history.md) | [Korean](../../docs/versions/local-history.md) |
| Public baseline | [The original public baseline](revisions/public-baseline.md) | [Korean](../../docs/materials/001-stage-1/README.md) |
| Revision 2 conditions | [Revision 2 · neutral predictions and continuous-training assumptions](revisions/revision-2-conditions.md) | [Korean](../../docs/2%EC%B0%A8_%EC%A4%91%EB%A6%BD%EC%9B%90%EC%9D%B8_%EC%97%B0%EC%86%8D%ED%95%99%EC%8A%B5.md) |
| GPU throughput update | [October 30, 2026 · GPU throughput change](revisions/gpu-throughput-20261030.md) | [Korean](../../docs/versions/gpu-throughput-20261030.md) |
| Early partial revision 3 | [Revision 3 · early partial snapshot](revisions/revision-3-early-snapshot.md) | [Korean](../../docs/versions/3%EC%B0%A8-%EC%B4%88%EA%B8%B0%EB%B6%80%EB%B6%84.md) |

## Revisions 3–11

| Revision | English reading guide | Korean detailed record |
| ---: | --- | --- |
| 3 | [External archive intake and readiness](revisions/revision-3.md) | [Korean](../../docs/versions/3%EC%B0%A8.md) |
| 4 | [Separate research batches and paper operation](revisions/revision-4.md) | [Korean](../../docs/versions/4%EC%B0%A8.md) |
| 5 | [Month-boundary data recovery](revisions/revision-5.md) | [Korean](../../docs/versions/5%EC%B0%A8.md) |
| 6 | [Continuous data research](revisions/revision-6.md) | [Korean](../../6%EC%B0%A8/README.md) |
| 7 | [Fine-tuning a pretrained time-series model](revisions/revision-7.md) | [Korean](../../7%EC%B0%A8/README.md) |
| 8 | [Repeated fine-tuning on fixed data](revisions/revision-8.md) | [Korean](../../8%EC%B0%A8/README.md) |
| 9 | [Training stopped and model evidence preserved](revisions/revision-9.md) | [Korean](../../9%EC%B0%A8/README.md) |
| 10 | [Cost-adjusted research and ledger diagnostics](revisions/revision-10.md) | [Korean](../../10%EC%B0%A8/README.md) |
| 11 | [Zero-shot TimesFM comparison](revisions/revision-11.md) | [Korean](../../11%EC%B0%A8/README.md) |

## Revision 12 · GPU research and paper account

Revision 12 introduced an independent research runtime and a simulated spot account. This section records the revision 12 checks. The revision 13 dashboard is documented separately below.

| Revision | Source | Details | Comparison |
| :---: | :---: | :--- | :--- |
| **12** | [Source](../../12차/) | [English details](../../en/12차/docs/details.md) · [Korean details](../../12차/docs/12차_설명.md) | [English comparison](../../en/12차/docs/comparison.md) · [Byte comparison](../../12차/전체비교.md) |

Collected 30,000 completed five-minute candles and trained four CUDA candidates. The first retrospective candidate failed cost stress and was not adopted.

The repaired implementation passed 24 backend and 19 UI-logic tests, not a new profitability test.

Single actual-quote paper checks held cash because no model was approved.

| Level | English revision 12 | Same-level Korean source |
| :---: | :---: | :---: |
| **LEVEL 1 - Beginner** | [Details](../../en/12차/docs/details.md#user-content-reading-level-1) | [Korean](../../12차/docs/12차_설명.md#user-content-reading-level-1) |
| **LEVEL 2 - Explorer** | [Details](../../en/12차/docs/details.md#user-content-reading-level-2) | [Korean](../../12차/docs/12차_설명.md#user-content-reading-level-2) |
| **LEVEL 3 - Practitioner** | [Details](../../en/12차/docs/details.md#user-content-reading-level-3) | [Korean](../../12차/docs/12차_설명.md#user-content-reading-level-3) |
| **LEVEL 4 - Advanced** | [Details](../../en/12차/docs/details.md#user-content-reading-level-4) | [Korean](../../12차/docs/12차_설명.md#user-content-reading-level-4) |
| **LEVEL 5 - Expert** | [Details](../../en/12차/docs/details.md#user-content-reading-level-5) | [Korean](../../12차/docs/12차_설명.md#user-content-reading-level-5) |

The checks placed no real orders. Docker connectivity and continuous launch were blocked in the recorded environment. Profitability and continuous operation were unverified.

Revision 11 and its STOP are preserved.
<!-- revision12-pending:end -->

## Revision 13 Operations

Revision 13 adds a dashboard for progress, timing and control status while retaining the revision 12 research workflow. Pause, resume and stop were verified with a separate test process. The research worker received neither a pause nor a stop command. This section records the behavior observed during verification.

| Revision | Source | Details | Full comparison |
| :---: | :---: | :--- | :--- |
| **13차 / Revision 13** | [Source](../../13차) | [Five levels](../../13차/en/docs/reading-levels.md) · [Korean source](../../13차/docs/reading-levels.md) | [Full diff index, Korean](../../13차/전체비교.md) |
