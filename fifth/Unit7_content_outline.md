# Unit 7 — Implementation and Maintenance · Content Outline

**IT 242 Software Design and Development · 5 LHs → 5 sessions (S36–S40) · 50 min each**
This is the *content map* — what fills each slot before the slides are generated.
The **syllabus is the backbone** (`course.txt`). There are **no instructor lecture PDFs for IT 242**, so
§0 maps each syllabus topic to the **prescribed textbooks**.
**Running case everywhere:** Model College SIS (fictional — see `CASE_BIBLE.md`): built by Fewa Tech
(4 developers + 1 tester, Scrum), Laravel/PHP + MySQL, go-live **before the next admission season**;
late fee NPR 50/day after the due date, max NPR 1,000; dues must be zero before an exam form is accepted.

> Template per session (from the standard): Opening hook (5m) → Content (35m) → Activity (5m) →
> Check for understanding (5m) → Real-life application (3m) → Summary (2m).
> Every concept → understand + apply pair; every confusable set → a §7A depth table.

> ⚠️ **Exam-alignment note:** no IT 242 past paper is in the repo. 🎯 answers are written from the
> syllabus wording + the textbooks (Valacich & George is the lead text). Replace with real-paper
> phrasing if a TU/BIM IT 242 paper surfaces.

---

## §0. SYLLABUS ↔ SOURCE MAPPING

Sources: **VG** = Valacich & George, *Modern Systems Analysis and Design* 9e (lead text) · **SOM** =
Sommerville, *Software Engineering* 10e · **DWR** = Dennis/Wixom/Roth, *SAD* 7e.

| # | Syllabus topic | Primary source | Secondary | Gap / decision |
|---|---|---|---|---|
| 1 | **System implementation** | VG ch12 (process: coding, testing, installation, documentation, training, support; deliverables) | DWR ch13 | Activity × deliverable × SIS table; process flow diagram |
| 2 | **Software application testing** | VG ch12 (test plan; static/dynamic × manual/automated; inspections, walkthroughs, desk checking, syntax checking; unit, integration, system, stub testing; acceptance — alpha (recovery, security, stress, performance) & beta) | SOM ch8 (V&V, development/release/user testing, equivalence partitions, boundary values, TDD) | Split across S36 (kinds & levels) and S37 (plans, cases, acceptance). Add SOM's partition/boundary technique so test cases are *designed*, not guessed. Python-verified test-case solved problem |
| 3 | **Installation** | VG ch12 (direct, parallel, single-location/pilot, phased; planning installation, data conversion) | DWR ch13 (conversion style/location/modules) | 4-strategy timeline diagram; cost/risk comparison; justified choice for the SIS go-live |
| 4 | **Documenting the system** | VG ch12 (system vs user documentation; internal/external; types of user docs) | DWR ch13 | System vs user comparison; user-doc types × SIS example |
| 5 | **Training and supporting users** | VG ch12 (training topics & methods; help desk, information center, automated support, vendor support) | DWR ch13 | Training plan per SIS user group (solved problem); support-tier diagram |
| 6 | **Organizational issues in implementation** | VG ch12 (why implementation fails; management support, user commitment, user involvement; success factors — commitment to project/change, project definition & planning, realistic expectations; user characteristics; attitudes; system use & satisfaction) | DWR ch13 (change management, resistance) | Failure-case table (Nepal); resistance × response table |
| 7 | **Maintaining information systems** | VG ch13 (maintenance process; corrective, adaptive, perfective, preventive; cost & factors; maintainability) | SOM ch9 (evolution, distribution of effort) | 4-type comparison; classify-8-requests solved problem; effort pie (figures vary by study — stated on face) |
| 8 | **Conducting systems maintenance** | VG ch13 (managing: personnel, effectiveness measures incl. MTBF, controlling requests, configuration management, baseline modules, system librarian, build routines; automated tools; web-site maintenance) | SOM ch9 (reengineering) | Change-request flow diagram; MTBF solved problem (Python-verified); capstone |

**DECISIONS (defaults chosen — tell me to change):**
- **5 sessions** (1 per LH), S36–S40, image prefix `s36_…s40_`.
- **Testing is split over two sessions** (it is the biggest topic): S36 = kinds & levels, S37 = plans, cases, acceptance.
- **Equivalence partitioning + boundary-value analysis** (SOM ch8) added — VG names test cases but not how to choose them.
- **Maintenance-effort figures:** shown as the classic Lientz & Swanson split (perfective ≈ 50%, adaptive ≈ 25%,
  corrective ≈ 21%, preventive ≈ 4%) with an on-face note that studies differ and young/badly built systems are
  corrective-heavy. Lifetime cost: "maintenance commonly 60–80% of IS budget/lifetime cost" (VG).
- **VG test-type grid** used as: manual-static = inspections; manual-dynamic = walkthroughs, desk checking;
  automated-static = syntax checking; automated-dynamic = unit, integration, system tests.
- **SIS go-live recommendation:** phased by module (Admission → Fees → Exam forms/Marks → Parent portal), with a
  short parallel run for Fees only (money) — justified by a cost × risk scoring table.

---

## Unit 7 learning outcomes
1. Describe the **implementation process** and its deliverables; classify tests as **static/dynamic** and **manual/automated**; distinguish **unit, integration, system** testing and **stubs** (S36).
2. Write a **test plan** and **test cases** using equivalence partitions and boundary values; distinguish **alpha vs beta** acceptance testing and **verification vs validation** (S37).
3. Compare **direct, parallel, pilot, phased** installation and choose one with a cost–risk justification; distinguish **system vs user documentation** (S38).
4. Plan **training** per user group, describe **user-support** options, and explain **why implementation fails** and the factors in success (S39).
5. Classify **maintenance** (corrective, adaptive, perfective, preventive), explain its **cost factors**, compute **MTBF**, and describe **controlling requests & configuration management** (S40).

---

## S36 — The Implementation Process & Kinds of Testing
**Hook:** "Fewa Tech says 'the code is finished'. The principal asks: 'So we go live tomorrow?' Why is the answer no?"
**Concepts:** (1) implementation process: coding → testing → installation → documentation → training → support; deliverables · (2) static vs dynamic, manual vs automated (VG 2×2 grid) · (3) inspections, walkthroughs, desk checking, syntax checking · (4) unit, integration (top-down + stubs), system testing.
**§7A:** activity × deliverable × SIS; static vs dynamic comparison; review-technique comparison; levels comparison (unit/integration/system/acceptance); SIS defect × level that catches it (≥6, + cost if missed).
**Visuals:** `s36_impl_process.png`, `s36_test_grid.png`, `s36_testing_levels.png` (V-model).
**Misconception:** "Testing = running the program at the end."

## S37 — Test Plans, Test Cases & Acceptance Testing
**Hook:** "A student pays 21 days late. The SIS charges NPR 1,050. The cap was NPR 1,000. Which test would have caught it?"
**Concepts:** (1) master test plan · (2) test cases; equivalence partitions & boundary values · (3) acceptance testing: alpha (recovery, security, stress, performance) vs beta · (4) verification vs validation.
**§7A:** test-plan sections × SIS; test-case template; alpha vs beta; alpha test types × SIS × consequence; V vs V.
**Visuals:** `s37_late_fee_boundaries.png`, `s37_acceptance_flow.png`.
**Solved problem:** 8 test cases for the late-fee rule (Python-verified: −5→0, 0→0, 1→50, 19→950, 20→1,000, 21→1,000, 30→1,000, "abc"→error).
**Misconception:** "If all tests pass, the software has no bugs."

## S38 — Installation & Documenting the System
**Hook:** "Admission opens in 3 weeks. Switch the whole college to the SIS on Sunday morning — or not?"
**Concepts:** (1) four installation strategies · (2) planning installation (data conversion, timing, rollback) · (3) system vs user documentation · (4) types of user documentation.
**§7A:** 4-strategy comparison; Nepal/IT rollout examples (≥6) with consequence; SIS cost×risk scoring; system vs user docs; user-doc types × SIS.
**Visuals:** `s38_installation_timelines.png`, `s38_documentation_tree.png`.
**Solved problem:** choose & justify the SIS go-live strategy.
**Misconception:** "Parallel is always safest, so always use it."

## S39 — Training & Supporting Users; Why Implementation Fails
**Hook:** "Six months after go-live the accountant still keeps fees in Excel 'just in case'. The software works. What failed?"
**Concepts:** (1) training — topics & methods · (2) supporting users — automated support, help desk, information center, vendor · (3) why implementation fails — management support, user commitment, involvement · (4) factors in success — commitment, planning, realistic expectations, user characteristics, attitudes; use & satisfaction.
**§7A:** training methods comparison; SIS training plan per user group; support channels; success-factor scaffolding; Nepal failure cases (≥6); resistance × response.
**Visuals:** `s39_support_tiers.png`, `s39_success_factors.png`.
**Solved problem:** training plan for every SIS user group.
**Misconception:** "If the system is good, people will use it."

## S40 — Maintaining Information Systems (+ unit capstone)
**Hook:** "Go-live was the finish line? The SIS will spend more money after go-live than before it."
**Concepts:** (1) maintenance process · (2) four types · (3) cost of maintenance & factors; maintainability · (4) managing maintenance — personnel, MTBF, controlling requests, configuration management, baseline, system librarian · (5) automated tools & web-site maintenance.
**§7A:** 4 types comparison; cost factors × SIS; organisation of maintenance staff; effectiveness measures; tools; web-site checklist.
**Visuals:** `s40_maintenance_types.png`, `s40_lifetime_cost.png`, `s40_change_flow.png`.
**Solved problems:** classify 8 SIS change requests; MTBF from a failure log (Python-verified: 712 h / 4 = 178 h, then 718 h / 2 = 359 h); capstone: from bug report to release.
**Misconception:** "Maintenance = fixing bugs."

---

## End-of-unit
Cheat sheet · glossary · consolidated quiz (12 MCQs + short/applied/discussion) · end title.
