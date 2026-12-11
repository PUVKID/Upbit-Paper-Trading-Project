<!-- ky-reader:start -->
<p align="center"><a href="../../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="design-followup.md">한국어</a> &nbsp; · &nbsp; <a href="../../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=13%EC%B0%A8%2Fdocs%2Fdesign-followup.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# 13차 화면 디자인 후속 수정

**화면의 배치와 읽기 편의성을 다듬었습니다. 연구 작업자와 학습·매매 조건은 바꾸지 않았습니다.**

| 영역 | 이번 변경 | 그대로 유지한 동작 |
| :---: | :--- | :--- |
| **상단** | 전체 폭의 남색 헤더, 기존 도구 배치 | 버튼의 기존 이벤트와 식별자 |
| **탐색** | 본문 안 218px 카테고리, 좁은 화면 대응 규칙 | 자산·학습·수집 등 실제 메뉴 |
| **글꼴·테마** | NanumGothic 우선 글꼴, 14px 본문, 라이트·다크 색상 | 테마 전환과 실제 자료 차트 |
| **진행** | 학습·수집의 실제 관측값과 서로 다른 색의 막대 | 분모·대기·오류에 따른 표시 조건 |
| **구현** | 기존 DOM 요소를 이동하며 배치를 정리 | 제어 API·연구 코드·실행 중인 작업자 |

**수집처럼 끝이 정해지지 않은 작업에는 종료 ETA를 만들지 않습니다.** 디스크 전체 분모와 실제 단계 목록이 없는 곳에는 임의의 여유 비율이나 단계 막대를 넣지 않았습니다.

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 수준별로 읽기

| 수준 | 살펴볼 내용 |
| :--- | :--- |
| **LEVEL 1 - Beginner** | 위에는 도구, 왼쪽에는 메뉴, 본문에는 선택한 작업을 보여 줍니다. 막대는 실제 관측값이 있을 때만 표시합니다. |
| **LEVEL 2 - Explorer** | 밝은 화면과 어두운 화면의 색·글자 크기를 정리했습니다. 메뉴와 버튼은 원래 동작을 유지합니다. |
| **LEVEL 3 - Practitioner** | `operations.css`가 테마와 반응형 배치를 정의하고, `applyReferenceLayout`이 기존 도구·메뉴·본문 요소를 옮깁니다. |
| **LEVEL 4 - Advanced** | 기존 요소를 복제하지 않아 이벤트와 ID를 유지합니다. 초기화 재호출과 필요한 요소가 없는 경우도 검사합니다. |
| **LEVEL 5 - Expert** | 외부 자료 요청·제어 경로를 추가하지 않습니다. CSS 정적 검사와 제어 결함 검사를 실제 화면 검증과 구분하며, 후속 공개 전후의 파일 해시를 대조합니다. |

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 검증 범위

| 항목 | 확인한 범위 | 남은 범위 |
| :---: | :--- | :--- |
| **자동 검사** | 동결한 화면 코드의 Node 검사와 동일 색 덮어쓰기 제어 검사 | CSS 자동 검사는 전체 브라우저 렌더링의 증명이 아님 |
| **실제 화면** | 제작 단계에서 라이트·다크, 학습·자산 메뉴 전환 확인 | 모바일·200% 확대 실제 렌더링은 미검증 |
| **차트** | 기존 실측 차트와 메뉴 연결 유지 | 점별 툴팁은 아직 구현되지 않음 |
| **실행 환경** | 이 후속 변경은 화면 자산·검사·설명만 포함 | 연구 작업자 재시작·현재 학습에 새 복구 유틸 연결은 수행하지 않음 |

전체 공통 대시보드 규격의 완료를 뜻하지 않습니다. 현재 자료에 맞는 화면 변경과 확인한 동작만 기록합니다.

[13차](../README.md) · [상세](details.md) · [수준별 설명](reading-levels.md) · [English](../en/docs/design-followup.md)
