# 12차 문서 탐색 전체 비교

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>


**Baseline**: `44f31d18e6403307e5e0ab2f5a66d385df98a417`. 이 비교 파일 자체는 제외합니다.

~~~~~diff
diff --git "a/12\354\260\250/README.md" "b/12\354\260\250/README.md"
index 32fb0e5..3a43cf5 100644
--- "a/12\354\260\250/README.md"
+++ "b/12\354\260\250/README.md"
@@ -29,11 +29,11 @@
 
 | 수준 | 설명 | 11차와 비교 |
 |---|---|---|
-| LEVEL 1 - Beginner | [상태와 계좌](docs/12차_설명.md#user-content-reading-level-1) | [핵심 변화](docs/11차_비교.md#user-content-reading-level-1) |
-| LEVEL 2 - Explorer | [자료와 흐름](docs/12차_설명.md#user-content-reading-level-2) | [구성 변화](docs/11차_비교.md#user-content-reading-level-2) |
-| LEVEL 3 - Practitioner | [실행과 중단](docs/12차_설명.md#user-content-reading-level-3) | [운영 차이](docs/11차_비교.md#user-content-reading-level-3) |
-| LEVEL 4 - Advanced | [모델과 위험](docs/12차_설명.md#user-content-reading-level-4) | [검증 차이](docs/11차_비교.md#user-content-reading-level-4) |
-| LEVEL 5 - Expert | [재현과 한계](docs/12차_설명.md#user-content-reading-level-5) | [증거 비교](docs/11차_비교.md#user-content-reading-level-5) |
+| LEVEL 1 - Beginner | [상태와 계좌](docs/12차_설명.md#reading-level-1) | [핵심 변화](docs/11차_비교.md#reading-level-1) |
+| LEVEL 2 - Explorer | [자료와 흐름](docs/12차_설명.md#reading-level-2) | [구성 변화](docs/11차_비교.md#reading-level-2) |
+| LEVEL 3 - Practitioner | [실행과 중단](docs/12차_설명.md#reading-level-3) | [운영 차이](docs/11차_비교.md#reading-level-3) |
+| LEVEL 4 - Advanced | [모델과 위험](docs/12차_설명.md#reading-level-4) | [검증 차이](docs/11차_비교.md#reading-level-4) |
+| LEVEL 5 - Expert | [재현과 한계](docs/12차_설명.md#reading-level-5) | [증거 비교](docs/11차_비교.md#reading-level-5) |
 
 [전체 소스 비교](전체비교.md) · [English](../en/12차/README.md)
 
diff --git "a/12\354\260\250/docs/11\354\260\250_\353\271\204\352\265\220.md" "b/12\354\260\250/docs/11\354\260\250_\353\271\204\352\265\220.md"
index 27e7b4e..932c59d 100644
--- "a/12\354\260\250/docs/11\354\260\250_\353\271\204\352\265\220.md"
+++ "b/12\354\260\250/docs/11\354\260\250_\353\271\204\352\265\220.md"
@@ -3,7 +3,9 @@
 두 모델은 자료·평가 조건이 달라 수익률이나 정확도를 직접 순위로 비교할 수 없습니다. 기존11차는 변경하지 않았습니다.
 
 <a id="reading-level-1"></a>
-<details><summary>LEVEL 1 - Beginner · 목적</summary>
+## LEVEL 1 - Beginner · 목적
+
+[같은 수준 안내](../../docs/읽기안내/레벨1.md) · [같은 수준 상세](12차_설명.md#reading-level-1)
 
 | 항목 | 11차 | 12차 |
 |---|---|---|
@@ -11,11 +13,13 @@
 | 화면 | 이전 상태 조회 | 자산·학습·자료·거래 분리, 저장 테마 |
 | 결과 | 미채택 모델 | 첫 후보도 비용 스트레스 탈락, 관망 |
 
-[같은 수준 설명](12차_설명.md#user-content-reading-level-1)
-</details>
+[같은 수준 설명](12차_설명.md#reading-level-1)
+
 
 <a id="reading-level-2"></a>
-<details><summary>LEVEL 2 - Explorer · 자료와 상태</summary>
+## LEVEL 2 - Explorer · 자료와 상태
+
+[같은 수준 안내](../../docs/읽기안내/레벨2.md) · [같은 수준 상세](12차_설명.md#reading-level-2)
 
 | 항목 | 보존한11차 | 새12차 |
 |---|---|---|
@@ -24,11 +28,13 @@
 | 상태 | 과거 기록 | 조회 시각·서비스 시각·학습 상태·채택 여부 분리 |
 | 운영 | 기존 중단 설정 유지 | 상시 기동 차단·Docker 미연결을 표시 |
 
-[같은 수준 설명](12차_설명.md#user-content-reading-level-2)
-</details>
+[같은 수준 설명](12차_설명.md#reading-level-2)
+
 
 <a id="reading-level-3"></a>
-<details><summary>LEVEL 3 - Practitioner · 실행 경계</summary>
+## LEVEL 3 - Practitioner · 실행 경계
+
+[같은 수준 안내](../../docs/읽기안내/레벨3.md) · [같은 수준 상세](12차_설명.md#reading-level-3)
 
 | 항목 | 차이 | 보존/제한 |
 |---|---|---|
@@ -37,11 +43,13 @@
 | 계좌 보호 | 잠금 후 복원, 중복 키 보존 | 오래된 잠금은 확인 전 삭제하지 않음 |
 | 접속 | loopback Host/Origin·비공개 경로 제한 | 주문·원격 제어 API 없음 |
 
-[같은 수준 설명](12차_설명.md#user-content-reading-level-3)
-</details>
+[같은 수준 설명](12차_설명.md#reading-level-3)
+
 
 <a id="reading-level-4"></a>
-<details><summary>LEVEL 4 - Advanced · 모델과 검증</summary>
+## LEVEL 4 - Advanced · 모델과 검증
+
+[같은 수준 안내](../../docs/읽기안내/레벨4.md) · [같은 수준 상세](12차_설명.md#reading-level-4)
 
 | 항목 | 11차 | 수정한12차 |
 |---|---|---|
@@ -51,11 +59,13 @@
 | 전략 | 기존 평가/운영 규칙 | 손절·익절·만기·위험 판단 공유, 정확한 비용2배 |
 | 채택 | 이전 미채택 | 첫 실험도 미채택. 수정판의 새 성능은 미확인 |
 
-[같은 수준 설명](12차_설명.md#user-content-reading-level-4)
-</details>
+[같은 수준 설명](12차_설명.md#reading-level-4)
+
 
 <a id="reading-level-5"></a>
-<details><summary>LEVEL 5 - Expert · 증거와 남은 검증</summary>
+## LEVEL 5 - Expert · 증거와 남은 검증
+
+[같은 수준 안내](../../docs/읽기안내/레벨5.md) · [같은 수준 상세](12차_설명.md#reading-level-5)
 
 | 근거 | 의미 | 비교 한계 |
 |---|---|---|
@@ -65,5 +75,5 @@
 | 같은 가격 흐름 재생 | 검증과 계좌 체결 규칙 일치 확인 | 5분봉으로10초 장중 경로를 복원할 수 없음 |
 | 전체 비교 | 공백·주석·바이너리 해시 포함 | 실행 결과와 별도 소스 증거 |
 
-[전체 소스 비교](../전체비교.md) · [같은 수준 설명](12차_설명.md#user-content-reading-level-5)
-</details>
+[전체 소스 비교](../전체비교.md) · [같은 수준 설명](12차_설명.md#reading-level-5)
+
diff --git "a/12\354\260\250/docs/12\354\260\250_\354\204\244\353\252\205.md" "b/12\354\260\250/docs/12\354\260\250_\354\204\244\353\252\205.md"
index 5353cad..a054f68 100644
--- "a/12\354\260\250/docs/12\354\260\250_\354\204\244\353\252\205.md"
+++ "b/12\354\260\250/docs/12\354\260\250_\354\204\244\353\252\205.md"
@@ -3,7 +3,9 @@
 가상계좌와 연구 결과는 별도입니다. 화면의 조회 성공도 학습·매매 서비스의 실행을 뜻하지 않습니다.
 
 <a id="reading-level-1"></a>
-<details><summary>LEVEL 1 - Beginner · 현재 상태</summary>
+## LEVEL 1 - Beginner · 현재 상태
+
+[같은 수준 안내](../../docs/읽기안내/레벨1.md) · [같은 수준 비교](11차_비교.md#reading-level-1)
 
 | 화면 | 확인할 내용 | 의미 |
 |---|---|---|
@@ -14,11 +16,13 @@
 
 2026-12-02에는 완료5분봉30,000개와 실제 ticker 판단을 확인했습니다. 승인 모델이 없어 관망했으며, 실제 시세의 매수·매도 체결이나 수익을 확인한 것은 아닙니다. 상시 서비스 기동은 차단되어 단발 확인만 수행했습니다. 오래된 관측은 지연 상태로 표시합니다.
 
-[같은 수준 비교](11차_비교.md#user-content-reading-level-1)
-</details>
+[같은 수준 비교](11차_비교.md#reading-level-1)
+
 
 <a id="reading-level-2"></a>
-<details><summary>LEVEL 2 - Explorer · 두 작업 흐름</summary>
+## LEVEL 2 - Explorer · 두 작업 흐름
+
+[같은 수준 안내](../../docs/읽기안내/레벨2.md) · [같은 수준 비교](11차_비교.md#reading-level-2)
 
 | 흐름 | 입력 → 처리 → 출력 | 독립성 |
 |---|---|---|
@@ -30,11 +34,13 @@
 
 5분봉에서15·30·60분 및 더 긴 과거 변화량을 함께 계산합니다. 1분·15분 원시 봉이나 외부50GB 아카이브까지 새로 통합·완료했다고 주장하지 않습니다. 과거 자료로 새 후보를 학습하는 방식이며, 한 모델의 크기나 가중치가 끝없이 커지는 구조는 아닙니다.
 
-[같은 수준 비교](11차_비교.md#user-content-reading-level-2)
-</details>
+[같은 수준 비교](11차_비교.md#reading-level-2)
+
 
 <a id="reading-level-3"></a>
-<details><summary>LEVEL 3 - Practitioner · 실행</summary>
+## LEVEL 3 - Practitioner · 실행
+
+[같은 수준 안내](../../docs/읽기안내/레벨3.md) · [같은 수준 비교](11차_비교.md#reading-level-3)
 
 Python3.12와 CUDA 지원 GPU 환경이 필요합니다. 의존성은 `requirements.txt`를 참고합니다. 화면은 별도로 실행할 수 있습니다.
 
@@ -55,11 +61,13 @@ python -m venv .venv
 
 서버는 loopback만 사용하며 정확한 Host·포트와 Origin을 검사합니다. 주문·시작·재시작·장부 수정 API는 없습니다. Windows 네이티브 CUDA 실험과 Docker 실행은 구분하며, 이번 Docker 엔진 연결은 실패했습니다.
 
-[같은 수준 비교](11차_비교.md#user-content-reading-level-3)
-</details>
+[같은 수준 비교](11차_비교.md#reading-level-3)
+
 
 <a id="reading-level-4"></a>
-<details><summary>LEVEL 4 - Advanced · 모델과 위험</summary>
+## LEVEL 4 - Advanced · 모델과 위험
+
+[같은 수준 안내](../../docs/읽기안내/레벨4.md) · [같은 수준 비교](11차_비교.md#reading-level-4)
 
 | 항목 | 구현 |
 |---|---|
@@ -83,11 +91,13 @@ python -m venv .venv
 
 검증과 계좌는 같은 판단 함수를 사용하고 같은 순회에서 청산 후 재진입하지 않습니다. 다만 과거5분봉 시가와 실시간10초 ticker의 경로는 다르므로 장중 손절·유동성·가격 공백까지 재현한 검증은 아닙니다. 실제 주문 없이 비용을 가정한 모의 체결입니다.
 
-[같은 수준 비교](11차_비교.md#user-content-reading-level-4)
-</details>
+[같은 수준 비교](11차_비교.md#reading-level-4)
+
 
 <a id="reading-level-5"></a>
-<details><summary>LEVEL 5 - Expert · 재현과 한계</summary>
+## LEVEL 5 - Expert · 재현과 한계
+
+[같은 수준 안내](../../docs/읽기안내/레벨5.md) · [같은 수준 비교](11차_비교.md#reading-level-5)
 
 | 근거 | 확인 | 제한 |
 |---|---|---|
@@ -104,5 +114,5 @@ python -m venv .venv
 
 재현에는 최종 소스, 원시 봉 해시·시각, 라이브러리·드라이버, 구간·임계값·비용·모델 해시가 필요합니다. 공개 묶음에는 원시 자료·모델·장부·개인 지침을 포함하지 않으므로 여기의 수치만으로 완전 재현을 주장하지 않습니다. JSON 원값과 수정 전 실험이라는 표식을 보존합니다.
 
-[같은 수준 비교](11차_비교.md#user-content-reading-level-5)
-</details>
+[같은 수준 비교](11차_비교.md#reading-level-5)
+
diff --git a/README.md b/README.md
index 197551f..d6046de 100644
--- a/README.md
+++ b/README.md
@@ -574,11 +574,11 @@ python -m venv .venv
 
 | 수준 | 새 12차 상세 | 같은 수준 비교 |
 |---|---|---|
-| LEVEL 1 - Beginner | [설명](12차/docs/12차_설명.md#user-content-reading-level-1) | [비교](12차/docs/11차_비교.md#user-content-reading-level-1) |
-| LEVEL 2 - Explorer | [설명](12차/docs/12차_설명.md#user-content-reading-level-2) | [비교](12차/docs/11차_비교.md#user-content-reading-level-2) |
-| LEVEL 3 - Practitioner | [설명](12차/docs/12차_설명.md#user-content-reading-level-3) | [비교](12차/docs/11차_비교.md#user-content-reading-level-3) |
-| LEVEL 4 - Advanced | [설명](12차/docs/12차_설명.md#user-content-reading-level-4) | [비교](12차/docs/11차_비교.md#user-content-reading-level-4) |
-| LEVEL 5 - Expert | [설명](12차/docs/12차_설명.md#user-content-reading-level-5) | [비교](12차/docs/11차_비교.md#user-content-reading-level-5) |
+| LEVEL 1 - Beginner | [설명](12차/docs/12차_설명.md#reading-level-1) | [비교](12차/docs/11차_비교.md#reading-level-1) |
+| LEVEL 2 - Explorer | [설명](12차/docs/12차_설명.md#reading-level-2) | [비교](12차/docs/11차_비교.md#reading-level-2) |
+| LEVEL 3 - Practitioner | [설명](12차/docs/12차_설명.md#reading-level-3) | [비교](12차/docs/11차_비교.md#reading-level-3) |
+| LEVEL 4 - Advanced | [설명](12차/docs/12차_설명.md#reading-level-4) | [비교](12차/docs/11차_비교.md#reading-level-4) |
+| LEVEL 5 - Expert | [설명](12차/docs/12차_설명.md#reading-level-5) | [비교](12차/docs/11차_비교.md#reading-level-5) |
 
 실제 주문은 없습니다. Docker 연결과 상시 실행은 차단 상태로 확인됐으며, 연구 완료를 운영·수익 보장으로 해석하지 않습니다. 11차 결과·STOP은 보존했습니다.
 <!-- revision12-pending:end -->
diff --git a/docs/REVISION_INDEX.md b/docs/REVISION_INDEX.md
index 8e86e90..380f94b 100644
--- a/docs/REVISION_INDEX.md
+++ b/docs/REVISION_INDEX.md
@@ -56,11 +56,11 @@
 
 | 수준 | 새 12차 상세 | 같은 수준 비교 |
 |---|---|---|
-| LEVEL 1 - Beginner | [설명](../12차/docs/12차_설명.md#user-content-reading-level-1) | [비교](../12차/docs/11차_비교.md#user-content-reading-level-1) |
-| LEVEL 2 - Explorer | [설명](../12차/docs/12차_설명.md#user-content-reading-level-2) | [비교](../12차/docs/11차_비교.md#user-content-reading-level-2) |
-| LEVEL 3 - Practitioner | [설명](../12차/docs/12차_설명.md#user-content-reading-level-3) | [비교](../12차/docs/11차_비교.md#user-content-reading-level-3) |
-| LEVEL 4 - Advanced | [설명](../12차/docs/12차_설명.md#user-content-reading-level-4) | [비교](../12차/docs/11차_비교.md#user-content-reading-level-4) |
-| LEVEL 5 - Expert | [설명](../12차/docs/12차_설명.md#user-content-reading-level-5) | [비교](../12차/docs/11차_비교.md#user-content-reading-level-5) |
+| LEVEL 1 - Beginner | [설명](../12차/docs/12차_설명.md#reading-level-1) | [비교](../12차/docs/11차_비교.md#reading-level-1) |
+| LEVEL 2 - Explorer | [설명](../12차/docs/12차_설명.md#reading-level-2) | [비교](../12차/docs/11차_비교.md#reading-level-2) |
+| LEVEL 3 - Practitioner | [설명](../12차/docs/12차_설명.md#reading-level-3) | [비교](../12차/docs/11차_비교.md#reading-level-3) |
+| LEVEL 4 - Advanced | [설명](../12차/docs/12차_설명.md#reading-level-4) | [비교](../12차/docs/11차_비교.md#reading-level-4) |
+| LEVEL 5 - Expert | [설명](../12차/docs/12차_설명.md#reading-level-5) | [비교](../12차/docs/11차_비교.md#reading-level-5) |
 
 실제 주문은 없습니다. Docker 연결과 상시 실행은 차단 상태로 확인됐으며, 연구 완료를 운영·수익 보장으로 해석하지 않습니다. 11차 결과·STOP은 보존했습니다.
 <!-- revision12-pending:end -->
diff --git a/docs/changes/2026-12-02_revision12-navigation.md b/docs/changes/2026-12-02_revision12-navigation.md
new file mode 100644
index 0000000..5159971
--- /dev/null
+++ b/docs/changes/2026-12-02_revision12-navigation.md
@@ -0,0 +1,11 @@
+# 12차 문서 탐색 보완
+
+| 위치 | 수정 |
+|---|---|
+| 영문 첫 화면 | LEVEL 1~5 버튼과 선택표를 영어 안내에 연결 |
+| 12차 상세·직전 비교 | 다섯 수준을 보이는 제목으로 구성해 선택한 본문으로 바로 이동 |
+| 수준별 이동 | 한글·영문 각각 같은 수준의 안내·상세·비교를 왕복 |
+
+학습·가상계좌 코드, 원시 실험 수치, 이전 차수와 STOP은 보존했습니다. 첫 후보 미채택·수정판 수익 미검증·상시 실행 미완료라는 상태도 동일합니다.
+
+[전체 비교](2026-12-02_revision12-navigation-full.md)
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md"
index 001b3ea..1c8afc1 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md"
@@ -1588,13 +1588,13 @@ python -m venv .venv
 
 | 차수 | 자료 폴더 | 상세 설명 | 직전 비교 |
 |---|---|---|---|
-| 12차 | [소스](../../12차/) | [상세](../../12차/docs/12차_설명.md#user-content-reading-level-1) | [11차 비교](../../12차/docs/11차_비교.md#user-content-reading-level-1) · [전체 바이트 비교](../../12차/전체비교.md) |
+| 12차 | [소스](../../12차/) | [상세](../../12차/docs/12차_설명.md#reading-level-1) | [11차 비교](../../12차/docs/11차_비교.md#reading-level-1) · [전체 바이트 비교](../../12차/전체비교.md) |
 
 완료5분봉30,000개를 수집하고 CUDA 후보4개를 학습했습니다. 첫 회고 후보는 비용 스트레스에서 탈락하여 미채택했습니다. 그 뒤 수정판의 백엔드24개·화면 로직19개 검사를 통과했으며, 수정판 수익성·상시 운영은 미검증입니다. 실제 시세 단발 판단은 승인 모델 부재로 관망했습니다.
 
 | 수준 | 새 12차 상세 | 같은 수준 비교 |
 |---|---|---|
-| LEVEL 1 - Beginner | [설명](../../12차/docs/12차_설명.md#user-content-reading-level-1) | [비교](../../12차/docs/11차_비교.md#user-content-reading-level-1) |
+| LEVEL 1 - Beginner | [설명](../../12차/docs/12차_설명.md#reading-level-1) | [비교](../../12차/docs/11차_비교.md#reading-level-1) |
 
 실제 주문은 없습니다. Docker 연결과 상시 실행은 차단 상태로 확인됐으며, 연구 완료를 운영·수익 보장으로 해석하지 않습니다. 11차 결과·STOP은 보존했습니다.
 <!-- revision12-pending:end -->
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md"
index 1536f6d..d0d9f84 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md"
@@ -2006,13 +2006,13 @@ python -m venv .venv
 
 | 차수 | 자료 폴더 | 상세 설명 | 직전 비교 |
 |---|---|---|---|
-| 12차 | [소스](../../12차/) | [상세](../../12차/docs/12차_설명.md#user-content-reading-level-2) | [11차 비교](../../12차/docs/11차_비교.md#user-content-reading-level-2) · [전체 바이트 비교](../../12차/전체비교.md) |
+| 12차 | [소스](../../12차/) | [상세](../../12차/docs/12차_설명.md#reading-level-2) | [11차 비교](../../12차/docs/11차_비교.md#reading-level-2) · [전체 바이트 비교](../../12차/전체비교.md) |
 
 완료5분봉30,000개를 수집하고 CUDA 후보4개를 학습했습니다. 첫 회고 후보는 비용 스트레스에서 탈락하여 미채택했습니다. 그 뒤 수정판의 백엔드24개·화면 로직19개 검사를 통과했으며, 수정판 수익성·상시 운영은 미검증입니다. 실제 시세 단발 판단은 승인 모델 부재로 관망했습니다.
 
 | 수준 | 새 12차 상세 | 같은 수준 비교 |
 |---|---|---|
-| LEVEL 2 - Explorer | [설명](../../12차/docs/12차_설명.md#user-content-reading-level-2) | [비교](../../12차/docs/11차_비교.md#user-content-reading-level-2) |
+| LEVEL 2 - Explorer | [설명](../../12차/docs/12차_설명.md#reading-level-2) | [비교](../../12차/docs/11차_비교.md#reading-level-2) |
 
 실제 주문은 없습니다. Docker 연결과 상시 실행은 차단 상태로 확인됐으며, 연구 완료를 운영·수익 보장으로 해석하지 않습니다. 11차 결과·STOP은 보존했습니다.
 <!-- revision12-pending:end -->
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
index 2abdfe8..5538093 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
@@ -1856,13 +1856,13 @@ python -m venv .venv
 
 | 차수 | 자료 폴더 | 상세 설명 | 직전 비교 |
 |---|---|---|---|
-| 12차 | [소스](../../12차/) | [상세](../../12차/docs/12차_설명.md#user-content-reading-level-3) | [11차 비교](../../12차/docs/11차_비교.md#user-content-reading-level-3) · [전체 바이트 비교](../../12차/전체비교.md) |
+| 12차 | [소스](../../12차/) | [상세](../../12차/docs/12차_설명.md#reading-level-3) | [11차 비교](../../12차/docs/11차_비교.md#reading-level-3) · [전체 바이트 비교](../../12차/전체비교.md) |
 
 완료5분봉30,000개를 수집하고 CUDA 후보4개를 학습했습니다. 첫 회고 후보는 비용 스트레스에서 탈락하여 미채택했습니다. 그 뒤 수정판의 백엔드24개·화면 로직19개 검사를 통과했으며, 수정판 수익성·상시 운영은 미검증입니다. 실제 시세 단발 판단은 승인 모델 부재로 관망했습니다.
 
 | 수준 | 새 12차 상세 | 같은 수준 비교 |
 |---|---|---|
-| LEVEL 3 - Practitioner | [설명](../../12차/docs/12차_설명.md#user-content-reading-level-3) | [비교](../../12차/docs/11차_비교.md#user-content-reading-level-3) |
+| LEVEL 3 - Practitioner | [설명](../../12차/docs/12차_설명.md#reading-level-3) | [비교](../../12차/docs/11차_비교.md#reading-level-3) |
 
 실제 주문은 없습니다. Docker 연결과 상시 실행은 차단 상태로 확인됐으며, 연구 완료를 운영·수익 보장으로 해석하지 않습니다. 11차 결과·STOP은 보존했습니다.
 <!-- revision12-pending:end -->
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
index 7017010..f3e38fb 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
@@ -1910,13 +1910,13 @@ python -m venv .venv
 
 | 차수 | 자료 폴더 | 상세 설명 | 직전 비교 |
 |---|---|---|---|
-| 12차 | [소스](../../12차/) | [상세](../../12차/docs/12차_설명.md#user-content-reading-level-4) | [11차 비교](../../12차/docs/11차_비교.md#user-content-reading-level-4) · [전체 바이트 비교](../../12차/전체비교.md) |
+| 12차 | [소스](../../12차/) | [상세](../../12차/docs/12차_설명.md#reading-level-4) | [11차 비교](../../12차/docs/11차_비교.md#reading-level-4) · [전체 바이트 비교](../../12차/전체비교.md) |
 
 완료5분봉30,000개를 수집하고 CUDA 후보4개를 학습했습니다. 첫 회고 후보는 비용 스트레스에서 탈락하여 미채택했습니다. 그 뒤 수정판의 백엔드24개·화면 로직19개 검사를 통과했으며, 수정판 수익성·상시 운영은 미검증입니다. 실제 시세 단발 판단은 승인 모델 부재로 관망했습니다.
 
 | 수준 | 새 12차 상세 | 같은 수준 비교 |
 |---|---|---|
-| LEVEL 4 - Advanced | [설명](../../12차/docs/12차_설명.md#user-content-reading-level-4) | [비교](../../12차/docs/11차_비교.md#user-content-reading-level-4) |
+| LEVEL 4 - Advanced | [설명](../../12차/docs/12차_설명.md#reading-level-4) | [비교](../../12차/docs/11차_비교.md#reading-level-4) |
 
 실제 주문은 없습니다. Docker 연결과 상시 실행은 차단 상태로 확인됐으며, 연구 완료를 운영·수익 보장으로 해석하지 않습니다. 11차 결과·STOP은 보존했습니다.
 <!-- revision12-pending:end -->
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md"
index 851bcc4..049c647 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md"
@@ -2010,13 +2010,13 @@ python -m venv .venv
 
 | 차수 | 자료 폴더 | 상세 설명 | 직전 비교 |
 |---|---|---|---|
-| 12차 | [소스](../../12차/) | [상세](../../12차/docs/12차_설명.md#user-content-reading-level-5) | [11차 비교](../../12차/docs/11차_비교.md#user-content-reading-level-5) · [전체 바이트 비교](../../12차/전체비교.md) |
+| 12차 | [소스](../../12차/) | [상세](../../12차/docs/12차_설명.md#reading-level-5) | [11차 비교](../../12차/docs/11차_비교.md#reading-level-5) · [전체 바이트 비교](../../12차/전체비교.md) |
 
 완료5분봉30,000개를 수집하고 CUDA 후보4개를 학습했습니다. 첫 회고 후보는 비용 스트레스에서 탈락하여 미채택했습니다. 그 뒤 수정판의 백엔드24개·화면 로직19개 검사를 통과했으며, 수정판 수익성·상시 운영은 미검증입니다. 실제 시세 단발 판단은 승인 모델 부재로 관망했습니다.
 
 | 수준 | 새 12차 상세 | 같은 수준 비교 |
 |---|---|---|
-| LEVEL 5 - Expert | [설명](../../12차/docs/12차_설명.md#user-content-reading-level-5) | [비교](../../12차/docs/11차_비교.md#user-content-reading-level-5) |
+| LEVEL 5 - Expert | [설명](../../12차/docs/12차_설명.md#reading-level-5) | [비교](../../12차/docs/11차_비교.md#reading-level-5) |
 
 실제 주문은 없습니다. Docker 연결과 상시 실행은 차단 상태로 확인됐으며, 연구 완료를 운영·수익 보장으로 해석하지 않습니다. 11차 결과·STOP은 보존했습니다.
 <!-- revision12-pending:end -->
diff --git "a/en/12\354\260\250/README.md" "b/en/12\354\260\250/README.md"
index 3891441..a6706ad 100644
--- "a/en/12\354\260\250/README.md"
+++ "b/en/12\354\260\250/README.md"
@@ -17,11 +17,11 @@ The repaired implementation passed 24 backend and 19 UI-logic tests; the five in
 
 | Level | Details | Comparison |
 |---|---|---|
-| LEVEL 1 - Beginner | [Account and status](docs/details.md#user-content-reading-level-1) | [Purpose](docs/comparison.md#user-content-reading-level-1) |
-| LEVEL 2 - Explorer | [Data flows](docs/details.md#user-content-reading-level-2) | [Architecture](docs/comparison.md#user-content-reading-level-2) |
-| LEVEL 3 - Practitioner | [Operation](docs/details.md#user-content-reading-level-3) | [Boundaries](docs/comparison.md#user-content-reading-level-3) |
-| LEVEL 4 - Advanced | [Model and risk](docs/details.md#user-content-reading-level-4) | [Validation](docs/comparison.md#user-content-reading-level-4) |
-| LEVEL 5 - Expert | [Evidence and limits](docs/details.md#user-content-reading-level-5) | [Reproducibility](docs/comparison.md#user-content-reading-level-5) |
+| LEVEL 1 - Beginner | [Account and status](docs/details.md#reading-level-1) | [Purpose](docs/comparison.md#reading-level-1) |
+| LEVEL 2 - Explorer | [Data flows](docs/details.md#reading-level-2) | [Architecture](docs/comparison.md#reading-level-2) |
+| LEVEL 3 - Practitioner | [Operation](docs/details.md#reading-level-3) | [Boundaries](docs/comparison.md#reading-level-3) |
+| LEVEL 4 - Advanced | [Model and risk](docs/details.md#reading-level-4) | [Validation](docs/comparison.md#reading-level-4) |
+| LEVEL 5 - Expert | [Evidence and limits](docs/details.md#reading-level-5) | [Reproducibility](docs/comparison.md#reading-level-5) |
 
 [Korean](../../12차/README.md) · [Full source comparison](../../12차/전체비교.md)
 
diff --git "a/en/12\354\260\250/docs/comparison.md" "b/en/12\354\260\250/docs/comparison.md"
index 4f0e6a1..8663d87 100644
--- "a/en/12\354\260\250/docs/comparison.md"
+++ "b/en/12\354\260\250/docs/comparison.md"
@@ -3,7 +3,9 @@
 The datasets, targets and periods differ. Accuracy and return figures are not directly comparable rankings. Revision11 is preserved.
 
 <a id="reading-level-1"></a>
-<details><summary>LEVEL 1 - Beginner · Purpose</summary>
+## LEVEL 1 - Beginner · Purpose
+
+[Same-level guide](../../docs/읽기안내/레벨1.md) · [Same-level details](details.md#reading-level-1)
 
 | Area | Revision11 | Revision12 |
 |---|---|---|
@@ -11,11 +13,13 @@ The datasets, targets and periods differ. Accuracy and return figures are not di
 | UI | Earlier status viewer | Assets, learning, data and trade views |
 | Approval | Previous model not adopted | First new candidate also rejected; held cash |
 
-[Same-level details](details.md#user-content-reading-level-1)
-</details>
+[Same-level details](details.md#reading-level-1)
+
 
 <a id="reading-level-2"></a>
-<details><summary>LEVEL 2 - Explorer · Data and state</summary>
+## LEVEL 2 - Explorer · Data and state
+
+[Same-level guide](../../docs/읽기안내/레벨2.md) · [Same-level details](details.md#reading-level-2)
 
 | Area | Preserved11 | New12 |
 |---|---|---|
@@ -24,11 +28,13 @@ The datasets, targets and periods differ. Accuracy and return figures are not di
 | State | Historical observations | Request time, service time, research and approval separated |
 | Operation | Earlier pause preserved | Continuous-launch and Docker failures disclosed |
 
-[Same-level details](details.md#user-content-reading-level-2)
-</details>
+[Same-level details](details.md#reading-level-2)
+
 
 <a id="reading-level-3"></a>
-<details><summary>LEVEL 3 - Practitioner · Boundaries</summary>
+## LEVEL 3 - Practitioner · Boundaries
+
+[Same-level guide](../../docs/읽기안내/레벨3.md) · [Same-level details](details.md#reading-level-3)
 
 | Area | Change | Limit |
 |---|---|---|
@@ -37,11 +43,13 @@ The datasets, targets and periods differ. Accuracy and return figures are not di
 | Account | Restore after lock, persistent decision keys | Verify owner before clearing a stale lock |
 | HTTP | Loopback Host/Origin checks | No order or worker-control API |
 
-[Same-level details](details.md#user-content-reading-level-3)
-</details>
+[Same-level details](details.md#reading-level-3)
+
 
 <a id="reading-level-4"></a>
-<details><summary>LEVEL 4 - Advanced · Validation</summary>
+## LEVEL 4 - Advanced · Validation
+
+[Same-level guide](../../docs/읽기안내/레벨4.md) · [Same-level details](details.md#reading-level-4)
 
 | Area | Revision11 | Repaired12 |
 |---|---|---|
@@ -51,11 +59,13 @@ The datasets, targets and periods differ. Accuracy and return figures are not di
 | Exits/costs | Earlier evaluation/operation rules | Shared stop/take/horizon/risk decisions; exact double-rate costs |
 | Approval | No previous promotion | First candidate rejected; new strategy score unverified |
 
-[Same-level details](details.md#user-content-reading-level-4)
-</details>
+[Same-level details](details.md#reading-level-4)
+
 
 <a id="reading-level-5"></a>
-<details><summary>LEVEL 5 - Expert · Evidence</summary>
+## LEVEL 5 - Expert · Evidence
+
+[Same-level guide](../../docs/읽기안내/레벨5.md) · [Same-level details](details.md#reading-level-5)
 
 | Evidence | Meaning | Limit |
 |---|---|---|
@@ -65,5 +75,5 @@ The datasets, targets and periods differ. Accuracy and return figures are not di
 | Same-quote replay | Matching paper/evaluation decision fills | Does not reconstruct ten-second paths from five-minute bars |
 | Full source comparison | Comments, whitespace and binary hashes | Separate from execution evidence |
 
-[Full comparison](../../../12차/전체비교.md) · [Same-level details](details.md#user-content-reading-level-5)
-</details>
+[Full comparison](../../../12차/전체비교.md) · [Same-level details](details.md#reading-level-5)
+
diff --git "a/en/12\354\260\250/docs/details.md" "b/en/12\354\260\250/docs/details.md"
index 6d0f703..2e6f8d1 100644
--- "a/en/12\354\260\250/docs/details.md"
+++ "b/en/12\354\260\250/docs/details.md"
@@ -3,7 +3,9 @@
 Research completion, model approval, quote observation and continuous operation are different states.
 
 <a id="reading-level-1"></a>
-<details><summary>LEVEL 1 - Beginner · Account and status</summary>
+## LEVEL 1 - Beginner · Account and status
+
+[Same-level guide](../../docs/읽기안내/레벨1.md) · [Same-level comparison](comparison.md#reading-level-1)
 
 | View | Meaning | Caution |
 |---|---|---|
@@ -14,11 +16,13 @@ Research completion, model approval, quote observation and continuous operation
 
 On December2,2026, completed candles and single actual-quote paper decisions were checked. No model was approved, so the account held cash and had no fills. Continuous launch was blocked. Stale observations are labelled rather than presented as live operation.
 
-[Same-level comparison](comparison.md#user-content-reading-level-1)
-</details>
+[Same-level comparison](comparison.md#reading-level-1)
+
 
 <a id="reading-level-2"></a>
-<details><summary>LEVEL 2 - Explorer · Independent flows</summary>
+## LEVEL 2 - Explorer · Independent flows
+
+[Same-level guide](../../docs/읽기안내/레벨2.md) · [Same-level comparison](comparison.md#reading-level-2)
 
 | Flow | Processing | Dependency |
 |---|---|---|
@@ -30,11 +34,13 @@ The ticker loop uses a ten-second interval. Initial preparation targets6,000 com
 
 Features combine multiple lookback scales, including15/30/60-minute changes, from five-minute candles. This is not a claim that new raw one-minute/15-minute feeds or a50GB external archive were integrated. Each study trains new candidates from retained history; a single neural model is not continually growing in size.
 
-[Same-level comparison](comparison.md#user-content-reading-level-2)
-</details>
+[Same-level comparison](comparison.md#reading-level-2)
+
 
 <a id="reading-level-3"></a>
-<details><summary>LEVEL 3 - Practitioner · Run and stop</summary>
+## LEVEL 3 - Practitioner · Run and stop
+
+[Same-level guide](../../docs/읽기안내/레벨3.md) · [Same-level comparison](comparison.md#reading-level-3)
 
 Python3.12 and a compatible CUDA environment are required. Install `12차/requirements.txt` in a dedicated environment. The read-only dashboard runs independently with `python server.py --port 8765` from the revision12 folder.
 
@@ -49,11 +55,13 @@ Account restoration occurs after exclusive writer-lock acquisition. A `work/runt
 
 The server accepts only loopback hosts with the correct port and permitted Origin. It exposes no order, start, restart or account-mutation API. Windows-native CUDA execution is distinct from Docker; Docker engine connectivity was not restored here.
 
-[Same-level comparison](comparison.md#user-content-reading-level-3)
-</details>
+[Same-level comparison](comparison.md#reading-level-3)
+
 
 <a id="reading-level-4"></a>
-<details><summary>LEVEL 4 - Advanced · Model and risk</summary>
+## LEVEL 4 - Advanced · Model and risk
+
+[Same-level guide](../../docs/읽기안내/레벨4.md) · [Same-level comparison](comparison.md#reading-level-4)
 
 | Item | Contract |
 |---|---|
@@ -77,11 +85,13 @@ I/O and feature preparation use the CPU. CUDA build, warnings and actual booster
 
 Paper and validation use the same decision function and do not re-enter immediately after an exit in the same pass. However, historical five-minute opens cannot reconstruct a live ten-second intrabar path. Liquidity, gaps and actual fill quality are not verified by this simulation.
 
-[Same-level comparison](comparison.md#user-content-reading-level-4)
-</details>
+[Same-level comparison](comparison.md#reading-level-4)
+
 
 <a id="reading-level-5"></a>
-<details><summary>LEVEL 5 - Expert · Evidence and limitations</summary>
+## LEVEL 5 - Expert · Evidence and limitations
+
+[Same-level guide](../../docs/읽기안내/레벨5.md) · [Same-level comparison](comparison.md#reading-level-5)
 
 | Evidence | Observed | Boundary |
 |---|---|---|
@@ -98,5 +108,5 @@ New approved models must match `shared_exit_v1` and their hashes. Prior evaluati
 
 Reproduction needs source, input candle hashes/timestamps, versions, driver, splits, thresholds, costs and model hashes. Raw data, weights, ledger and private instructions are excluded from publication; these aggregate numbers are not sufficient for full reproduction. Original JSON fractions and the pre-repair stage marker are preserved.
 
-[Same-level comparison](comparison.md#user-content-reading-level-5)
-</details>
+[Same-level comparison](comparison.md#reading-level-5)
+
diff --git a/en/README.md b/en/README.md
index 005e421..6ebfb21 100644
--- a/en/README.md
+++ b/en/README.md
@@ -11,13 +11,13 @@
   <a href="README.md"><img src="../assets/readme/language-en-active.svg" alt="English · current language" width="126" height="32" /></a>
 </p>
 <p align="center">
-  <a href="../docs/읽기안내/레벨1.md"><img src="../assets/readme/level-1.svg" alt="LEVEL 1 - Beginner (Korean source)" width="92" height="32" /></a>
-  <a href="../docs/읽기안내/레벨2.md"><img src="../assets/readme/level-2.svg" alt="LEVEL 2 - Explorer (Korean source)" width="92" height="32" /></a>
-  <a href="../docs/읽기안내/레벨3.md"><img src="../assets/readme/level-3.svg" alt="LEVEL 3 - Practitioner (Korean source)" width="92" height="32" /></a>
-  <a href="../docs/읽기안내/레벨4.md"><img src="../assets/readme/level-4.svg" alt="LEVEL 4 - Advanced (Korean source)" width="92" height="32" /></a>
-  <a href="../docs/읽기안내/레벨5.md"><img src="../assets/readme/level-5.svg" alt="LEVEL 5 - Expert (Korean source)" width="92" height="32" /></a>
+  <a href="docs/읽기안내/레벨1.md"><img src="../assets/readme/level-1.svg" alt="LEVEL 1 - Beginner" width="92" height="32" /></a>
+  <a href="docs/읽기안내/레벨2.md"><img src="../assets/readme/level-2.svg" alt="LEVEL 2 - Explorer" width="92" height="32" /></a>
+  <a href="docs/읽기안내/레벨3.md"><img src="../assets/readme/level-3.svg" alt="LEVEL 3 - Practitioner" width="92" height="32" /></a>
+  <a href="docs/읽기안내/레벨4.md"><img src="../assets/readme/level-4.svg" alt="LEVEL 4 - Advanced" width="92" height="32" /></a>
+  <a href="docs/읽기안내/레벨5.md"><img src="../assets/readme/level-5.svg" alt="LEVEL 5 - Expert" width="92" height="32" /></a>
 </p>
-<p align="center"><small>LEVEL links open the Korean source at the same reading level.</small></p>
+<p align="center"><small>LEVEL links open the English guide at the same reading level.</small></p>
 <picture>
   <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="../assets/readme/flow-en-dark-mobile.svg" />
   <source media="(max-width: 600px)" srcset="../assets/readme/flow-en-light-mobile.svg" />
@@ -36,11 +36,11 @@ See [Windows atomic-save improvements (Korean source)](../11차/Windows_원자
 
 | Level | What this guide covers |
 | --- | --- |
-| [LEVEL 1 - Beginner (Korean source)](../docs/읽기안내/레벨1.md) | Unfamiliar terms explained with actual behavior, examples, and easily misunderstood limits. |
-| [LEVEL 2 - Explorer (Korean source)](../docs/읽기안내/레벨2.md) | Inputs, processing, outputs, feature connections, and revision changes. |
-| [LEVEL 3 - Practitioner (Korean source)](../docs/읽기안내/레벨3.md) | Prerequisites, usage steps, settings, results, and checking failures. |
-| [LEVEL 4 - Advanced (Korean source)](../docs/읽기안내/레벨4.md) | Module design, state transitions, verification boundaries, and implementation choices. |
-| [LEVEL 5 - Expert (Korean source)](../docs/읽기안내/레벨5.md) | Actual code, protocols, settings, full comparisons, and measurement evidence. |
+| [LEVEL 1 - Beginner](docs/읽기안내/레벨1.md) | Unfamiliar terms explained with actual behavior, examples, and easily misunderstood limits. |
+| [LEVEL 2 - Explorer](docs/읽기안내/레벨2.md) | Inputs, processing, outputs, feature connections, and revision changes. |
+| [LEVEL 3 - Practitioner](docs/읽기안내/레벨3.md) | Prerequisites, usage steps, settings, results, and checking failures. |
+| [LEVEL 4 - Advanced](docs/읽기안내/레벨4.md) | Module design, state transitions, verification boundaries, and implementation choices. |
+| [LEVEL 5 - Expert](docs/읽기안내/레벨5.md) | Actual code, protocols, settings, full comparisons, and measurement evidence. |
 
 All guides cover the same project and all revisions. The existing detailed body remains below.
 <!-- project-levels:end -->
@@ -576,11 +576,11 @@ Collected 30,000 completed five-minute candles and trained four CUDA candidates.
 
 | Level | English revision 12 | Same-level Korean source |
 |---|---|---|
-| LEVEL 1 - Beginner | [Details](../en/12차/docs/details.md#user-content-reading-level-1) | [Korean](../12차/docs/12차_설명.md#user-content-reading-level-1) |
-| LEVEL 2 - Explorer | [Details](../en/12차/docs/details.md#user-content-reading-level-2) | [Korean](../12차/docs/12차_설명.md#user-content-reading-level-2) |
-| LEVEL 3 - Practitioner | [Details](../en/12차/docs/details.md#user-content-reading-level-3) | [Korean](../12차/docs/12차_설명.md#user-content-reading-level-3) |
-| LEVEL 4 - Advanced | [Details](../en/12차/docs/details.md#user-content-reading-level-4) | [Korean](../12차/docs/12차_설명.md#user-content-reading-level-4) |
-| LEVEL 5 - Expert | [Details](../en/12차/docs/details.md#user-content-reading-level-5) | [Korean](../12차/docs/12차_설명.md#user-content-reading-level-5) |
+| LEVEL 1 - Beginner | [Details](../en/12차/docs/details.md#reading-level-1) | [Korean](../12차/docs/12차_설명.md#reading-level-1) |
+| LEVEL 2 - Explorer | [Details](../en/12차/docs/details.md#reading-level-2) | [Korean](../12차/docs/12차_설명.md#reading-level-2) |
+| LEVEL 3 - Practitioner | [Details](../en/12차/docs/details.md#reading-level-3) | [Korean](../12차/docs/12차_설명.md#reading-level-3) |
+| LEVEL 4 - Advanced | [Details](../en/12차/docs/details.md#reading-level-4) | [Korean](../12차/docs/12차_설명.md#reading-level-4) |
+| LEVEL 5 - Expert | [Details](../en/12차/docs/details.md#reading-level-5) | [Korean](../12차/docs/12차_설명.md#reading-level-5) |
 
 No real orders. Docker connectivity and continuous launch remain blocked; research completion is not proof of operation or profit. Revision 11 and its STOP are preserved.
 <!-- revision12-pending:end -->
diff --git a/en/docs/REVISION_INDEX.md b/en/docs/REVISION_INDEX.md
index e6a03ef..f1f1bbf 100644
--- a/en/docs/REVISION_INDEX.md
+++ b/en/docs/REVISION_INDEX.md
@@ -15,11 +15,11 @@ Collected 30,000 completed five-minute candles and trained four CUDA candidates.
 
 | Level | English revision 12 | Same-level Korean source |
 |---|---|---|
-| LEVEL 1 - Beginner | [Details](../../en/12차/docs/details.md#user-content-reading-level-1) | [Korean](../../12차/docs/12차_설명.md#user-content-reading-level-1) |
-| LEVEL 2 - Explorer | [Details](../../en/12차/docs/details.md#user-content-reading-level-2) | [Korean](../../12차/docs/12차_설명.md#user-content-reading-level-2) |
-| LEVEL 3 - Practitioner | [Details](../../en/12차/docs/details.md#user-content-reading-level-3) | [Korean](../../12차/docs/12차_설명.md#user-content-reading-level-3) |
-| LEVEL 4 - Advanced | [Details](../../en/12차/docs/details.md#user-content-reading-level-4) | [Korean](../../12차/docs/12차_설명.md#user-content-reading-level-4) |
-| LEVEL 5 - Expert | [Details](../../en/12차/docs/details.md#user-content-reading-level-5) | [Korean](../../12차/docs/12차_설명.md#user-content-reading-level-5) |
+| LEVEL 1 - Beginner | [Details](../../en/12차/docs/details.md#reading-level-1) | [Korean](../../12차/docs/12차_설명.md#reading-level-1) |
+| LEVEL 2 - Explorer | [Details](../../en/12차/docs/details.md#reading-level-2) | [Korean](../../12차/docs/12차_설명.md#reading-level-2) |
+| LEVEL 3 - Practitioner | [Details](../../en/12차/docs/details.md#reading-level-3) | [Korean](../../12차/docs/12차_설명.md#reading-level-3) |
+| LEVEL 4 - Advanced | [Details](../../en/12차/docs/details.md#reading-level-4) | [Korean](../../12차/docs/12차_설명.md#reading-level-4) |
+| LEVEL 5 - Expert | [Details](../../en/12차/docs/details.md#reading-level-5) | [Korean](../../12차/docs/12차_설명.md#reading-level-5) |
 
 No real orders. Docker connectivity and continuous launch remain blocked; research completion is not proof of operation or profit. Revision 11 and its STOP are preserved.
 <!-- revision12-pending:end -->
diff --git "a/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md" "b/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md"
index 896968c..18f8d6c 100644
--- "a/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md"
+++ "b/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md"
@@ -12,7 +12,7 @@ The account starts with virtual KRW10 million. No real orders are possible. Read
 | LEVEL 4 - Advanced | [Guide](레벨4.md) |
 | LEVEL 5 - Expert | [Guide](레벨5.md) |
 
-[Project home](../../README.md) · [Revision12 details](../../12차/docs/details.md#user-content-reading-level-1) · [Same-level profile (Korean)](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨1.md)
+[Project home](../../README.md) · [Revision12 details](../../12차/docs/details.md#reading-level-1) · [Same-level profile (Korean)](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨1.md)
 
 This English guide explains this project at the selected level; the linked profile guide is Korean. Historical project material is preserved separately.
 
@@ -23,13 +23,13 @@ The original text below/above remains historical. Revision 12 is a new, independ
 
 | Revision | Source | Details | Comparison |
 |---|---|---|---|
-| 12 | [Source](../../../12차/) | [English details](../../../en/12차/docs/details.md#user-content-reading-level-1) | [English comparison](../../../en/12차/docs/comparison.md#user-content-reading-level-1) · [Byte comparison](../../../12차/전체비교.md) |
+| 12 | [Source](../../../12차/) | [English details](../../../en/12차/docs/details.md#reading-level-1) | [English comparison](../../../en/12차/docs/comparison.md#reading-level-1) · [Byte comparison](../../../12차/전체비교.md) |
 
 Collected 30,000 completed five-minute candles and trained four CUDA candidates. The first retrospective candidate failed cost stress and was not adopted. The repaired implementation passed 24 backend and 19 UI-logic tests, not a new profitability test. Single actual-quote paper checks held cash because no model was approved.
 
 | Level | English revision 12 | Same-level Korean source |
 |---|---|---|
-| LEVEL 1 - Beginner | [Details](../../../en/12차/docs/details.md#user-content-reading-level-1) | [Korean](../../../12차/docs/12차_설명.md#user-content-reading-level-1) |
+| LEVEL 1 - Beginner | [Details](../../../en/12차/docs/details.md#reading-level-1) | [Korean](../../../12차/docs/12차_설명.md#reading-level-1) |
 
 No real orders. Docker connectivity and continuous launch remain blocked; research completion is not proof of operation or profit. Revision 11 and its STOP are preserved.
 <!-- revision12-pending:end -->
diff --git "a/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md" "b/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md"
index aa08ca1..a336dff 100644
--- "a/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md"
+++ "b/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md"
@@ -12,7 +12,7 @@ The collector stores completed five-minute candles for five coins and keeps time
 | LEVEL 4 - Advanced | [Guide](레벨4.md) |
 | LEVEL 5 - Expert | [Guide](레벨5.md) |
 
-[Project home](../../README.md) · [Revision12 details](../../12차/docs/details.md#user-content-reading-level-2) · [Same-level profile (Korean)](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨2.md)
+[Project home](../../README.md) · [Revision12 details](../../12차/docs/details.md#reading-level-2) · [Same-level profile (Korean)](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨2.md)
 
 This English guide explains this project at the selected level; the linked profile guide is Korean. Historical project material is preserved separately.
 
@@ -23,13 +23,13 @@ The original text below/above remains historical. Revision 12 is a new, independ
 
 | Revision | Source | Details | Comparison |
 |---|---|---|---|
-| 12 | [Source](../../../12차/) | [English details](../../../en/12차/docs/details.md#user-content-reading-level-2) | [English comparison](../../../en/12차/docs/comparison.md#user-content-reading-level-2) · [Byte comparison](../../../12차/전체비교.md) |
+| 12 | [Source](../../../12차/) | [English details](../../../en/12차/docs/details.md#reading-level-2) | [English comparison](../../../en/12차/docs/comparison.md#reading-level-2) · [Byte comparison](../../../12차/전체비교.md) |
 
 Collected 30,000 completed five-minute candles and trained four CUDA candidates. The first retrospective candidate failed cost stress and was not adopted. The repaired implementation passed 24 backend and 19 UI-logic tests, not a new profitability test. Single actual-quote paper checks held cash because no model was approved.
 
 | Level | English revision 12 | Same-level Korean source |
 |---|---|---|
-| LEVEL 2 - Explorer | [Details](../../../en/12차/docs/details.md#user-content-reading-level-2) | [Korean](../../../12차/docs/12차_설명.md#user-content-reading-level-2) |
+| LEVEL 2 - Explorer | [Details](../../../en/12차/docs/details.md#reading-level-2) | [Korean](../../../12차/docs/12차_설명.md#reading-level-2) |
 
 No real orders. Docker connectivity and continuous launch remain blocked; research completion is not proof of operation or profit. Revision 11 and its STOP are preserved.
 <!-- revision12-pending:end -->
diff --git "a/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md" "b/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
index 027141d..a74e03e 100644
--- "a/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
+++ "b/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
@@ -12,7 +12,7 @@ Use the dedicated Python environment and revision12 folder. collect-once, train-
 | LEVEL 4 - Advanced | [Guide](레벨4.md) |
 | LEVEL 5 - Expert | [Guide](레벨5.md) |
 
-[Project home](../../README.md) · [Revision12 details](../../12차/docs/details.md#user-content-reading-level-3) · [Same-level profile (Korean)](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨3.md)
+[Project home](../../README.md) · [Revision12 details](../../12차/docs/details.md#reading-level-3) · [Same-level profile (Korean)](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨3.md)
 
 This English guide explains this project at the selected level; the linked profile guide is Korean. Historical project material is preserved separately.
 
@@ -23,13 +23,13 @@ The original text below/above remains historical. Revision 12 is a new, independ
 
 | Revision | Source | Details | Comparison |
 |---|---|---|---|
-| 12 | [Source](../../../12차/) | [English details](../../../en/12차/docs/details.md#user-content-reading-level-3) | [English comparison](../../../en/12차/docs/comparison.md#user-content-reading-level-3) · [Byte comparison](../../../12차/전체비교.md) |
+| 12 | [Source](../../../12차/) | [English details](../../../en/12차/docs/details.md#reading-level-3) | [English comparison](../../../en/12차/docs/comparison.md#reading-level-3) · [Byte comparison](../../../12차/전체비교.md) |
 
 Collected 30,000 completed five-minute candles and trained four CUDA candidates. The first retrospective candidate failed cost stress and was not adopted. The repaired implementation passed 24 backend and 19 UI-logic tests, not a new profitability test. Single actual-quote paper checks held cash because no model was approved.
 
 | Level | English revision 12 | Same-level Korean source |
 |---|---|---|
-| LEVEL 3 - Practitioner | [Details](../../../en/12차/docs/details.md#user-content-reading-level-3) | [Korean](../../../12차/docs/12차_설명.md#user-content-reading-level-3) |
+| LEVEL 3 - Practitioner | [Details](../../../en/12차/docs/details.md#reading-level-3) | [Korean](../../../12차/docs/12차_설명.md#reading-level-3) |
 
 No real orders. Docker connectivity and continuous launch remain blocked; research completion is not proof of operation or profit. Revision 11 and its STOP are preserved.
 <!-- revision12-pending:end -->
diff --git "a/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md" "b/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
index bf9af84..dd2ba17 100644
--- "a/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
+++ "b/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
@@ -12,7 +12,7 @@ The model forecasts12five-minute bars using18causal features. Depth3/5 and256/51
 | LEVEL 4 - Advanced | [Guide](레벨4.md) |
 | LEVEL 5 - Expert | [Guide](레벨5.md) |
 
-[Project home](../../README.md) · [Revision12 details](../../12차/docs/details.md#user-content-reading-level-4) · [Same-level profile (Korean)](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨4.md)
+[Project home](../../README.md) · [Revision12 details](../../12차/docs/details.md#reading-level-4) · [Same-level profile (Korean)](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨4.md)
 
 This English guide explains this project at the selected level; the linked profile guide is Korean. Historical project material is preserved separately.
 
@@ -23,13 +23,13 @@ The original text below/above remains historical. Revision 12 is a new, independ
 
 | Revision | Source | Details | Comparison |
 |---|---|---|---|
-| 12 | [Source](../../../12차/) | [English details](../../../en/12차/docs/details.md#user-content-reading-level-4) | [English comparison](../../../en/12차/docs/comparison.md#user-content-reading-level-4) · [Byte comparison](../../../12차/전체비교.md) |
+| 12 | [Source](../../../12차/) | [English details](../../../en/12차/docs/details.md#reading-level-4) | [English comparison](../../../en/12차/docs/comparison.md#reading-level-4) · [Byte comparison](../../../12차/전체비교.md) |
 
 Collected 30,000 completed five-minute candles and trained four CUDA candidates. The first retrospective candidate failed cost stress and was not adopted. The repaired implementation passed 24 backend and 19 UI-logic tests, not a new profitability test. Single actual-quote paper checks held cash because no model was approved.
 
 | Level | English revision 12 | Same-level Korean source |
 |---|---|---|
-| LEVEL 4 - Advanced | [Details](../../../en/12차/docs/details.md#user-content-reading-level-4) | [Korean](../../../12차/docs/12차_설명.md#user-content-reading-level-4) |
+| LEVEL 4 - Advanced | [Details](../../../en/12차/docs/details.md#reading-level-4) | [Korean](../../../12차/docs/12차_설명.md#reading-level-4) |
 
 No real orders. Docker connectivity and continuous launch remain blocked; research completion is not proof of operation or profit. Revision 11 and its STOP are preserved.
 <!-- revision12-pending:end -->
diff --git "a/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md" "b/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md"
index c028d6e..b1ed141 100644
--- "a/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md"
+++ "b/en/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md"
@@ -12,7 +12,7 @@ Keep the pre-repair run20261202T110749Z-455afd53 separate from repaired-strategy
 | LEVEL 4 - Advanced | [Guide](레벨4.md) |
 | LEVEL 5 - Expert | [Guide](레벨5.md) |
 
-[Project home](../../README.md) · [Revision12 details](../../12차/docs/details.md#user-content-reading-level-5) · [Same-level profile (Korean)](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨5.md)
+[Project home](../../README.md) · [Revision12 details](../../12차/docs/details.md#reading-level-5) · [Same-level profile (Korean)](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨5.md)
 
 This English guide explains this project at the selected level; the linked profile guide is Korean. Historical project material is preserved separately.
 
@@ -23,13 +23,13 @@ The original text below/above remains historical. Revision 12 is a new, independ
 
 | Revision | Source | Details | Comparison |
 |---|---|---|---|
-| 12 | [Source](../../../12차/) | [English details](../../../en/12차/docs/details.md#user-content-reading-level-5) | [English comparison](../../../en/12차/docs/comparison.md#user-content-reading-level-5) · [Byte comparison](../../../12차/전체비교.md) |
+| 12 | [Source](../../../12차/) | [English details](../../../en/12차/docs/details.md#reading-level-5) | [English comparison](../../../en/12차/docs/comparison.md#reading-level-5) · [Byte comparison](../../../12차/전체비교.md) |
 
 Collected 30,000 completed five-minute candles and trained four CUDA candidates. The first retrospective candidate failed cost stress and was not adopted. The repaired implementation passed 24 backend and 19 UI-logic tests, not a new profitability test. Single actual-quote paper checks held cash because no model was approved.
 
 | Level | English revision 12 | Same-level Korean source |
 |---|---|---|
-| LEVEL 5 - Expert | [Details](../../../en/12차/docs/details.md#user-content-reading-level-5) | [Korean](../../../12차/docs/12차_설명.md#user-content-reading-level-5) |
+| LEVEL 5 - Expert | [Details](../../../en/12차/docs/details.md#reading-level-5) | [Korean](../../../12차/docs/12차_설명.md#reading-level-5) |
 
 No real orders. Docker connectivity and continuous launch remain blocked; research completion is not proof of operation or profit. Revision 11 and its STOP are preserved.
 <!-- revision12-pending:end -->
~~~~~
