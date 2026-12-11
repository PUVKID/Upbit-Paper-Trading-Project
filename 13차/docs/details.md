<!-- ky-reader:start -->
<p align="center"><a href="../../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="details.md">한국어</a> &nbsp; · &nbsp; <a href="../../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=13%EC%B0%A8%2Fdocs%2Fdetails.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# 13차 상세

**화면 후속 수정:** 공통 글꼴·테마·배치를 적용하고 실측 차트와 기존 제어 동작을 유지합니다. [변경 내용과 검증 범위](design-followup.md).

**실행 환경과 공개 코드의 범위**

공개 기준 커밋과 비교하면 12차 `runtime/service.py`의 오류 보고·학습 자식 종료 코드 처리, `runtime/storage.py`의 권한 오류 재시도, `tests/test_recovery.py`가 달라졌습니다. 아래 worker·SHA 보존 설명은 8765 화면 교체 시 실제 실행 중이던 연구 환경에 대한 관측입니다. 공개 코드의 복구 수리를 현재 worker에 재시작·적용했다는 뜻은 아닙니다.

| 구성 | 실제 역할 | 하지 않는 일 |
| :--- | :--- | :--- |
| `gateway.py` | 12차 상태와 정적 화면을 읽고 운영 API·오버레이 제공 | 연구 작업자 시작·모델 변경·원본 자산 복제 |
| `controls.py` | 대상 인스턴스 확인, 제어 의도 저장, pause/resume/stop | 임의 PID 제어·자동 재개·종료 뒤 재시작 |
| `checkpoints.py` | 완료 fit·단계 산출물의 조건과 해시 검증 | 실행 중인 12차 연결·미완료 부스팅 복원 |
| `web/operations.js`, `operations.css` | 운영 줄·진행 바·시간·중지 모달 추가 | 연구 작업자·제어 API·실측 차트의 교체 |
| `switch_dashboard.py` | 확인된 기존 읽기 전용 8765 서버만 교체 완료 | 이번 문서 작업에서 실행·배포하지 않음 |

[첫 화면](../README.md) · [English](../en/docs/details.md)  
[LEVEL 1](reading-levels.md#reading-level-1) · [LEVEL 2](reading-levels.md#reading-level-2) · [LEVEL 3](reading-levels.md#reading-level-3) · [LEVEL 4](reading-levels.md#reading-level-4) · [LEVEL 5](reading-levels.md#reading-level-5)

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 상태와 시간

| 표시 | 계산·조건 | 제한 |
| :---: | :--- | :--- |
| **학습 진행** | 완료 후보 / 전체 후보 | 부스팅 라운드 비율이 아님 |
| **수집 진행** | `goal_rows / target_rows`, 별도로 총 `rows` | 초기 준비율이지 무기한 수집 완료율이 아님 |
| **ETA** | 유한 작업, 같은 run의 증가 관측 최소 3개, 양의 속도 중앙값 | 대기·중지·오류·초기 목표 달성 뒤에는 미확정 |
| **예상 종료** | 관측 속도로 추정, KST·Asia/Seoul 표시 | 확정 약속 아님 |
| **용량** | 현재 자료 파일 크기 합, MB/GB/TB 표시 | 목표 용량·학습 지식량이 아님 |
| **일시정지 시간** | 저장한 누적 시간과 현재 정지 구간 | 재개 후 정지 전 속도 표본을 이어 쓰지 않음 |

수집 기록 시각 2026-12-03 07:37 KST의 상태 자료는 누적 30,705행, 초기 기여 30,000 / 30,000행이었습니다. 수집은 계속되며 학습은 새 holdout(후보 선택에 쓰지 않은 평가 구간) 표본을 기다립니다.

그 기다림의 종료 시각을 만들지 않습니다.

운영 조회는 응답 종료 후 1초 뒤 다음 요청을 예약합니다. 진행 중 조회는 겹치지 않으며 조회·제어 요청은 8초에 시간 초과 처리합니다. 운영 응답이 10초 넘게 오래되거나 조회가 실패하면 제어를 잠그고 ETA를 미확정으로 표시합니다.

서버의 작업 관측 신선도 기준 30초와 화면의 운영 응답 기준 10초는 서로 다른 기준입니다.

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 제어 계약

| 동작 | 적용 범위 | 사용자에게 필요한 구분 |
| :---: | :--- | :--- |
| **일시정지** | 수집·학습·모의판단 전체 서비스와 확인된 학습 자식 | 학습만 멈추고 계좌 판단은 계속하는 기능 아님 |
| **재개** | 일시정지한 동일 프로세스 인스턴스 | 종료한 서비스 새 기동과 다름 |
| **중지** | 명시 확인 후 STOP 의도 저장, 서비스 종료 요청 | 즉시 종료 보장·자산 강제 청산 아님 |
| **상태 변화·불확실 응답** | 최신 상태 재조회, 제어 제한 | 자동 재전송·사용자 의도 자동 해제 없음 |

컨트롤러는 작업 위치·명령·writer 잠금과 생성 시각을 바탕으로 대상을 묶고, 확인되지 않은 자식이나 변경된 인스턴스에는 명령을 거부하도록 구현합니다. 정확한 loopback Host/Origin, 토큰, 인스턴스, 요청 ID와 중지 확인을 검사합니다.

PID 보호를 포함한 F1~F8 지정 검토는 수정 후 독립 재검사를 통과했으며 모든 상황의 안전을 보장하지 않습니다. 사용자 중지는 자동 재개로 덮지 않습니다.

일시정지 중에도 시장 가격은 변하며 위험 판단과 가상 청산도 멈춥니다.

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 복구와 검사

| 근거 | 확인된 결과 | 넘지 못한 범위 |
| :--- | :--- | :--- |
| **기록된 Python 검사** | 최종 30 / 30, 종료 0 | 후속 수정 전체 승인이나 장기 운영 증거 아님 |
| **기록된 Node 검사** | 최종 14 / 14, 종료 0 | 모의 DOM, 실제 브라우저·배포 증거 아님 |
| **별도 실제 더미 프로세스** | 정지 중 카운터 불변, 재개 후 증가, 중지 후 종료 0 | 실제 연구 작업자에 제어 명령을 보낸 시험 아님 |
| **일시정지 저장** | 컨트롤러를 다시 만들어도 paused 유지 | 종료한 연구 프로세스 복원 아님 |
| **실제 GPU 별도 시험** | 완료 학습 저장 → `os._exit(17)` 요청·실제 Windows 비정상 종료 -1073740791 → 새 프로세스 신규 fit 0·재사용 1·예측 일치 | 합성 입력의 직렬화 검증, 시장 예측 정확도 아님 |

기록된 검사 명령은 13차 루트 기준 `python -B -X utf8 -m unittest discover -s tests -p 'test_*.py' -v`와 `node --test web/operations.test.cjs`입니다. 문서 편집 중 재실행한 결과로 표시하지 않습니다. 최종 전달된 결과는 Python 30/30·Node 14/14, 각각 종료 0이며 문서 담당자의 재실행 증거와 구분합니다.

복구 도구는 입력 배열의 형태·자료형·해시, 구간, 설정, seed, 전처리, 코드, Python·XGBoost·GPU 환경을 묶습니다. 완료 모델 UBJ와 전처리, 단계 산출물 해시를 저장하고 완료 기록과 포인터를 원자 갱신합니다. 조건 변경은 별도 결과로 구분하고 손상·불완전 기록은 거부합니다. 완료된 fit만 재사용하며 진행 중 부스팅은 복원하지 않습니다. 현재 게이트웨이는 checkpoint를 `staged`로 표시하고 실제 12차 신규·재사용 횟수는 미확인으로 둡니다.

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 초기 검토 이력과 해결

| 초기 항목 | 발견한 문제 | 최종 확인 |
| :---: | :--- | :--- |
| **F1** | 재개 완료 전 running 저장 | 수정 후 독립 재검사 PASS |
| **F2** | 롤백 중 오류로 남은 대상 복구 생략 | 수정 후 독립 재검사 PASS |
| **F3** | 정지 의도 저장 전 중단·잔류 명령 잠금 | 수정 후 독립 재검사 PASS; 알 수 없는 정지 시간 `None` 처리도 재확인 |
| **F4** | STOP과 제어 의도 저장의 부분 실패 | 수정 후 독립 재검사 PASS |
| **F5** | 빈 단계 지문으로 재사용 허용 | 수정 후 독립 재검사 PASS |
| **F6** | 지문 계산 뒤 가변 입력 변경 | 수정 후 독립 재검사 PASS |
| **F7** | 교체 시작 실패의 롤백 누락 | 수정 후 독립 재검사 PASS |
| **F8** | 준비 응답과 새 서버 소유권 결합 부족 | 수정 후 독립 재검사 PASS |

초기에는 이 여덟 항목 때문에 적용을 보류했습니다. 수정 후 독립 검증은 모두 PASS이며 현재 미해결 FAIL로 표시하지 않습니다. 최초 Python 15개 → 후속 18개 → 최종 30개, Node 이전 13개 → 최종 14개 통과를 구분해 보존합니다.

중간 ETA 검사 실패 후 수정·재검사 통과 이력도 최종 성공으로 덮어 지우지 않습니다. 이는 지정 사례의 확인이지 전체 무오류·100% 보장이 아닙니다.

최종 Python 30/30·Node 14/14가 통과했습니다. Node 13/13은 이전 통과 기록이며, 작은 양의 관측 속도를 0으로 반올림하지 않는 표시와 소수점 한 자리 진행률 검사를 RED → GREEN으로 추가했습니다.

백엔드 재시작 없이 실제 8765 화면 새로고침으로 갱신 JS 제공을 확인했습니다.

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## GPU 저장·복원 이력

| 단계 | 실제 결과 | 해석 |
| :---: | :--- | :--- |
| **이전 교차 환경 시도** | DLL 경로 등 환경 지문 변경으로 이전 캐시 미선택; 옛 probe가 새 합성 fit을 수행한 뒤 단계 산출물 없음으로 실패 | 조건 불일치 시 캐시 거부는 정상이나, 복원만 의도한 경로가 학습한 것은 별도 실패 |
| **최종 코드 저장** | 완료 GPU fit·전처리·단계 산출물 저장, 신규 fit 1 | 저장 완료와 프로세스 종료 결과는 별개 |
| **의도적 종료** | `os._exit(17)`을 요청했으나 실제 Windows 비정상 종료 코드는 -1073740791 | 정상 종료 17 또는 깔끔한 종료 PASS로 기록하지 않음 |
| **같은 13차 환경의 새 프로세스** | 복원 전용 실행 종료 0, 신규 fit 0·재사용 1·`prediction_match=true` | 합성 입력의 저장·복원 일치; 시장 정확도 아님 |
| **복원 전용 보호** | `reuse_only`가 일치하는 완료 기록이 없으면 모델 생성 전에 거부 | 복원 실패를 새 학습으로 바꾸지 않음 |

엄격한 복원에는 입력·구간·설정·seed·전처리·코드와 DLL 경로를 포함한 런타임 지문의 일치, 완료 모델·단계 기록 및 해시 검사가 필요합니다. 환경이 다르면 이전 캐시를 복원했다고 주장하지 않습니다.

실패 이력은 보존하며 현재 12차 가중치에 새 계약을 소급하지 않습니다.

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 실제 적용과 남은 범위

**기존 주소 8765에 게이트웨이를 실제 적용했으며 교체 대상은 기존 읽기 전용 서버뿐이었습니다.**

기존 소스·입력·STOP·장부·모델은 초기화하지 않았고 연구 작업자는 12차에 그대로 남았습니다.

2026-12-03 07:37 KST 실제 IAB 탭 1에서 제어 상태 `running`·`errors=[]`, 모의판단 주기 950 → 955와 누적 30,705행을 확인했습니다. 연구 PID·생성 시각 및 12차 runtime/server 전체 SHA는 교체 전후 동일했습니다. 실제 다크·라이트 PC 화면을 확인하고 중지 모달은 열었다가 취소했습니다. 실서비스 pause/stop은 보내지 않았으며 실제 제어 동작은 별도 카운터 fixture에서만 시험했습니다. 반응형 CSS 구조는 확인했지만 새 좁은 화면의 브라우저 렌더는 검증하지 않았습니다.

현재 체크포인트 도구는 여전히 12차 학습에 연결되지 않았습니다. 종료한 PID의 재시작은 지원하지 않습니다. 이번 적용은 실제 주문이나 새 모델 성능 실험이 아닙니다.

이 문서 담당자는 제공된 최종 적용·독립 검증 사실을 반영했으며 해당 시험·전환을 직접 재실행하지 않았습니다. 원격 게시 완료 주장도 아닙니다.

원시 자료·가중치·계좌·로그·개인 경로·실제 PID·비공개 지침은 공개하지 않습니다. 새 논문이나 PDF는 없습니다.

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 수준별 상세 연결

<a id="reading-level-1"></a>

### LEVEL 1 - Beginner

**화면의 수집량과 남은 시간은 서로 다른 뜻입니다.**

전체 일시정지는 계좌 판단까지 멈추지만 자산을 팔지 않습니다.

[완전한 같은 수준 설명](reading-levels.md#reading-level-1) · [같은 수준 비교](comparison.md#reading-level-1)

<a id="reading-level-2"></a>

### LEVEL 2 - Explorer

**12차 상태를 게이트웨이가 읽고 운영 줄이 표시합니다.**

복구 도구는 이 실행 경로와 분리되어 있습니다.

[완전한 같은 수준 설명](reading-levels.md#reading-level-2) · [같은 수준 비교](comparison.md#reading-level-2)

<a id="reading-level-3"></a>

### LEVEL 3 - Practitioner

**관측 시각과 제어 대상을 확인한 뒤 사용합니다.**

중지 뒤 재시작을 재개 버튼으로 할 수 없습니다.

[완전한 같은 수준 설명](reading-levels.md#reading-level-3) · [같은 수준 비교](comparison.md#reading-level-3)

<a id="reading-level-4"></a>

### LEVEL 4 - Advanced

**표시와 명령의 상태 경쟁, 인스턴스 변경, 오래된 응답은 별도로 다룹니다.**

독립 재검사 통과를 검증 범위 밖의 보장으로 확대하지 않습니다.

[완전한 같은 수준 설명](reading-levels.md#reading-level-4) · [같은 수준 비교](comparison.md#reading-level-4)

<a id="reading-level-5"></a>

### LEVEL 5 - Expert

**단위검사·별도 실제 프로세스·합성 GPU 직렬화·배포를 다른 증거로 평가해야 합니다.**

완료 fit 재사용을 시장 성능으로 해석하지 않습니다.

[완전한 같은 수준 설명](reading-levels.md#reading-level-5) · [같은 수준 비교](comparison.md#reading-level-5)
