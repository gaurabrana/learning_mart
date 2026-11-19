# Unit 2 — Project Management · Content Outline

**IT 242 Software Design and Development · 4 LHs → 4 sessions (S7–S10) · 50 min each**
This is the *content map* — what fills each slot before the full material + slides are generated.
The **syllabus is the backbone** (`course.txt`). There are **no instructor lecture PDFs for IT 242**, so
§0 maps each syllabus topic to the **prescribed textbooks** instead of old slides.
Running case everywhere: **Model College SIS** (fictional — see `CASE_BIBLE.md`): budget NPR 28 lakh,
~9 months from 1 Shrawan 2083, built by Fewa Tech with Scrum.

> Template per session (from the standard): Opening hook (5m) → Content (35m) → Activity (5m) →
> Check for understanding (5m) → Real-life application (3m) → Summary (2m).
> Every concept → understand + apply pair; every confusable set → a §7A depth table.
> **Procedural unit** → solved problems with every step shown (§6.7).

> ⚠️ **Exam-alignment note:** no IT 242 past paper is in the repo. 🎯 answers are written from the
> syllabus wording + Valacich & George ch3. Replace with real-paper phrasing if a TU/BIM paper surfaces.

---

## §0. SYLLABUS ↔ SOURCE MAPPING

Sources: **VG** = Valacich & George, *Modern Systems Analysis and Design* 9e (lead text) · **SOM** =
Sommerville, *Software Engineering* 10e · **DWR** = Dennis/Wixom/Roth, *SAD* 7e.

| # | Syllabus topic | Primary source | Secondary | Gap / decision |
|---|---|---|---|---|
| 1 | **Project management and PM activities** | VG ch3 (project, project manager, 4 phases: initiating · planning · executing · closing down; activity lists per phase) | SOM ch22 (PM activities, risk); DWR ch2 | Add the triple constraint (VG mentions scope/time/cost implicitly); add PM ↔ Scrum roles table because the case uses Scrum |
| 2 | **Gantt chart and network diagram** | VG ch3 (Gantt vs network diagram, when to use each) | SOM ch23 (bar charts, activity networks) | Draw both for the SIS from ONE activity list; comparison table |
| 3 | **Representing and scheduling project plans** | VG ch3 (WBS; estimating with PERT `(o+4r+p)/6`; CPM: ES/EF/LS/LF, slack, critical path) | SOM ch23 (scheduling, milestones) | Full forward/backward pass worked on the SIS; "what if X slips" problem; total vs free slack (beyond VG, labelled) |
| 4 | **Using project management software** | VG ch3 (MS Project walk-through: tasks, links, Gantt/network views, baseline) | ProjectLibre / GanttProject docs (free, used in lab) | Generic 8-step workflow mapped to ProjectLibre menus; resources, costs, baseline & tracking; this is **Lab practical 1** |

**➕ BONUS (beyond the literal syllabus, folded in because the lab/exams need it):**
- **Triple constraint** (scope–time–cost, quality in the middle) — the language every PM decision uses.
- **Dependency types** (FS/SS/FF/SF) — PM software asks for them.
- **Total vs free slack**, schedule-recovery options (crashing, fast-tracking, scope cut) — the natural follow-up to "what if it slips?".
- **PERT project σ / probability** — one optional step in the PERT solved problem, marked "going further".
- **Tracking Gantt** (baseline vs actual) — the second half of using PM software.

**DECISIONS (defaults chosen — tell me to change):**
- **4 sessions** (1 per LH), S7–S10. Images `s7_*` … `s10_*`.
- **Time unit = WEEKS** for the SIS plan (week 0 = 1 Shrawan 2083). A 9-month plan in days would make the
  CPM arithmetic unreadable on a projector. The "what-if" problem therefore uses **"slips 3 weeks"**.
  The in-class mini network (result-publication day) uses **days**, so students see both units.
- **One schedule model** (10 activities A–J) is used for the WBS, Gantt, network, PERT, CPM, what-if,
  software lab and tracking — the numbers never disagree. It is computed in `build_unit2_images.py`
  and re-asserted in `build_unit2_pptx.py`.
- **Who is the project manager?** Fewa Tech's project manager owns schedule, budget and contract;
  development inside activities E/F runs as 2-week Scrum sprints (IT coordinator = Product Owner, senior
  dev = Scrum Master). The CPM plan is the contract-level plan; sprints are how E and F are executed.
- **Tools:** ProjectLibre (free, MS-Project-like) is the lab tool; MS Project and GanttProject shown as alternatives.

### The SIS schedule model (verified with Python)

| ID | Activity | o / r / p (wk) | te | Pred. | ES–EF | LS–LF | Slack |
|---|---|---|---|---|---|---|---|
| A | Initiate & plan project | 2 / 3 / 4 | 3 | — | 0–3 | 0–3 | 0 |
| B | Requirements determination | 5 / 6 / 13 | 7 | A | 3–10 | 3–10 | 0 |
| C | Database & system design | 4 / 5 / 6 | 5 | B | 10–15 | 10–15 | 0 |
| D | UI design & prototype | 2 / 4 / 6 | 4 | B | 10–14 | 11–15 | 1 |
| E | Admission, Fees & Notices dev | 11 / 14 / 23 | 15 | C, D | 15–30 | 15–30 | 0 |
| F | Exam, Results & Portal dev | 9 / 12 / 15 | 12 | C | 15–27 | 18–30 | 3 |
| G | Data migration | 3 / 5 / 13 | 6 | C | 15–21 | 30–36 | 15 |
| H | Integration & system testing | 4 / 5 / 12 | 6 | E, F | 30–36 | 30–36 | 0 |
| I | User training | 2 / 3 / 4 | 3 | E | 30–33 | 33–36 | 3 |
| J | Install & go-live | 1 / 2 / 3 | 2 | G, H, I | 36–38 | 36–38 | 0 |

**Critical path A → B → C → E → H → J = 38 weeks** (go-live ≈ end of Chaitra 2083). Critical-path σ ≈ 2.8 wk → P(≤ 40 wk) ≈ 76%.
**What-if:** D slips 3 wk → 40 wk, new critical path A-B-D-E-H-J (C gains 2 wk slack, free slack 0) · F or I slips 3 → still 38 (they become critical) · G slips 3 → 38 (slack 15) · any critical activity slips 3 → 41.
**Tracking (week 20):** C took 6 wk (1 late) → E/F/G start wk 16; E 20% done → forecast E end 32 → go-live 40 (+2 wk variance).
**One-time cost NPR 28 lakh (Unit 4 itemisation):** planning study 0.5 (A) · development contract 20 (B–F, H) · data conversion 1.5 (G) · training 1.5 (I) · server 3.5 + site preparation 1 (J). Recurring 4 L/yr and benefits 12 L/yr belong to Unit 4 (NPV +2,32,560; break-even ≈ 4.5 yr).

---

## Unit 2 learning outcomes
1. Define a project and project management, explain the triple constraint, and describe the project manager's role and skills (S7).
2. Describe the four PM phases (initiating, planning, executing, closing down) and the activities in each (S7).
3. Build a work breakdown structure, list activities with durations and dependencies, and draw a Gantt chart and a network diagram (S8).
4. Compare Gantt charts and network diagrams and choose the right one for a purpose (S8).
5. Estimate durations with PERT, run a CPM forward and backward pass, compute slack, find the critical path, and analyse a delay (S9).
6. Use project-management software (ProjectLibre / MS Project) to enter, schedule, resource, baseline and track a project plan (S10 + Lab 1).

---

## S7 — Project Management & the Project Manager (+ the 4 PM phases)
**Hook:** Shrawan 2083: the principal approves a NPR 28-lakh SIS budget (NPR 20 lakh Fewa Tech contract) that must be live before admissions. Who decides what happens each week — and who notices in Mangsir that it is slipping?
**Concepts:**
1. **Project & project management** — temporary, unique, goal-bound; project vs ongoing operations; **triple constraint**.
2. **The project manager** — role and skills (leadership, management, customer relations, technical problem solving, conflict, team, risk & change management); PM vs analyst vs Scrum Master vs Product Owner.
3. **The four PM phases** — initiating, planning, executing, closing down; deliverable of each.
4. **Inside the phases** — VG's activity lists (initiation plan, PM workbook; WBS/estimates/schedule/risk/communication plan/SOW/baseline plan; monitor, change control, status; close contract, post-project review).
**§7A:** project vs operations examples (≥6) · triple-constraint trade-offs (≥6) · PM skills × SIS task · role comparison · phase × activities × deliverable · "which phase?" classification (≥6) · planning-activity scaffolding · executing/closing "if skipped →" table.
**Visual:** triple constraint triangle; 4-phase flow. · **Activity:** principal wants a parent portal added in Poush, same go-live — negotiate. · **Misconception:** "PM = making a Gantt chart" / "Agile projects need no PM".

## S8 — WBS, Gantt Charts & Network Diagrams
**Hook:** "Build the SIS" can't be scheduled. "Import 1,800 student records from Excel" can. How do you get from one to the other, and how do you draw it?
**Concepts:**
1. **Work breakdown structure** — hierarchical decomposition into work packages; 100% rule; WBS dictionary.
2. **Activities, durations & dependencies** — predecessors; FS/SS/FF/SF; the SIS activity list A–J.
3. **Gantt chart** — bars on a calendar; shows when & how long; weak at dependencies.
4. **Network diagram (AON)** — boxes + arrows; shows order & parallel paths; basis for CPM.
**§7A:** WBS dictionary · bad vs good work packages (≥6) · dependency types · SIS activity list · Gantt elements · Gantt vs network comparison · "which chart for which job?" (≥6).
**Visual:** WBS tree; SIS Gantt; SIS AON network. · **Solved problems:** build the SIS WBS; draw the Gantt chart. · **Misconception:** "A Gantt chart shows the critical path by itself."

## S9 — Scheduling: PERT Estimates, CPM, Slack & the Critical Path
**Hook:** Fewa Tech says the fees module takes "about 14 weeks"; the accountant says eSewa approval alone took 2 months. Which number goes in the plan — and which activities can't slip at all?
**Concepts:**
1. **PERT three-point estimate** — te = (o + 4r + p)/6; σ = (p − o)/6.
2. **CPM forward & backward pass** — ES/EF (max of predecessors' EF), LF/LS (min of successors' LS).
3. **Slack & the critical path** — slack = LS − ES; zero-slack chain = longest path = project duration; total vs free slack.
4. **PERT vs CPM** and schedule recovery (crash, fast-track, scope cut, move people from slack activities).
**§7A:** o/r/p comparison · PERT table for SIS · ES/EF/LS/LF comparison · critical vs non-critical examples · total/free/zero slack · PERT vs CPM · what-if table (≥6) · recovery options payoff table.
**Visual:** node anatomy; solved CPM network; critical-path Gantt; what-if Gantt. · **Solved problems:** PERT expected times; full CPM forward/backward pass; critical path; "D slips 3 weeks". · **Activity:** result-publication mini network (days; critical P1-P2-P3-P6 = 11 days). · **Misconception:** "The critical path is the most important/hardest work."

## S10 — Using Project Management Software (Lab practical 1)
**Hook:** You computed 40 numbers by hand for 10 activities. Real projects have 300 activities and change every week. Let the software do the arithmetic — your job is the logic.
**Concepts:**
1. **What PM software does** — ProjectLibre, MS Project, GanttProject, Jira/Trello (agile boards).
2. **The 8-step workflow** — calendar → tasks/WBS → durations → links → resources → baseline → track → report.
3. **Resources & costs** — resource sheet, assignments, over-allocation, levelling; SIS one-time cost NPR 28 lakh mapped to WBS/activities.
4. **Baseline & tracking** — baseline vs actual vs forecast; variance; tracking Gantt.
**§7A:** tool comparison · step × menu × SIS entry · resource sheet · budget table · baseline/actual/forecast/variance · status situations → action (≥6).
**Visual:** software workflow; tracking Gantt at week 20. · **Solved problems:** Lab 1 — enter the SIS plan into ProjectLibre and check it matches the hand CPM; tracking at week 20 (forecast 40, +2 wk). · **Activity:** Lab 1 brief. · **Misconception:** "The software makes the plan."

---

## End-of-unit
Capstone solved problem (SIS add-on: biometric attendance module — PERT → CPM → critical path P-Q-S-U = 13 wk,
R total slack 2 / free slack 0) · cheat sheet · glossary · consolidated quiz (12 MCQs + short/applied/discussion).
