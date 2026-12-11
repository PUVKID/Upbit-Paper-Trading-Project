<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="README.md">한국어</a> &nbsp; · &nbsp; <a href="../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=13%EC%B0%A8%2FREADME.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Upbit 5-Coin Project · 13차

**화면 후속 수정:** 공통 글꼴·테마·배치를 적용하고 실측 차트와 기존 제어 동작을 유지합니다. [변경 내용과 검증 범위](docs/design-followup.md).

**실행 환경과 공개 코드의 범위**

공개 기준 커밋과 비교하면 12차 `runtime/service.py`의 오류 보고·학습 자식 종료 코드 처리, `runtime/storage.py`의 권한 오류 재시도, `tests/test_recovery.py`가 달라졌습니다. 아래 worker·SHA 보존 설명은 8765 화면 교체 시 실제 실행 중이던 연구 환경에 대한 관측입니다. 공개 코드의 복구 수리를 현재 worker에 재시작·적용했다는 뜻은 아닙니다.

| 영역 | 이번 변경 | 현재 경계 |
| :---: | :--- | :--- |
| **운영 화면** | 기존 주소 `http://127.0.0.1:8765/`에 진행·시간·제어 표시 추가 | 기존 8765에 적용 완료, 실제 PC 화면 확인 |
| **연구** | 12차 수집·GPU 학습·현물 모의판단 유지 | 모델·입력·평가 규칙·성능 변경 없음 |
| **제어** | 전체 서비스 일시정지·같은 프로세스 재개·중지 확인 | 수집·학습·모의판단 모두 멈춤, 자산 강제 청산 없음 |
| **복구** | 완료 GPU 학습 결과의 저장·새 프로세스 복원 시험 | 별도 도구만 준비, 실행 중인 12차에는 미적용 |
| **검토** | 기록된 Python 30/30·Node 14/14 통과 | F1~F8 독립 재검사 PASS, 전체 보장 아님 |

12차를 다시 만들지 않고 **운영 상태를 읽고 제어 범위를 분명하게 보여 주는 화면**을 덧붙입니다. BTC·SOL·ETH·XRP·DOGE 공개 시세와 모의계좌를 다루며 실제 주문을 내지 않습니다.

최강 모델·100% 정확도·수익·손실 상한을 보장하지 않습니다.

[English](en/README.md) · [상세](docs/details.md) · [12차 비교](docs/comparison.md)

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 적용 확인

2026-12-03 07:37 KST 실제 IAB 탭 1에서 제어 상태 `running`·`errors=[]`, 모의판단 주기 950 → 955와 누적 30,705행을 확인했습니다. 연구 PID·생성 시각 및 12차 runtime/server 전체 SHA는 교체 전후 동일했습니다. 실제 다크·라이트 PC 화면을 확인하고 중지 모달은 열었다가 취소했습니다. 실서비스 pause/stop은 보내지 않았으며 실제 제어 동작은 별도 카운터 fixture에서만 시험했습니다. 반응형 CSS 구조는 확인했지만 새 좁은 화면의 브라우저 렌더는 검증하지 않았습니다.

최종 Python 30/30·Node 14/14가 통과했습니다. Node 13/13은 이전 통과 기록이며, 작은 양의 관측 속도를 0으로 반올림하지 않는 표시와 소수점 한 자리 진행률 검사를 RED → GREEN으로 추가했습니다.

백엔드 재시작 없이 실제 8765 화면 새로고침으로 갱신 JS 제공을 확인했습니다.

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 읽기 수준

| 수준 | 읽을 내용 | 같은 수준 비교 |
| :--- | :--- | :---: |
| <a id="reading-level-1"></a>[LEVEL 1 - Beginner](docs/reading-levels.md#reading-level-1) | 화면과 멈춤의 의미 | [비교](docs/comparison.md#reading-level-1) |
| <a id="reading-level-2"></a>[LEVEL 2 - Explorer](docs/reading-levels.md#reading-level-2) | 자료·화면·제어의 연결 | [비교](docs/comparison.md#reading-level-2) |
| <a id="reading-level-3"></a>[LEVEL 3 - Practitioner](docs/reading-levels.md#reading-level-3) | 상태 확인과 사용 순서 | [비교](docs/comparison.md#reading-level-3) |
| <a id="reading-level-4"></a>[LEVEL 4 - Advanced](docs/reading-levels.md#reading-level-4) | 모듈·상태 전이·실패 처리 | [비교](docs/comparison.md#reading-level-4) |
| <a id="reading-level-5"></a>[LEVEL 5 - Expert](docs/reading-levels.md#reading-level-5) | 검사·복구 조건·증거 한계 | [비교](docs/comparison.md#reading-level-5) |

<details>
<summary><strong>확인된 수집·시험·남은 범위</strong></summary>

| 근거 | 관측 | 해석 |
| :---: | :--- | :--- |
| **수집 상태** | 2026-12-03 07:37 KST 관측 자료에 누적 30,705행, 초기 목표 30,000행 | 초기 목표 후에도 계속 수집. 50GB 수집 완료가 아님 |
| **학습 상태** | 새 평가 자료 대기, 완료 후보 0 / 4 | 이전 시험을 재사용하지 않음. 대기 종료 ETA 미확정 |
| **별도 더미 프로세스** | 일시정지 중 카운터 정지, 재개 후 증가, 중지 후 종료 | 일시정지 의도 저장·컨트롤러 재생성 후 유지도 시험 |
| **별도 실제 GPU** | 완료 fit 저장 후 `os._exit(17)` 요청(실제 Windows 종료 -1073740791), 같은 13차 환경의 새 복원 전용 프로세스에서 신규 fit 0·재사용 1·예측 일치 | 합성 입력 직렬화 시험이지 시장 정확도 시험이 아님 |
| **화면 기반** | 후속 공통 글꼴·라이트/다크 배치 적용, Three.js 실측 차트 유지 | 운영 조회만 응답 완료 후 1초 뒤 비중복 예약 |
| **공개 범위** | 코드 역할·집계 결과·사용 제한 | 원시 자료·가중치·계좌·토큰·개인 경로·실제 PID 제외 |

사용자 일시정지·중지는 자동으로 해제하지 않습니다. 중지한 프로세스의 재시작은 지원하지 않으며, 기존 12차 가중치를 새 체크포인트로 복원했다고 주장하지 않습니다. 백엔드 PID 보호를 포함한 지정 항목의 독립 재검사를 통과했습니다. 초기 F1~F8은 수정 뒤 독립 재검사에서 모두 PASS했습니다. F3의 알 수 없는 일시정지 시간은 `None`으로 처리하도록 수정하고 다시 확인했습니다. 이는 해당 검토 항목의 통과이며 전체 무오류·100% 안전 보장은 아닙니다.

</details>

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 차수와 자료

| 차수 | 역할 | 자료 |
| :---: | :--- | :---: |
| **[12차](../12차/)** | 연구 서비스와 기존 화면 자산의 원본 | [기존 설명](../12차/docs/12차_설명.md) |
| **[13차](./)** | 원본 자산 읽기 + 운영 게이트웨이·별도 복구 도구 | [상세](docs/details.md) · [변경 비교](docs/comparison.md) |

새 연구 논문이 없는 운영 화면 변경이므로 논문·PDF를 만들지 않습니다. 기존 읽기 전용 8765 서버만 교체했고 실행 중 연구 작업자·입력은 유지했습니다. 공개 저장소의 12차 복구 보완과 현재 worker 배포 상태는 구분합니다.
