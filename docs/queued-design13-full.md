# Full configuration comparison

Baseline: `cd688babb32d4d738a57dedd860558117689b0e2`. This file itself is excluded.

~~~~~diff
diff --git a/.github/publication-queue.json b/.github/publication-queue.json
index 5709c08..0840279 100644
--- a/.github/publication-queue.json
+++ b/.github/publication-queue.json
@@ -8,6 +8,13 @@
       "not_before": "2026-12-03T09:00:00+09:00",
       "payload_commit": "3a85d72e2e5a4a5e36f5984fd93988228c7741d0",
       "payload_sha256": "b82b4c0a1ef0e6620745d9b9387feca87b8ec07d5b3f9e0118dbcdb7089bde16"
+    },
+    {
+      "id": "upbit13-design-followup",
+      "date": "2026-12-03",
+      "not_before": "2026-12-03T09:00:00+09:00",
+      "payload_commit": "9654c14491e7f147abddb97aa8db99148fd86677",
+      "payload_sha256": "bfb0a6bd5f4839a19cbfe535efb48ab3f1d68a321597d99bfe8821a975c42773"
     }
   ]
 }
\ No newline at end of file
diff --git a/docs/queued-design13.md b/docs/queued-design13.md
new file mode 100644
index 0000000..0693d6c
--- /dev/null
+++ b/docs/queued-design13.md
@@ -0,0 +1,18 @@
+# 13차 화면 후속 예약 / Design follow-up queue
+
+| 항목 / Item | 내용 / Detail |
+|---|---|
+| 배정 / Allocation | 2026-12-03 슬롯 5, 기존 1–4 보존 / Slot 5; preserve slots 1–4 |
+| 일정 / Schedule | 한국 시간 09:00, 실패 시 10:00 / KST 09:00; retry 10:00 |
+| 등록 시점 / Registration | 09시 이후 등록되면 다음 10시 실행에서 처리 / Registration after 09:00 is handled by the next 10:00 run |
+| 순서 / Order | 운영 기능 묶음 뒤에 별도 화면 후속 묶음 / Separate UI bundle after the operations bundle |
+| 변경 / Change | 공통 글꼴·테마·헤더·메뉴 배치와 검사 보완 / Shared typography, themes, header, navigation and improved tests |
+| 보존 / Preserved | 실제 작업자·연구 설정·제어 API / Running worker, research settings and control API |
+| 제한 / Limits | 모바일·200% 미검증, 점 툴팁 미구현 / Mobile and 200% unverified; point tooltips not implemented |
+
+기존 13차 원문 해시가 맞을 때만 적용합니다. 가장 진한 잔디의 현재 참고 138건은 색 보장이 아니며 빈 커밋을 만들지 않습니다.
+Publication requires matching revision 13 preimages. The observed 138-contribution reference does not guarantee a color; no empty commits are created.
+
+[한글 설명 / Korean](https://github.com/PUVKID/Upbit-Paper-Trading-Project/blob/review/13-design-followup/13차/docs/design-followup.md) · [English](https://github.com/PUVKID/Upbit-Paper-Trading-Project/blob/review/13-design-followup/13차/en/docs/design-followup.md) · [설정 전체 비교 / Full configuration diff](queued-design13-full.md)
+
+예약 등록과 실제 main 게시 완료는 다릅니다. Actual default-branch publication is verified after execution.
~~~~~
