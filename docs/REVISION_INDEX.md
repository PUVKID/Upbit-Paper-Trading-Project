<!-- portfolio-doc-nav:start -->

[프로젝트 개요](../README.md) · [English](../en/docs/REVISION_INDEX.md) · [포트폴리오에서 보기 ↗](https://puvkid.github.io/PUVKID/?lang=ko#project=Upbit-Paper-Trading-Project&view=doc&file=docs%2FREVISION_INDEX.md)

[한국어](REVISION_INDEX.md) · [레벨 1 · 입문](%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md) · [레벨 2 · 초급](%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md) · [레벨 3 · 중급](%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md) · [레벨 4 · 고급](%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md) · [레벨 5 · 전문가](%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md)

<!-- portfolio-doc-nav:end -->

<a name="️-차수별-독립-프로젝트-안내"></a>

# 차수별 독립 프로젝트 안내

## 11차 화면 통합 안내

11차에서는 조회 화면을 [11차 대시보드](../11차/대시보드/)에 통합했습니다. 유효 비교 10회, 추가 학습 0회, 후보 미채택 및 STOP 기록을 보존했습니다. 이 통합은 11차 이력에 해당합니다.

[다섯 수준 통합 설명](../11차/UI통합_안내.md) · [UI 전용 전체 비교](../11차/UI_전체비교.md) · [공개 변경 기록](changes/2026-11-26_11차_UI통합.md)

## 11차 사전 학습 모델 Zero-Shot 비교

유효 GPU 비교 10회는 기존 7회, 원래 계획의 잔여 2회, 자료 부족에 따른 대체 1회입니다.

추가 학습 0회·완료 후 중지·기존 5 코인 모의 매매 유지를 구분합니다. 처리한 창 56,320개는 시장 예측 56,300개와 다시 불러오기 확인 20개로 나뉩니다. 후속 평가의 방향 표본 28,150개에서 가중 일치율은 49.136767%였습니다.

현금 7회·거래 발생 3회 모두 기본 비용에서 손실로 신규 후보를 적용하지 않았습니다.

방향 일치율을 승률로 바꾸거나 회차수익을 연속 계좌의 누적으로 합산하지 않습니다.

[회차별 결과](../11차/README.md) · [집계](../11차/실험결과.json) · [보완 계획](../11차/실행보완계획.json) · [전체 비교](../11차/전체비교.md)

[프로젝트 첫 화면](../README.md)에서 전체 구현을 읽고 아래에서 실제 차수·최종본·부분 자료를 선택할 수 있습니다. 각 상세 페이지에는 해당 코드·설정·자료 종류에 맞는 기능·사용 조건·실제 관측과 전체 비교를 연결했습니다.

| 차수·자료 | 자료 폴더·원본 | 상세 설명 | 직전 비교·범위 |
| :---: | :--- | :--- | :--- |
| **로컬 1차·2차 보존** | [확인 범위](versions/) | [원본 보존과 공개 제외](versions/local-history.md) · [영어로 읽기](../en/docs/revisions/local-history.md) | [세부 비교 미확인 근거](versions/local-history.md) |
| **기존 공개 기본** | [자료 폴더](materials/001-stage-1) · [원본 파일](../engine.py) | [상세 설명](materials/001-stage-1/README.md) · [영어로 읽기](../en/docs/revisions/public-baseline.md) | [전체 비교·범위](versions/stage-1.md) |
| **2차 조건 문서** | [자료 폴더](.) | [상세 설명](2%EC%B0%A8_%EC%A4%91%EB%A6%BD%EC%9B%90%EC%9D%B8_%EC%97%B0%EC%86%8D%ED%95%99%EC%8A%B5.md) · [영어로 읽기](../en/docs/revisions/revision-2-conditions.md) | [전체 비교·범위](2%EC%B0%A8_%EC%A4%91%EB%A6%BD%EC%9B%90%EC%9D%B8_%EC%97%B0%EC%86%8D%ED%95%99%EC%8A%B5.md) |
| **GPU 처리량 개선** | [자료 폴더](../%ED%9B%84%EC%86%8D%EB%B3%B4%EC%A1%B4/2026-10-30_GPU%EC%B2%98%EB%A6%AC%EB%9F%89) | [상세 설명](versions/gpu-throughput-20261030.md) · [영어로 읽기](../en/docs/revisions/gpu-throughput-20261030.md) | [전체 비교·범위](revision-audit/GPU%EC%B2%98%EB%A6%AC%EB%9F%89.md) |
| **3차 초기 부분 보존** | [자료 폴더](../%ED%9B%84%EC%86%8D%EB%B3%B4%EC%A1%B4/2026-10-30_133824_3%EC%B0%A8%EC%B4%88%EA%B8%B0%EB%B6%80%EB%B6%84) | [상세 설명](versions/3%EC%B0%A8-%EC%B4%88%EA%B8%B0%EB%B6%80%EB%B6%84.md) · [영어로 읽기](../en/docs/revisions/revision-3-early-snapshot.md) | [전체 비교·범위](revision-audit/3%EC%B0%A8.md) |
| **3차** | [자료 폴더](../3%EC%B0%A8) | [상세 설명](versions/3%EC%B0%A8.md) · [영어로 읽기](../en/docs/revisions/revision-3.md) | [전체 비교·범위](revision-audit/3%EC%B0%A8-%EC%9B%90%EA%B2%A9%EB%B3%80%EA%B2%BD.md) |
| **4차** | [자료 폴더](../4%EC%B0%A8) | [상세 설명](versions/4%EC%B0%A8.md) · [영어로 읽기](../en/docs/revisions/revision-4.md) | [전체 비교·범위](revision-audit/3-to-4.md) |
| **5차** | [자료 폴더](../5%EC%B0%A8) | [상세 설명](versions/5%EC%B0%A8.md) · [영어로 읽기](../en/docs/revisions/revision-5.md) | [전체 비교·범위](revision-audit/4-to-5.md) |
| **6차** | [자료 폴더](../6%EC%B0%A8) | [상세 설명](../6%EC%B0%A8/README.md) · [영어로 읽기](../en/docs/revisions/revision-6.md) | [전체 비교·범위](../6%EC%B0%A8/%EC%A0%84%EC%B2%B4%EB%B9%84%EA%B5%90.md) |
| **7차** | [자료 폴더](../7%EC%B0%A8) | [상세 설명](../7%EC%B0%A8/README.md) · [영어로 읽기](../en/docs/revisions/revision-7.md) | [전체 비교·범위](../7%EC%B0%A8/%EC%A0%84%EC%B2%B4%EB%B9%84%EA%B5%90.md) |
| **8차** | [자료 폴더](../8%EC%B0%A8) | [상세 설명](../8%EC%B0%A8/README.md) · [영어로 읽기](../en/docs/revisions/revision-8.md) | [전체 비교·범위](../8%EC%B0%A8/%EC%A0%84%EC%B2%B4%EB%B9%84%EA%B5%90.md) |
| **9차** | [자료 폴더](../9%EC%B0%A8) | [상세 설명](../9%EC%B0%A8/README.md) · [영어로 읽기](../en/docs/revisions/revision-9.md) | [전체 비교·범위](../9%EC%B0%A8/%EC%A0%84%EC%B2%B4%EB%B9%84%EA%B5%90.md) |
| **10차** | [자료 폴더](../10%EC%B0%A8) | [상세 설명](../10%EC%B0%A8/README.md) · [영어로 읽기](../en/docs/revisions/revision-10.md) | [전체 비교·범위](../10%EC%B0%A8/%EC%A0%84%EC%B2%B4%EB%B9%84%EA%B5%90.md) |
| **11차** | [자료 폴더](../11차/) | [GPU10회 완료·fit0·미채택](../11차/README.md) · [영어로 읽기](../en/docs/revisions/revision-11.md)<br>[대시보드 통합](../11차/UI통합_안내.md) | [전체 비교·범위](../11차/전체비교.md)<br>[UI 전용 비교](../11차/UI_전체비교.md) |

11차는 [코드·자료·예산·저장·재로드 상세](../11차/README.md), [원래 10차 이후 전체 비교](../11차/전체비교.md), [이번 안내 보강 기록](changes/2026-11-03_차수별_독립안내.md)을 구분해 읽을 수 있습니다.

새 GPU 실행 없이 고정 공개 결과를 설명하며 원 7 +잔여 2 +대체 1 과 미채택·중지 상태를 보존합니다.

<!-- revision12-pending:start -->

## 12차 · GPU 연구와 가상계좌

**공개 시세 기반 연구와 현물 모의계좌를 분리했습니다.**

기존 본문과 결과는 이전 차수 이력입니다.

| 차수 | 자료 폴더 | 상세 설명 | 직전 비교 |
| :---: | :---: | :---: | :--- |
| **12차** | [소스](../12차/) | [상세](../12차/docs/12차_설명.md) · [영어로 읽기](../en/12차/docs/details.md) | [11차 비교](../12차/docs/11차_비교.md) · [전체 바이트 비교](../12차/전체비교.md) |

완성된 5분봉 30,000개를 수집하고 CUDA 후보 4개를 학습했습니다. 첫 회고 후보는 비용 스트레스에서 탈락하여 미채택했습니다. 그 뒤 수정판의 백엔드24개·화면 로직19개 검사를 통과했으며, 수정판 수익성·상시 운영은 미검증입니다.

실제 시세 단발 판단은 승인 모델 부재로 관망했습니다.

| 수준 | 새 12차 상세 | 같은 수준 비교 | 영문 12차 |
| :--- | :---: | :---: | :---: |
| **레벨 1 · 입문** | [설명](../12차/docs/12차_설명.md#user-content-reading-level-1) | [비교](../12차/docs/11차_비교.md#user-content-reading-level-1) | [영어로 읽기](../en/12차/docs/details.md#user-content-reading-level-1) |
| **레벨 2 · 초급** | [설명](../12차/docs/12차_설명.md#user-content-reading-level-2) | [비교](../12차/docs/11차_비교.md#user-content-reading-level-2) | [영어로 읽기](../en/12차/docs/details.md#user-content-reading-level-2) |
| **레벨 3 · 중급** | [설명](../12차/docs/12차_설명.md#user-content-reading-level-3) | [비교](../12차/docs/11차_비교.md#user-content-reading-level-3) | [영어로 읽기](../en/12차/docs/details.md#user-content-reading-level-3) |
| **레벨 4 · 고급** | [설명](../12차/docs/12차_설명.md#user-content-reading-level-4) | [비교](../12차/docs/11차_비교.md#user-content-reading-level-4) | [영어로 읽기](../en/12차/docs/details.md#user-content-reading-level-4) |
| **레벨 5 · 전문가** | [설명](../12차/docs/12차_설명.md#user-content-reading-level-5) | [비교](../12차/docs/11차_비교.md#user-content-reading-level-5) | [영어로 읽기](../en/12차/docs/details.md#user-content-reading-level-5) |

이 검증에서 실제 주문은 없었습니다. 당시 Docker 연결과 상시 실행은 차단 상태였으며, 수정판의 수익성과 상시 운영은 확인하지 못했습니다. 11차 결과와 STOP 기록은 보존했습니다.
<!-- revision12-pending:end -->

## 13차 운영 화면 · 기존 연구 유지

13차는 12차 연구를 유지하면서 진행 상황과 소요 시간, 제어 상태를 보여 주는 운영 화면을 추가했습니다. 일시정지·재개·중지는 별도 시험 프로세스에서 검증했으며, 실제 연구 작업자에게는 일시정지나 중지 명령을 보내지 않았습니다. 이 페이지는 검증 당시의 동작을 기록합니다.

| 차수 | 폴더 | 상세 | 전체 비교 |
| :---: | :---: | :---: | :---: |
| **13차** | [코드](../13차/) | [다섯 수준 설명](../13차/docs/reading-levels.md) · [영어로 읽기](../13차/en/docs/reading-levels.md) | [전체 비교](../13차/전체비교.md) |
