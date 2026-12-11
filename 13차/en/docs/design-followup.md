<!-- ky-reader:start -->
<p align="center"><a href="../../../en/README.md"><img src="../../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="design-followup.md">한국어</a> &nbsp; · &nbsp; <a href="../../../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Upbit-Paper-Trading-Project&amp;view=doc&amp;file=13%EC%B0%A8%2Fen%2Fdocs%2Fdesign-followup.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="../../../en/docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../../../en/docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../../../en/docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../../../en/docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../../../en/docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Revision 13 design follow-up

**This update improves layout and readability. It does not change the research worker or training and trading conditions.**

| Area | Change | Preserved behavior |
| :--- | :--- | :--- |
| **Header** | Full-width navy header with existing tools | Existing button handlers and identifiers |
| **Navigation** | In-content 218px navigation and narrow-layout rules | Real asset, training and collection categories |
| **Typography and themes** | NanumGothic-first stack, 14px body, light and dark colors | Theme switching and observed-data charts |
| **Progress** | Separate colors for actual training and collection observations | Denominator, waiting and error conditions |
| **Implementation** | Reposition existing DOM elements | Control API, research code and running worker |

**Continuous collection has no overall completion ETA.** No capacity ratio or invented stage bar is shown when the total denominator or actual stage list is unavailable.

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Reading levels

| Level | Focus |
| :---: | :--- |
| **LEVEL 1 - Beginner** | Tools appear at the top, categories on the left, and the selected task in the content area.<br>Bars require actual observations. |
| **LEVEL 2 - Explorer** | Light and dark colors and text sizes are consistent.<br>Existing menus and buttons retain their behavior. |
| **LEVEL 3 - Practitioner** | `operations.css` defines theme and responsive rules; `applyReferenceLayout` moves existing tool, navigation and content elements. |
| **LEVEL 4 - Advanced** | Moving rather than cloning elements retains handlers and IDs.<br>Reinitialization and missing-element cases are checked. |
| **LEVEL 5 - Expert** | No external data request or control path is added.<br>Static CSS and controlled-fault tests are distinguished from browser rendering, with before/after file hashes retained. |

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Validation scope

| Check | Observed scope | Remaining limit |
| :---: | :--- | :--- |
| **Automated** | Node checks of frozen assets and a same-color override control | Static CSS checks do not prove complete browser rendering |
| **Rendered UI** | Author checked light/dark and training/assets navigation | Mobile and 200% rendering remain unverified |
| **Charts** | Existing observed-data charts and navigation retained | Point tooltips are not implemented |
| **Runtime** | This follow-up contains UI assets, tests and documentation | No worker restart or integration of the new recovery utility with the running training process |

This is a scoped UI change, not a claim that every shared dashboard requirement is complete.

[Revision 13](../README.md) · [Details](details.md) · [Reading levels](reading-levels.md) · [한국어](../../docs/design-followup.md)
