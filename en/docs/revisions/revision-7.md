# Revision 7 · Fine-tuning a pretrained time-series model

[Project overview](../../README.md) · [Revision index](../REVISION_INDEX.md) · [한국어](../../../7%EC%B0%A8/README.md)

[1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

<div id="reading-level-1"></div>

## LEVEL 1 · Beginner

A separate pretrained model was fine-tuned on five coin series. The existing XGBoost model and paper account were preserved.

[Same level in Korean](../../../7%EC%B0%A8/README.md#user-content-reading-level-1) · [Previous: revision 6](revision-6.md#user-content-reading-level-1) · [Next: revision 8](revision-8.md#user-content-reading-level-1)

<div id="reading-level-2"></div>

## LEVEL 2 · Explorer

The recorded CUDA run used 40,998 training rows, context length 192, batch size 8 and 50 steps.

[Same level in Korean](../../../7%EC%B0%A8/README.md#user-content-reading-level-2) · [Previous: revision 6](revision-6.md#user-content-reading-level-2) · [Next: revision 8](revision-8.md#user-content-reading-level-2)

<div id="reading-level-3"></div>

## LEVEL 3 · Practitioner

The archive records changed weights and prediction agreement after reloading the checkpoint.

[Same level in Korean](../../../7%EC%B0%A8/README.md#user-content-reading-level-3) · [Previous: revision 6](revision-6.md#user-content-reading-level-3) · [Next: revision 8](revision-8.md#user-content-reading-level-3)

<div id="reading-level-4"></div>

## LEVEL 4 · Advanced

On 20 subsequent evaluation windows, relative MAE was 0.210743%, compared with 0.204550% for the last-close baseline. Direction agreement at the final horizon was 20%.

[Same level in Korean](../../../7%EC%B0%A8/README.md#user-content-reading-level-4) · [Previous: revision 6](revision-6.md#user-content-reading-level-4) · [Next: revision 8](revision-8.md#user-content-reading-level-4)

<div id="reading-level-5"></div>

## LEVEL 5 · Expert

The baseline had lower error in this small evaluation. Direction agreement measures predictions on the selected windows. It does not measure trade wins or account returns.

[Same level in Korean](../../../7%EC%B0%A8/README.md#user-content-reading-level-5) · [Previous: revision 6](revision-6.md#user-content-reading-level-5) · [Next: revision 8](revision-8.md#user-content-reading-level-5)
