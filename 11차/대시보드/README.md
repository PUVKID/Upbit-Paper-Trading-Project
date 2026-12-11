<!-- ky-reader:start -->
<p align="center"><a href="../../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="README.md">한국어</a> &nbsp; · &nbsp; <a href="../../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=11%EC%B0%A8%2F%EB%8C%80%EC%8B%9C%EB%B3%B4%EB%93%9C%2FREADME.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# 11차 투자 연구 스튜디오 · 대시보드 통합

Astryx 화면을 11차의 실제 대시보드 파일로 통합했습니다. **표시 계층의 통합이며 11차 연구 결과의 변경은 아닙니다.** 실험 원본 README·학습 코드·STOP·결과는 수정하거나 복제하지 않았습니다.

| 구성 | 실제 위치·역할 | 경계 |
| :---: | :--- | :--- |
| **현재 화면** | 이 폴더의 `web/` | 보존 이력 폴더를 참조 실행하지 않음 |
| **읽기 전용 서버** | 이 폴더의 `server.py` | loopback `127.0.0.1:8881`, 기존 상태 조회만 전달 |
| **시작 진입점** | [시작.ps1](시작.ps1) | 이 폴더를 cwd로 사용, 기존 프로세스를 종료하지 않음 |
| **테마** | 보존된 공식 CSS·Rust 생성 CSS·화면 어댑터 | 새 Rust 생성·빌드 없이 기존 생성 해시 재사용 |
| **실험 원본** | 기존 D 프로젝트의 11차 | 이 UI 안내가 실험 원본 설명을 대체하지 않음 |

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 시작과 교체

**현재 UI 진입점은 이 E11 대시보드 하나입니다.** 구 UI를 선택지나 병행 기본값으로 운영하지 않습니다. 부모 담당자가 기존 8881 읽기 전용 화면의 commandline을 확인한 뒤 이 경로의 서버로 교체합니다. 실행 중인 8881 서버가 남아 있다면 이 시작 명령을 중복 실행하지 않습니다.

기동 담당자가 사용할 cwd는 `E:/2026/Upbit 5-Coin Project/11차/대시보드`입니다. 준비된 Python에서 실행할 인자는 다음과 같습니다.

```powershell
python -B -X utf8 server.py --port 8881
```

또는 이 폴더의 `시작.ps1`을 사용합니다. 스크립트는 사용자 홈의 기존 Codex runtime Python을 확인하고 위 서버를 실행합니다. Python 설치·컨테이너 기동·학습·수집·실주문·다른 프로세스 종료는 수행하지 않습니다. 이 통합 담당자는 실제 기동을 실행하지 않았으며 부모의 교체·GET 확인이 남아 있습니다.

주소는 `http://127.0.0.1:8881/`입니다. 화면 문서 HTTP 200과 `/api/status` HTTP 503은 다른 상태입니다. 상태 조회의 503을 정상 시세나 계좌 연결 성공으로 표시하지 않습니다.

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 재현 조건과 확인 범위

| 항목 | 유지한 조건 | 한계 |
| :---: | :--- | :--- |
| **기존 UI 검증** | 45항목의 조작부·양테마·폭·포커스 근거와 독립 UI PASS 재사용 | 이번에 같은 UI 검사를 반복하지 않음 |
| **새 경로 확인** | 실제 복사 바이트·정적 연결·기본 포트·시작 인자 확인 | 실제 서비스 기동·GET·브라우저 표시는 부모 담당 |
| **D 상태 relay** | `D:/2026/Upbit 5-Coin Project/tools/docker_control.py` | 기존 D 의존 유지. E 전체 이전 완료가 아님 |
| **Rust 테마 생성** | `E:/2026/Astryx 공통 디자인/1차`의 기존 생성기·공식 CSS | 공통 Cargo 소스·lock·실행 환경은 이 폴더에 없음 |
| **검사 원본** | 기존 비공개 검증 기록을 재사용 | 개인 원본 목록에 의존하는 `검사.py`는 복사하지 않음 |

상세 조건은 [11차 UI 통합 설명](docs/11차_UI통합.md)을 확인하십시오. 공개 게시·독립 통합 검증·현재 데이터 연결 성공을 이 파일 저장만으로 완료했다고 보고하지 않습니다. 과거 디자인 폴더는 이력으로 보존하며 실행 경로로 연결하지 않습니다.
