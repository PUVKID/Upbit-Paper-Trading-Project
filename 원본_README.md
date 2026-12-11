<!-- ky-reader:start -->
<p align="center"><a href="README.md"><img src="assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="%EC%9B%90%EB%B3%B8_README.md">한국어</a> &nbsp; · &nbsp; <a href="en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=%EC%9B%90%EB%B3%B8_README.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# 모의 투자 스튜디오

<!-- user-levels:start -->
<details>
<summary><strong>읽기 수준 선택</strong></summary>

| 레벨 | 읽는 목적 |
| :---: | :--- |
| **[LEVEL 1 - Beginner](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md)** | 목적과 입력·출력을 쉬운 말로 이해하기 |
| **[LEVEL 2 - Explorer](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md)** | 주요 기능과 전체 처리 흐름 살펴보기 |
| **[LEVEL 3 - Practitioner](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md)** | 설정·실행 순서와 결과 확인하기 |
| **[LEVEL 4 - Advanced](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md)** | 구현 선택과 조건·한계 비교하기 |
| **[LEVEL 5 - Expert](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md)** | 세부 근거와 재현 조건 검토하기 |

</details>
<!-- user-levels:end -->

단일 실행 위치는 `.`이며 기존 `2026` 컨테이너의 `/workspace/2026/Upbit 5-Coin Project`에 그대로 연결됩니다. 별도 연구 컨테이너나 실행 폴더를 만들지 않습니다. 이전 위치의 고유 내용과 검증 이력은 `보존자료`에 있습니다.

운영 중인 SQLite는 같은 도커 Linux 환경 안에서만 읽고 씁니다.

Windows 호스트 Python과 도커가 동일 DB/WAL을 동시에 열지 않습니다.

호스트 점검은 JSON·HTTP만 사용합니다.

복구·일관성 백 업·데이터 검사도 도커 내부에서 수행하며 활성 DB 파일의 단순 복사 본을 정상 백업으로 간주하지 않습니다. 2026-10-26 혼합 접근 이후 입출력/손상 오류가 발생한 이력을 보존했습니다.

최신 승인(2026-10-26): 가상 원금 합계 10,000,000원으로 BTC·SOL·ETH·XRP·DOGE 다섯 코인을 운용합니다.

계좌 시작 시각은 2026-10-26 15:28:27 한국 시각(06:28:27 UTC)이며 GPU 학습과 공개 시세 가상 매매를 종료 기한 없이 동시에 처리합니다.

실제 주문·인증 키·공매도·레버리지·알림은 사용하지 않습니다.

성과와 거래 횟수를 보장하거나 거래를 강제하지 않습니다.

대시보드 주소는 http://127.0.0.1:8765 입니다.

수집·과거 이력 탐색·GPU 학습·가상 매매·웹 서버는 기존 2026 안의 프로젝트 프로세스로 실행합니다.

호스트는 로컬 전용 읽기 게이트웨이만 담당합니다. `work`의 시세·모델·같은 원금의 계좌 장부를 이어 사용합니다.

이전 25,000,000 원 장부나 `paper_only`가 정확히 true가 아닌 장부는 복원을 거부하며 원금을 몰래 덮어쓰지 않습니다.

운용 부적격인 legacy 또는 미검증 모델은 승격 비교에서 제외하고 현금 보유 수익률 0을 기준으로 삼습니다.

새 후보의 비용 차감 수익·위험 조정 수익 양수 및 최소 완료 거래 증거 하한은 유지합니다.

검증된 v2 운용 모델과의 기존 확률·거래 비교는 유지합니다.

최적화 학습률 eta는 실제 학습 인자에서 기록하며 예측 확률·매매 임계값·후보 진행률이나 달성 성능이 아닙니다.

기록 없는 값은 미기록으로 표시합니다.

2차는 성공한 학습·연구 회 차 다음에 고정 휴식 없이 다음 후보를 실행합니다. 기존 900초 대기는 사용하지 않습니다. 실제 데이터 읽기·특성 계산·GPU 적합·평가 시간은 필요하며 API 속도 제한과 장애 재시도 간격은 유지합니다.

GPU 사용률 100%나 반복 횟수에 비례한 수익 개선을 보장하지 않습니다.

중립 쏠림은 예측 분포·라벨 분포·확률 분위수·매매 후보별 비용과 기각 이유로 구분합니다. 무거래 기준 선은 남겨 두며 거래 수를 채우려고 주문하지 않습니다. 19~20일 UTC 잠금 시험은 이미 소비됐으므로 반복 평가하지 않습니다.

새 후보의 시간 순 연구 구간과 운용 모델의 실제 적용 여부를 구분해서 표시합니다.

`execution_probe.py`는 별도 진단 계좌에서 공개 호가의 매수·매도 경로만 검사합니다. `work/reports/execution_probe.json` 결과는 본 계좌의 거래·수익과 합치지 않습니다. 이 진단은 모델이 수익을 냈다는 증거가 아닙니다.

운용 검증은 5분마다 SQLite 무결성·기본 봉 최신성·완성 모델의 GPU 학습 근거·현물 잔고·예약 전 체결 여부를 점검합니다. 결과는 `work/service/health_result.json`에 기록합니다. 이 검사는 코드의 독립 검증이나 실제 수익 검증을 대신하지 않습니다.

<img src="assets/ky/section.svg" width="46" height="5" alt=""/>

## 운영

이 폴더에서 `운영.ps1`을 실행합니다. 인자를 생략하면 현재 상태를 조회합니다.

```powershell
.\운영.ps1 start
.\운영.ps1 status
.\운영.ps1 stop
```

웹 화면 연결은 다음 명령으로 실행합니다. 기존 2026의 외부 포트를 바꾸거나 컨테이너를 재시작하지 않습니다.

```powershell
.\운영.ps1 serve
```

학습 및 계좌 설정은 `engine-config.json`, 작업 주기와 시작 시각은 `service.json`입니다.

프로젝트 의존성은 2026 안의 `.venv`에 분리합니다.

운영 도구는 2026의 기존 표식과 정확한 D 드라이브 마운트를 검사하고 해당 프로젝트의 감독 프로세스만 시작·정지합니다.

다른 프로젝트와 2026 자체를 정지하거나 삭제하지 않습니다.

<img src="assets/ky/section.svg" width="46" height="5" alt=""/>

## 실제 기록

- `work/data/candles.sqlite3`: 완료된 UTC 캔들, 과거 이력 커서, API 요청 속도 공유 제어.
- `work/data/summary.json`: 다섯 코인·아홉 시간봉의 실제 저장 통계.
- `work/models/versions`: 학습 회차별 완성 모델과 명세. 기존 버전 보존.
- `work/reports/experiments`: 실제 데이터 기반 실험 결과. 검증과 최종 잠금 시험을 구분.
- `work/service`: 작업 상태, GPU 장치 전체 실측값, 순환 운영 로그.
- `work/paper`: 실시간 모의계좌와 거래 장부. 학습용 백테스트와 분리.

저장 이력은 계속 증가합니다.

학습도 수집된 이력에 따라 확장하며, 메모리 보호를 위해 코인당 기본 봉 최대 2,000,000개·각 원 시 시간봉 최대 8,000,000개를 한 번에 읽도록 설정했습니다.

이는 실행 기간 제한이 아니며 현재 시장의 장기 이력을 포함하도록 설정한 자원 상한입니다.

향후 이 상한에 도달하면 실제 메모리 사용량을 검토한 뒤 확장해야 합니다.

<img src="assets/ky/section.svg" width="46" height="5" alt=""/>

## 평가 해석

**정확도 95%는 목표입니다.**

대시보드의 전체 표본 정확도·클래스 분포·다수 클래스 기준선·Macro F1·Balanced accuracy를 함께 확인합니다. 무거래나 특정 표본만 고른 조건부 정확도를 전체 성능으로 표시하지 않습니다.

과거 시험 기간을 반복 튜닝에 재사용하지 않도록 감사 기록을 남깁니다.

모의체결은 현재 업비트 공개호가 잔량을 소비하는 방식으로 부분체결을 반영합니다.

수수료는 매수·매도 각각 0.05%, 추가 슬리피지는 각각 0.05%로 설정한 모의 가정입니다.

실제 계정별 수수료 확인을 위해 인증계좌에 접근하지 않습니다.

현금 보유와 거래 보류도 운용 결과에 포함하며, 손실 억제 설정은 수익이나 손실 한도를 보장하지 않습니다.

모든 코인 합계 최대 투자 비중은 초기 원금의 50%, 코인당 최대 12.5%입니다. 일일 손실 1.5%에 도달하면 신규 매수를 막되 기존 보유분의 매도·손절은 계속 처리합니다.

평가금액에는 청산 비용을 반영합니다.

컴퓨터·도커·프로젝트 감독 프로세스가 실행 중이어야 지속 운용됩니다. 컨테이너 재시작 뒤에는 프로젝트 시작과 로컬 게이트웨이 실행을 확인해야 합니다. 예약 알림 두 건은 사용자 요청에 따라 일시중지했습니다.
