# 예약 게시 실행 그룹

기존 실행이 작업 생성 없이 대기에 머무르는 상황을 확인해 예약 게시 실행 그룹을 `reviewed-daily-publication-v2`로 분리합니다.

| 항목 | 설정 |
|---|---|
| 게시 시간 | 매일 09:00 KST, 10:00 재시도 |
| 실행 그룹 | 새 그룹 하나를 공유해 같은 저장소의 새 실행을 직렬화 |
| 게시 대상 | 해당 날짜에 배정된 승인 묶음 |
| 중복 방지 | 기존 게시 기록과 파일 해시 확인 |
| 충돌 처리 | 현재 main 확인 후 일반 push, 충돌 시 중단 |

기존 대기 기록은 유지합니다. 새 그룹은 기존 그룹의 대기와 분리하지만 GitHub 서버나 실행기 자체의 문제까지 해결한다고 보장하지 않습니다. 정각 실행 여부도 GitHub 스케줄러 상태에 따라 달라질 수 있습니다.

[전체 설정 차이](scheduler-recovery.diff)

## English

The scheduled publisher uses a new fixed concurrency group to separate new runs from the stalled group. The 09:00/10:00 KST schedule, reviewed payload checks, publication state, and normal push conflict checks are unchanged. This separates concurrency groups; it does not guarantee recovery from a GitHub service or runner issue. Old run records are retained.
