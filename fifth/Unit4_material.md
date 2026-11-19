# IT 242 — Unit 4: Planning
### Full Lecturer-Ready Session Material (S11–S15)

**Program:** BIM, 5th Semester · **Course:** IT 242 Software Design and Development · **Unit weight:** 5 lecture hours
**Sessions:** S11–S15 (50 min each, one session per lecture hour) · **Local context:** Nepal / South Asia
**Format:** Markdown — source of truth; the built deck is `IT242_Unit4.pptx`, regenerated via `/usr/bin/python3 build_unit4_pptx.py` → `IT242_Unit4.pptx` (imports `deckkit.py`). Diagrams are built by `/usr/bin/python3 build_unit4_images.py` into `images/`. Built to **COURSE_MATERIAL_STANDARD.md** — self-contained, PDF-safe, and carrying the **§7A depth tables** (every confusable set → a comparison table; every "X vs not-X" idea → a concrete-example table; every claim → a scaffolding table). All economic-feasibility arithmetic (NPV, ROI, break-even, sensitivity, weighted scores) is **computed and asserted in the build script**; every figure below is copied from that computation.
**Sources:** **Valacich & George**, *Modern Systems Analysis and Design* 9e (lead text — ch4 identifying & selecting projects, corporate & IS planning; ch5 initiating & planning, feasibility, the Baseline Project Plan, structured walkthroughs) · **Dennis, Wixom & Roth**, *Systems Analysis and Design* 7e (project selection, feasibility analysis) · **Sommerville**, *Software Engineering* 10e. Topic-by-topic mapping is in `Unit4_content_outline.md` §0.

> **How to read this file.** This is written to **carry a full 50 minutes on its own.** Each session
> has **minute markers** `[~X min]`, the actual **explanation to deliver** (prose, not just bullets),
> a **worked Nepal example**, a **common misconception + correction**, a **🎯 exam-ready answer**, an
> embedded **§7A depth table**, a **timed in-class activity**, and lecturer cue cards in `> 🎙️` blocks.
> `[SLIDE]` marks slide-ready blocks; `🖼️` marks diagram cues. Pace tags: `[THEORY] [EXAMPLE]
> [ACTIVITY] [QUIZ]`. Total per session: **5 + 35 + 5 + 3 + 2 = 50 min.** The 36 depth tables below
> (including the running-case table) are the SAME ones generated in `build_unit4_pptx.py`, with identical
> headers and rows, in the same order, so this source and the deck stay in sync.

> ⚠️ **Exam-alignment note.** **No IT 242 past paper was available.** Every **🎯 exam-ready answer**
> and the end-of-unit quiz are derived from the **syllabus wording + the prescribed textbooks**
> (Valacich & George as the lead text), not from a real past paper. Treat the framings as strong model
> answers, and replace them with real-paper phrasing if a TU/BIM IT 242 paper surfaces.

> 📌 **Numbering note.** The official IT 242 syllabus has **no Unit 3** — the units run 1, 2, 4, 5, 6,
> 7, 8 and total **48 lecture hours.** This is Unit 4 by official numbering; its sessions (S11–S15)
> continue directly from Unit 2's S7–S10, and the next unit is Unit 5 (Analysis).

> 🏫 **Running case — FICTIONAL.** *Model College* (Lakeside Road, Pokhara), its *Student Information
> System (SIS)* and the vendor *Fewa Tech* are invented for teaching. The college, its people, its
> numbers and its project are fictional; real Nepali services and laws named alongside it (eSewa,
> Khalti, TU, the Individual Privacy Act, the Electronic Transactions Act, etc.) are used only as
> familiar context.

---

## Unit 4 — Learning Outcomes
By the end of this unit, students will be able to:
1. **Describe** how projects are identified, ranked and selected, and apply weighted scoring to choose one (S11).
2. **Explain** corporate strategic planning and IS planning, and contrast top-down with bottom-up planning (S12).
3. **Describe** project initiation and planning activities, write a scope statement, and name the six feasibility types (S13).
4. **Classify** costs and benefits and compute NPV, ROI and the break-even point with discounting (S14).
5. **Assess** technical risk and the other feasibility types; build and review a Baseline Project Plan (S15).

> Planning is the FIRST phase of the SDLC (Unit 1). It decides whether the SIS is built at all. Its output — the Baseline Project Plan — is what Analysis (Unit 5) starts from, and its schedule uses Unit 2's Gantt charts.

### Unit 4 — Roadmap
| This unit (S11–S15) | Where the rest of the course picks it up |
|---|---|
| S11 — Identifying & selecting systems development projects | Unit 1 — Systems development environment (done) |
| S12 — Corporate & information systems planning | Unit 2 — Project management (done) |
| S13 — Initiating & planning projects; the six feasibility types | Unit 5 — Analysis (requirements, DFDs, E-R) |
| S14 — Economic feasibility — costs, benefits, NPV, ROI, break-even | Unit 6 — Design (database, forms, interfaces) |
| S15 — Technical, operational, schedule, legal & political feasibility; the Baseline Project Plan | Unit 7 — Implementation & maintenance |
|  | Unit 8 — Object-oriented development (UML) |

### The running case used in every session

[SLIDE] **Our running case — the numbers this unit uses**

> **Deliver (≈2 min, at the start of S11 or as pre-reading):** "In Units 1 and 2 we chose a
> development model for the Model College SIS and scheduled it. Unit 4 steps back to the decision that
> comes first: **should the college build it at all?** Every number in this table is used in this unit's
> solved problems — the one-time cost, the yearly running cost, the yearly benefit, the 5-year life and
> the 10% discount rate. The decision is exactly the one real Nepali colleges face." Walk the table row by row; ask students to copy the last four rows into
> their notebooks, because S14 uses them for the NPV, ROI and break-even calculations.

**📊 Depth table — Our running case — the numbers this unit uses**

| Item | Detail (Model College SIS — fictional) |
|---|---|
| Organisation | Model College, Lakeside Road, Pokhara — ~1,800 BIM/BBA/BBS students |
| Today | Admission in a paper register, fees in Excel, marks in separate sheets per department |
| Proposed system | SIS: admission, fees (cash/eSewa/Khalti), exam forms, results, SMS, parent portal |
| Who builds it | Fewa Tech, Pokhara (fictional) — Scrum team; IT coordinator is Product Owner |
| One-time cost | NPR 28,00,000 (development, hardware, data conversion, training) |
| Recurring cost | NPR 4,00,000 per year (maintenance contract, hosting, SMS) |
| Tangible benefit | NPR 12,00,000 per year (overtime saved, fee leakage recovered, paper saved) |
| Life & rate | 5-year life · discount rate 10% · ~9 months to build, start Shrawan 2083 |

*ℹ️ These figures are used in every Unit 4 solved problem — and must agree with Unit 2's budget.*

> 🎙️ Speaker note: The Unit 2 budget and schedule use these same figures (NPR 28,00,000 one-time, NPR 4,00,000 per year, ~9 months from Shrawan 2083). If students spot a mismatch with Unit 2, the CASE_BIBLE figures win.

---
---

# S11 — Identifying & Selecting Systems Development Projects
**Lecture hour 1 of 5 (Unit 4) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **One budget, three good ideas**

> **Deliver (≈2 min):** Read the scenario aloud, slowly. "The principal of Model College has about NPR 30 lakh for IT this year. Accounts wants a fee system, the librarian wants a library system, and the BIM teachers want an e-learning portal. All three are good ideas. There is money for one. Who decides — and on what basis?"
>
> **Run a quick reaction (≈3 min):** Take a quick show of hands: which project would you fund — the fee system, the library system or the e-learning portal? Ask two students to justify their vote. Most will answer from feeling ("fees matter most", "students need e-learning"). Then ask the question this session answers: **who decides, and on what basis?** Land the agenda: **sources of requests → the three-step process → evaluation criteria → weighted scoring.**

> 🎙️ Speaker note: Keep the show-of-hands result on the board. At the end of the solved problem, compare the class's gut vote with the weighted-scoring result.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Where Project Requests Come From `[THEORY]` `[~8 min]`

[SLIDE] **The higher the source, the bigger and more strategic the project.**

> **Deliver:** Give the definition and write its key words on the board. **Systems development projects are identified by four kinds of sources: top management, a steering committee, user departments, and the IS (IT) group. Each source sees the organisation from a different height, so each tends to propose a different kind of project.**
> Then make four points:
> - **Top management proposes big, strategic, long projects ("one SIS for the whole college").** The principal sees the whole college and the next five years, so her requests are naturally college-wide — and naturally expensive and slow to deliver.
> - **A steering committee — managers from several departments — weighs cross-department value and cost.** Because several managers sit at one table, the committee is where one office's wish is weighed against another's. Its weakness is that meetings are slow and members bargain for their own office.
> - **User departments propose small, local fixes fast ("an Excel macro for late fees").** The accountant feels one pain every day and wants it gone this month. Such projects are cheap and quick, but when every office builds its own tool, 'islands of data' appear.
> - **The IS group proposes technical integration and upgrades ("move the server to the cloud").** The IT officer sees servers, backups and licences. These projects keep the lights on, but they rarely change how the business itself works.
>
> Ask of any request: **who asked for it?** The answer predicts how big, how strategic and how risky it is likely to be.

- 🇳🇵 **Local example (walk through it):** At Model College the accountant asks for an SMS-reminder app (user department), the IT officer asks for cloud backup (IS group), and the principal asks for one integrated SIS (top management). The steering committee — principal, accountant, exam chief, IT officer — receives all three and must rank them. Notice that the three requests differ in size exactly as the source table predicts: the principal's is the biggest, the accountant's the smallest.

> ❌ **Common misconception:** *"Requests only come from the IT department."*
> ✅ **Correction — say it out loud:** "Most requests come from users and managers who feel a business pain. The IT group is only one of four sources — and often the least strategic one." In the hook, not one of the three projects came from the IT officer.

> 🎯 **Exam-ready answer:** "Project requests come from four sources: top management (strategic, large, long projects), a steering committee (cross-functional projects with formal cost-benefit review), user departments (narrow, fast, local projects), and the IS group (projects that integrate with existing systems). The source shapes the project's size, scope and strategic value."

> 🎙️ Speaker note: ~8 min. Ask which source the three hook projects came from. Key terms: top management · steering committee · user department · IS development group · strategic focus.

**📊 Depth table — Four sources of project requests (adapted from Valacich & George)**

| Source | Typical focus | Typical project | Strength | Weakness |
|---|---|---|---|---|
| Top management | Strategic, whole-organisation | College-wide SIS | Big strategic payoff | Large, long, risky |
| Steering committee | Cross-department | Shared fee + exam module | Formal cost-benefit; balanced | Slow; politics between members |
| User department | Narrow, local, non-strategic | Late-fee Excel tool (accounts) | Fast; few approvals | Islands of data; duplication |
| IS / IT group | Integration, technology | Move server to cloud; backups | Fits existing systems | Less attention to business value |

*ℹ️ Real colleges mix these: at Model College the principal sponsors the SIS, a steering committee ranks requests, and the IT officer advises.*

**📊 Depth table — Requests at Model College — who asked, and what it means**

| Request | Source | Size | What happens if it is chosen |
|---|---|---|---|
| One SIS for admission, fees, exams, results | Principal (top management) | Large · 9 months | Whole college changes; big benefit, big risk |
| Block exam form until dues are cleared | Steering committee | Medium | Fee and exam offices must agree on one rule |
| SMS reminder for unpaid fees | Accounts (user dept.) | Small · 2 weeks | Quick win; may duplicate the student list |
| Online library catalogue | Librarian (user dept.) | Medium | Useful, but separate from student records |
| Daily cloud backup of Excel files | IT officer (IS group) | Small | Safer data; no new business feature |
| Parent login to see marks and dues | Principal + steering committee | Medium | Better parent trust; needs SIS data first |

*ℹ️ Read the 'Source' column against the 'Size' column: the higher the source, the bigger the request. The last row shows that a good idea can still depend on another project being done first.*

#### Concept 2 — The Identification & Selection Process `[THEORY]` `[~8 min]`

[SLIDE] **Collect → compare → commit. Same yardstick for every request.**

> **Deliver:** Give the definition and write its key words on the board. **Project identification and selection is a three-step process: (1) identify potential development projects, (2) classify and rank them using agreed criteria, and (3) select the projects to fund and start. Its output is a schedule of approved projects.**
> Then make four points:
> - **Identify: collect all requests (from the four sources) into one list.** Nothing is ranked until everything is on one list. A request that never reaches the list is never considered fairly.
> - **Classify & rank: score each request on the same criteria, with weights agreed in advance.** Two rules make ranking fair: one set of criteria for every request, and weights fixed before anyone sees a score. The solved problem at the end of this session works the arithmetic in full.
> - **Select: fund the top projects that fit the budget and staff; the rest wait or are dropped.** Ranking is not funding. The committee goes down the ranked list until the budget and the available people run out; what is left waits or is dropped.
> - **Repeat every year — and re-decide after each phase (incremental commitment).** Selection is not a once-only vote. The selected project must earn its next tranche of money after every phase — Valacich & George call this **incremental commitment**.
>
> The deliverable students must name is **the schedule of approved projects**: collect → compare → commit, with the same yardstick for every request.

> 🖼️ Visual: `s11_selection_process.png` — the four sources of requests (top management, steering committee, user departments, IS/IT group) feed three boxes left to right — 1 identify, 2 classify & rank (criteria, weights), 3 select — which produce the output 'schedule of approved projects'. A band underneath reads 'incremental commitment: after EACH phase, decide again — continue, change scope, or stop'.

- 🇳🇵 **Local example (walk through it):** The college's steering committee lists the three requests (identify), scores them on five weighted criteria — SIS 4.00, library 3.45, e-learning 3.10 (classify & rank) — and funds the SIS this year while the library system is deferred (select). Their minute is the 'schedule of approved projects'. The library system is not rejected for ever. It is deferred, and it goes back on next year's list.

> ❌ **Common misconception:** *"Once a project is selected, it is committed until the end."*
> ✅ **Correction — say it out loud:** "Selection is incremental commitment: after planning, analysis and design the project is re-evaluated and can be redirected or cancelled." The incremental-commitment table below shows six points where the SIS could still be stopped or redirected.

> 🎯 **Exam-ready answer:** "Project identification and selection has three steps: identifying potential projects from all sources; classifying and ranking them on agreed, weighted criteria; and selecting the projects to fund, matched to available resources. The deliverable is a schedule of specific IS development projects. Decisions follow incremental commitment — each project is re-evaluated after every phase."

> 🎙️ Speaker note: ~8 min. Walk the picture left to right with the three college requests. Key terms: identification · classification & ranking · selection · schedule of projects · incremental commitment.

**📊 Depth table — The three steps — what happens at Model College**

| Step | Key question | Activity | SIS example |
|---|---|---|---|
| 1  Identify | What could we build? | Gather requests from all four sources | List: SIS, library system, e-learning portal |
| 2  Classify & rank | Which matters most? | Score each request on weighted criteria | Steering committee scores the three (S11 solved problem) |
| 3  Select | What do we fund now? | Match top-ranked projects to budget and staff | SIS approved; library deferred to next year |
| Output | What did we decide? | Schedule of approved projects | SIS starts Shrawan 2083; library reconsidered 2084 |

*ℹ️ The 'Output' row is what students must name as the deliverable of selection: a schedule of approved projects, not a single decision.*

**📊 Depth table — Incremental commitment — decision points in the SIS project**

| After this phase… | Decision options | What the college learns | Benefit of deciding again |
|---|---|---|---|
| Project selection | Fund / defer / drop | SIS ranks first (4.00) | Money goes to the most valuable idea |
| Planning (Unit 4) | Go / redirect / cancel | NPV positive but small (NPR 2.3 lakh) | Can still stop before big spending |
| Analysis (Unit 5) | Continue / cut scope | Parent portal needs more than expected | Scope trimmed before design |
| Design (Unit 6) | Build / change design | Payment link needs a different API | Fix on paper, not in code |
| Each sprint review | Next sprint / re-plan | Clerks find the fee screen slow | Course corrected within 2 weeks |
| After go-live | Maintain / enhance / retire | Usage data on modules | Investment kept under review |

*ℹ️ Incremental commitment = you never sign a blank cheque. The project earns the next phase's money at each step.*

#### Concept 3 — Evaluation Criteria for Ranking Projects `[THEORY]` `[~8 min]`

[SLIDE] **Agree the ruler before you measure the projects.**

> **Deliver:** Give the definition and write its key words on the board. **Projects are ranked on criteria such as strategic alignment, potential benefits, resource availability, project size and duration, and technical difficulty or risk. Value-chain analysis helps by showing where in the organisation's activities a system adds the most value.**
> Then make four points:
> - **Strategic alignment: does it move the organisation toward its mission and objectives?** Strategic alignment is usually the heaviest criterion: a system that does not move the organisation toward its mission is a cost, not an investment. S12 shows where Model College's mission comes from.
> - **Benefits vs resources: how much value, and do we have the money, people and time?** Benefits and resources pull in opposite directions. The biggest benefit often needs the most money and people, so both must be scored.
> - **Size & risk: larger, newer-technology projects are riskier and score lower on those criteria.** Size and technical risk are scored so that **5 means small and safe**. A huge project that uses unfamiliar technology gets a LOW score on these rows. Students often get this backwards.
> - **Weights reflect priorities; agree them BEFORE scoring so no project is favoured.** If the weights are set after the scores are known, anyone can tune them so that their favourite project wins. Fixing the weights first is what makes the ranking defensible.
>
> Value-chain analysis is the tool behind the 'value chain' row. A system that improves a core activity (admission, fees, exams) scores higher than one that improves a support activity (the library). **Agree the ruler before you measure the projects.**

- 🇳🇵 **Local example (walk through it):** The steering committee agrees weights first: strategic alignment 30, benefits 25, resources 15, size 10, technical risk 20. The SIS scores high on alignment and benefits but low on size; the library system scores high on resources and risk but low on alignment. Weighted totals, not gut feeling, decide. The solved problem below does exactly this arithmetic, and the picture after it shows which criteria carry the SIS to first place.

> ❌ **Common misconception:** *"Pick the project with the biggest benefit."*
> ✅ **Correction — say it out loud:** "A big benefit with unavailable resources or very high risk can lose to a smaller, surer project. Ranking uses ALL criteria, weighted." The 'Change the weights' activity shows how a different set of priorities can change the winner.

> 🎯 **Exam-ready answer:** "Projects are evaluated on criteria such as strategic alignment, value-chain contribution, potential tangible and intangible benefits, resource availability, project size and duration, and technical difficulty and risk. The organisation agrees weights for these criteria in advance, scores each project, and ranks them by weighted total so that selection is consistent and defensible."

> 🎙️ Speaker note: ~8 min. Stress: weights agreed first, then scores. Key terms: evaluation criteria · strategic alignment · value-chain analysis · weighting · technical risk.

**📊 Depth table — Evaluation criteria — the question behind each one**

| Criterion | Question it asks | SIS answer | Library-system answer |
|---|---|---|---|
| Strategic alignment | Does it serve the mission/objectives? | Yes — 'faster, transparent services' | Partly — supports study, not admin |
| Value chain | Which core activity does it improve? | Admission, fees, exams (core) | Library service (support) |
| Potential benefits | How much value, tangible + intangible? | NPR 12 lakh/yr + parent trust | Fewer lost books; smaller |
| Resource availability | Money, people, time available? | Needs most of the budget | Fits budget easily |
| Size / duration | How big and how long? | Large — 9 months | Small — 3 months |
| Technical risk | How new / uncertain is the technology? | Medium — payment APIs new | Low — standard package |

*ℹ️ Every row gives the SIS and the library system a different answer, which is why one criterion alone cannot decide. The weights in the solved problem combine them.*

**📊 Depth table — Strong vs weak project candidates (college first, then other Nepal cases)**

| Candidate | Verdict | Why (criteria) | Consequence if funded |
|---|---|---|---|
| Model College SIS | Strong | High alignment + benefits; medium risk | Core processes fixed; trust rises |
| Model College new website theme | Weak | Low benefit; no strategic change | Money spent, no pain removed |
| Model College e-learning portal (now) | Medium | Aligned, but no student data yet; risky | Built on Excel data — rework later |
| Cooperative mobile app before core system | Weak | Builds on unreliable records | App shows wrong balances |
| Hospital token/queue system | Strong | Small, cheap, visible benefit | Shorter OPD queues quickly |
| Municipality custom ERP from scratch | Weak | Huge size + high risk; no IT staff | Late, over budget, abandoned |
| Bank's eSewa/Khalti QR integration | Strong | Strategic; proven technology | More digital payments, fewer cash queues |

*ℹ️ Strong candidates combine alignment and benefit with manageable risk; weak ones fail on at least one criterion, usually alignment or risk.*

#### ✏️ SOLVED PROBLEM — Choose one of three college projects by weighted scoring `[EXAMPLE]` `[~6 min]`

[SLIDE] **Choose one of three college projects by weighted scoring**

**Problem.** Model College can fund ONE project this year: (A) the SIS, (B) a library management system, (C) an e-learning portal. The steering committee agreed weights: strategic alignment 30, potential benefits 25, resource availability 15, size/duration 10, technical risk 20. Scores (1–5) are in the previous table. Which project should be selected?

**Data table** (in the deck it is the slide just before the problem — the 'previous table' the problem refers to):

**📊 Depth table — Weighted scoring — the data (scores 1–5, 5 = best; for risk, 5 = LOWEST risk)**

| Criterion (weight) | A  SIS | B  Library system | C  E-learning portal |
|---|---|---|---|
| Strategic alignment (30) | 5 | 3 | 4 |
| Potential benefits (25) | 5 | 3 | 3 |
| Resource availability (15) | 3 | 4 | 3 |
| Project size / duration (10) | 2 | 4 | 3 |
| Technical difficulty / risk (20) | 3 | 4 | 2 |
| Weighted total (÷100) | 4.00 | 3.45 | 3.10 |

*ℹ️ Weights add to 100. Weighted total = Σ (score × weight) ÷ 100, so the maximum possible is 5.00.*

**Steps.**
1. Check the weights add to 100: 30 + 25 + 15 + 10 + 20 = 100. ✔
2. A (SIS): 5×30 + 5×25 + 3×15 + 2×10 + 3×20 = 150 + 125 + 45 + 20 + 60 = 400 → 400 ÷ 100 = 4.00.
3. B (Library): 3×30 + 3×25 + 4×15 + 4×10 + 4×20 = 90 + 75 + 60 + 40 + 80 = 345 → 3.45.
4. C (E-learning): 4×30 + 3×25 + 3×15 + 3×10 + 2×20 = 120 + 75 + 45 + 30 + 40 = 310 → 3.10.
5. Rank: A 4.00 > B 3.45 > C 3.10. Sanity check: A loses on size and resources but wins strongly on the two heaviest criteria.

**Worked answer.** Select the SIS (weighted score 4.00 of 5.00). The library system (3.45) is the runner-up and can be scheduled next year; the e-learning portal (3.10) should wait until the SIS provides clean student data. Always show the multiplication, the totals, AND one sentence explaining why the winner wins.

> 🎙️ Speaker note: ~6 min. Let pairs compute B and C before revealing. Insist that students show every multiplication and total, then add one sentence of interpretation.

[SLIDE] **The weighted scores, criterion by criterion**

> 🖼️ Visual (full slide): `s11_weighted_scores.png` — Each coloured block = score × weight ÷ 100. The SIS wins on the two heaviest criteria (alignment, benefits).

#### 🛠 ACTIVITY — "Change the weights" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Raise one weight — does the winner change?**

> **Run it:**
> 1. In pairs: the college board says 'we have little money this year' — raise resource availability to 35 and cut strategic alignment to 10 (others unchanged).
> 2. Recompute the three weighted totals using the same scores.
> 3. Does the winner change? Write one sentence explaining why.
> 4. Share: what does this tell you about who sets the weights?

**✅ Expected answer (on the slide face, so the PDF carries it).** New totals: A = (50+125+105+20+60)/100 = 3.60; B = (30+75+140+40+80)/100 = 3.65; C = (40+75+105+30+40)/100 = 2.90. The library system now narrowly wins. Lesson: weights encode priorities — agree them before scoring, openly, or the ranking can be steered.

> 🎙️ Speaker note: Have one pair show their working on the board. The lesson is not 'the library is better'; it is that whoever sets the weights shapes the result, so weights must be agreed openly and first.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** Which source typically proposes small, fast, local projects?
a) top management  b) steering committee  c) ✅ **user departments**  d) the board
*(Why: user departments see one local pain and want it fixed quickly.)*

**MCQ 2.** The correct order of the selection process is:
a) select → rank → identify  b) ✅ **identify → classify & rank → select**  c) rank → identify → select
*(Why: identify everything first, then compare on agreed criteria, then fund the top of the list.)*

**MCQ 3.** 'Re-deciding after each phase whether to continue' is called:
a) scope creep  b) ✅ **incremental commitment**  c) bottom-up planning  d) baselining
*(Why: the project must earn the next phase's money at every decision point; it can be redirected or cancelled.)*

**Q4.** Weights 40/40/20, scores 3, 4, 5. Weighted total?
✅ **(3×40 + 4×40 + 5×20) ÷ 100 = (120 + 160 + 100) ÷ 100 = 3.80**

**Discussion prompt:** *Who should sit on the college's steering committee, and why not only the IT officer?*

> 🎙️ Speaker note: The discussion should conclude that the committee needs every office that is affected (principal, accounts, exam section, library) plus the IT officer as adviser. A committee made only of IT staff scores technology, not business value.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** Every college, bank and ministry in Nepal has more IT ideas than money. The analyst who can rank them transparently — with a table, not a hunch — earns management's trust. In your first job, the request you are handed has usually already passed through this process. Knowing the process lets you ask the right first question: *where does this project rank, and why?*

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. Requests come from top management, a steering committee, user departments, and the IS group — each with its own focus.
2. Process: identify → classify & rank on weighted criteria → select; output = a schedule of approved projects.
3. Weighted scoring makes choices consistent; incremental commitment lets you stop or redirect after every phase.

**Next session (S12):** corporate strategic planning and IS planning: where the 'strategic alignment' score actually comes from.

---
---

# S12 — Corporate & Information Systems Planning
**Lecture hour 2 of 5 (Unit 4) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **Three offices, three systems, one student typed three times**

> **Deliver (≈2 min):** Read the scenario aloud, slowly. "Five years ago the accounts office bought a fee program, the exam section built its own marks sheets, and the library bought a catalogue app. Each worked alone. Today none of them share a student list, and every student is typed in three times. Nobody planned this — and that is exactly the problem."
>
> **Run a quick reaction (≈3 min):** Ask: **whose job was it to stop this?** Take answers: the IT officer, the principal, the accountant. The honest answer is "nobody's", because there was no plan for anyone to follow. Land the agenda: **why plan → corporate strategic planning → IS planning → top-down vs bottom-up.**

> 🎙️ Speaker note: This hook is the 'before' picture for the whole session; return to it in Concepts 1 and 4.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Why a Planning-Based Approach? `[THEORY]` `[~6 min]`

[SLIDE] **No plan → islands of systems. A plan → one connected system.**

> **Deliver:** Give the definition and write its key words on the board. **A planning-based approach selects projects because they fit a written organisational plan, rather than ad hoc — whoever asks loudest. Without a plan, organisations build islands of systems that duplicate data, cannot talk to each other, and do not serve the strategy.**
> Then make four points:
> - **Ad hoc selection reacts to today's pain; planned selection serves the next 3–5 years.** Ad hoc selection answers whoever is loudest this month. A plan answers what the college needs over the next three to five years.
> - **A plan shows which systems must come first (shared data before reports built on it).** Some systems are foundations. Results, the parent portal and the library all depend on a clean student record, so the student database must come first, and only a plan reveals this order.
> - **It lets managers compare projects against the same strategic goals.** When every request is compared against the same written goals, the decision can be explained to the department whose project lost.
> - **Planning costs time, but prevents rework and duplicate spending later.** Planning takes weeks. Rebuilding three disconnected systems takes years and lakhs of rupees.
>
> Point back to the hook: three offices, three systems, one student typed three times. That is the bill for not planning. **No plan → islands of systems. A plan → one connected system.**

- 🇳🇵 **Local example (walk through it):** Before planning, Model College paid three times for three systems that each stored the student list. With a plan, the steering committee decides: build the SIS student database first, then add fees, exams, parent portal and — next year — the library, all on the same data. The same logic is why banks moved branch-level tools onto one core-banking system: one view of each customer.

> ❌ **Common misconception:** *"Planning delays real work, so skip it and start coding."*
> ✅ **Correction — say it out loud:** "Unplanned projects are fast to start but expensive to live with: duplicated data, systems that can't connect, and repeated purchases. Planning is cheap compared to rebuilding." The cost of skipping the plan is visible in every 'ad hoc result' cell of the table below.

> 🎯 **Exam-ready answer:** "A planning-based approach selects and sequences IS projects according to the organisation's strategic plan and IS plan rather than ad hoc requests. It prevents isolated systems with duplicated, inconsistent data, ensures shared foundations are built first, and lets projects be compared against common strategic goals."

> 🎙️ Speaker note: ~6 min. Use the hook story as the 'before' picture. Key terms: ad hoc selection · planning-based approach · islands of information · sequencing.

**📊 Depth table — Ad hoc vs planned project selection — what actually happens**

| Situation | Ad hoc result | Planned result | Benefit of planning |
|---|---|---|---|
| Accounts wants a fee app | Buys its own; own student list | Fee module of one SIS | One student record, no re-typing |
| Exam wants faster results | Bigger Excel sheets | Marks module reads SIS data | Results linked to dues and courses |
| Parents want online marks | Separate parent site | Parent portal on SIS data | No double data entry |
| Library wants a catalogue | Stand-alone app | Scheduled after SIS, linked to students | Borrowing tied to enrolment |
| IT officer wants a new server | Bought before needs are known | Sized for the SIS plan | No under/over-buying |
| Bank: branches buy own tools | Customer data in 50 places | Central core-banking first | One view of each customer |

*ℹ️ Every 'ad hoc result' creates a separate copy of data or a separate purchase; every 'planned result' reuses one shared foundation.*

#### Concept 2 — Corporate Strategic Planning `[THEORY]` `[~8 min]`

[SLIDE] **Mission = why. Objectives = what, measurably. Strategy = how we win.**

> **Deliver:** Give the definition and write its key words on the board. **Corporate strategic planning is the ongoing process of defining an organisation's mission, objectives and strategies. It describes where the organisation is now (current enterprise), where it wants to be (future enterprise), and the plan to move between them.**
> Then make four points:
> - **Mission statement: why the organisation exists — its purpose, in a few sentences.** Keep it short. Model College's mission fits in one sentence: affordable, quality management education with transparent, caring services.
> - **Objective statements: measurable goals that move it toward the mission.** An objective must be measurable. 'Admission processed within 1 day by 2084' can be checked; 'better admission' cannot.
> - **Competitive strategy: how it will win — low cost, differentiation, or focus on a niche.** There are three classic choices: be the cheapest (low-cost producer), be different or better (differentiation), or serve one segment very well (focus). Model College chooses differentiation: 'the most transparent college in Pokhara'.
> - **IS planning then asks which information systems support these choices.** Corporate planning comes first and IS planning follows from it. Without a strategic plan, IS planning has nothing to align to.
>
> The chain to remember: **mission → objectives → strategy → systems.** Break any link and the system loses its strategic-alignment score. Mission = why. Objectives = what, measurably. Strategy = how we win.

> 🖼️ Visual: `s12_strategic_planning.png` — current enterprise (paper register, Excel fees, result-day chaos) → the strategic plan (mission — why we exist; objectives — measurable goals; competitive strategy — how we win) → future enterprise ('most trusted college in Pokhara', online services). Caption: strategic planning comes FIRST; IS planning then asks which systems move the college from left to right.

- 🇳🇵 **Local example (walk through it):** Model College's mission promises 'transparent, caring services'. Objective: fee dues known in real time with leakage under 1%. Strategy: differentiation — be the most transparent college in Pokhara. That chain is why the SIS scored 5 on strategic alignment in S11: it directly delivers objectives 1–4. Read the strategic-plan table below from left to right: each objective points straight at the SIS module that delivers it.

> ❌ **Common misconception:** *"A mission statement is a slogan on the website."*
> ✅ **Correction — say it out loud:** "A real mission drives objectives, objectives drive projects. If no objective needs a proposed system, the system has no strategic alignment." Test any mission by asking: which objective and which project does it lead to?

> 🎯 **Exam-ready answer:** "Corporate strategic planning is an ongoing process that defines the organisation's mission (why it exists), objectives (measurable goals) and competitive strategy (low-cost, differentiation or focus) to move from the current enterprise to a desired future enterprise. It must come before IS planning, which identifies the information systems that support it."

> 🎙️ Speaker note: ~8 min. Build Model College's mission and objectives with the class. Key terms: corporate strategic planning · mission statement · objective statements · competitive strategy · current vs future enterprise.

**📊 Depth table — Model College's strategic plan (fictional)**

| Element | Model College | What IS must support |
|---|---|---|
| Mission | Affordable, quality management education with transparent, caring services | Services that are fast, fair and visible |
| Objective 1 | Admission processed within 1 day (now 1 week) by 2084 | Online admission module |
| Objective 2 | Fee dues known in real time; leakage below 1% | Fee module with eSewa/Khalti + receipts |
| Objective 3 | Results published within 30 days of exams | Marks & results module |
| Objective 4 | Every parent can see marks & dues online | Parent portal + SMS |
| Competitive strategy | Differentiation: 'most transparent college in Pokhara' | An SIS that parents and students trust |

*ℹ️ Each objective is measurable and maps to one SIS module in the right-hand column. That mapping is what 'strategic alignment' means in practice.*

**📊 Depth table — Three competitive strategies — with Nepal examples**

| Strategy | Meaning | Nepal example | IS that supports it |
|---|---|---|---|
| Low-cost producer | Win by being cheapest | Budget airline; low-fee community campus | Cost control, automation, lean staff |
| Product differentiation | Win by being different/better | Hospital with online reports; Model College's transparency | Customer portals, quality tracking |
| Product focus / niche | Win by serving one segment very well | Trekking agency for one region; IT-only college | Specialised CRM, niche booking |

*ℹ️ Model College chooses differentiation. A community campus competing on low fees would justify a very different set of systems.*

#### Concept 3 — Information Systems Planning (ISP) `[THEORY]` `[~8 min]`

[SLIDE] **ISP turns the strategic plan into a list of systems and the order to build them.**

> **Deliver:** Give the definition and write its key words on the board. **Information systems planning is an orderly way to assess the information needs of an organisation and define the systems, databases and technologies that will best satisfy them. It is done in three steps: describe the current situation, set the future direction, and develop a transformation plan.**
> Then make four points:
> - **Current situation: which systems, data, people and technology exist today?** The current situation is an honest inventory. Model College has a paper register, Excel files, a Facebook page, 12 PCs and one IT officer.
> - **Future direction: which systems and data does the strategic plan require?** The future direction comes from the strategic plan: for each objective, which systems and which data are needed?
> - **Transformation plan: which projects, in what order, with what resources?** The transformation plan is the sequence of projects that gets the college from today to that future: year 1 SIS, year 2 library, year 3 e-learning.
> - **Planning matrices link functions, data and locations to spot shared data.** A planning matrix crosses functions with data entities. Read down a column: if every function uses STUDENT, the student database is the foundation and must be built first.
>
> ISP turns the strategic plan into a list of systems and the order to build them; the hardware is decided last. The entities in the matrix (STUDENT, FEE_INVOICE, MARKS, COURSE) return in Unit 5 as the E-R model.

- 🇳🇵 **Local example (walk through it):** Model College's IS plan: current situation — register, Excel and a Facebook page; future direction — one SIS database used by every office; transformation plan — year 1 SIS (fees, exams, results, parent portal), year 2 library, year 3 e-learning. The function-to-data matrix proved STUDENT must come first. The matrix below is the evidence for that order; the IS-plan outline after it is the document the college would actually write.

> ❌ **Common misconception:** *"IS planning means deciding which computers to buy."*
> ✅ **Correction — say it out loud:** "Hardware is a small part. ISP decides which SYSTEMS and DATA the organisation needs and in which order; technology choices follow from that." In the IS-plan outline below, hardware appears only inside 'current situation'. It is one fact among many, not the plan.

> 🎯 **Exam-ready answer:** "Information systems planning is an orderly means of assessing an organisation's information needs and defining the systems, databases and technologies that best satisfy them. It describes the current situation, determines the future direction from the corporate strategic plan, and develops a transformation plan of projects. Planning matrices link functions, data and locations."

> 🎙️ Speaker note: ~8 min. Show the matrix — students meet these entities again in Unit 5 E-R. Key terms: information systems planning (ISP) · transformation plan · planning matrix · function-to-data entity · IS plan.

**📊 Depth table — A planning matrix: college functions × data entities (C = create, U = use)**

| Function | STUDENT | FEE_INVOICE / PAYMENT | MARKS | COURSE |
|---|---|---|---|---|
| Admission | C | — | — | U |
| Fee collection | U | C | — | — |
| Exam form processing | U | U (dues = 0?) | — | U |
| Marks & results | U | — | C | U |
| Parent portal | U | U | U | U |
| Library (later) | U | U (fines) | — | — |

*ℹ️ Read down a column: STUDENT is used by EVERY function — so the shared student database must be built first. That is the transformation plan's first step.*

**📊 Depth table — Outline of the college's Information Systems Plan**

| Section | Contents | Model College example |
|---|---|---|
| Organisational mission & strategy | From the corporate plan | Transparency; objectives 1–4 |
| IS mission & constraints | Role of IS; budget, staff, policy limits | 'IS makes every service visible'; NPR 30 lakh; 1 IT officer |
| Current situation | Systems, data, hardware, skills today | Register, Excel, Facebook page, 12 PCs |
| Long-term plan (3–5 yrs) | Target systems and data | SIS + library + e-learning on one database |
| Short-term plan (1 yr) | Projects to start now | SIS (fees, exams, results) — this year |
| Conclusions | Risks, dependencies, review dates | Data migration risk; review each Chaitra |

*ℹ️ This outline is what a college would actually write. Its short-term-plan section is the input to S11's selection process.*

#### Concept 4 — Top-Down vs Bottom-Up Planning `[THEORY]` `[~7 min]`

[SLIDE] **Top-down: strategy → systems. Bottom-up: problems → systems.**

> **Deliver:** Give the definition and write its key words on the board. **Top-down planning starts from the organisation's mission and strategy and works down to the systems and projects needed. Bottom-up planning starts from current business problems in individual departments and builds projects up from them. Valacich & George favour top-down for IS planning.**
> Then make four points:
> - **Top-down gives a broad view; systems fit together and share data.** Because top-down starts from the whole organisation, it sees that admission, fees and exams all need the same student record.
> - **Top-down needs senior managers' time and commitment.** Its cost is senior managers' time. If the principal and the committee lose interest, the plan becomes an abstract document that nobody follows.
> - **Bottom-up fixes local pain quickly but can miss the big picture.** Bottom-up is fast: a department fixes its own problem in weeks. But each fix sees only one office.
> - **Bottom-up projects often overlap or leave gaps between departments.** The result of pure bottom-up growth is the hook story: overlapping tools, gaps between offices, and no shared data.
>
> In practice: **set direction top-down, then collect bottom-up requests and fit each one into the plan.** Top-down: strategy → systems. Bottom-up: problems → systems.

> 🖼️ Visual: `s12_is_planning.png` — two columns. Top-down (preferred): corporate strategic plan → IS plan (systems, data, tech) → specific projects (SIS, library…), giving a broad view where projects share data. Bottom-up: accounts' fee app, exam's marks sheet and library's book list assembled later into an 'overall plan' — fast, but overlapping, duplicated and with gaps.

- 🇳🇵 **Local example (walk through it):** Bottom-up, Model College got three disconnected tools. Top-down, the principal and steering committee start from 'transparent services' and derive one SIS on shared data. They still collect bottom-up requests — e.g. the accountant's SMS reminder — but now it becomes a feature of the SIS, not a separate app. The accountant's request does not disappear. It is simply delivered as part of the SIS, using the SIS's single student list.

> ❌ **Common misconception:** *"Bottom-up is wrong and should never be used."*
> ✅ **Correction — say it out loud:** "Bottom-up requests reveal real pain. The trap is using ONLY bottom-up; good planning sets direction top-down and fits bottom-up requests into it." The comparison table's last row shows both approaches side by side for Model College.

> 🎯 **Exam-ready answer:** "Top-down planning derives information systems from the organisation's mission, objectives and strategy, giving a broad, integrated view but needing management commitment. Bottom-up planning starts from current departmental problems, giving quick, practical results but risking duplicated data, gaps and poor alignment. IS planning is preferably top-down, informed by bottom-up requests."

> 🎙️ Speaker note: ~7 min. Point back to the hook: that college grew bottom-up. Key terms: top-down planning · bottom-up planning · integration · alignment · islands of systems.

**📊 Depth table — Top-down vs bottom-up planning**

| Dimension | Top-down | Bottom-up |
|---|---|---|
| Starting point | Mission, objectives, strategy | Current problems in departments |
| Who drives it | Senior management + steering committee | Department heads and users |
| View | Broad, whole organisation | Narrow, one office at a time |
| Integration | Systems planned to share data | Islands of systems likely |
| Speed to first result | Slower to start | Fast, quick wins |
| Main risk | Plan too abstract if managers disengage | Duplication, gaps, misalignment |
| Model College example | Plan says: shared SIS first, then library | Each office buys its own tool (the hook story) |

*ℹ️ In practice: plan top-down, then collect bottom-up requests and check each one against the plan.*

#### 🛠 ACTIVITY — "Mission to project" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Trace one objective down to a system and its data**

> **Run it:**
> 1. In groups of 3, choose ONE Model College objective from the strategic-plan table.
> 2. Name the system or module that supports it.
> 3. Name the data entities it needs (STUDENT, FEE_INVOICE, MARKS…) — does another function already create them?
> 4. Decide: top-down or bottom-up — which way did you just plan?

**✅ Expected answer (on the slide face, so the PDF carries it).** Example: Objective 3 'results in 30 days' → marks & results module → needs STUDENT, COURSE, MARKS; STUDENT is created by admission, so admission must be built first. Working from objective to system is top-down planning.

> 🎙️ Speaker note: Groups that pick Objective 2 (fees) find FEE_INVOICE created by fee collection but STUDENT created by admission. Every route leads back to admission, which is the planning matrix's lesson again.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** 'Results published within 30 days of exams' is a:
a) mission statement  b) ✅ **objective statement**  c) competitive strategy  d) transformation plan
*(Why: it is a measurable goal that moves the college toward its mission.)*

**MCQ 2.** A college that wins by being the most transparent follows which strategy?
a) low-cost  b) ✅ **differentiation**  c) focus  d) bottom-up
*(Why: being different or better (here, more transparent) than competitors is product differentiation.)*

**MCQ 3.** ISP's three steps are current situation, future direction, and:
a) coding  b) ✅ **transformation plan**  c) walkthrough  d) NPV
*(Why: ISP moves from the current situation to the future direction through a transformation plan of projects.)*

**Q4.** Main risk of bottom-up planning?
✅ **Isolated systems with duplicated data that do not serve the overall strategy**

**Discussion prompt:** *Name a Nepali organisation whose systems clearly grew bottom-up. What would a plan have changed?*

> 🎙️ Speaker note: Accept any well-argued example (banks before core banking, offices with separate Excel tools). The answer to 'what would a plan have changed' should name shared data built first.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** Every large Nepali institution — banks moving to one core-banking system, ministries joining the Nagarik App — is paying today for years of bottom-up IT. Analysts who plan top-down prevent that bill. When you join any organisation, ask to see its strategic plan. Every project you work on should trace back to one of its objectives.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. Plan-based selection avoids islands of systems; ad hoc selection rewards whoever asks loudest.
2. Corporate strategic planning sets mission, objectives and competitive strategy; IS planning derives systems, data and their order.
3. Prefer top-down planning (strategy → systems), then fit bottom-up requests into the plan.

**Next session (S13):** the SIS is chosen. How is the project initiated and planned, and what are the six feasibility questions?

---
---

# S13 — Initiating & Planning the Project; the Six Feasibility Types
**Lecture hour 3 of 5 (Unit 4) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Can you start coding on Monday?"**

> **Deliver (≈2 min):** Read the scenario aloud, slowly. "The steering committee has selected the SIS. The principal phones Fewa Tech: 'Good news — can you start coding on Monday?' The senior developer replies: 'Not yet. We don't know the scope, the budget, the risks, or whether the clerks will even use it.' What has to happen between 'selected' and 'start building'?"
>
> **Run a quick reaction (≈3 min):** Ask the class to list what the developer does not yet know. Collect four: **scope, budget, risks, and whether the users will accept it.** Each one is answered by an activity in this session. Land the agenda: **the SSR → initiation → planning & scope → the six feasibility types.**

> 🎙️ Speaker note: Write the four unknowns on the board and tick each one off as the session reaches it.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — The System Service Request (SSR) `[THEORY]` `[~6 min]`

[SLIDE] **SSR = the formal 'please help us' that starts the SDLC.**

> **Deliver:** Give the definition and write its key words on the board. **A System Service Request (SSR) is the standard form an organisation uses to formally ask for a new or changed information system. It names the requester, describes the problem and the service wanted, and states urgency and contacts. An approved SSR triggers project initiation.**
> Then make four points:
> - **Written by the business side (the user or manager who feels the problem), not by IT.** The person who feels the pain writes it. At Model College the principal signs as sponsor, and the IT coordinator is the contact.
> - **Describes the PROBLEM and the desired service — not a technical solution.** It describes the problem ('the same student is typed three times') and the service wanted ('one integrated SIS'), not 'build it in Laravel'.
> - **Reviewed by the steering committee alongside other SSRs (S11 process).** The SSR goes into the same pile as every other request and is ranked by the S11 process.
> - **Once approved, a project manager is assigned and initiation begins.** Approval assigns a project manager (here, Fewa Tech's senior analyst), and the planning phase formally begins.
>
> No SSR, no project. **SSR = the formal 'please help us' that starts the SDLC.**

- 🇳🇵 **Local example (walk through it):** Model College's principal submits an SSR: problem — the same student is typed three times, dues surface only at exam-form time, results take two months; service — one integrated SIS; urgency — live before next admission. The steering committee approves it and Fewa Tech's senior analyst is named project manager. Walk the SSR table below field by field as if it were the real form on the principal's desk.

> ❌ **Common misconception:** *"The SSR should specify the technology — Laravel, MySQL, cloud."*
> ✅ **Correction — say it out loud:** "An SSR states the business problem and the service needed. Choosing technology is a later design decision; fixing it in the SSR closes off better options." Laravel/MySQL is chosen later, in design, once requirements are known.

> 🎯 **Exam-ready answer:** "A System Service Request is a standard form used to request the development or change of an information system. It records the requester and sponsor, the problem, the service requested, urgency and a liaison contact. It describes the business need rather than a technical solution, and its approval by the steering committee starts project initiation and planning."

> 🎙️ Speaker note: ~6 min. Show the SSR table as if it were the real form. Key terms: System Service Request (SSR) · sponsor · liaison · problem statement · project initiation.

**📊 Depth table — The SIS System Service Request — field by field**

| SSR field | Model College SIS entry |
|---|---|
| Requested by | Principal (sponsor); contact: IT coordinator |
| Date / urgency | Baisakh 2083 · HIGH — must be live before next admission season |
| Type of request | New system (replaces register + Excel files) |
| Problem statement | Student typed 3×; dues found late; results take 2+ months; parents phone daily |
| Service requested | One SIS: admission, fees, exam forms, results, notices/SMS, parent portal |
| Liaison | IT coordinator (later Product Owner); accountant; exam section chief |
| Sponsor sign-off | Principal — approved by steering committee after weighted scoring (S11) |

*ℹ️ Notice what is missing: no programming language, no database, no hosting choice. An SSR describes the problem and the service, not the solution.*

#### Concept 2 — Project Initiation `[THEORY]` `[~7 min]`

[SLIDE] **Initiation organises the people; planning organises the work.**

> **Deliver:** Give the definition and write its key words on the board. **Project initiation is the first part of the planning phase: it assembles the team and organises the project so that planning can begin. Its activities are forming the team, building a relationship with the customer, writing an initiation plan, setting management procedures, and setting up the project environment and workbook.**
> Then make four points:
> - **Team: project manager, analysts, developers, user representatives.** The team should include the people who will use the system, not only the people who will build it. The accountant sits on the SIS initiation team.
> - **Customer relationship: who decides, who must be consulted, how often you meet.** Agree early who decides and who must be consulted. Here the principal decides, and the IT coordinator speaks for the college day to day.
> - **Procedures: how to report progress, handle changes, store documents.** Write down how progress is reported and how changes are requested before the first argument, not after it.
> - **Project workbook: one shared place for every plan, minute and deliverable.** The workbook is the project's memory: for the SIS, a shared Google Drive folder, a Trello board and a Git repository. Everything that is agreed goes there.
>
> **Initiation organises the people; planning organises the work.** Use the left half of the initiation-and-planning picture.

> 🖼️ Visual: `s13_initiation_planning.png` — SSR → INITIATION (form the team, build the customer relationship, initiation plan + procedures, set up the workbook) → PLANNING (scope & alternatives, FEASIBILITY, tasks/schedule/resources/budget, risk & communication plan) → Baseline Project Plan + Statement of Work. Caption: it ends with a decision point — approve, redirect, or cancel.

- 🇳🇵 **Local example (walk through it):** In week 1 Fewa Tech forms the SIS initiation team, agrees with the principal that the IT coordinator speaks for the college day to day, sets a Friday status email and a change-request rule, and opens a shared 'SIS-Workbook' folder. Only then does detailed planning start. None of these steps produces any software. All of them stop arguments later.

> ❌ **Common misconception:** *"Initiation is paperwork — skip it and start planning."*
> ✅ **Correction — say it out loud:** "Without agreed contacts, procedures and a workbook, every later decision is argued again and documents are lost. Most early project fights are initiation failures." A two-week initiation plan is a small price compared with months of re-arguing decisions.

> 🎯 **Exam-ready answer:** "Project initiation organises the project so planning can begin. Its activities are establishing the initiation team, building the relationship with the customer, establishing the initiation plan, setting management procedures for reporting, change and communication, and establishing the project management environment and project workbook."

> 🎙️ Speaker note: ~7 min. Left half of the picture. Key terms: project initiation · initiation team · management procedures · project workbook · customer relationship.

**📊 Depth table — Initiation activities — done for the SIS**

| Initiation activity | What it means | Model College SIS |
|---|---|---|
| Establish the initiation team | Who works on planning | Fewa Tech senior analyst + IT coordinator + accountant |
| Relationship with the customer | Know the customer and decision-makers | Weekly meeting with the principal; IT coordinator = day-to-day contact |
| Establish the initiation plan | How initiation itself will run | Two-week plan: interviews, SSR review, draft scope |
| Management procedures | Reporting, change, communication rules | Friday status email; change requests via IT coordinator |
| Project environment & workbook | Tools and shared document store | Shared Google Drive 'SIS-Workbook'; Trello board; Git repo |

*ℹ️ None of these activities produces code. They decide who talks to whom, how, and where documents live — the groundwork that prevents later disputes.*

#### Concept 3 — Project Planning & the Scope Statement `[THEORY]` `[~8 min]`

[SLIDE] **If it isn't written as in scope, it is out of scope.**

> **Deliver:** Give the definition and write its key words on the board. **Project planning defines clear, separate activities and the work needed for each. Its first step is describing the project scope — what the system will and will not do — together with alternatives and feasibility. It then divides work into tasks, estimates resources, schedules them, and plans communication, risk and budget.**
> Then make four points:
> - **Scope statement: in-scope and out-of-scope features, written down and agreed.** The out-of-scope list matters as much as the in-scope list. It is the written answer when someone later says 'I thought payroll was included'.
> - **Alternatives: build, buy a package, or extend Excel — compared on feasibility.** Planning compares at least three alternatives (build, buy a package, extend Excel) on the six feasibility types.
> - **Tasks, time, people and cost: the Gantt chart and budget from Unit 2.** Tasks, durations and people are scheduled with the Gantt chart and network diagram from Unit 2.
> - **Outputs: the Baseline Project Plan and a Statement of Work (SOW).** The outputs are a short Statement of Work for the sponsor to sign and the full Baseline Project Plan.
>
> Spend time on the out-of-scope rows, because that is where disputes start. **If it isn't written as in scope, it is out of scope.**

- 🇳🇵 **Local example (walk through it):** Fewa Tech's planning for the SIS produces a scope statement (admission, fees, exams, results, notices, parent portal IN; library, payroll, hostel, native mobile app OUT), a task list, a 9-month schedule, a communication plan, a risk list and a budget of NPR 28 lakh plus NPR 4 lakh a year — all feeding the Baseline Project Plan. Each line of the planning-activities table below shows where that piece of the plan is worked out (S14, S15 or Unit 2).

> ❌ **Common misconception:** *"Scope is obvious — everyone knows what an SIS is."*
> ✅ **Correction — say it out loud:** "Each person imagines a different SIS (the accountant imagines payroll in it). Unwritten scope is the main cause of scope creep and end-of-project disputes." Scope creep is the uncontrolled growth of scope after agreement. A written out-of-scope list is the cheapest defence against it.

> 🎯 **Exam-ready answer:** "Project planning defines the activities and work needed to complete the project. It describes the scope, alternatives and feasibility; divides the work into tasks; estimates resources and creates a schedule; and develops communication, standards, risk and budget plans. Its outputs are the Statement of Work and the Baseline Project Plan."

> 🎙️ Speaker note: ~8 min. Spend time on out-of-scope items — that's where disputes start. Key terms: project planning · scope statement · scope creep · work breakdown · Statement of Work (SOW).

**📊 Depth table — Planning activities — done for the SIS**

| Planning activity | Model College SIS result |
|---|---|
| Describe scope, alternatives, feasibility | Scope table (next slide); 3 alternatives; six feasibility checks (S14–S15) |
| Divide the project into tasks | Work breakdown: admission, fees, exams, results, notices, parent portal |
| Estimate resources & schedule | 6-person team; ~9 months from Shrawan 2083 (Gantt from Unit 2) |
| Communication plan | Friday email; sprint review every 2 weeks; monthly steering meeting |
| Standards & procedures | Coding standard; BS dates on receipts; Git branching |
| Identify & assess risk | Payment API, data migration, user resistance (S15) |
| Preliminary budget | NPR 28,00,000 one-time + NPR 4,00,000/yr (S14) |
| Statement of Work + Baseline Project Plan | SOW for the principal to sign; BPP reviewed in a walkthrough (S15) |

*ℹ️ Each row feeds the Baseline Project Plan; the right-hand column points to where the item is worked out in detail.*

**📊 Depth table — SIS scope — in or out? (and what happens if it is unclear)**

| Feature | In / out of scope | Reason | If left unclear… |
|---|---|---|---|
| Online admission form | IN | Core objective 1 | — |
| Fee payment by eSewa/Khalti | IN | Core objective 2 | — |
| Marks entry & result publication | IN | Core objective 3 | — |
| Parent portal + SMS | IN | Core objective 4 | — |
| Library management | OUT (year 2) | Deferred in S11 selection | Team builds it 'for free' → schedule slips |
| Staff payroll | OUT | Not a student service; HR has its own | Accountant expects it → dispute at go-live |
| Hostel & transport | OUT | Few users; separate request later | Scope creep from hostel warden |
| Mobile app (Android/iOS) | OUT (web works on phones) | Budget; responsive web is enough | Vendor and college argue over 'app' |

*ℹ️ Scope creep = uncontrolled growth of scope after agreement. A written out-of-scope list is the cheapest defence.*

#### Concept 4 — The Six Types of Feasibility `[THEORY]` `[~8 min]`

[SLIDE] **Six questions: worth it? buildable? used? on time? legal? accepted?**

> **Deliver:** Give the definition and write its key words on the board. **Feasibility assessment asks whether the proposed project is worth doing and can succeed. Valacich & George name six types: economic, technical, operational, schedule, legal and contractual, and political. A project must pass all six — failing any one can sink it.**
> Then make four points:
> - **Economic: do benefits exceed costs over the system's life? (S14)** This is the one students expect. It fills the whole of S14: discounting, NPV, ROI and break-even.
> - **Technical: can we build it with available technology and skills? (S15)** Almost any technology exists somewhere. The real question is whether this team can build it, and S15 measures that as risk.
> - **Operational / schedule: will people use it, and can it be ready in time?** These two are about people and time. A system nobody uses fails, and so does one that arrives after the admission season.
> - **Legal & contractual / political: any legal block, and who may resist?** These two are about rules and power: laws and contracts on one side, and the people who stand to gain or lose control on the other.
>
> Six questions: **worth it? buildable? used? on time? legal? accepted?** A 'no' to any one can sink the project, so the BPP must answer all six.

> 🖼️ Visual: `s13_feasibility_six.png` — the six types of feasibility as six questions to answer before spending: economic, technical, operational, schedule, legal & contractual, political.

- 🇳🇵 **Local example (walk through it):** For the SIS: economic — small positive NPV; technical — medium risk from the new payment API; operational — clerks need reassurance and training; schedule — 9 months is tight before admission; legal — student data under the Individual Privacy Act and eSewa/Khalti merchant terms; political — the exam chief must be won over. Each of these six lines is answered in detail in S14 (economic) and S15 (the other five).

> ❌ **Common misconception:** *"Feasibility means 'can it be coded?'"*
> ✅ **Correction — say it out loud:** "That is only technical feasibility. Many technically perfect Nepali systems failed operationally (nobody used them) or politically (someone powerful blocked them)." The red-flags table below gives one example of each type of failure, and an early fix for it.

> 🎯 **Exam-ready answer:** "Feasibility assessment evaluates whether a proposed system is worth doing and can succeed. Valacich & George identify six types: economic (benefits vs costs), technical (ability to build with available technology and skills), operational (whether it solves the problem and will be used), schedule (ready in time), legal and contractual (laws, regulations, contracts), and political (stakeholder support)."

> 🎙️ Speaker note: ~8 min. Each type gets one line now; S14–S15 go deep. Key terms: feasibility · economic · technical · operational · schedule · legal & contractual · political.

**📊 Depth table — The six feasibility types compared**

| Type | Key question | Evidence used | Model College SIS answer |
|---|---|---|---|
| Economic | Do benefits outweigh costs? | NPV, ROI, break-even | NPV +NPR 2.3 lakh, break-even 4.5 yrs (S14) |
| Technical | Can we build it with our technology & skills? | Risk factors: size, structure, familiarity | Medium risk — payment API new (S15) |
| Operational | Will it solve the problem and be used? | User interviews, process fit | Yes if clerks are trained; fears overtime loss |
| Schedule | Can it be ready when needed? | Gantt, critical path, deadline | 9 months fits before admission — tight |
| Legal & contractual | Any law, regulation or contract issue? | Acts, TU rules, vendor contract | Privacy Act; eSewa merchant terms; contract |
| Political | Will key people support or block it? | Stakeholder analysis | Exam chief may resist losing control of marks |

*ℹ️ The right-hand column is the six-line feasibility summary that S14 and S15 justify in detail.*

**📊 Depth table — Feasibility red flags — one per type (college first, then other Nepal cases)**

| Red flag | Feasibility type | Consequence if ignored | Early fix |
|---|---|---|---|
| SIS benefits barely beat costs | Economic | Money lost if benefits slip | Sensitivity check; phase the spend |
| Vendor never used eSewa/Khalti APIs | Technical | Payment module late or buggy | Prototype the payment link first |
| Clerks fear the SIS will cut overtime | Operational | System bypassed; Excel returns | Involve clerks; retrain; reassign work |
| Admission season starts in 9 months | Schedule | Go-live in peak season = chaos | Release fees/admission first |
| Hospital stores patient data abroad | Legal | Privacy Act breach, penalty | Local hosting; consent; legal review |
| Ward chairs lose power to e-system | Political | Quiet sabotage, low use | Give them a role; show benefits |

*ℹ️ Each red flag has an early, cheap fix. Feasibility assessment exists to find these while fixing them is still cheap.*

#### 🛠 ACTIVITY — "Guard the scope" `[ACTIVITY]` `[~5 min]`

[SLIDE] **A 'small' request arrives mid-project — in or out?**

> **Run it:**
> 1. The accountant emails mid-project: 'Please add staff salary slips to the SIS — it's small.'
> 2. In pairs: is this in scope? Check the scope table.
> 3. Which feasibility types does the request affect? Name at least two.
> 4. Write the reply the IT coordinator should send (2 sentences).

**✅ Expected answer (on the slide face, so the PDF carries it).** Out of scope (payroll is explicitly OUT). Affects schedule (extra weeks before admission season) and economic feasibility (extra cost), maybe technical (new data). Reply: 'Payroll is outside the agreed SIS scope. Please submit a separate SSR; the steering committee will rank it for next year.'

> 🎙️ Speaker note: Reward replies that are polite but firm and that route the request back into the S11 process (a new SSR) instead of saying a flat 'no'.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** The form that formally starts a request for a new system is the:
a) BPP  b) ✅ **System Service Request**  c) Statement of Work  d) Gantt chart
*(Why: the SSR is the formal request; the SOW and BPP come at the end of planning.)*

**MCQ 2.** Setting up the shared project workbook belongs to:
a) ✅ **initiation**  b) planning  c) analysis  d) implementation
*(Why: the project environment and workbook are set up during initiation, before detailed planning begins.)*

**MCQ 3.** 'Will the clerks actually use it?' is which feasibility type?
a) technical  b) political  c) ✅ **operational**  d) schedule
*(Why: operational feasibility asks whether the system solves the problem and will be used.)*

**Q4.** Name the six feasibility types.
✅ **Economic, technical, operational, schedule, legal & contractual, political**

**Discussion prompt:** *Which feasibility type do you think kills most Nepali government IT projects? Why?*

> 🎙️ Speaker note: Expect answers like operational (nobody uses it) and political (officials resist losing control). Point out that pure technical failure is rarely the main cause.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** Written scope and a six-way feasibility check are what let a Nepali vendor and a client agree on what 'done' means — before money changes hands. Most vendor–client disputes in Nepal come down to 'that was never in scope'. A signed scope statement and SOW settle them in minutes.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. An approved System Service Request starts the project; it states the business problem, not the technology.
2. Initiation organises people and procedures; planning sets scope, tasks, schedule, risk and budget → BPP + SOW.
3. Six feasibility types: economic, technical, operational, schedule, legal & contractual, political — all must pass.

**Next session (S14):** economic feasibility in full: classify costs and benefits, then compute NPV, ROI and break-even for the SIS.

---
---

# S14 — Economic Feasibility — Costs, Benefits, NPV, ROI, Break-even
**Lecture hour 4 of 5 (Unit 4) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **28 ÷ 8 = 3.5 years?**

> **Deliver (≈2 min):** Read the scenario aloud, slowly. "The SIS costs NPR 28 lakh now and then saves NPR 8 lakh a year (12 lakh benefit − 4 lakh running cost). Quick maths: 28 ÷ 8 = 3.5 years to get the money back. The principal is happy. But NPR 8 lakh received in year 4 is NOT worth NPR 8 lakh today. So when does the SIS really pay for itself?"
>
> **Run a quick reaction (≈3 min):** Write **28 ÷ 8 = 3.5** on the board and leave it there. Ask: "Would you rather have NPR 8 lakh today or NPR 8 lakh in four years?" Everyone picks today, and that instinct is the time value of money. Promise the class that by the end of the session they will compute the true answer (≈ 4.53 years). Land the agenda: **benefits → costs → time value of money → NPV, ROI, break-even → solved problems.**

> 🎙️ Speaker note: Come back to the 3.5 on the board after solved problem 3. Crossing it out and writing 4.53 is the moment the session is built around.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Tangible vs Intangible Benefits `[THEORY]` `[~7 min]`

[SLIDE] **If you can put a rupee on it, it's tangible. If not, still write it down.**

> **Deliver:** Give the definition and write its key words on the board. **A tangible benefit can be measured in money with reasonable certainty — e.g. overtime saved. An intangible benefit is real but hard to measure in money — e.g. better parent trust. Both must be listed; only tangible ones go into the NPV calculation.**
> Then make four points:
> - **Tangible: fewer errors, less overtime, less paper, recovered fee leakage — priced in NPR.** Each tangible SIS benefit has a rupee figure the analyst can defend: NPR 4,50,000 overtime, NPR 5,50,000 fee leakage, NPR 2,00,000 paper.
> - **Intangible: better decisions, staff morale, reputation, faster service — described in words.** Intangibles are written in words in the BPP, beside the numbers. They are real; they just cannot be priced reliably.
> - **Try to make benefits tangible: 'calmer result day' → hours of overtime saved.** Push to quantify. 'A calmer result day' can become hours of overtime saved, and once it is priced it becomes tangible.
> - **A small positive NPV plus strong intangibles is a stronger case than NPV alone.** When the NPV is small, as it will be for the SIS, the intangible benefits often decide the case.
>
> **If you can put a rupee on it, it's tangible. If not, still write it down.**

- 🇳🇵 **Local example (walk through it):** The SIS's tangible benefits are NPR 4,50,000 overtime + NPR 5,50,000 fee leakage + NPR 2,00,000 paper = NPR 12,00,000 a year. Its intangible benefits — parent trust, calm result days, live dashboards for the principal — are listed beside the NPV in the Baseline Project Plan. Only the NPR 12,00,000 total goes into the S14 calculations; the three intangibles travel with it into the BPP.

> ❌ **Common misconception:** *"Intangible benefits don't count because they can't be measured."*
> ✅ **Correction — say it out loud:** "They count in the decision; they just can't go into the NPV formula. Ignoring them under-sells projects like the SIS whose biggest gain is trust." Problem 4 shows why the intangibles matter: if the tangible benefits fall slightly, they are what is left to argue the case.

> 🎯 **Exam-ready answer:** "A tangible benefit is one that can be measured in money with reasonable certainty, such as reduced overtime, fewer errors or recovered revenue. An intangible benefit cannot easily be measured in money, such as improved morale, reputation or decision quality. Tangible benefits enter NPV, ROI and break-even calculations; intangible benefits are listed and weighed qualitatively."

> 🎙️ Speaker note: ~7 min. Ask class to suggest SIS benefits and sort them live. Key terms: tangible benefit · intangible benefit · cost-benefit analysis · quantify.

**📊 Depth table — SIS benefits — tangible or intangible? (with value)**

| Benefit | Tangible / intangible | Value per year | Why it matters |
|---|---|---|---|
| Clerk overtime saved (no 3× typing) | Tangible | NPR 4,50,000 | Directly reduces salary cost |
| Fee leakage recovered (dues tracked) | Tangible | NPR 5,50,000 | Money that was never collected |
| Printing & paper saved | Tangible | NPR 2,00,000 | Receipts, registers, notices online |
| Parents trust the college more | Intangible | — | More admissions; better reputation |
| Calm result day, faster results | Intangible | — | Fewer complaints; student satisfaction |
| Principal sees dues & marks live | Intangible | — | Better, faster decisions |
| Total tangible benefit | — | NPR 12,00,000 | This figure enters the NPV table |

*ℹ️ Only the three tangible rows add up to the NPR 12,00,000 that enters the NPV table; the intangible rows are listed beside the numbers in the BPP.*

#### Concept 2 — Classifying Costs — Tangible/Intangible, One-time/Recurring `[THEORY]` `[~8 min]`

[SLIDE] **One-time = year 0. Recurring = every year after.**

> **Deliver:** Give the definition and write its key words on the board. **Costs are classified on two questions. Tangible or intangible: can it be measured in money? One-time or recurring: is it paid once at start-up, or again every year of operation? One-time costs sit in year 0; recurring costs repeat in years 1–5.**
> Then make four points:
> - **One-time: development, hardware, data conversion, training, site preparation.** These all happen before or at go-live, so in the cash-flow table they go in year 0, where they are not discounted.
> - **Recurring: maintenance contract, hosting, SMS, licences, support staff time.** These continue for as long as the system runs (5 years for the SIS), and each year's amount is discounted separately.
> - **Intangible costs: staff stress, productivity dip at changeover, loss of a familiar routine.** They are listed in the BPP beside the numbers, in the same way as intangible benefits, and are not added into the NPV.
> - **Fixed vs variable is a third view: SMS cost rises with use; hosting does not.** The SMS bill grows with the number of messages sent; hosting stays the same. It matters when you estimate later years.
>
> Every item gets two labels. **One-time = year 0. Recurring = every year after.**

> 🖼️ Visual: `s14_cost_benefit_grid.png` — a 2 × 2 grid classifying every item on two questions (tangible/intangible × one-time/recurring), filled with SIS examples.

- 🇳🇵 **Local example (walk through it):** The SIS's one-time costs (development contract, server, data conversion, training, site prep, planning study) total NPR 28,00,000 in year 0. Its recurring costs (AMC, hosting, SMS, payment charges, IT support) total NPR 4,00,000 every year for 5 years. The clerks' changeover stress is an intangible one-time cost. Solved problem 1 classifies all sixteen items and checks that they add up to exactly these totals.

> ❌ **Common misconception:** *"Training and data conversion are recurring because people keep learning."*
> ✅ **Correction — say it out loud:** "Initial training and loading old records happen once at start-up — one-time. Only ongoing refresher costs would be recurring." Ask 'does this happen once at start-up, or every year?' before labelling.

> 🎯 **Exam-ready answer:** "System costs are classified as tangible (measurable in money) or intangible (hard to measure, such as lost productivity), and as one-time (incurred once at project start, e.g. development, hardware, data conversion, training) or recurring (incurred throughout the system's life, e.g. maintenance, hosting, licences, support). One-time costs fall in year 0; recurring costs repeat each year."

> 🎙️ Speaker note: ~8 min. Use the grid; then the classification table. Key terms: tangible cost · intangible cost · one-time cost · recurring cost · fixed vs variable.

**📊 Depth table — Four cost/benefit categories compared**

| Category | Meaning | Where it goes | SIS example |
|---|---|---|---|
| Tangible | Measurable in money | Into NPV / ROI / break-even | AMC NPR 2,00,000 per year |
| Intangible | Real but hard to price | Listed beside the numbers | Clerks' stress at changeover |
| One-time | Paid once, at start-up | Year 0 of the cash-flow table | Development NPR 28,00,000 in total |
| Recurring | Paid every year of operation | Years 1–5 of the table | Operating NPR 4,00,000 per year |

*ℹ️ Every item gets TWO labels: tangible/intangible AND one-time/recurring.*

#### Concept 3 — The Time Value of Money `[THEORY]` `[~7 min]`

[SLIDE] **A rupee tomorrow is worth less than a rupee today.**

> **Deliver:** Give the definition and write its key words on the board. **The time value of money (TVM) means a rupee today is worth more than a rupee in the future, because today's rupee could be invested to earn a return. Future amounts are converted to present value (PV) by dividing by (1 + i)ⁿ, where i is the discount rate and n the year.**
> Then make four points:
> - **Present value: PV = F ÷ (1 + i)ⁿ  (F = future amount, i = discount rate, n = years).** Worked example: NPR 1,00,000 received in year 3 is worth 1,00,000 ÷ 1.10³ = 1,00,000 × 0.7513 = NPR 75,130 today.
> - **Discount factor = 1 ÷ (1 + i)ⁿ; at 10%: 0.9091, 0.8264, 0.7513, 0.6830, 0.6209.** Use the four-decimal factors throughout, so that hand calculations match the slides. Their sum for years 1–5, 3.7907, is the annuity factor for a constant yearly amount.
> - **The discount rate is the organisation's cost of capital or required return (the SIS uses 10%).** A higher rate shrinks future benefits faster and makes projects harder to justify. Management sets the rate (for example, the cost of borrowing or what the money could earn elsewhere); the analyst does not pick it to suit the answer.
> - **Only after discounting can money from different years be added fairly.** Treat rupees from different years like different currencies: convert them all to today's money before adding.
>
> **A rupee tomorrow is worth less than a rupee today.** Every number in the rest of S14 depends on this one idea.

> 🖼️ Visual: `s14_tvm.png` — six bars showing what NPR 1,00,000 received in year n is worth today at 10%, each labelled with its factor — shrinking from NPR 1,00,000 (year 0) to NPR 62,090 (year 5, × 0.6209).

- 🇳🇵 **Local example (walk through it):** The SIS saves NPR 8,00,000 net in year 4. At 10%, its present value is 8,00,000 × 0.6830 = NPR 5,46,400. So the 'NPR 8 lakh' of year 4 is really worth about NPR 5.46 lakh in today's money — which is why the hook's 3.5-year payback was too optimistic. Return to the hook: the 3.5-year payback treated every future rupee as if it were received today.

> ❌ **Common misconception:** *"Add up all five years of benefits — NPR 60 lakh — and compare with costs."*
> ✅ **Correction — say it out loud:** "Rupees from different years can't be added directly. Discount each year first, then add the present values." The NPR 60 lakh of undiscounted benefits is worth only NPR 45,48,840 once each year is discounted (step A of problem 2).

> 🎯 **Exam-ready answer:** "The time value of money is the concept that money available today is worth more than the same amount in the future, because it can earn a return. Future cash flows are converted to present value using PV = F ÷ (1 + i)ⁿ, where i is the discount rate (cost of capital) and n the number of years; 1 ÷ (1 + i)ⁿ is the discount factor."

> 🎙️ Speaker note: ~7 min. Work NPR 1,00,000 in 3 years on the board: 1,00,000 × 0.7513 = 75,130. Key terms: time value of money · present value (PV) · discount rate · discount factor · cost of capital.

**📊 Depth table — Discount factors at 10% — and what NPR 1,00,000 is worth today**

| Year (n) | Calculation | Discount factor (4 dp) | PV of NPR 1,00,000 |
|---|---|---|---|
| 0 | 1 ÷ (1.10)^0 | 1.0000 | NPR 1,00,000 |
| 1 | 1 ÷ (1.10)^1 | 0.9091 | NPR 90,910 |
| 2 | 1 ÷ (1.10)^2 | 0.8264 | NPR 82,640 |
| 3 | 1 ÷ (1.10)^3 | 0.7513 | NPR 75,130 |
| 4 | 1 ÷ (1.10)^4 | 0.6830 | NPR 68,300 |
| 5 | 1 ÷ (1.10)^5 | 0.6209 | NPR 62,090 |
| Sum yrs 1–5 | Annuity factor | 3.7907 | Used for a constant yearly amount |

*ℹ️ Students use these 4-decimal factors throughout the unit, so every hand calculation matches the slides exactly.*

#### Concept 4 — NPV, ROI and Break-even Analysis `[THEORY]` `[~8 min]`

[SLIDE] **NPV = how much. ROI = how efficient. Break-even = how soon.**

> **Deliver:** Give the definition and write its key words on the board. **Net present value (NPV) is the total present value of benefits minus the total present value of costs. Return on investment (ROI) is NPV divided by the total PV of costs. Break-even analysis finds when the cumulative present value of benefits first equals the cumulative present value of costs.**
> Then make four points:
> - **NPV = Σ PV(benefits) − Σ PV(costs). NPV > 0 → economically feasible at that rate.** In words: bring everything to today's money, then take benefits minus costs. A positive NPV means the project earns more than the 10% required return.
> - **ROI = NPV ÷ Σ PV(costs) × 100% — profit per rupee invested; compares projects of different sizes.** NPV alone favours big projects. ROI asks how much each rupee earns, so a small project and a big one can be compared fairly.
> - **Break-even: first year cumulative net PV ≥ 0, then interpolate within that year.** Add a cumulative net-PV column to the table. The year in which it first turns zero or positive is the break-even year.
> - **Ratio = (yearly net PV − cumulative net PV) ÷ yearly net PV; add to previous whole years.** The ratio is the share of that year still needed to cover the deficit carried in from the year before. Add it to the whole years already completed.
>
> **NPV = how much. ROI = how efficient. Break-even = how soon.** Give the formulas here; the solved problems that follow do the arithmetic.

- 🇳🇵 **Local example (walk through it):** For the SIS: Σ PV benefits = NPR 45,48,840, Σ PV costs = NPR 43,16,280. NPV = NPR 2,32,560 (positive → feasible). ROI = 2,32,560 ÷ 43,16,280 = 5.39%. Break-even ≈ 4.53 years — inside the 5-year life, but only just. The four solved problems below show every figure; students should be able to reproduce each one by hand.

> ❌ **Common misconception:** *"Break-even = one-time cost ÷ yearly net saving (28 ÷ 8 = 3.5 years)."*
> ✅ **Correction — say it out loud:** "That ignores the time value of money. Discounted break-even for the SIS is about 4.53 years — a full year later." Solved problem 3 places the two answers side by side: 3.5 years naive, about 4.53 years discounted.

> 🎯 **Exam-ready answer:** "Net present value is the sum of the present values of all benefits minus the sum of the present values of all costs over the system's life; a positive NPV means the project is economically feasible at that discount rate. ROI is NPV divided by the present value of total costs. Break-even analysis finds the point at which cumulative discounted benefits equal cumulative discounted costs."

> 🎙️ Speaker note: ~8 min. Formulas here; the worked problem follows. Key terms: net present value (NPV) · return on investment (ROI) · break-even analysis · cumulative PV · discounted payback.

**📊 Depth table — NPV vs ROI vs break-even — three questions, three answers**

| Measure | Question it answers | Formula | Decision rule | SIS result |
|---|---|---|---|---|
| NPV | How much value does it add, in today's rupees? | Σ PV benefits − Σ PV costs | Accept if NPV > 0 | NPR 2,32,560 |
| ROI | How much return per rupee invested? | NPV ÷ Σ PV costs × 100% | Higher is better; compare with alternatives | 5.39% |
| Break-even | When does it pay back? | Year + (yearly net PV − cumulative) ÷ yearly net PV | Sooner is better; must be within system life | ≈ 4.53 years |

*ℹ️ Use all three: a project can have positive NPV but a break-even too close to the end of its life (like the SIS) — a warning sign.*

#### ✏️ SOLVED PROBLEM 1 — Classify the SIS's costs and benefits `[EXAMPLE]` `[~5 min]`

[SLIDE] **Classify the SIS's costs and benefits**

**Problem.** Classify each item as tangible/intangible and one-time/recurring, and as cost or benefit: development contract NPR 20,00,000; server & network 3,50,000; data conversion 1,50,000; training 1,50,000; site prep 1,00,000; planning study 50,000; AMC 2,00,000/yr; hosting 60,000/yr; SMS 60,000/yr; payment charges 30,000/yr; IT support 50,000/yr; staff stress at changeover; overtime saved 4,50,000/yr; fee leakage 5,50,000/yr; paper 2,00,000/yr; parent trust.

**Steps.**
1. Ask of each item: is it paid/gained once at start-up, or every year? → one-time vs recurring.
2. Ask: can it be priced in NPR with reasonable certainty? → tangible vs intangible.
3. One-time tangible costs: 20,00,000 + 3,50,000 + 1,50,000 + 1,50,000 + 1,00,000 + 50,000 = 28,00,000. ✔
4. Recurring tangible costs: 2,00,000 + 60,000 + 60,000 + 30,000 + 50,000 = 4,00,000 per year. ✔
5. Recurring tangible benefits: 4,50,000 + 5,50,000 + 2,00,000 = 12,00,000 per year. ✔
6. Intangible: staff stress (one-time cost); parent trust (recurring benefit) — listed, not in NPV.

**Worked answer.** One-time tangible costs = NPR 28,00,000 (year 0). Recurring tangible costs = NPR 4,00,000/yr. Recurring tangible benefits = NPR 12,00,000/yr. Intangibles: staff stress at changeover (cost), parent trust (benefit). These three totals are exactly the inputs to the NPV table in problem 2.

> 🎙️ Speaker note: ~5 min. Have students attempt each step before revealing it. Insist that students show every multiplication and total, then add one sentence of interpretation.

**📊 Depth table — Classification answer — every item, two labels**

| Item | Cost / benefit | Tangible? | One-time / recurring | NPR |
|---|---|---|---|---|
| Development contract (Fewa Tech) | Cost | Tangible | One-time | 20,00,000 |
| Server & network equipment | Cost | Tangible | One-time | 3,50,000 |
| Data conversion (old records) | Cost | Tangible | One-time | 1,50,000 |
| User training | Cost | Tangible | One-time | 1,50,000 |
| Site preparation (campus LAN) | Cost | Tangible | One-time | 1,00,000 |
| Planning study / project mgmt | Cost | Tangible | One-time | 50,000 |
| Annual maintenance contract | Cost | Tangible | Recurring | 2,00,000 / yr |
| Cloud hosting + domain | Cost | Tangible | Recurring | 60,000 / yr |
| SMS gateway | Cost | Tangible | Recurring | 60,000 / yr |
| eSewa/Khalti gateway charges | Cost | Tangible | Recurring | 30,000 / yr |
| IT officer support time | Cost | Tangible | Recurring | 50,000 / yr |
| Staff stress / productivity dip | Cost | Intangible | One-time | — |
| Overtime saved | Benefit | Tangible | Recurring | 4,50,000 / yr |
| Fee leakage recovered | Benefit | Tangible | Recurring | 5,50,000 / yr |
| Printing & paper saved | Benefit | Tangible | Recurring | 2,00,000 / yr |
| Parent trust, college image | Benefit | Intangible | Recurring | — |

*ℹ️ Totals by label: one-time tangible costs 28,00,000; recurring tangible costs 4,00,000 per year; recurring tangible benefits 12,00,000 per year. The two intangible rows carry no rupee figure.*

#### ✏️ SOLVED PROBLEM 2 — Five-year NPV of the SIS at 10% `[EXAMPLE]` `[~8 min]`

[SLIDE] **Five-year NPV of the SIS at 10%**

**Problem.** Using CASE_BIBLE figures — one-time cost NPR 28,00,000 (year 0), operating cost NPR 4,00,000/yr and tangible benefit NPR 12,00,000/yr for 5 years, discount rate 10% — compute the NPV of the SIS. Is it economically feasible?

**Working tables** (in the deck each is its own slide, shown before the steps; students fill them in first):

**📊 Depth table — Step A — present value of BENEFITS (NPR 12,00,000 per year, years 1–5)**

| Year | Benefit (NPR) | Discount factor | PV of benefit (NPR) |
|---|---|---|---|
| 0 | 0 | 1.0000 | 0 |
| 1 | 12,00,000 | 0.9091 | 10,90,920 |
| 2 | 12,00,000 | 0.8264 | 9,91,680 |
| 3 | 12,00,000 | 0.7513 | 9,01,560 |
| 4 | 12,00,000 | 0.6830 | 8,19,600 |
| 5 | 12,00,000 | 0.6209 | 7,45,080 |
| Total | 60,00,000 (undiscounted) | — | 45,48,840 |

*ℹ️ Check: 12,00,000 × annuity factor 3.7907 = 45,48,840 ✔ (same as the row-by-row sum).*

**📊 Depth table — Step B — present value of COSTS (28,00,000 in year 0; 4,00,000 per year)**

| Year | Cost (NPR) | Discount factor | PV of cost (NPR) |
|---|---|---|---|
| 0 | 28,00,000 | 1.0000 | 28,00,000 |
| 1 | 4,00,000 | 0.9091 | 3,63,640 |
| 2 | 4,00,000 | 0.8264 | 3,30,560 |
| 3 | 4,00,000 | 0.7513 | 3,00,520 |
| 4 | 4,00,000 | 0.6830 | 2,73,200 |
| 5 | 4,00,000 | 0.6209 | 2,48,360 |
| Total | 48,00,000 (undiscounted) | — | 43,16,280 |

*ℹ️ Year-0 costs are not discounted (factor 1.0000) — they are already in today's money.*

**📊 Depth table — Step C — net PV year by year, and cumulative (the NPV table)**

| Year | PV benefits | PV costs | Net PV this year | Cumulative net PV |
|---|---|---|---|---|
| 0 | 0 | 28,00,000 | −28,00,000 | −28,00,000 |
| 1 | 10,90,920 | 3,63,640 | 7,27,280 | −20,72,720 |
| 2 | 9,91,680 | 3,30,560 | 6,61,120 | −14,11,600 |
| 3 | 9,01,560 | 3,00,520 | 6,01,040 | −8,10,560 |
| 4 | 8,19,600 | 2,73,200 | 5,46,400 | −2,64,160 |
| 5 | 7,45,080 | 2,48,360 | 4,96,720 | 2,32,560 |
| Total | 45,48,840 | 43,16,280 | NPV = 2,32,560 | — |

*ℹ️ Cumulative turns positive in year 5 → break-even happens during year 5. (With unrounded factors NPV = 2,32,629; the NPR 69 gap is rounding.)*

**Steps.**
1. Discount factors at 10%: 0.9091, 0.8264, 0.7513, 0.6830, 0.6209 (year 0 = 1.0000).
2. PV benefits = 12,00,000 × each factor → 10,90,920, 9,91,680, 9,01,560, 8,19,600, 7,45,080; total 45,48,840 (step A).
3. PV costs = 28,00,000 (year 0) + 4,00,000 × each factor → 3,63,640, 3,30,560, 3,00,520, 2,73,200, 2,48,360; total 43,16,280 (step B).
4. NPV = 45,48,840 − 43,16,280 = NPR 2,32,560.
5. NPV > 0 at the college's 10% cost of capital → the SIS is economically feasible (but the margin is small).

**Worked answer.** NPV = NPR 2,32,560 (positive) → economically feasible at 10%. The margin is only about 5% of PV costs, so the Baseline Project Plan should also present the intangible benefits and a sensitivity check (problem 4).

> 🎙️ Speaker note: ~8 min. Students fill steps A and B in pairs first. Insist that students show every multiplication and total, then add one sentence of interpretation.

#### ✏️ SOLVED PROBLEM 3 — ROI and break-even point of the SIS `[EXAMPLE]` `[~6 min]`

[SLIDE] **ROI and break-even point of the SIS**

**Problem.** From problem 2 (NPV = NPR 2,32,560, PV costs = NPR 43,16,280, cumulative net PV in step C), calculate the overall ROI and the break-even point. Compare with the 'naive' payback of 28 ÷ 8 = 3.5 years.

**Steps.**
1. ROI = NPV ÷ PV costs = 2,32,560 ÷ 43,16,280 = 0.0539 → 5.39%.
2. Break-even year: cumulative net PV is −2,64,160 at end of year 4 and +2,32,560 at end of year 5 → break-even falls in year 5.
3. Year-5 net PV cash flow = 4,96,720. Ratio = (yearly − cumulative) ÷ yearly = (4,96,720 − 2,32,560) ÷ 4,96,720 = 0.532.
4. Break-even = 4 + 0.532 = 4.53 years ≈ 4 years 6 months.
5. Naive payback (no discounting) = 3.5 years — about 1.0 year too optimistic.

**Worked answer.** ROI = 5.39% over 5 years. Break-even ≈ 4.53 years (≈ 4 years 6 months) — inside the 5-year life, but late. Discounting moved payback a full year later than 28 ÷ 8 = 3.5.

> 🎙️ Speaker note: ~6 min. Have students attempt each step before revealing it. Insist that students show every multiplication and total, then add one sentence of interpretation.

[SLIDE] **Break-even chart — where the cumulative PV lines cross**

> 🖼️ Visual (full slide): `s14_breakeven.png` — Cumulative PV of costs starts at 28 lakh; benefits catch up and cross at ≈ 4.53 years. Right of the line = profit zone.

#### ✏️ SOLVED PROBLEM 4 — Sensitivity check — what if benefits are only NPR 10 lakh a year? `[EXAMPLE]` `[~4 min]`

[SLIDE] **Sensitivity check — what if benefits are only NPR 10 lakh a year?**

**Problem.** The accountant warns that fee-leakage recovery may be smaller than estimated, so tangible benefits might be NPR 10,00,000 per year instead of 12,00,000. Costs are unchanged. Recompute NPV. What does this mean for the decision?

**Steps.**
1. PV benefits = 10,00,000 × annuity factor 3.7907 = NPR 37,90,700.
2. PV costs unchanged = NPR 43,16,280.
3. NPV = 37,90,700 − 43,16,280 = NPR −5,25,580 (negative).
4. A 17% drop in benefits turns the project from feasible to not feasible — the SIS is sensitive to the benefit estimate.
5. Action: verify the fee-leakage figure from last year's records; phase spending; count intangibles.

**Worked answer.** NPV becomes NPR −5,25,580 → not economically feasible on tangibles alone. The decision therefore depends on (a) checking the fee-leakage estimate and (b) the intangible benefits. Showing this sensitivity honestly is part of a good Baseline Project Plan.

> 🎙️ Speaker note: ~4 min. Have students attempt each step before revealing it. Insist that students show every multiplication and total, then add one sentence of interpretation.

#### 🛠 ACTIVITY — "Your own NPV" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Compute the library system's NPV and ROI**

> **Run it:**
> 1. The library system (from S11) costs NPR 6,00,000 one-time, NPR 50,000/yr to run, and saves NPR 2,00,000/yr for 5 years.
> 2. In pairs: net yearly saving = ? Multiply by the annuity factor 3.7907.
> 3. Subtract the one-time cost to get NPV. Is it feasible?
> 4. Compute ROI = NPV ÷ PV of total costs.

**✅ Expected answer (on the slide face, so the PDF carries it).** Net saving 1,50,000/yr × 3.7907 = 5,68,605; NPV = 5,68,605 − 6,00,000 = −31,395 → not feasible over 5 years at 10%. PV costs = 6,00,000 + 50,000 × 3.7907 = 7,89,535; ROI = −31,395 ÷ 7,89,535 ≈ −3.98%. Another reason the library waits.

> 🎙️ Speaker note: Calculators allowed. Point out the link to S11: the library ranked second on weighted scoring and also has a negative NPV over 5 years. Two independent reasons to wait.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** Annual maintenance contract is a:
a) one-time tangible cost  b) ✅ **recurring tangible cost**  c) intangible benefit  d) one-time intangible cost
*(Why: it is paid every year (recurring) and is priced in rupees (tangible).)*

**Q2.** PV of NPR 5,00,000 received in year 2 at 10%?
✅ **5,00,000 × 0.8264 = NPR 4,13,200**

**MCQ 3.** NPV of the SIS is positive. This means:
a) it pays back in year 1  b) ✅ **discounted benefits exceed discounted costs at 10%**  c) ROI is 100%
*(Why: NPV > 0 only says discounted benefits exceed discounted costs at the chosen rate; it says nothing about payback in year 1 or ROI of 100%.)*

**Q4.** Cumulative net PV −2,64,160 (yr 4), +2,32,560 (yr 5); yr-5 net PV 4,96,720. Break-even?
✅ **4 + (4,96,720 − 2,32,560) ÷ 4,96,720 = 4 + 0.532 ≈ 4.53 years**

**Discussion prompt:** *Should a college ever approve a project with negative NPV? When?*

> 🎙️ Speaker note: Yes, sometimes: when the intangible or strategic benefits are large (for example, a legal requirement or a big rise in trust), or when not doing it costs more. The decision must then be argued openly in the BPP.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** Boards and banks in Nepal approve IT budgets on NPV and payback. An analyst who can show the discounted table — and its sensitivity — gets the project funded, or stops a bad one early. The same three numbers (NPV, ROI, break-even) appear in bank loan appraisals, project proposals and BBA/BIM finance courses. Learn them once and you will use them for life.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. Label every item twice: tangible/intangible and one-time/recurring; only tangibles enter the calculation.
2. Discount with PV = F ÷ (1 + i)ⁿ before adding years; at 10% the factors are 0.9091 … 0.6209.
3. SIS: NPV = NPR 2,32,560, ROI = 5.39%, break-even ≈ 4.53 yrs — feasible but sensitive to the benefit estimate.

**Next session (S15):** the other five feasibility types (technical risk first), then building and reviewing the Baseline Project Plan.

---
---

# S15 — Technical, Operational, Schedule, Legal & Political Feasibility — and the Baseline Project Plan
**Lecture hour 5 of 5 (Unit 4) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **The numbers say yes. Is that enough?**

> **Deliver (≈2 min):** Read the scenario aloud, slowly. "The NPV says yes. But the clerks quietly fear the SIS will end their overtime pay, Fewa Tech has never connected to eSewa, admission season will not wait, student data is now protected by law, and the exam chief likes controlling the marks sheets. Money is only one of six questions."
>
> **Run a quick reaction (≈3 min):** Read the five worries in the hook slowly. Ask students to sort them: which is about **technology**, which about **people**, which about **time**, which about **law**, and which about **power**? They have just named the five remaining feasibility types. Land the agenda: **technical risk → the other four feasibility types → building the BPP → reviewing it in a structured walkthrough.**

> 🎙️ Speaker note: Keep the five-way sort on the board; each concept of the session takes one or two of them.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Technical Feasibility & Project Risk Factors `[THEORY]` `[~8 min]`

[SLIDE] **Big + unclear + unfamiliar = danger.**

> **Deliver:** Give the definition and write its key words on the board. **Technical feasibility asks whether the organisation can build and run the system with available technology and skills — mainly by assessing project risk. Valacich & George name four risk factors: project size, project structure, the team's familiarity with the technology, and the user group's familiarity with such systems.**
> Then make four points:
> - **Larger projects (more people, time, departments) are riskier.** Size is measured by people, duration and number of departments. The SIS has 6 people, 9 months, 6 modules and 4 offices.
> - **Low structure (unclear, changing requirements) raises risk.** Structure: clear, stable rules (such as admission) are low risk; unclear rules (scholarships, back-paper fees) are higher risk.
> - **Risk rises when the team or the users are unfamiliar with the technology or application.** Familiarity applies twice: the team's familiarity with the technology (Fewa Tech has never used the eSewa/Khalti APIs) and the users' familiarity with such systems (the clerks have used only Excel).
> - **Combine the factors (matrix) to judge overall risk, then plan mitigation.** Valacich & George combine the factors in a grid. The result is not pass/fail but a level of risk with a plan to reduce it.
>
> **Big + unclear + unfamiliar = danger.** On the risk-matrix picture, place the two stars: the core modules (low risk) and the payment link (high risk).

> 🖼️ Visual: `s15_risk_matrix.png` — Valacich & George's grid — structure (high/low) across, team familiarity with the technology (high/low) down, with large/small size inside each cell. Two stars: SIS core modules (low structure, high familiarity → LOW risk) and the eSewa/Khalti link (low structure, low familiarity → HIGH risk).

- 🇳🇵 **Local example (walk through it):** SIS core modules: medium size, fairly clear rules, and Fewa Tech knows Laravel/MySQL — low risk. The eSewa/Khalti payment link: new to Fewa Tech — higher risk. The clerks are new to integrated systems — user-side risk. Overall: MEDIUM risk with a clear mitigation plan (worked next). Solved problem 1 turns this paragraph into a scored risk register.

> ❌ **Common misconception:** *"Technical feasibility = does the technology exist?"*
> ✅ **Correction — say it out loud:** "The technology almost always exists. The real question is whether THIS team, for THESE users, on THIS size of project, can use it — that is risk." Valacich & George's four factors are all about the project, the team and the users — none is about whether the technology exists.

> 🎯 **Exam-ready answer:** "Technical feasibility assesses the organisation's ability to construct the proposed system, largely by assessing development risk. Risk factors are project size, project structure (how clear and stable requirements are), the development group's familiarity with the technology and application, and the user group's familiarity. High risk is not fatal if it is identified and managed."

> 🎙️ Speaker note: ~8 min. Place the two stars: core modules vs payment link. Key terms: technical feasibility · project risk · project size · project structure · familiarity with technology.

**📊 Depth table — The four technical-risk factors — what raises risk**

| Risk factor | Lower risk when… | Higher risk when… | Other Nepal example (higher risk) |
|---|---|---|---|
| Project size | Few people, short time, one department | Many people, long time, many departments | Nationwide land-records system |
| Project structure | Requirements clear and stable | Requirements unclear, changing | Startup app still finding its market |
| Team familiarity with technology | Team has used the tools before | New language, API or platform | First-time blockchain pilot at a bank |
| User group familiarity | Users know computers and similar systems | Users new to computers / this type of system | Rural cooperative's first core system |

*ℹ️ Each row is a sliding scale, not a yes/no. The right-hand column shows what 'higher risk' looks like outside the college.*

#### ✏️ SOLVED PROBLEM 1 — Technical-risk assessment of the SIS `[EXAMPLE]` `[~6 min]`

[SLIDE] **Technical-risk assessment of the SIS**

**Problem.** Rate each risk factor for the SIS as Low / Medium / High (1 / 2 / 3), give the reason, total the score (4 = lowest, 12 = highest risk), locate the project on the risk matrix, and propose one mitigation per factor. Facts: 6-person team, 9 months, 6 modules; fee & result rules partly unclear; Fewa Tech knows Laravel/MySQL but not eSewa/Khalti APIs; clerks have used only Excel.

**Steps.**
1. Project size: 6 people, 9 months, 6 modules, 4 offices → Medium (2).
2. Project structure: admission & fee rules known; scholarship & back-paper rules unclear → Medium (2).
3. Team familiarity: Laravel/MySQL familiar; payment APIs new → Medium (2) overall; High for the payment module.
4. User familiarity: clerks used only Excel; parents new to portals → High (3).
5. Total = 2 + 2 + 2 + 3 = 9 of 12 → MEDIUM-HIGH. Matrix: core = low-structure × high familiarity → LOW; payment link = low familiarity → HIGH.

**Worked answer.** Overall technical risk: MEDIUM-HIGH (9/12), concentrated in two places — the payment integration and the users. Mitigations: (1) prototype the eSewa/Khalti link in sprint 1 using their sandbox; (2) clarify scholarship and back-paper rules with the exam chief before sprint 3; (3) release in increments, fees first; (4) train clerks early and keep Excel in parallel for one term. Verdict: technically feasible with these mitigations.

> 🎙️ Speaker note: ~6 min. Have students attempt each step before revealing it. Marks go to the evidence and the mitigation for each factor, not to the final label alone.

**📊 Depth table — SIS risk register — factor, rating, mitigation**

| Risk factor | Rating (1–3) | Evidence | Mitigation |
|---|---|---|---|
| Project size | 2 — Medium | 6 people, 9 months, 6 modules | Incremental releases; fees module first |
| Project structure | 2 — Medium | Scholarship & back-paper rules unclear | Rules workshop with exam chief before sprint 3 |
| Team familiarity | 2 — Medium | Laravel known; eSewa/Khalti API new | Sprint-1 prototype on payment sandbox |
| User familiarity | 3 — High | Clerks used only Excel | Early training; parallel Excel for one term |
| Total | 9 / 12 | MEDIUM-HIGH | Feasible with mitigations |

*ℹ️ A total of 9 out of 12 is medium-high, but the risk is concentrated in two places (payment integration and user familiarity), so the mitigation can be targeted.*

#### Concept 2 — Operational, Schedule, Legal & Political Feasibility `[THEORY]` `[~8 min]`

[SLIDE] **Will they use it? On time? Legally? Without a fight?**

> **Deliver:** Give the definition and write its key words on the board. **Operational feasibility asks whether the system will solve the problem and be used. Schedule feasibility asks whether it can be ready in time. Legal and contractual feasibility checks laws, regulations and contracts. Political feasibility asks how key stakeholders will react — who gains or loses power.**
> Then make four points:
> - **Operational: fits how people work; users accept it; solves the SSR's problem.** The clerks' fear of losing overtime is the SIS's main operational risk, and the answer is new roles, not new screens.
> - **Schedule: realistic timeline vs hard deadlines (admission season, fiscal year).** The admission season is a fixed date. If the whole SIS cannot be ready by then, admission and fees are released first.
> - **Legal & contractual: data privacy, e-transaction law, licences, vendor contract terms.** For the SIS this means privacy of student data, validity of electronic receipts, payment-gateway terms, ownership of the code and the AMC (the checklist table below).
> - **Political: information is power — a system that moves control can be resisted.** Whoever controls information holds power. Today the exam chief controls the marks sheets, so the SIS moves power away from the exam chief.
>
> **Will they use it? On time? Legally? Without a fight?** Each question has a row with SIS evidence in the table below.

- 🇳🇵 **Local example (walk through it):** Model College SIS: operational — clerks get new roles (data verification, help desk) instead of retyping; schedule — admission and fees go live first, results later; legal — privacy consent on the admission form, eSewa/Khalti merchant agreement, college owns the code; political — the exam chief is made owner of the marks module. Every action in this example is a condition written into the BPP, not a vague hope.

> ❌ **Common misconception:** *"If the system is good, people will use it."*
> ✅ **Correction — say it out loud:** "Users who fear losing overtime, status or control can quietly bypass a good system. Operational and political feasibility are about people, not features." The fix is usually a role, not a feature: new duties for the clerks, ownership of a module for the exam chief.

> 🎯 **Exam-ready answer:** "Operational feasibility assesses whether the system will solve the business problem and be accepted and used. Schedule feasibility assesses whether it can be completed within the required time. Legal and contractual feasibility assesses legal, regulatory and contractual obligations. Political feasibility assesses how key stakeholders will view the system and whether they may resist it."

> 🎙️ Speaker note: ~8 min. Each type has a table row with SIS evidence. Key terms: operational · schedule · legal & contractual · political feasibility · stakeholder resistance.

**📊 Depth table — The four 'non-money, non-tech' feasibility types — SIS verdict**

| Type | Question | SIS evidence | Verdict & action |
|---|---|---|---|
| Operational | Will it solve the problem and be used? | Removes 3× typing; clerks fear losing overtime | Feasible if clerks are involved and reassigned |
| Schedule | Ready before the deadline? | 9 months; admission season fixed | Tight — release admission & fees first |
| Legal & contractual | Any legal or contract obstacle? | Student data; online payments; vendor contract | Feasible — privacy policy, merchant agreement, IP & AMC clauses |
| Political | Will powerful people support it? | Exam chief controls marks sheets today | Feasible if exam chief becomes module owner |

*ℹ️ Every verdict is 'feasible if…'. The condition is the action the BPP must commit to.*

**📊 Depth table — Legal & contractual checklist for the SIS (and what goes wrong if skipped)**

| Issue | Law / document | What the SIS must do | Consequence if ignored |
|---|---|---|---|
| Student personal data | Individual Privacy Act, 2075 | Consent, access control, purpose limit | Legal complaint; reputation damage |
| Electronic receipts & records | Electronic Transactions Act, 2063 | Valid e-records; audit trail; backups | Receipts disputed; audit failure |
| Online fee collection | eSewa/Khalti merchant agreement | Follow settlement & refund terms | Payments frozen; reconciliation errors |
| Exam & result rules | TU / university regulations | Grading, re-totaling, back-paper rules | Results challenged; TU objection |
| Who owns the code | Vendor contract (IP clause) | College owns source code & data | Locked in to Fewa Tech forever |
| Support after go-live | AMC contract (NPR 2 lakh/yr) | Response times, bug-fix terms | Bugs unfixed; no one responsible |

*ℹ️ Check current versions of the Acts with the college's legal adviser — this table shows WHAT to check, not legal advice.*

#### Concept 3 — Building the Baseline Project Plan (BPP) `[THEORY]` `[~7 min]`

[SLIDE] **BPP = the plan everyone signs; changes later are measured against it.**

> **Deliver:** Give the definition and write its key words on the board. **The Baseline Project Plan is the main deliverable of project initiation and planning. It records everything learned in planning — scope, alternatives, feasibility and management plans — and becomes the agreed baseline against which later progress and changes are measured.**
> Then make four points:
> - **1 Introduction: overview, recommendation and scope.** This is the part a busy principal reads first. For the SIS it recommends building, and it repeats the in/out scope list from S13 so that nobody can later claim a different scope.
> - **2 System description: alternatives considered and the chosen solution.** Showing the rejected options matters. The board must see that buying a package and extending Excel were considered, and why building won.
> - **3 Feasibility assessment: economic, technical, operational, schedule, legal, political.** This is the longest section. S14's NPV table and sensitivity check and S15's risk register and legal checklist go here.
> - **4 Management issues: team, communication plan, standards, schedule.** This explains how the project will be run: who is on the team, how often they report, which standards they follow (such as BS dates on receipts), and the Gantt chart from Unit 2.
>
> Map each section to a session of this unit. **BPP = the plan everyone signs; changes later are measured against it.**

> 🖼️ Visual: `s15_bpp_structure.png` — four columns — 1 introduction (overview, recommendation, scope in/out), 2 system description (alternatives, chosen solution), 3 feasibility assessment (economic NPV/ROI/break-even plus technical, operational, schedule, legal, political), 4 management issues (team, communication plan, standards, Gantt) — under the banner 'BPP for Model College SIS = the planning phase's main deliverable', with a band below: reviewed in a structured walkthrough → approved = baseline; later changes go through change control.

- 🇳🇵 **Local example (walk through it):** Fewa Tech's SIS BPP: introduction (recommend building the SIS; scope table), system description (build vs buy vs Excel → build), feasibility (NPV NPR 2,32,560, ROI 5.39%, break-even ≈ 4.53 yrs, medium-high technical risk, legal checklist) and management issues (Scrum team, Friday reports, 9-month Gantt). Every figure in it has already been worked in this unit; the BPP is where they are gathered and signed.

> ❌ **Common misconception:** *"The BPP is written once and filed away."*
> ✅ **Correction — say it out loud:** "It is the BASELINE: every later change request is compared against it, and it is updated (with approval) as the project learns more." The SSR/SOW/BPP comparison below separates the three documents students most often confuse.

> 🎯 **Exam-ready answer:** "The Baseline Project Plan is the main outcome of project initiation and planning. It contains an introduction (overview, recommendation, scope), a system description (alternatives and chosen solution), a feasibility assessment (economic, technical, operational, schedule, legal and contractual, political), and management issues (team, communication, standards, schedule). It is the baseline for tracking and controlling change."

> 🎙️ Speaker note: ~7 min. Map each section to a session of this unit. Key terms: Baseline Project Plan (BPP) · baseline · Statement of Work · system description · management issues.

**📊 Depth table — The SIS Baseline Project Plan — section by section**

| BPP section | Contents | Model College SIS content | Came from |
|---|---|---|---|
| 1  Introduction | Overview, recommendation, scope | Build one SIS; scope table (6 modules IN; library, payroll OUT) | S13 |
| 2  System description | Alternatives, chosen solution | Build (Fewa Tech) vs buy package vs extend Excel → build web SIS | S13 |
| 3a  Economic | Costs, benefits, NPV, ROI, break-even | NPV 2,32,560; ROI 5.39%; break-even ≈ 4.53 yrs; sensitivity | S14 |
| 3b  Other feasibility | Technical, operational, schedule, legal, political | Medium-high risk + mitigations; legal checklist; exam chief role | S15 |
| 4  Management issues | Team, communication, standards, schedule | Scrum team of 6; Friday email; BS dates; 9-month Gantt | S13 + Unit 2 |

*ℹ️ The 'Came from' column shows that the BPP is the sum of this unit: each section is the written result of one session.*

**📊 Depth table — SSR vs Statement of Work vs Baseline Project Plan**

| Document | Who writes it | When | Purpose | SIS example |
|---|---|---|---|---|
| System Service Request | The business (requester) | Before selection | Ask for help with a problem | Principal's request for one SIS |
| Statement of Work | Project manager / vendor | End of planning | Short summary of work, deliverables, timing for sign-off | 2-page SOW signed by the principal |
| Baseline Project Plan | Analysts + project manager | End of planning | Full plan: scope, alternatives, feasibility, management | ~30-page BPP reviewed in a walkthrough |

*ℹ️ Three documents, three moments: the SSR asks, the SOW summarises for signature, and the BPP is the full baseline.*

#### Concept 4 — Reviewing the BPP — the Structured Walkthrough `[THEORY]` `[~7 min]`

[SLIDE] **Find problems in the room, not in production.**

> **Deliver:** Give the definition and write its key words on the board. **A structured walkthrough is a peer-group review of a project deliverable, such as the BPP, held to find errors, omissions and problems early. It follows a set agenda and fixed roles; issues are recorded, not solved, in the meeting, and the author fixes them afterwards.**
> Then make four points:
> - **Roles: coordinator, presenter, user, secretary, standards bearer, maintenance oracle.** The coordinator runs the meeting, the presenter (usually the author) explains, users check real needs, the secretary records, the standards bearer checks standards, and the maintenance oracle asks whether it can be maintained later.
> - **Short (1–2 hours); reviewers read the document beforehand.** Reading beforehand is what keeps the meeting short: the time goes on issues, not on reading the document aloud.
> - **Outcome: accept, accept with revisions, or reject and re-review.** 'Accept with revisions' is the normal, healthy result. It means the plan is sound and that specific issues have been logged for the author to fix.
> - **Held after each major deliverable — cheap error-finding before money is spent.** Hold one after the BPP, after the requirements and after the design. Each is a cheap checkpoint before the next tranche of money is spent.
>
> Issues are recorded, not solved, in the meeting; the author fixes them afterwards. **Find problems in the room, not in production.**

> 🖼️ Visual: `s15_walkthrough.png` — the BPP draft in the centre with the six roles around it (coordinator, presenter, user, secretary, standards bearer, maintenance oracle). Caption: find problems, don't fix them in the meeting · peers, not bosses · 1–2 hours.

- 🇳🇵 **Local example (walk through it):** The SIS BPP walkthrough (90 min): the coordinator runs the agenda, the analyst presents, the accountant and exam chief act as users, the QA lead is standards bearer, the IT officer is maintenance oracle, a junior developer records. Six issues are logged; outcome — 'accept with revisions'. The second table below lists the six issues and what each would have cost if it had been found after go-live.

> ❌ **Common misconception:** *"A walkthrough is where the boss grades the analyst."*
> ✅ **Correction — say it out loud:** "It is a PEER review to find problems, not to judge people or fix things in the meeting. Managers are usually kept out so people speak freely." The secretary records issues; nobody is scored.

> 🎯 **Exam-ready answer:** "A structured walkthrough is a peer-group review of a system development deliverable, such as the Baseline Project Plan, to find errors and omissions early. It uses defined roles — coordinator, presenter, user, secretary, standards bearer and maintenance oracle — records issues without solving them in the meeting, and ends with accept, accept with revisions, or re-review."

> 🎙️ Speaker note: ~7 min. Assign the six roles to students for the activity. Key terms: structured walkthrough · coordinator · presenter · standards bearer · maintenance oracle · peer review.

**📊 Depth table — Walkthrough roles — who does what in the SIS BPP review**

| Role | Responsibility | SIS walkthrough |
|---|---|---|
| Coordinator | Plans and runs the meeting; keeps it on agenda | Fewa Tech's senior analyst |
| Presenter | Explains the deliverable; usually its author | Analyst who wrote the BPP |
| User | Checks it meets real needs | College accountant and exam chief |
| Secretary | Records issues and actions | Junior developer |
| Standards bearer | Checks the work follows agreed standards | Fewa Tech QA lead |
| Maintenance oracle | Asks 'can this be maintained later?' | College IT officer |

*ℹ️ The managers who might judge the analyst are not on this list. The review is among peers so that people speak freely.*

**📊 Depth table — What the SIS walkthrough caught — and what it would have cost later**

| Issue found | Raised by | Fix in the BPP | Cost if found after go-live |
|---|---|---|---|
| Back-paper fee missing from scope | User (exam chief) | Added to fee module scope | Back-paper students can't pay; rework |
| No BS-date standard for receipts | Standards bearer | Standard added: BS dates on all receipts | Receipts reprinted; audit queries |
| Hosting credentials held only by vendor | Maintenance oracle | College holds admin access | Locked out if vendor leaves |
| Benefit estimate not sensitivity-tested | Coordinator | Added 10-lakh scenario | Board surprised if benefits fall |
| Training placed during exam week | User (accountant) | Training moved to Dashain break | Clerks absent; poor adoption |
| No parallel run before cut-over | Maintenance oracle | One term of Excel in parallel | Data loss with no fallback |

*ℹ️ Every issue is cheap to fix on paper and expensive after go-live. The right-hand column is the case for holding the walkthrough.*

#### ✏️ SOLVED PROBLEM (Capstone) — Should Model College approve the SIS? — a six-way feasibility verdict `[EXAMPLE]` `[~6 min]`

[SLIDE] **Should Model College approve the SIS? — a six-way feasibility verdict**

**Problem.** As the analyst, write the feasibility verdict for the SIS BPP using all of Unit 4: weighted score 4.00; NPV NPR 2,32,560; ROI 5.39%; break-even ≈ 4.53 yrs; sensitivity NPV NPR −5,25,580 at 10 lakh benefits; technical risk 9/12; clerks fear overtime loss; 9 months to admission season; privacy and payment-contract duties; exam chief may resist.

**Steps.**
1. Strategic: highest weighted score (4.00) and serves all four college objectives → strong alignment.
2. Economic: NPV +2,32,560, ROI 5.39%, break-even 4.53 yrs → feasible but thin; sensitive to the fee-leakage estimate.
3. Technical: medium-high risk (9/12), concentrated in payment API and user familiarity → feasible with sprint-1 prototype and training.
4. Operational & political: clerks and exam chief may resist → give new roles and module ownership.
5. Schedule & legal: tight deadline → fees & admission first; privacy consent, merchant agreement, code ownership in the contract.
6. Decide: approve, with conditions — this is incremental commitment, re-checked after analysis.

**Worked answer.** RECOMMEND: approve the SIS, with conditions — (1) verify the fee-leakage estimate before signing; (2) prototype the eSewa/Khalti link in sprint 1; (3) release admission & fees before admission season; (4) make the exam chief owner of the marks module and retrain clerks; (5) include privacy, IP and AMC clauses in the contract. Re-evaluate after analysis (incremental commitment).

> 🎙️ Speaker note: ~6 min. Ask students to defend or attack the verdict. Marks go to the evidence and the mitigation for each factor, not to the final label alone.

#### 🛠 ACTIVITY — "Mini walkthrough" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Run a six-role review of the SIS scope**

> **Run it:**
> 1. Groups of 6: assign the six walkthrough roles.
> 2. The presenter reads the SIS scope + schedule in 1 minute.
> 3. Every role raises ONE issue from its point of view; the secretary records them — no solving.
> 4. Coordinator announces: accept, accept with revisions, or re-review.

**✅ Expected answer (on the slide face, so the PDF carries it).** Typical issues: user — 'hostel fees not covered'; standards bearer — 'no naming standard for reports'; maintenance oracle — 'who renews the SSL certificate?'. Most groups should reach 'accept with revisions'. Point out that nobody fixed anything in the meeting — that's correct.

> 🎙️ Speaker note: Watch that the groups only record issues and do not solve them. Interrupt any group that starts redesigning; that is the most common walkthrough mistake.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** Which is NOT a Valacich & George technical risk factor?
a) project size  b) project structure  c) team familiarity  d) ✅ **office colour scheme**
*(Why: VG's four factors are project size, project structure, team familiarity with the technology, and user group familiarity.)*

**MCQ 2.** The exam chief resisting loss of control over marks is a ___ feasibility issue.
a) technical  b) economic  c) ✅ **political**  d) schedule
*(Why: resistance because someone loses control or power is political feasibility.)*

**MCQ 3.** NPV, ROI and break-even appear in which BPP section?
a) introduction  b) system description  c) ✅ **feasibility assessment**  d) management issues
*(Why: all economic measures sit in section 3, the feasibility assessment.)*

**MCQ 4.** In a walkthrough, who asks 'can this be maintained later?'
a) presenter  b) secretary  c) ✅ **maintenance oracle**  d) user
*(Why: the maintenance oracle speaks for whoever will have to maintain the system after go-live.)*

**Discussion prompt:** *Why should managers usually NOT attend a structured walkthrough?*

> 🎙️ Speaker note: Managers are kept out so that people speak freely; when the boss is present, a walkthrough turns into an appraisal and issues get hidden.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** In Nepal, IT projects rarely fail because code can't be written — they fail on adoption, deadlines, contracts and politics. A BPP that faces all six feasibility questions, reviewed by peers, is the cheapest insurance a project can buy. When you review a project, check all six feasibility types and make sure the plan has been read by peers before anyone signs.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. Technical feasibility = risk: size, structure, team familiarity, user familiarity — rate, then mitigate.
2. Operational, schedule, legal & contractual, political feasibility are about people, time, law and power.
3. The BPP (intro · system description · feasibility · management) is reviewed in a structured walkthrough with six roles.

**Next unit (Unit 5):** Analysis: with the BPP approved, we determine the SIS's detailed requirements and model its processes (DFDs) and data (E-R).

---
---

# 📄 UNIT 4 — CHEAT SHEET
*One-page revision reference — what to read the night before the exam.*

| Topic | The compressed essentials |
|---|---|
| **Selecting projects (S11)** | Sources: top management · steering committee · user departments · IS group. Process: identify → classify & rank → select → schedule of projects. Criteria: strategic alignment, value chain, benefits, resources, size, technical risk. Weighted total = Σ score × weight ÷ 100. Incremental commitment: re-decide after each phase. |
| **Planning (S12)** | Corporate strategic plan: mission (why) · objectives (measurable) · competitive strategy (low-cost / differentiation / focus); current → future enterprise. ISP: current situation → future direction → transformation plan; planning matrices (function × data). Prefer top-down (strategy → systems) over bottom-up (problems → systems). |
| **Initiation & planning (S13)** | SSR starts it. Initiation: team, customer relationship, initiation plan, procedures, workbook. Planning: scope & alternatives, feasibility, tasks, schedule, resources, communication, standards, risk, budget → SOW + BPP. Six feasibility types: economic · technical · operational · schedule · legal & contractual · political. |
| **Economic feasibility (S14)** | Tangible vs intangible; one-time (yr 0) vs recurring. PV = F ÷ (1+i)ⁿ; 10% factors 0.9091 · 0.8264 · 0.7513 · 0.6830 · 0.6209 (sum 3.7907). NPV = ΣPV benefits − ΣPV costs. ROI = NPV ÷ ΣPV costs. Break-even = yr + (yearly − cumulative) ÷ yearly. SIS: NPV 2,32,560 · ROI 5.39% · BEP ≈ 4.53 yrs. |
| **Other feasibility & BPP (S15)** | Technical risk factors: size · structure · team familiarity · user familiarity. Operational (used?), schedule (in time?), legal & contractual (laws, contracts), political (power). BPP: 1 Introduction · 2 System description · 3 Feasibility assessment · 4 Management issues. Walkthrough roles: coordinator, presenter, user, secretary, standards bearer, maintenance oracle. |

---

# 📖 UNIT 4 — GLOSSARY
*Key terms — quick reference.*

| Term | Definition |
|---|---|
| **Steering committee** | Cross-department managers who review and rank project requests. |
| **Project identification & selection** | Identify → classify & rank → select IS projects. |
| **Incremental commitment** | Re-deciding after each phase whether to continue. |
| **Weighted scoring** | Σ score × weight to rank projects on agreed criteria. |
| **Value-chain analysis** | Finding which organisational activities a system improves most. |
| **Corporate strategic planning** | Defining mission, objectives and competitive strategy. |
| **Mission statement** | Why the organisation exists. |
| **Objective statement** | A measurable goal toward the mission. |
| **Competitive strategy** | Low-cost, differentiation, or niche focus. |
| **IS planning (ISP)** | Assessing information needs and defining systems, data and technology. |
| **Top-down planning** | Deriving systems from strategy. |
| **Bottom-up planning** | Deriving systems from departmental problems. |
| **System Service Request (SSR)** | Formal request for a new or changed system. |
| **Project workbook** | Shared store of all project documents. |
| **Scope statement** | What the system will and will not do. |
| **Statement of Work (SOW)** | Short document describing work, deliverables and timing for sign-off. |
| **Feasibility** | Whether a project is worth doing and can succeed (six types). |
| **Tangible / intangible** | Measurable in money / hard to measure in money. |
| **One-time / recurring cost** | Paid once at start-up / paid every year. |
| **Time value of money** | Money today is worth more than money later. |
| **Discount rate / factor** | Required return i; factor = 1 ÷ (1+i)ⁿ. |
| **Net present value (NPV)** | Σ PV benefits − Σ PV costs. |
| **Return on investment (ROI)** | NPV ÷ Σ PV costs. |
| **Break-even point** | When cumulative PV benefits equal cumulative PV costs. |
| **Baseline Project Plan (BPP)** | Planning-phase deliverable: intro, system description, feasibility, management. |
| **Structured walkthrough** | Peer review of a deliverable with defined roles. |

---

# 📋 UNIT 4 — END-OF-UNIT QUIZ
*Use as a 15–20 min in-class quiz or a take-home review. Answer key at the end.*
*(Note: no IT 242 past paper was available — these are built from the syllabus and Valacich & George.)*

> 🎙️ Speaker note: The deck shows Section A as twelve one-line items with their answers, for revision.
> This file gives the same twelve items as full four-option MCQs, so they can be printed and used as a
> test.

### Section A — Multiple Choice (1 mark each)
1. Which source of project requests typically proposes large, strategic, long projects?
   a) user departments  b) the IS / IT group  c) top management  d) the software vendor
2. The second step of project identification and selection is to:
   a) classify and rank the projects  b) identify potential projects  c) select projects to fund  d) build the Baseline Project Plan
3. Re-deciding after each phase whether to continue, redirect or cancel a project is called:
   a) scope creep  b) bottom-up planning  c) baselining  d) incremental commitment
4. "Why the organisation exists" is stated in its:
   a) objective statements  b) mission statement  c) competitive strategy  d) transformation plan
5. Planning that starts from the mission and strategy and works down to systems is:
   a) bottom-up planning  b) ad hoc selection  c) top-down planning  d) incremental planning
6. The standard form that formally starts a request for a new or changed system is the:
   a) System Service Request (SSR)  b) Statement of Work (SOW)  c) Baseline Project Plan (BPP)  d) Gantt chart
7. "Will the clerks actually use the system?" is a question of:
   a) technical feasibility  b) schedule feasibility  c) political feasibility  d) operational feasibility
8. Converting the old student records into the SIS at start-up is a:
   a) recurring tangible cost  b) one-time tangible cost  c) one-time intangible cost  d) recurring intangible benefit
9. The discount factor for year 3 at 10% (4 decimal places) is:
   a) 0.9091  b) 0.8264  c) 0.7513  d) 0.6830
10. NPV = Σ PV benefits − Σ PV costs. The NPV of the Model College SIS (5 years, 10%) is:
    a) NPR 2,32,560  b) NPR 12,00,000  c) NPR −5,25,580  d) NPR 45,48,840
11. Which of these is NOT one of Valacich & George's technical-risk factors?
    a) project size  b) project structure  c) user group familiarity  d) the vendor's office location
12. In a structured walkthrough, the role that checks the work follows agreed standards is the:
    a) maintenance oracle  b) standards bearer  c) secretary  d) presenter

### Section B — Short Answer (2 marks each)
13. List the **four sources** of project requests.
14. Name the **three elements** of a corporate strategic plan.
15. Distinguish **top-down** and **bottom-up** planning.
16. List the **six feasibility types**.
17. Distinguish **tangible/intangible** and **one-time/recurring** costs, with an example of each.
18. Name the **four sections** of a Baseline Project Plan.

### Section C — Applied (3 marks each)
19. A project costs NPR 10,00,000 now, NPR 1,00,000 per year to run, and saves NPR 4,00,000 per year for 4 years. Compute **NPV, ROI and break-even** at 10%.
20. **Score three projects** of your choice on five weighted criteria and select one.
21. **Assess technical risk** for a hospital's first patient-record system.

### Section D — Discussion (open-ended)
22. "**If NPV is positive, the project should be approved.**" Argue for and against, using the other five feasibility types.

---

### ✅ Answer Key (Section A)
1-c · 2-a · 3-d · 4-b · 5-c · 6-a · 7-d · 8-b · 9-c · 10-a · 11-d · 12-b

*(Why, briefly: 1 the higher the source, the bigger the project · 2 identify → **classify & rank** → select ·
3 incremental commitment · 4 mission = why · 5 strategy → systems = top-down · 6 the SSR starts it; SOW and
BPP end planning · 7 "will it be used?" = operational · 8 done once at start-up, priced in rupees · 9 1 ÷ 1.10³ =
0.7513 · 10 45,48,840 − 43,16,280 = 2,32,560 (45,48,840 is PV benefits; −5,25,580 is the sensitivity case) ·
11 size, structure, team familiarity, user familiarity — office location is not a factor · 12 standards bearer.)*

> **Sections B–D: grade on key terms.** **Q13** — top management, steering committee, user departments,
> IS (development) group; credit one line on each one's typical focus. **Q14** — mission statement (why the
> organisation exists), objective statements (measurable goals), competitive strategy (low-cost,
> differentiation or focus). **Q15** — top-down: from mission/strategy to systems, broad and integrated,
> needs management commitment; bottom-up: from departmental problems to systems, fast but risks
> duplicated data, gaps and misalignment; credit "plan top-down, fit bottom-up requests in". **Q16** —
> economic, technical, operational, schedule, legal & contractual, political. **Q17** — tangible =
> measurable in money (AMC NPR 2,00,000/yr), intangible = hard to price (staff stress at changeover);
> one-time = paid once at start-up, year 0 (development, data conversion, training), recurring = paid
> every year (hosting, SMS, AMC). **Q18** — 1 introduction, 2 system description, 3 feasibility
> assessment, 4 management issues.
>
> **Q19 (worked).** Discount factors 0.9091, 0.8264, 0.7513, 0.6830; annuity factor for 4 years = 3.1698.
> Net yearly saving = 4,00,000 − 1,00,000 = 3,00,000; PV = 3,00,000 × 3.1698 = 9,50,940.
> **NPV = 9,50,940 − 10,00,000 = NPR −49,060 → not feasible over 4 years at 10%.** (Same result the long
> way: PV benefits 4,00,000 × 3.1698 = 12,67,920; PV costs 10,00,000 + 1,00,000 × 3.1698 = 13,16,980;
> 12,67,920 − 13,16,980 = −49,060.) **ROI = −49,060 ÷ 13,16,980 ≈ −3.73%.** **Break-even:** cumulative net
> PV is −7,27,270 (yr 1), −4,79,350 (yr 2), −2,53,960 (yr 3), −49,060 (yr 4) — it never reaches zero, so
> **there is no break-even within the 4-year life.** Full marks need the table, the three answers, and
> the verdict.
>
> **Q20** — weights adding to 100 and agreed before scoring; every score × weight shown; totals ÷ 100;
> a ranked list and one sentence on why the winner wins (as in the S11 solved problem). **Q21** — rate the
> four factors: size (large — many wards and staff), structure (medium/low — clinical workflows vary),
> team familiarity (depends on the vendor; often low for medical-device and lab integration), user
> familiarity (often low — nurses and clerks new to such systems) → high risk; mitigations: pilot one
> ward, prototype integrations first, early training, parallel paper records. **Q22** — *For:* positive
> NPV means discounted benefits exceed discounted costs at the required rate. *Against:* a project can
> still fail technically (high risk), operationally (users bypass it), on schedule (misses a hard
> deadline), legally (privacy or contract breach) or politically (powerful people block it); a thin NPV
> may also be sensitive to estimates (the SIS turns to −5,25,580 if benefits fall to NPR 10 lakh).
> Reward a conclusion such as "positive NPV is necessary but not sufficient — all six feasibility types
> must pass".

---

## ✅ Unit 4 complete (full lecturer-ready depth)
The deck is built: **IT242_Unit4.pptx** — self-contained and PDF-safe, carrying all **36 §7A depth
tables** (the running-case table plus comparison, concrete-example, scaffolding, matrix and worked
NPV tables) across 5 sessions and 19 concepts, **7 solved problems** (S11 weighted scoring; S14 cost
classification, five-year NPV, ROI & break-even, sensitivity; S15 technical-risk assessment and the
capstone six-way feasibility verdict), and **12 diagrams** (selection process, weighted scores,
strategic planning, top-down vs bottom-up, initiation & planning, six feasibility types, cost/benefit
grid, time value of money, break-even chart, risk matrix, BPP structure, walkthrough roles). This
Markdown source carries those **same 36 depth tables inline**, in deck order, so the source of truth
and the deck stay in sync. Regenerate with `/usr/bin/python3 build_unit4_pptx.py` → `IT242_Unit4.pptx`
(imports `deckkit.py`); diagrams via `/usr/bin/python3 build_unit4_images.py`. Built to
**COURSE_MATERIAL_STANDARD.md**, Nepal-localised throughout.
**Key results:** NPV **NPR 2,32,560** · ROI **5.39%** · break-even **≈ 4.53 years** · sensitivity NPV
**NPR −5,25,580**. **Next: Unit 5 — Analysis.**

