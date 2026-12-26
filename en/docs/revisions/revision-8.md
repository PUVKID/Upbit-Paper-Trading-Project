# Revision 8 · Repeated fine-tuning on fixed data

[Project overview](../../README.md) · [Revision index](../REVISION_INDEX.md) · [한국어](../../../8%EC%B0%A8/README.md)

[1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

<div id="reading-level-1"></div>

## LEVEL 1 · Beginner

Starting from revision 7, the same fixed training and tuning data were used for ten fit calls.

[Same level in Korean](../../../8%EC%B0%A8/README.md#user-content-reading-level-1) · [Previous: revision 7](revision-7.md#user-content-reading-level-1) · [Next: revision 9](revision-9.md#user-content-reading-level-1)

<div id="reading-level-2"></div>

## LEVEL 2 · Explorer

Each call ran 50 steps, for 500 steps across the ten calls. The iteration count is separate from epochs and independent evaluations.

[Same level in Korean](../../../8%EC%B0%A8/README.md#user-content-reading-level-2) · [Previous: revision 7](revision-7.md#user-content-reading-level-2) · [Next: revision 9](revision-9.md#user-content-reading-level-2)

<div id="reading-level-3"></div>

## LEVEL 3 · Practitioner

The first save validation failed and the record preserves that failure. Reload was recovered without another fit before the remaining nine calls.

[Same level in Korean](../../../8%EC%B0%A8/README.md#user-content-reading-level-3) · [Previous: revision 7](revision-7.md#user-content-reading-level-3) · [Next: revision 9](revision-9.md#user-content-reading-level-3)

<div id="reading-level-4"></div>

## LEVEL 4 · Advanced

Training loss fell from 4.521545 to 3.839211, while tuning loss rose from 7.453165 to 8.106275. The divergence raises an overfitting concern.

[Same level in Korean](../../../8%EC%B0%A8/README.md#user-content-reading-level-4) · [Previous: revision 7](revision-7.md#user-content-reading-level-4) · [Next: revision 9](revision-9.md#user-content-reading-level-4)

<div id="reading-level-5"></div>

## LEVEL 5 · Expert

There was no new independent evaluation and no promotion to the paper account. The run does not establish improved forecast accuracy or returns.

[Same level in Korean](../../../8%EC%B0%A8/README.md#user-content-reading-level-5) · [Previous: revision 7](revision-7.md#user-content-reading-level-5) · [Next: revision 9](revision-9.md#user-content-reading-level-5)
