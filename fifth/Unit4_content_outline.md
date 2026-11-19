# Unit 4 — Planning · Content Outline

**IT 242 Software Design and Development · 5 LHs → 5 sessions (S11–S15) · 50 min each**
This is the *content map* — what fills each slot of the deck. The **syllabus is the backbone** (`course.txt`).
There are **no instructor lecture PDFs for IT 242**, so §0 maps each syllabus topic to the **prescribed textbooks**.
The official syllabus has **no Unit 3** — this is Unit 4 by official numbering (sessions continue from Unit 2's S7–S10).

> Template per session (from the standard): Opening hook (5m) → Content (35m) → Activity (5m) →
> Check for understanding (5m) → Real-life application (3m) → Summary (2m).
> Every concept → understand + apply pair; every confusable set → a §7A depth table.

> ⚠️ **Exam-alignment note:** no IT 242 past paper is in the repo. 🎯 answers are written from the
> syllabus wording + Valacich & George (lead text). Replace with real-paper phrasing if one surfaces.

> **Running case (USER INSTRUCTION — use everywhere):** *Model College — Student Information System (SIS)*
> (fictional; facts in `CASE_BIBLE.md`). Every concept's 🌍 example, every solved problem, activity and diagram is
> built on it; other Nepal examples appear only as secondary table rows.

---

## §0. SYLLABUS ↔ SOURCE MAPPING

Sources: **VG** = Valacich & George, *Modern Systems Analysis and Design* 9e (lead text) · **DWR** = Dennis/Wixom/Roth,
*SAD* 7e · **SOM** = Sommerville, *Software Engineering* 10e.

| # | Syllabus topic | Primary source | Secondary | Gap / decision |
|---|---|---|---|---|
| 1 | **Identifying and selecting systems development projects** | VG ch4 (3-step process; sources of requests; evaluation criteria; deliverables; incremental commitment) | DWR ch2 (project selection, portfolio) | Add a **weighted-scoring solved problem** (3 college projects) — VG names the criteria but students need the arithmetic |
| 2 | **Corporate and information systems planning** | VG ch4 (need for planning; corporate strategic planning: mission, objectives, competitive strategy; ISP; top-down vs bottom-up; planning matrices; IS plan outline) | — | Build Model College's mission/objectives/strategy and a function-to-data matrix so the abstractions become concrete |
| 3 | **Initiating and planning systems development projects** | VG ch5 (SSR; initiation activities; planning activities; deliverables) | VG ch3 (project charter, workbook) | Activity × SIS-example scaffolding table; in-scope / out-of-scope table |
| 4 | **Project feasibility** | VG ch5 (economic: tangible/intangible benefits & costs, one-time vs recurring, TVM, NPV, ROI, BEA; technical risk factors; operational, schedule, legal & contractual, political) | DWR ch2 (feasibility analysis) | Economic feasibility gets its own PROCEDURAL session (S14) with full worked NPV/ROI/BEA using CASE_BIBLE numbers; arithmetic verified in Python in the build |
| 5 | **Building and reviewing the Baseline Project Plan** | VG ch5 (BPP structure — intro, system description, feasibility assessment, management issues; structured walkthroughs, roles, review form) | — | BPP outline for the SIS as the capstone; walkthrough roles table |

**➕ BONUS (folded in because later units need it):** value-chain analysis (one row in criteria table); planning
matrices (function-to-data entity) — previews Unit 5's E-R entities; sensitivity check ("what if benefits are only
NPR 10 lakh/yr?") — shows why intangibles and risk matter beside NPV.

**DECISIONS (defaults chosen — tell me to change):**
- **5 sessions** (1 per LH): S11 selecting projects · S12 corporate & IS planning · S13 initiation & planning +
  feasibility overview · S14 economic feasibility (procedural) · S15 other feasibility types + BPP + walkthrough.
- **Discount factors are rounded to 4 decimals** (0.9091, 0.8264, 0.7513, 0.6830, 0.6209) — what a student
  reproduces by hand or from a PV table. Exact (unrounded) NPV differs by NPR 69 (2,32,629 vs 2,32,560); noted on the slide.
- **ROI = NPV ÷ PV of total costs** (VG's definition — overall ROI on discounted figures).
- **Break-even = year of first non-negative cumulative PV + interpolation** using VG's ratio
  (yearly PV cash flow − cumulative PV cash flow) ÷ yearly PV cash flow.
- **Cost / benefit breakdown** of the CASE_BIBLE totals (invented, adds up exactly):
  one-time 28,00,000 = development contract 20,00,000 + server & network 3,50,000 + data conversion 1,50,000 +
  training 1,50,000 + campus network/site prep 1,00,000 + project management & SSR study 50,000;
  recurring 4,00,000/yr = AMC 2,00,000 + cloud hosting & domain 60,000 + SMS gateway 60,000 + payment-gateway charges 30,000 + IT officer support 50,000;
  benefits 12,00,000/yr = clerk overtime saved 4,50,000 + fee leakage recovered 5,50,000 + printing/paper saved 2,00,000.
  ⚠️ Unit 2 budget slides must use the same breakdown.
- **Weighted scoring:** criteria & weights = strategic alignment 30 · potential benefits 25 · resource availability 15 ·
  project size/duration 10 · technical difficulty/risk 20 (score 5 = lowest risk). SIS 4.00 · Library 3.45 · E-learning 3.10.
- **Technical-risk matrix** follows VG's size × structure × familiarity grid.

---

## Unit 4 learning outcomes
1. Describe how projects are **identified, classified, ranked and selected**, name the sources of requests and the evaluation criteria, and apply **weighted scoring** (S11).
2. Explain **corporate strategic planning** (mission, objectives, competitive strategy) and **IS planning**; contrast **top-down vs bottom-up** planning (S12).
3. Describe the **initiation and planning** activities and their deliverables, write a **scope** statement, and explain the **six feasibility types** (S13).
4. Classify **costs and benefits** and compute **NPV, ROI and break-even** with discounting (S14).
5. Assess **technical risk** and the other feasibility types, and describe how a **Baseline Project Plan** is built and reviewed in a **structured walkthrough** (S15).

---

## S11 — Identifying & Selecting Systems Development Projects
**Hook:** "The principal has NPR 30 lakh. Accounts wants a fee app, the librarian wants a library system, the BIM teachers want an e-learning portal. Who decides — and how?"
**Concepts:** (1) sources of project requests — top management, steering committee, user departments, IS group (VG table); (2) the 3-step process: identify → classify & rank → select; (3) evaluation criteria (strategic alignment, value chain, benefits, resources, size, technical risk); (4) deliverables & incremental commitment.
**§7A:** sources comparison (focus, typical project, strength, weakness); process step × activity × SIS example; criteria × question × SIS answer; good vs weak project candidates (≥6, + consequence); incremental-commitment decision points.
**Visual:** `s11_selection_process.png`, `s11_weighted_scores.png`. **Solved problem:** weighted scoring of SIS vs library vs e-learning. **Misconception:** "The loudest department's project goes first."

## S12 — Corporate & Information Systems Planning
**Hook:** "Three offices each bought their own software — none share a student list. Who should have stopped this?"
**Concepts:** (1) why plan-based selection beats ad hoc; (2) corporate strategic planning — current → strategic plan → future; mission, objectives, competitive strategy (low-cost, differentiation, focus); (3) IS planning — current situation, future direction, transformation plan; planning matrices; IS plan outline; (4) top-down vs bottom-up.
**§7A:** ad hoc vs planned consequences (≥6); Model College mission/objective/strategy table; competitive strategies × Nepal examples; function-to-data matrix; IS plan sections; top-down vs bottom-up comparison.
**Visual:** `s12_strategic_planning.png`, `s12_is_planning.png`. **Misconception:** "IS planning = buying computers."

## S13 — Initiating & Planning Projects; Feasibility Overview
**Hook:** "The principal approved the SIS. Can Fewa Tech start coding Monday?"
**Concepts:** (1) the System Service Request (SSR); (2) initiation activities; (3) planning activities & the scope statement; (4) the six feasibility types (economic, technical, operational, schedule, legal & contractual, political).
**§7A:** SSR fields for SIS; initiation vs planning activity tables; in-scope vs out-of-scope (≥6 + consequence); six-feasibility comparison (question, measured by, SIS answer); feasibility red flags in Nepal projects (≥6 + consequence).
**Visual:** `s13_initiation_planning.png`, `s13_feasibility_six.png`. **Misconception:** "Feasibility = can it be coded?"

## S14 — Economic Feasibility: Costs, Benefits, NPV, ROI, Break-even (PROCEDURAL)
**Hook:** "NPR 28 lakh now to save NPR 8 lakh a year. 28 ÷ 8 = 3.5 years — easy? Not quite: money later is worth less."
**Concepts:** (1) tangible vs intangible benefits; (2) costs — tangible/intangible, one-time vs recurring; (3) time value of money & discount factors; (4) NPV, ROI, break-even.
**§7A:** tangible vs intangible benefits (≥6 + why it matters); cost classification (≥8); discount factor table; NPV vs ROI vs break-even comparison; year-by-year NPV table.
**Visual:** `s14_cost_benefit_grid.png`, `s14_tvm.png`, `s14_breakeven.png` (full-slide). **Solved problems:** (a) classify 12 SIS items; (b) 5-year NPV at 10%; (c) ROI & break-even; (d) sensitivity — benefits only NPR 10 lakh/yr.
**Results:** PV benefits 45,48,840 · PV costs 43,16,280 · **NPV +2,32,560** · **ROI 5.39%** · **break-even ≈ 4.53 years**. Sensitivity: NPV −5,25,580.
**Misconception:** "Payback = cost ÷ yearly saving" (ignores discounting: 3.5 vs 4.53 years).

## S15 — Other Feasibility Types & the Baseline Project Plan
**Hook:** "The numbers say yes. But the clerks fear losing overtime, the eSewa link is new to the vendor, and admission season won't wait."
**Concepts:** (1) technical feasibility & risk factors (size, structure, team familiarity with technology, user group familiarity); (2) operational, schedule, legal & contractual, political feasibility; (3) building the BPP (4 sections); (4) reviewing it — structured walkthroughs.
**§7A:** risk factor × SIS rating × mitigation; other feasibility types × SIS evidence × verdict; legal/contractual issues (Electronic Transactions Act, Privacy Act 2075, TU rules, vendor contract); BPP section × contents × SIS content; walkthrough roles; walkthrough findings (≥6 + consequence if missed).
**Visual:** `s15_risk_matrix.png`, `s15_bpp_structure.png`, `s15_walkthrough.png`. **Solved problems:** technical-risk assessment of SIS; capstone feasibility verdict / BPP summary.
**Misconception:** "A walkthrough is where the boss grades the analyst."

---

## End-of-unit
Cheat sheet · glossary · consolidated quiz (12 MCQs + short/applied/discussion) · end title.
