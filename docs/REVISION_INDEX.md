<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="REVISION_INDEX.md">한국어</a> &nbsp; · &nbsp; <a href="../en/docs/REVISION_INDEX.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=docs%2FREVISION_INDEX.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

<a name="️-차수별-독립-프로젝트-안내"></a>

# 차수별 독립 프로젝트 안내

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 11차 화면 통합 안내

현재 조회 UI를 [11차 대시보드](../11차/대시보드/)에 실제 파일로 통합했습니다. 연구의 유효10회·추가 학습0·미채택·STOP과 원래 비교는 보존합니다. UI만 별도 새 차수로 게시하지 않습니다.

[다섯 수준 통합 설명](../11차/UI통합_안내.md) · [UI 전용 전체 비교](../11차/UI_전체비교.md) · [공개 변경 기록](changes/2026-11-26_11차_UI통합.md)

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 11차 사전 학습 모델 Zero-Shot 비교

유효 GPU 비교 10회는 원 7회 +원 계획 잔여 2회 +자료 부족 대체 1회입니다.

추가 학습 0회·완료 후 중지·기존 5 코인 모의 매매 유지를 구분합니다. 56,320 처리 창은 시장 예측 56,300 창과 재로 드 확인 20개이며, 후속 평가 28,150 방향 표본의 가중 일 치율은 49.136767%입니다.

현금 7회·거래 발생 3회 모두 기본 비용에서 손실로 신규 후보를 적용하지 않았습니다.

방향 일치율을 승률로 바꾸거나 회차수익을 연속 계좌의 누적으로 합산하지 않습니다.

[회차별 결과](../11차/README.md) · [집계](../11차/실험결과.json) · [보완 계획](../11차/실행보완계획.json) · [전체 비교](../11차/전체비교.md)

[프로젝트 첫 화면](../README.md)에서 전체 구현을 읽고 아래에서 실제 차수·최종본·부분 자료를 선택할 수 있습니다. 각 상세 페이지에는 해당 코드·설정·자료 종류에 맞는 기능·사용 조건·실제 관측과 전체 비교를 연결했습니다.

| 차수·자료 | 자료 폴더·원본 | 상세 설명 | 직전 비교·범위 |
| :---: | :--- | :--- | :--- |
| **로컬 1차·2차 보존** | [확인 범위](versions/) | [원본 보존과 공개 제외](versions/local-history.md) | [세부 비교 미확인 근거](versions/local-history.md) |
| **기존 공개 기본** | [자료 폴더](materials/001-stage-1) · [원본 파일](../engine.py) | [상세 설명](materials/001-stage-1/README.md) | [전체 비교·범위](versions/stage-1.md) |
| **2차 조건 문서** | [자료 폴더](.) | [상세 설명](2%EC%B0%A8_%EC%A4%91%EB%A6%BD%EC%9B%90%EC%9D%B8_%EC%97%B0%EC%86%8D%ED%95%99%EC%8A%B5.md) | [전체 비교·범위](2%EC%B0%A8_%EC%A4%91%EB%A6%BD%EC%9B%90%EC%9D%B8_%EC%97%B0%EC%86%8D%ED%95%99%EC%8A%B5.md) |
| **GPU 처리량 개선** | [자료 폴더](../%ED%9B%84%EC%86%8D%EB%B3%B4%EC%A1%B4/2026-10-30_GPU%EC%B2%98%EB%A6%AC%EB%9F%89) | [상세 설명](versions/gpu-throughput-20261030.md) | [전체 비교·범위](revision-audit/GPU%EC%B2%98%EB%A6%AC%EB%9F%89.md) |
| **3차 초기 부분 보존** | [자료 폴더](../%ED%9B%84%EC%86%8D%EB%B3%B4%EC%A1%B4/2026-10-30_133824_3%EC%B0%A8%EC%B4%88%EA%B8%B0%EB%B6%80%EB%B6%84) | [상세 설명](versions/3%EC%B0%A8-%EC%B4%88%EA%B8%B0%EB%B6%80%EB%B6%84.md) | [전체 비교·범위](revision-audit/3%EC%B0%A8.md) |
| **3차** | [자료 폴더](../3%EC%B0%A8) | [상세 설명](versions/3%EC%B0%A8.md) | [전체 비교·범위](revision-audit/3%EC%B0%A8-%EC%9B%90%EA%B2%A9%EB%B3%80%EA%B2%BD.md) |
| **4차** | [자료 폴더](../4%EC%B0%A8) | [상세 설명](versions/4%EC%B0%A8.md) | [전체 비교·범위](revision-audit/3-to-4.md) |
| **5차** | [자료 폴더](../5%EC%B0%A8) | [상세 설명](versions/5%EC%B0%A8.md) | [전체 비교·범위](revision-audit/4-to-5.md) |
| **6차** | [자료 폴더](../6%EC%B0%A8) | [상세 설명](../6%EC%B0%A8/README.md) | [전체 비교·범위](../6%EC%B0%A8/%EC%A0%84%EC%B2%B4%EB%B9%84%EA%B5%90.md) |
| **7차** | [자료 폴더](../7%EC%B0%A8) | [상세 설명](../7%EC%B0%A8/README.md) | [전체 비교·범위](../7%EC%B0%A8/%EC%A0%84%EC%B2%B4%EB%B9%84%EA%B5%90.md) |
| **8차** | [자료 폴더](../8%EC%B0%A8) | [상세 설명](../8%EC%B0%A8/README.md) | [전체 비교·범위](../8%EC%B0%A8/%EC%A0%84%EC%B2%B4%EB%B9%84%EA%B5%90.md) |
| **9차** | [자료 폴더](../9%EC%B0%A8) | [상세 설명](../9%EC%B0%A8/README.md) | [전체 비교·범위](../9%EC%B0%A8/%EC%A0%84%EC%B2%B4%EB%B9%84%EA%B5%90.md) |
| **10차** | [자료 폴더](../10%EC%B0%A8) | [상세 설명](../10%EC%B0%A8/README.md) | [전체 비교·범위](../10%EC%B0%A8/%EC%A0%84%EC%B2%B4%EB%B9%84%EA%B5%90.md) |
| **11차** | [자료 폴더](../11차/) | [GPU10회 완료·fit0·미채택](../11차/README.md)<br>[대시보드 통합](../11차/UI통합_안내.md) | [전체 비교·범위](../11차/전체비교.md)<br>[UI 전용 비교](../11차/UI_전체비교.md) |

11차는 [코드·자료·예산·저장·재로드 상세](../11차/README.md), [원래 10차 이후 전체 비교](../11차/전체비교.md), [이번 안내 보강 기록](changes/2026-11-03_차수별_독립안내.md)을 구분해 읽을 수 있습니다.

새 GPU 실행 없이 고정 공개 결과를 설명하며 원 7 +잔여 2 +대체 1 과 미채택·중지 상태를 보존합니다.


<!-- revision12-pending:start -->

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 12차 · GPU 연구와 가상계좌

**공개 시세 기반 연구와 현물 모의계좌를 분리했습니다.**

기존 본문과 결과는 이전 차수 이력입니다.

| 차수 | 자료 폴더 | 상세 설명 | 직전 비교 |
| :---: | :---: | :---: | :--- |
| **12차** | [소스](../12차/) | [상세](../12차/docs/12차_설명.md) | [11차 비교](../12차/docs/11차_비교.md) · [전체 바이트 비교](../12차/전체비교.md) |

완료5분봉30,000개를 수집하고 CUDA 후보4개를 학습했습니다. 첫 회고 후보는 비용 스트레스에서 탈락하여 미채택했습니다. 그 뒤 수정판의 백엔드24개·화면 로직19개 검사를 통과했으며, 수정판 수익성·상시 운영은 미검증입니다.

실제 시세 단발 판단은 승인 모델 부재로 관망했습니다.

| 수준 | 새 12차 상세 | 같은 수준 비교 |
| :--- | :---: | :---: |
| **LEVEL 1 - Beginner** | [설명](../12차/docs/12차_설명.md#reading-level-1) | [비교](../12차/docs/11차_비교.md#reading-level-1) |
| **LEVEL 2 - Explorer** | [설명](../12차/docs/12차_설명.md#reading-level-2) | [비교](../12차/docs/11차_비교.md#reading-level-2) |
| **LEVEL 3 - Practitioner** | [설명](../12차/docs/12차_설명.md#reading-level-3) | [비교](../12차/docs/11차_비교.md#reading-level-3) |
| **LEVEL 4 - Advanced** | [설명](../12차/docs/12차_설명.md#reading-level-4) | [비교](../12차/docs/11차_비교.md#reading-level-4) |
| **LEVEL 5 - Expert** | [설명](../12차/docs/12차_설명.md#reading-level-5) | [비교](../12차/docs/11차_비교.md#reading-level-5) |

실제 주문은 없습니다. Docker 연결과 상시 실행은 차단 상태로 확인됐으며, 연구 완료를 운영·수익 보장으로 해석하지 않습니다. 11차 결과·STOP은 보존했습니다.
<!-- revision12-pending:end -->


<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 13차 운영 화면 · 기존 연구 유지

| 차수 | 폴더 | 상세 | 전체 비교 |
| :---: | :---: | :---: | :---: |
| **13차** | [코드](../13차/) | [다섯 수준 설명](../13차/docs/reading-levels.md) | [전체 비교](../13차/전체비교.md) |
