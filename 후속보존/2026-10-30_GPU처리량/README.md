<!-- ky-reader:start -->
<p align="center"><a href="../../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="README.md">한국어</a> &nbsp; · &nbsp; <a href="../../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=%ED%9B%84%EC%86%8D%EB%B3%B4%EC%A1%B4%2F2026-10-30_GPU%EC%B2%98%EB%A6%AC%EB%9F%89%2FREADME.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

<a name="-gpu-처리량-개선-독립-안내"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## GPU 처리량 개선 독립 안내

[목적·기능·환경·사용법·결과·전체 비교 →](../../docs/versions/gpu-throughput-20261030.md)

# GPU 처리량 개선 · 2026-10-30

<!-- user-levels:start -->
<details>
<summary><strong>읽기 수준 선택</strong></summary>

| 레벨 | 읽는 목적 |
| :---: | :--- |
| **[LEVEL 1 - Beginner](../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md)** | 목적과 입력·출력을 쉬운 말로 이해하기 |
| **[LEVEL 2 - Explorer](../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md)** | 주요 기능과 전체 처리 흐름 살펴보기 |
| **[LEVEL 3 - Practitioner](../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md)** | 설정·실행 순서와 결과 확인하기 |
| **[LEVEL 4 - Advanced](../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md)** | 구현 선택과 조건·한계 비교하기 |
| **[LEVEL 5 - Expert](../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md)** | 세부 근거와 재현 조건 검토하기 |

</details>
<!-- user-levels:end -->

기존 루트 공개본을 보존하면서 현행 원본의 GPU 처리량 개선 코드를 따로 보관한 스냅샷입니다. 날짜는 변경 확인일이며 새 숫자 차수를 만든 것이 아닙니다.

`engine.py`는 완료 시각 인덱스 조회와 캔들 종료 시각 검증, 시장 안에서의 읽기 전용 학습 행렬 재사용, 최대 한 시장의 특징 선행 준비, 단계별 시간과 실제 파라미터 기록을 포함합니다.

특징 선행 준비는 후보 학습·평가 구간을 합치는 기능이 아닙니다.

실패는 호출자에게 전파하며 CPU 대체 금지·승격·잠금 시험·모의계좌 경계를 유지하는 코드입니다.

기존 공개 본의 대시보드·도구·설정 사본을 함께 보존하고 원본의 새 엔진과 검사 2개를 대조했습니다.  
운영 DB·장부·학습 모델·로그·벤더 번들은 제외했습니다.  
공개 설정은 실행 환경의 원본 운영 설정과 같다고 보증하지 않습니다.  
설치와 실행은 의존성 및 자신의 설정을 준비해야하며 운영 준비가 끝난 배포 판은 아닙니다.

- [설계·실측·한계](docs/2026-10-30_GPU처리량_개선.md)
- [추가 검사](tests/test_gpu_throughput.py)
- [기존 공개본과 전체 차이](../../docs/revision-audit/GPU처리량.md)

원본의 대시보드 검사 첫 문서 문자열에 있던 개인 경로·세션·실패 영수증은 공개 사본에서 제외했습니다.  
그 문서 문자열을 제외한 실행 AST는 원본과 동일한지 검사했습니다.  
이 정리 작업에서는 학습·실제 주문·모의 계좌 초기화를 실행하지 않았습니다.

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 보존 시점 구분

이 보존 본 engine.py의 SHA-256은 `52921c24eb4aa8ea02c7f829a483ad64877cb7c89bb40db42e3f9fde0eed1209`이며 초기 원본 수집 manifest와 일치합니다.

원본 루트는 이후 실제 3차 외부 자료 연결 작업으로 변경되었습니다.  
[3차의 별도 수집 시점](../../3차/README.md)과 구분하며 이 보존본을 계속 바뀌는 최신 운영 소스라고 보증하지 않습니다.
