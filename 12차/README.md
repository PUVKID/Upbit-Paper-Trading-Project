# Upbit 5-Coin Project · 12차

<!-- portfolio-doc-nav:start -->

[프로젝트 개요](../README.md) · [English](../en/12%EC%B0%A8/README.md) · [포트폴리오에서 보기 ↗](https://puvkid.github.io/PUVKID/?lang=ko#project=Upbit-Paper-Trading-Project&view=doc&file=12%EC%B0%A8%2FREADME.md)

[English · this revision](../en/12%EC%B0%A8/docs/details.md) · [레벨 1 입문](../12%EC%B0%A8/docs/12%EC%B0%A8_%EC%84%A4%EB%AA%85.md#user-content-reading-level-1) · [레벨 2 초급](../12%EC%B0%A8/docs/12%EC%B0%A8_%EC%84%A4%EB%AA%85.md#user-content-reading-level-2) · [레벨 3 중급](../12%EC%B0%A8/docs/12%EC%B0%A8_%EC%84%A4%EB%AA%85.md#user-content-reading-level-3) · [레벨 4 고급](../12%EC%B0%A8/docs/12%EC%B0%A8_%EC%84%A4%EB%AA%85.md#user-content-reading-level-4) · [레벨 5 전문가](../12%EC%B0%A8/docs/12%EC%B0%A8_%EC%84%A4%EB%AA%85.md#user-content-reading-level-5)

<!-- portfolio-doc-nav:end -->

공개 시세로 연구하는 GPU 모델과 가상 원금 1,000만 원의 현물 모의계좌입니다.

실제 주문·API 비밀키·텔레그램은 사용하지 않습니다. BTC·SOL·ETH·XRP·DOGE를 대상으로 합니다.

| 영역 | 12차 구현 | 확인된 범위 |
| :---: | :--- | :--- |
| **화면** | Astryx 스타일, 나눔고딕700, 라이트/다크, 자산·학습·자료·거래 화면 | 화면 로직19개 검사, 이전 격리 브라우저27개 검사 |
| **수집** | 요청당 최대200개, 완료5분봉 정렬·중복 제거, 새 자료 누적 | 6,000개 × 5코인 = 30,000개 수집. 50GB 수집 완료가 아님 |
| **학습** | CUDA 전용 XGBoost 수익률 회귀, 후보4개 비교 | 실제 cuda:0 학습 완료. 아래 결과는 수리 전 회고 실험 |
| **검증** | 시간순 구간, 시험·정답 보호, 비용2배, 공통 청산 규칙 | 수정판 백엔드24개 검사 통과. 새 전략의 수익 검증은 미완료 |
| **계좌** | 비용·손절·익절·보유 한도·낙폭 차단·중복 방지 | 실제 ticker로 단발 판단 확인. 승인 모델이 없어 모두 관망, 체결0 |
| **실행** | 수집·연구·계좌 작업을 분리한 서비스 | 상시 실행은 도구 정책에서 차단. Docker 연결 복구도 미완료 |

## 실험 결과

**2026-12-02의 회고 연구에서 GPU 후보4개를 학습했습니다.**

선택된 후보는 비용 스트레스에서 탈락하여 **매매 모델로 채택하지 않았습니다**.

| 수리 전 회고 지표 | 값 | 주의 |
| :---: | ---: | :--- |
| **기본 비용 수익률** | +0.227861% | 실시간 계좌 수익 아님 |
| **최대 낙폭** | 0.434988% | 이 평가 구간에 한정 |
| **비용 스트레스 수익률** | -0.192174% | 당시 가격 불이익 근사 방식 |
| **청산 거래** | 21건 | 회고 평가의 거래 수 |
| **방향 정확도** | 49.895090% | 중첩 표본7,149개, 거래 승률 아님 |

그 뒤 검증·계좌의 청산 규칙, 시험 자료 격리, 잠금과 접속 제한을 수정했습니다. 위 수치를 수정판 성능으로 소급하지 않습니다. 수정판은 새로운 미사용 시험 자료를 기다리며, 최강 모델·100% 정확도·수익·손실 한도를 보장하지 않습니다. 원시 수치는 [실험 요약](실험결과.json)에 보존했습니다.

## 읽기 수준

| 수준 | 설명 | 11차와 비교 |
| :--- | :---: | :---: |
| **LEVEL 1 - Beginner** | [상태와 계좌](docs/12차_설명.md#user-content-reading-level-1) | [핵심 변화](docs/11차_비교.md#user-content-reading-level-1) |
| **LEVEL 2 - Explorer** | [자료와 흐름](docs/12차_설명.md#user-content-reading-level-2) | [구성 변화](docs/11차_비교.md#user-content-reading-level-2) |
| **LEVEL 3 - Practitioner** | [실행과 중단](docs/12차_설명.md#user-content-reading-level-3) | [운영 차이](docs/11차_비교.md#user-content-reading-level-3) |
| **LEVEL 4 - Advanced** | [모델과 위험](docs/12차_설명.md#user-content-reading-level-4) | [검증 차이](docs/11차_비교.md#user-content-reading-level-4) |
| **LEVEL 5 - Expert** | [재현과 한계](docs/12차_설명.md#user-content-reading-level-5) | [증거 비교](docs/11차_비교.md#user-content-reading-level-5) |

[전체 소스 비교](전체비교.md) · [English](../en/12차/README.md)

기존11차의 결과와 STOP은 보존했습니다. 데이터·모델·장부·로그·개인 지침은 공개 묶음에 포함하지 않습니다. 동봉한 CSS로 화면을 실행할 수 있으며, Rust 테마 재생성에는 별도 개발 도구가 필요합니다.
