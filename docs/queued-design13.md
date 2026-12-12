# 13차 화면 후속 예약 / Design follow-up queue

| 항목 / Item | 내용 / Detail |
| :--- | :--- |
| 배정 / Allocation | 2026-12-03 슬롯 5, 기존 1–4 보존 / Slot 5; preserve slots 1–4 |
| 일정 / Schedule | 한국 시간 09:00, 실패 시 10:00 / KST 09:00; retry 10:00 |
| 등록 시점 / Registration | 09시 이후 등록되면 다음 10시 실행에서 처리 / Registration after 09:00 is handled by the next 10:00 run |
| 순서 / Order | 운영 기능 묶음 뒤에 별도 화면 후속 묶음 / Separate UI bundle after the operations bundle |
| 변경 / Change | 공통 글꼴·테마·헤더·메뉴 배치와 검사 보완 / Shared typography, themes, header, navigation and improved tests |
| 보존 / Preserved | 실제 작업자·연구 설정·제어 API / Running worker, research settings and control API |
| 제한 / Limits | 모바일·200% 미검증, 점 툴팁 미구현 / Mobile and 200% unverified; point tooltips not implemented |

기존 13차 원문 해시가 맞을 때만 적용합니다. 가장 진한 잔디의 현재 참고 138건은 색 보장이 아니며 빈 커밋을 만들지 않습니다.
Publication requires matching revision 13 preimages. The observed 138-contribution reference does not guarantee a color; no empty commits are created.

[한글 설명 / Korean](https://github.com/PUVKID/Upbit-Paper-Trading-Project/blob/review/13-design-followup/13차/docs/design-followup.md) · [English](https://github.com/PUVKID/Upbit-Paper-Trading-Project/blob/review/13-design-followup/13차/en/docs/design-followup.md) · [설정 전체 비교 / Full configuration diff](queued-design13-full.md)

예약 등록과 실제 main 게시 완료는 다릅니다. Actual default-branch publication is verified after execution.
