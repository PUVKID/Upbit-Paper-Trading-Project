# Upbit 13차 예약 게시 · Scheduled publication

| 항목 / Item | 내용 / Behavior |
| :--- | :--- |
| 변경 / Change | 운영 화면·서비스 제어·별도 체크포인트 유틸 / Operations dashboard, controls, separate checkpoint utilities |
| 일정 / Schedule | 2026-12-03 한국 시간 09:00, 실패 시 10:00 재시도 / KST 09:00, retry 10:00 |
| 배정 / Allocation | 하나의 검증 묶음, 슬롯 4. 기존 슬롯 1–3 보존 / One reviewed change set; earlier allocations preserved |
| 실행 / Runtime | GitHub Actions에서 실행하며 Codex·OpenAI 호출 없음 / No Codex or OpenAI tokens |
| 보존 / Preservation | 다른 파일의 동시 변경은 덮어쓰지 않으며 중복·빈 커밋을 만들지 않음 / No overwrite or empty commits |
| 범위 / Scope | 기존 연구 worker를 재시작하지 않음. 현재 학습과 새 복구 유틸의 연결·시장 수익성은 검증 결과가 아님 / No worker restart, no new profitability claim |

계정에서 가장 진한 색으로 관측된 최소 138건은 배정의 참고 목표이며, 고정 임계값이나 색 보장이 아닙니다.
The observed 138-contribution reference is not a fixed color threshold or a guarantee of enough real changes.

[검토 코드 / Reviewed code](https://github.com/PUVKID/Upbit-Paper-Trading-Project/tree/review/13-operations/13차) · [날짜별 배정 / Calendar](https://github.com/PUVKID/PUVKID/blob/main/.github/publication-calendar.json) · [설정 전체 비교 / Full configuration diff](queued-publication13-full.md)

검토 브랜치·불변 payload 등록과 실제 기본 브랜치 게시를 구분합니다. 예정일 게시 성공은 실행 후 원격 파일로 확인합니다.
Reviewed staging and actual default-branch publication are separate states; scheduled success is verified after execution.
