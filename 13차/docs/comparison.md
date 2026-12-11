<!-- ky-reader:start -->
<p align="center"><a href="../../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="comparison.md">한국어</a> &nbsp; · &nbsp; <a href="../../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=13%EC%B0%A8%2Fdocs%2Fcomparison.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# 12차 원본과 13차 게이트웨이 비교

**화면 후속 수정:** 공통 글꼴·테마·배치를 적용하고 실측 차트와 기존 제어 동작을 유지합니다. [변경 내용과 검증 범위](design-followup.md).

**실행 환경과 공개 코드의 범위**

공개 기준 커밋과 비교하면 12차 `runtime/service.py`의 오류 보고·학습 자식 종료 코드 처리, `runtime/storage.py`의 권한 오류 재시도, `tests/test_recovery.py`가 달라졌습니다. 아래 worker·SHA 보존 설명은 8765 화면 교체 시 실제 실행 중이던 연구 환경에 대한 관측입니다. 공개 코드의 복구 수리를 현재 worker에 재시작·적용했다는 뜻은 아닙니다.

| 범위 | 보존 | 추가 |
| :---: | :--- | :--- |
| **연구** | 12차 작업자·입력·평가 정책 | 성능 변경 없음 |
| **화면** | 후속 글꼴·테마 배치와 기존 실측 차트 | 운영 줄 |
| **안전 경계** | 기존 사용자 정지·STOP 의도 | 대상 결합 제어·별도 복구 도구 |

[첫 화면](../README.md) · [상세](details.md) · [English](../en/docs/comparison.md)

<a id="reading-level-1"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

| 항목 | 12차 원본 | 13차 추가 |
| :---: | :--- | :--- |
| **화면** | 자산·학습·자료·거래 화면 | 같은 화면에 운영 줄 추가 |
| **주소** | 읽기 전용 8765 | 같은 주소 게이트웨이 적용 완료 |
| **멈춤** | 기존 서비스·STOP 동작 | 전체 일시정지·동일 프로세스 재개·중지 확인 |

모델을 더 강하게 만든 차수가 아닙니다. 수집·학습·모의판단 전체가 멈추며 보유 자산을 팔지 않습니다. 종료 뒤 재시작 기능은 없습니다.

[같은 수준 설명](reading-levels.md#reading-level-1) · [같은 수준 12차](../../12차/docs/12차_설명.md#reading-level-1) · [English](../en/docs/comparison.md#reading-level-1)

<a id="reading-level-2"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

| 흐름 | 12차 소유 | 13차 연결 |
| :---: | :--- | :--- |
| **시세·연구·계좌** | 원래 작업자가 수행 | 상태 읽기, 작업자는 그대로 |
| **글꼴·테마·차트** | 기존 정적 자산과 실측 Three.js | 읽기 제공·오버레이 주입, 코드 복제 없음 |
| **수집량** | 초기 목표 30,000행, 이후 누적 | 목표 기여량과 실제 총량 분리 표시 |
| **학습 대기** | 새 holdout 필요 | 대기 이유 표시, 가짜 ETA 없음 |

현재 관측 총량은 30,705행으로 초기 목표보다 많습니다. 50GB 완료나 모델 성능 향상을 뜻하지 않습니다.

[같은 수준 설명](reading-levels.md#reading-level-2) · [같은 수준 12차](../../12차/docs/12차_설명.md#reading-level-2) · [English](../en/docs/comparison.md#reading-level-2)

<a id="reading-level-3"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

| 운영 | 12차 기반 | 13차 사용 계약 |
| :---: | :--- | :--- |
| **조회** | 저장 상태·기존 화면 | 운영 API 응답 후 1초 비중복 예약 |
| **제어** | 서비스와 학습 자식 | 확인된 인스턴스만 제어, 실패·오래된 응답이면 잠금 |
| **중지** | STOP을 읽는 서비스 | 전체 범위 모달·명시 확인, 자동 재전송 없음 |
| **복구** | 기존 모델·가중치 | 별도 도구 staged, 현재 가중치 복원 주장 없음 |

실제 전환은 읽기 전용 8765 서버만 교체했습니다. 연구 프로세스·생성 시각·12차 runtime/server SHA가 그대로이며 연구 코드·입력·정지 의도를 보존했습니다.

[같은 수준 설명](reading-levels.md#reading-level-3) · [같은 수준 12차](../../12차/docs/12차_설명.md#reading-level-3) · [English](../en/docs/comparison.md#reading-level-3)

<a id="reading-level-4"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

| 설계 | 보존 경계 | 새 처리 |
| :---: | :--- | :--- |
| **자산 제공** | 12차 web을 정본으로 유지 | HTML 응답에 추가 CSS/JS만 연결 |
| **상태** | 연구 revision=12 유지 | dashboard_revision=13과 운영 상태 분리 |
| **인스턴스** | 원래 작업 위치·명령·writer | 생성 시각·자식 확인·요청 제약, F1~F8 재검사 PASS |
| **복구** | 12차 학습 import 변경 없음 | 완료 fit·단계 지문 및 해시 검사 |

사용자 pause/stop을 자동 해제하지 않고 같은 프로세스 resume만 제공합니다. 중간 부스팅 복원·자동 재시작·강제 청산은 추가하지 않았습니다.

[같은 수준 설명](reading-levels.md#reading-level-4) · [같은 수준 12차](../../12차/docs/12차_설명.md#reading-level-4) · [English](../en/docs/comparison.md#reading-level-4)

<a id="reading-level-5"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

| 증거 | 12차 연구와의 관계 | 13차 결론 |
| :--- | :--- | :--- |
| **Python 최종 30/30·Node 14/14 통과 기록** | 기존 전략 수익 재측정 아님 | 당시 기능 검사, 후속 수정 검토와 별도 |
| **실제 더미 제어** | 연구 작업자 대신 별도 프로세스 | pause/resume/stop·정지 의도 유지 확인 |
| **실제 GPU probe** | 합성 자료, 시장 holdout 평가 아님 | 완료 fit 저장·종료 후 새 프로세스 신규 0·재사용 1·예측 일치 |
| **배포·승인** | 원본 연구는 그대로 | 게이트웨이 적용·F1~F8 재검사 PASS, 검증 범위는 한정 |

두 차수의 수익률·정확도를 새로 순위 매기지 않습니다. 기존 가중치에 체크포인트 복구 계약을 소급하지 않습니다.

[같은 수준 설명](reading-levels.md#reading-level-5) · [같은 수준 12차](../../12차/docs/12차_설명.md#reading-level-5) · [English](../en/docs/comparison.md#reading-level-5)

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 추가·수정·삭제

| 구분 | 자료 | 범위 |
| :---: | :--- | :--- |
| **추가** | `controls.py`, `gateway.py`, `checkpoints.py` | 제어·화면 제공·별도 완료 fit 재사용 |
| **추가** | `switch_dashboard.py`, `web/operations.js`, `web/operations.css` | 제한된 서버 교체 설계·운영 오버레이 |
| **추가** | `tests/`, `web/operations.test.cjs` | 단위·더미 실프로세스·별도 GPU 시험 |
| **추가** | 13차 한·영 README와 각 언어 문서 3개 | 상태·비교·완전한 다섯 읽기 수준 |
| **공개 코드 수정** | 오버레이의 자산 복제는 필요 없음 | 12차 복구 처리 2파일·회귀 검사 1파일 보완. 실행 중 worker 적용과 구분 |
| **원본 삭제** | 없음 | 연구·입력·모델·계좌·STOP 보존 |

이 문서는 구성·동작 비교이며 불변 바이트 전체 diff나 릴리스 manifest를 대신하지 않습니다. 새 논문·PDF는 없습니다. 공개 문서에는 원시 자료·가중치·개인 경로·실제 PID를 넣지 않습니다.

문서 편집은 서버 전환·제어·커밋·게시를 수행하지 않습니다.

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 초기 검토와 최종 확인

초기 F1~F8은 수정 뒤 독립 재검사에서 모두 PASS했습니다. F3의 알 수 없는 일시정지 시간은 `None`으로 처리하도록 수정하고 다시 확인했습니다. 이는 해당 검토 항목의 통과이며 전체 무오류·100% 안전 보장은 아닙니다.


<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 실제 확인 범위

2026-12-03 07:37 KST 실제 IAB 탭 1에서 제어 상태 `running`·`errors=[]`, 모의판단 주기 950 → 955와 누적 30,705행을 확인했습니다. 연구 PID·생성 시각 및 12차 runtime/server 전체 SHA는 교체 전후 동일했습니다. 실제 다크·라이트 PC 화면을 확인하고 중지 모달은 열었다가 취소했습니다. 실서비스 pause/stop은 보내지 않았으며 실제 제어 동작은 별도 카운터 fixture에서만 시험했습니다. 반응형 CSS 구조는 확인했지만 새 좁은 화면의 브라우저 렌더는 검증하지 않았습니다.

최종 Python 30/30·Node 14/14가 통과했습니다. Node 13/13은 이전 통과 기록이며, 작은 양의 관측 속도를 0으로 반올림하지 않는 표시와 소수점 한 자리 진행률 검사를 RED → GREEN으로 추가했습니다.

백엔드 재시작 없이 실제 8765 화면 새로고침으로 갱신 JS 제공을 확인했습니다.
