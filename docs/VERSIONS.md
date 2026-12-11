<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="VERSIONS.md">한국어</a> &nbsp; · &nbsp; <a href="../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=docs%2FVERSIONS.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# 현재 공개 파일과 차수별 변화

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 11차 사전 학습 모델 Zero-Shot 비교

PC 전용 zero-shot GPU10회 완료 후 중지입니다.

원 7 +원 계획 잔여 2 +자료 부족 대체 1이며 원래 10anchor 전부 완료가 아닙니다.

적 합 0·자동 반복 일시 정지·11차 STOP과 기존 6차 pause/7·8차 STOP·5 코인 모의 매매를 유지합니다.

최종 검증·원격 반영은 별도 영수증으로 관리합니다.

[회차별결과](../11차/README.md) · [집계](../11차/실험결과.json) · [보완계획](../11차/실행보완계획.json) · [전체비교](../11차/전체비교.md). 56,320 처리 창 =시장 56,300 +재로드 probe20, validation 방향 표본 28,150개·가중 방향 일치율 49.136767%·벽시계 1,003.807609초입니다. cash7/plain3·기본 비용 거래 3회 모두 손실로 미채택·운용 미적용입니다.

방향 일치율을 3 클래스 정확도·승률로 바꾸거나 회차수익을 누적 합산하지 않으며 후 향·사전 학습 노출 미확인·지평중첩·실호가 비용 한계를 유지합니다.

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 10차 비용 차감 수익 연구와 거래 장부 진단

[10차 결과](../10차/README.md) · [공개 실험 집계](../10차/실험결과.json) · [변경 기록](../10차/변경기록.md) · [전체 비교](../10차/전체비교.md).

업 비트 완료 OHLCV9 시간봉의 실제 CUDA 적합 30회와 저장/재로드 검증을 완료했습니다.

신규 후보는 두 fold의 후속 평가에서 현금 정책 0 거래·0 수익으로 거래 수·순 수익 기준 미달, 미채택입니다.

기존 모델은 학습 노출에 따른 후 향 진단이며 외부 50GB 전체 학습이나 수익 개선을 주장하지 않습니다.

최종 검증과 원격 반영은 별도 영수증으로 관리하며 GPU 성과와 구분합니다.

수익·정확도 100%·낙폭 10% 이내를 보장하지 않으며 이전 차수와 장부를 보존합니다.

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 9차 학습 중지와 거래 모델 재정비

[9차 설명](../9차/README.md) · [변경 기록](../9차/변경기록.md) · [직전 전체 비교](../9차/전체비교.md).

적합 전 중지 표식으로 자동 재학습을 막고 시세 수집·모의매매를 보존합니다.

기존 관측의 과적합 의심 신호를 정리하고 비용 차감 수익·위험과 미사용 시간순 평가를 중심으로 다음 방향을 제안합니다.

새 학습·모델 승격은 없습니다.

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 8차 가중치 연속 추가 학습

[8차 설명](../8차/README.md) · [변경 기록](../8차/변경기록.md) · [전체 비교](../8차/전체비교.md). 고정 학습·튜닝 자료로 기존 가중치를 이어 10회 추가 학습하며 회차별 가중치 변화·저장·재로드를 확인합니다. 독립 평가·수익·매매 적용을 수행했다는 뜻은 아닙니다.

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 7차 사전 학습 시계열 연구

[7차 설명](../7차/README.md) · [변경 기록](../7차/변경기록.md) · [전체 비교](../7차/전체비교.md).

사전 학습 모델의 가중치 연속 추가 학습·독립 평가·연구 상태 API와 PBL 디자인 기반 실제 3D 화면을 추가합니다.

연구 후보를 기존 운용 모델과 구분하고 미검증 수익·정확도를 만들지 않습니다.

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 6차 연속 데이터 연구

[6차 설명](../6차/README.md) · [실제 변경](../6차/변경기록.md) · [전체 비교](../6차/전체비교.md). 초기 연구 이후 새 고유 2GB 단위의 수집·학습·검증을 자동 연결합니다. 기존 요청 대기는 역사적 기록으로 보존하며 모의 매매는 독립 유지합니다.

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 5차 월 경계 누락 복구

[5차](../5차/README.md) · [변경 기록](../5차/변경기록.md) · [전체 비교](../5차/전체비교.md). 최근 분봉 공백을 보완하여 초기 연구를 재개하며 4차 두 트랙 계약과 독립 모의 매매는 유지합니다.

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 4차 두 트랙 연구와 복구

[전체 차수 표](REVISION_INDEX.md) · [4차](../4차/README.md) · [파일별 변경](../4차/변경기록.md) · [전체 비교](../4차/전체비교.md).

**최초 50GB 학습 완료 뒤 사용자 요청을 기다리고 이후 요청마다 새 2GB 수집·학습을 진행합니다.**

모의 매매는 독립 트랙으로 유지합니다. 아래 3차 자 동 재학습 조건은 이전 기록입니다.

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 3차 대용량 자료 연구

보존 대응 표에서 1차·2차의 존재를 확인했고 이번 새 소스는 3차로 분리했습니다. 이전 개인 운영 자료와 구체 비교 미확인 부분은 공개 완료로 주장하지 않습니다. 기존`기본`공개 자료와 로컬 차수 번호를 임의로 대응시키지 않습니다.

| 확인 차수 | 내용과 연결 | 직전 비교 |
| :---: | :--- | :---: |
| **1차·2차** | 개인 운영 자료 포함 압축 원본 로컬 보존, 공개 제외 | 세부비교미확인 |
| **기존 공개 GPU 개선** | [보존커밋](https://github.com/PUVKID/Upbit-Paper-Trading-Project/tree/892f759d1baad8ada8fbdbdd9f801b259dfa586c) | [기존설명](versions/gpu-throughput-20261030.md) |
| **3차** | [폴더](../3차/) · [설명](../3차/README.md) · [파일별추가수정목록](../3차/변경기록.md) | [전체Git차이](https://github.com/PUVKID/Upbit-Paper-Trading-Project/compare/892f759d1baad8ada8fbdbdd9f801b259dfa586c...main) |

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 2026-10-30 추가 개선

기존 `기본` 자료는 기준 커밋 `5d365eeff59b0d6d81607b336f14d238303c57a0`에 보존했습니다. 아래 기존 32개 집계는 그 시점의 기록이며 새 파일 합계로 해석하지 않습니다.

**확인된 개선:** GPU 처리량

**추가·수정 파일:** 수정 `engine.py`, 추가 `tests/test_gpu_throughput.py`, 추가 설계·개선 설명·전체 차이 문서, 수정 README·CHANGELOG·본 색인

**설명:** [변경 설명](versions/gpu-throughput-20261030.md) · [전체 엔진 차이](versions/gpu-throughput-20261030-engine-diff.md)


삭제 파일·새 바이너리·새 의존성은 없습니다. 모델·DB·운영 로그·개인 지침은 공개에서 제외합니다. 큰 엔진 차이에는 기존 반복문을 컨텍스트 내부로 옮긴 들여쓰기도 포함되며 기능 변화와 구분합니다.

| 차수·위치 | 현재 파일 | 추가 경로 | 내용 변경 | 이전에만 존재 |
| :---: | ---: | ---: | ---: | ---: |
| `기본` | 32 | 32 | 0 | 0 |

- **현재 연구 파일 합계**: **32개**. 루트 `README.md`, `CHANGELOG.md`, `.gitignore`와 `docs/` 관리 문서는 집계에서 제외합니다.
- 자료 위치별 파일 구성과 변경 내역을 정리했습니다.
- 추가·변경·이전 경로 수는 파일 비교 결과입니다. 기능 변경은 [README의 구체적인 구현·차수 설명](../README.md)을 함께 확인하세요.
- 제외된 원데이터·모델·인증정보와 관리 문서는 이 표의 대상이 아닙니다.

<a name="-자료별-의미와-근거"></a>

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 자료별 의미와 근거

| 자료 | 실제 경로 | 목적과 내용 | 근거 |
| :---: | :--- | :--- | :---: |
| **[기본](versions/stage-1.md)** | `engine.py` | 시세 수집·연구 결과와 호가 기반 모의체결을 연결하는 코드 묶음입니다. | [자료](../engine.py) |

연구 자료와 관련 코드를 경로별로 정리했습니다.


<a name="-연구개발-자료"></a>

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 연구·개발 자료

| 자료와 안내 | 자료의 성격 | 구체적인 차이와 연결 |
| :---: | :--- | :--- |
| **[기본](versions/stage-1.md)** | 모의거래 코드 | 모의계좌를 이용한 거래 실험을 다룹니다. |

각 안내에는 해당 주장의 파일·함수·노트북 셀 또는 원고 쪽수를 연결했습니다. 위 파일 수 표의 경로 비교와 이 표의 의미 비교는 집계 단위가 다릅니다.

<a name="-보존-시점과-전체-비교"></a>

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 보존 시점과 전체 비교

[모든 차수·보관본](REVISION_AUDIT.md) · [현행 3차 구성](versions/3차.md) · [13:38 초기 부분본](versions/3차-초기부분.md) · [892→efd 전체 원격 차이](revision-audit/3차-원격변경.md) · [제품자료](SOURCE_MATERIALS.md) · [원문 이미지](IMAGE_MATERIALS.md)

**루트 공통 엔진에 연결되는 현행 3차와 초기 13:38 부분 본을 구분합니다.**

기존 초기 GPU 스냅샷과 모든 고유 작업 자료·화면 검증 이미지를 함께 보존합니다.
