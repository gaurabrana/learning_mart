# IT 242 — Unit 2: Project Management
### Full Lecturer-Ready Session Material (S7–S10)

**Program:** BIM, 5th Semester · **Course:** IT 242 Software Design and Development · **Unit weight:** 4 lecture hours (+ Lab practical 1)
**Sessions:** S7–S10 (50 min each, one session per lecture hour) · **Local context:** Nepal / South Asia
**Format:** Markdown — source of truth; the built deck is `IT242_Unit2.pptx`. Diagrams: `/usr/bin/python3 build_unit2_images.py` → `images/s7_*.png … s10_*.png`. Deck: `/usr/bin/python3 build_unit2_pptx.py` → `IT242_Unit2.pptx` (imports `deckkit.py`). Built to **COURSE_MATERIAL_STANDARD.md** — self-contained, PDF-safe, and carrying the **§7A depth tables** (every confusable set → a comparison table; every "X vs not-X" idea → a concrete-example table; every claim → a scaffolding table). This is a **procedural unit**, so every technique (WBS, Gantt, PERT, CPM, what-if, software, tracking) has a **solved problem with every step shown.** Localised to Nepal's IT and organisational landscape.
**Sources:** **Valacich & George**, *Modern Systems Analysis and Design* 9e, ch3 (lead text — the project manager, the four PM phases, Gantt vs network diagrams, PERT, CPM, using MS Project) · **Sommerville**, *Software Engineering* 10e, ch22–23 (PM activities, risk, scheduling, bar charts, activity networks) · **Dennis, Wixom & Roth**, *Systems Analysis and Design* 7e, ch2 · ProjectLibre / GanttProject documentation (free tools used in the lab). Topic-by-topic mapping is in `Unit2_content_outline.md` §0.

> **How to read this file.** This is written to **carry a full 50 minutes on its own.** Each session
> has **minute markers** `[~X min]`, the actual **explanation to deliver** (prose, not just bullets),
> a **worked Nepal example**, a **common misconception + correction**, a **🎯 exam-ready answer**, an
> embedded **§7A depth table**, **solved problems** with numbered steps, a **timed in-class activity**,
> and lecturer cue cards in `> 🎙️` blocks. `[SLIDE]` marks slide-ready blocks; `🖼️` marks diagram
> cues — and because the diagrams carry worked answers, every one is **also described in words**, so
> this file is usable without the PNGs. Pace tags: `[THEORY] [EXAMPLE] [ACTIVITY] [QUIZ] [LAB 1]`.
> Total per session: **5 + 35 + 5 + 3 + 2 = 50 min.** The **32 depth tables** below (including the
> running-case table) are the SAME ones generated in `build_unit2_pptx.py`, with identical headers and
> rows, in the same order, so this source and the deck stay in sync. Tables marked **🧮 Worked table**
> are extra board-work tables (full forward/backward passes) computed from the same schedule model —
> they show the arithmetic that the deck's solved-problem slides state in steps.

> ⚠️ **Exam-alignment note.** **No IT 242 past paper was available.** Every **🎯 exam-ready answer**
> and the end-of-unit quiz are derived from the **syllabus wording + the prescribed textbooks**
> (Valacich & George ch3 as the lead text), not from a real past paper. Treat the framings as strong
> model answers, and replace them with real-paper phrasing if a TU/BIM IT 242 paper surfaces.

> 📌 **Numbering note.** The official IT 242 syllabus has **no Unit 3** — the units run 1, 2, 4, 5, 6,
> 7, 8 and total **48 lecture hours.** This file keeps the official numbers, so the unit after this one
> is **Unit 4 — Planning.**

> 🏫 **Running case — FICTIONAL.** *Model College* (Pokhara), its *Student Information System (SIS)*,
> and the software firm *Fewa Tech* are invented for teaching. The college, its people, its numbers,
> and its project are fictional; real Nepali services named alongside it (eSewa, Khalti, NEA, TU, etc.)
> are used only as familiar context.

> 🔢 **One schedule model.** All the numbers in this unit come from **one** 10-activity plan (A–J, in
> **weeks**, week 0 = 1 Shrawan 2083 ≈ mid-July 2026). It is computed in `build_unit2_images.py` and
> re-asserted in `build_unit2_pptx.py`, and was re-checked for this file: **critical path A → B → C →
> E → H → J = 38 weeks; slack D 1 · F 3 · I 3 · G 15 weeks; all others 0.** If you change a duration,
> rebuild both scripts — never hand-edit a number.

---

## Unit 2 — Learning Outcomes
By the end of this unit, students will be able to:
1. **Define** a project and project management, **explain** the triple constraint, and **describe** the project manager's role (S7).
2. **Describe** the four PM phases — initiating, planning, executing, closing down — and the activities in each (S7).
3. **Build** a work breakdown structure and **draw** a Gantt chart and a network diagram for a project (S8).
4. **Estimate** durations with PERT, **run** a CPM forward/backward pass, **find** slack and the critical path, and **analyse** a delay (S9).
5. **Enter, schedule, resource, baseline and track** a project plan in PM software such as ProjectLibre (S10 + Lab 1).

> Unit 1 chose **HOW** to develop (waterfall, spiral, agile). Unit 2 manages the work: **who does
> what, when, for how much.** Unit 4 (Planning) then uses this to build the baseline project plan and
> test feasibility.

### Unit 2 — Roadmap
| This unit (S7–S10) | Where the rest of the course picks it up |
|---|---|
| S7 Project management, the project manager & the 4 PM phases | Unit 1 — Systems development environment (done) |
| S8 Work breakdown structure, Gantt charts & network diagrams | Unit 4 — Planning (project selection, feasibility, baseline plan) |
| S9 Scheduling: PERT estimates, CPM, slack & the critical path | Unit 5 — Analysis (requirements, DFDs, E-R) |
| S10 Using PM software (ProjectLibre / MS Project) — Lab 1 | Unit 6 — Design (database, forms, interfaces) |
| Capstone + cheat sheet + glossary + unit quiz | Unit 7 — Implementation & maintenance · Unit 8 — Object-oriented development (UML) · *(no Unit 3 in the syllabus)* |

### The running case used in every session

[SLIDE] **The project we will manage — Model College SIS (fictional)**

> **Deliver (≈2 min, at the start of S7 or as pre-reading):** "In Unit 1 we decided *how* Model
> College's Student Information System should be developed. In this unit we **manage** that project:
> we break it into work, put it on a calendar, find which tasks cannot slip, and load it into project
> software. Model College and Fewa Tech are fictional, but the budget, the deadline, and the people are
> exactly what a real Pokhara college and software house would face." Walk the table row by row. Stress
> the last row: the plan is in **weeks**, and the **same ten activities A–J** are used from the first
> WBS to the last tracking report — so the numbers never disagree.

**📊 Depth table — The project we will manage — Model College SIS (fictional)**

| Item | Detail |
|---|---|
| Organisation | Model College, Lakeside Road, Pokhara — ~1,800 BIM/BBA/BBS students |
| Product | Student Information System: Admission · Fees · Exam forms · Results · Notices/SMS · Parent portal |
| Who builds it | Fewa Tech, Pokhara: project manager + Scrum team (Scrum Master, 4 developers, 1 tester) |
| Customer side | Principal = sponsor; IT coordinator = Product Owner; clerk, accountant, exam chief = key users |
| Budget | NPR 28 lakh one-time: Fewa Tech contract 20 L + server, data conversion, training, site prep, study |
| Schedule | Start 1 Shrawan 2083 (mid-July 2026) · ~9 months · live before the next admission season |
| Plan unit | WEEKS — week 0 = 1 Shrawan 2083; 10 activities A–J used all through this unit |

*ℹ️ One plan, many views: the same 10 activities become the WBS (S8), Gantt and network (S8), CPM (S9) and the ProjectLibre file (S10).*

> 🎙️ Speaker note: Ask students to copy the "Plan unit" row. Everything in S8–S10 refers to "week N
> from 1 Shrawan 2083".

---
---

# S7 — Project Management & the Project Manager
**Lecture hour 1 of 4 (Unit 2) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Who decides what happens in which week?"**

> **Deliver (≈2 min):** Paint the scene. "It is **1 Shrawan 2083.** The principal of Model College
> approves a **NPR 28-lakh** budget for a Student Information System — **NPR 20 lakh** of it a
> contract with Fewa Tech, a Pokhara software house. Six modules, seven people, and it must be **live
> before the next admission season.** There are dozens of tasks, two organisations, and one deadline.
> **Who decides what happens in which week — and who notices in Mangsir that it is slipping?**"
>
> **Run a quick reaction (≈3 min):** "Who has organised a college event — a sports week, a farewell, a
> tour — that went late or over budget? Why did it?" Take three answers. They will almost always be:
> nobody owned the plan, the work was never broken down, or someone added something at the last
> minute. Write those three causes on the side of the board — they are exactly the three things this
> unit fixes. Land the agenda: **project & triple constraint → the project manager → the 4 PM phases →
> the activities inside each phase.**

> 🎙️ Speaker note: Keep the "why it went wrong" list visible. You will tick it off: "no owner" → the
> project manager (Concept 2); "never broken down" → WBS (S8); "something added at the last minute" →
> triple constraint and change control (Concepts 1 and 4).

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Project & Project Management `[THEORY]` `[~9 min]`

[SLIDE] **Project = temporary + unique + goal. Scope, time, cost: pull one, the others move.**

> **Deliver:** Give the two definitions and write them on the board. **A project is a planned,
> temporary set of related activities with a clear start, end and goal, done to produce a unique
> result. Project management is the controlled process of initiating, planning, executing and closing
> down a project so it delivers its scope on time and within budget.** Then make four moves:
> - **Temporary & unique.** The SIS is built **once**. Running fees every month afterwards is
>   **operations**, not a project. A project has a finish line; an operation repeats forever.
> - **The triple constraint.** **Scope** (what is delivered), **time** (when), and **cost** (how much)
>   are linked — change one and at least one other must move. Draw the triangle.
> - **Quality sits in the middle.** If someone squeezes all three corners at once — more scope, same
>   date, same money — the triangle cannot hold, and quality is what silently gives way (testing gets
>   skipped, bugs reach users).
> - **A project needs** a sponsor, a manager, a team, a budget and an agreed definition of "done".
>
> Close with the sentence students should remember: **"Every change request is a triangle question —
> which corner pays for it?"**

> 🖼️ Visual: `s7_triple_constraint.png` — a triangle titled "The triple constraint — SIS project
> baseline". At the top corner **SCOPE: 6 modules**; bottom-left **TIME: ~9 months (38 wk),
> Shrawan–Chaitra 2083**; bottom-right **COST: NPR 28 lakh (one-time)**. In the middle: **QUALITY (fit
> for the college's use)**. Left annotation: "Add a module (scope ↑) → more time or more money". Right
> annotation: "Go-live 2 months earlier (time ↓) → more people (cost ↑) or fewer modules". Caption:
> "Pull one corner and at least one other must move — or quality is what silently gives way."

- 🇳🇵 **Local example (walk through it):** Model College's SIS is a project: it starts on 1 Shrawan
  2083, must finish by end of Chaitra (**38 weeks**), has a **NPR 28-lakh** budget and a fixed scope of
  **six modules**. Once live, issuing receipts every day is an **operation** run by the accountant. In
  Poush the principal asks for SMS alerts to parents "at no extra cost, same date" — the PM shows that
  **scope ↑ means time or cost ↑.**

> ❌ **Common misconception:** *"A project is any piece of work."*
> ✅ **Correction — say it out loud:** "Routine, repeating work — fee collection, backups, payroll — is
> **operations.** A project is **temporary** and creates something **unique.** Treating a project like
> routine work means nobody plans its end; treating operations like a project wastes effort
> re-planning the same thing every month."

> 🎯 **Exam-ready answer:** "A project is a planned, temporary undertaking of related activities with a
> defined start, end and goal, producing a unique result. Project management is the controlled process
> of initiating, planning, executing and closing down a project so that it delivers the agreed scope on
> time and within budget. Scope, time and cost form the triple constraint: changing one forces a change
> in at least one other, or quality suffers."

> 🎙️ Speaker note: ~9 min. Use the triangle with SIS numbers. Ask students for one project and one
> operation from college life. Key terms: project · operations · project management · triple
> constraint · scope · time · cost · quality · sponsor.

**📊 Depth table — Project or ongoing operation? — and why it matters**

| Work | Project or operation? | Why | If you treat it wrongly… |
|---|---|---|---|
| Building the SIS (Shrawan–Chaitra 2083) | Project | One-off, unique result, end date | No plan → never 'finished' |
| Collecting fees every semester | Operation | Repeats forever, same steps | Run as a project → reinvented each time |
| Migrating 1,800 records from Excel | Project | Happens once, then ends | Done ad hoc → duplicate/missing students |
| Daily backup of the SIS database | Operation | Routine, never 'complete' | Seen as one-off → backups stop |
| Adding a biometric attendance module | Project | New scope, budget, deadline | No scope control → creeps on forever |
| eSewa launching a new 'Pay college fee' feature | Project | Unique feature, launch date | Missed launch, angry merchants |
| NEA reading electricity meters monthly | Operation | Same cycle every month | — |

*ℹ️ Rule of thumb: if it has a finish line and produces something new, it is a project and needs a project manager.*

**📊 Depth table — The triple constraint in action — SIS decisions**

| Change requested | Scope | Time | Cost / quality effect |
|---|---|---|---|
| Principal adds parent portal mid-project | ↑ one module | +4–5 weeks | or +NPR ~3 lakh for extra developer |
| Go-live 2 months earlier (Magh) | Same | −8 weeks | More people (cost ↑) or drop modules |
| Budget cut to NPR 22 lakh | Fewer modules | Same | Notices/Portal pushed to phase 2 |
| Keep scope, time AND cost; skip testing | Same | Same | Quality ↓ — fee bugs after go-live |
| One developer leaves in Poush | Same | +3 weeks | Or hire replacement (cost ↑) |
| eSewa/Khalti integration dropped | ↓ cash only | −2 weeks | Cheaper, but parents still queue |

*ℹ️ Every change request is a triangle question: which corner pays for it? The project manager makes that visible to the sponsor.*

#### Concept 2 — The Project Manager `[THEORY]` `[~8 min]`

[SLIDE] **The PM is the project's air-traffic controller: doesn't fly the planes, keeps them from crashing.**

> **Deliver:** Define the role. **The project manager is the person responsible for initiating,
> planning, executing and closing down a project. He or she plans the work, gets the resources, keeps
> the team moving, talks to the customer, and is accountable for delivering the scope on time and
> within budget.** Use the air-traffic-controller analogy: the controller does not fly any plane, but
> without one, planes collide. Then group Valacich & George's skills into four lines:
> - **Leadership & team management** — assign work, motivate, settle conflicts between people.
> - **Customer relations** — keep the sponsor and users informed; manage their expectations.
> - **Technical problem solving** — understand the system well enough to judge options and risks.
> - **Risk & change management** — spot what could go wrong; control every change to scope.
>
> Then the key sentence: **a PM is accountable for the outcome, not for writing the code.**

- 🇳🇵 **Local example (walk through it):** In Kartik, Fewa Tech's PM sees that the **eSewa merchant
  approval is 3 weeks late.** She doesn't write code. She **tells the principal early**, **moves a
  developer to the Exam module** meanwhile, and **logs the risk.** In Poush, when the principal asks for
  SMS alerts, she writes a **change request** showing "+2 weeks or +NPR 1.5 lakh" and lets the sponsor
  choose.

> ❌ **Common misconception:** *"The project manager is just the best programmer"* — or *"agile projects
> don't need a PM."*
> ✅ **Correction:** "PM is a **management and communication** job, not a coding job. In Scrum the team
> self-organises inside each sprint, but someone must still own the **contract-level** schedule,
> budget, risks and reporting to the sponsor."

> 🎯 **Exam-ready answer:** "A project manager is the person responsible for initiating, planning,
> executing and closing down a project, and accountable for delivering its scope on time and within
> budget. The role needs leadership, management of resources, customer relations, technical
> problem-solving, conflict and team management, and risk and change management skills. The PM
> coordinates analysts, developers and users rather than doing all the technical work."

> 🎙️ Speaker note: ~8 min. Stress that a PM is accountable for outcome, not for writing code. Key terms:
> project manager · sponsor · stakeholder · risk management · change management · Scrum Master ·
> Product Owner.

**📊 Depth table — Project manager skills (Valacich & George) — with SIS tasks**

| Skill | What it means | SIS task that needs it |
|---|---|---|
| Leadership | Influence people to work toward the goal | Keep 4 developers focused through Dashain–Tihar |
| Management | Get and use resources well | Book the college server room for migration week |
| Customer relations | Work closely with the client | Monthly demo + status note to the principal |
| Technical problem solving | Design & judge technical options | Choose eSewa merchant API vs bank gateway |
| Conflict management | Resolve disagreements | Accountant vs exam chief on the 'dues' rule |
| Team management | Communicate, reward, coordinate | Daily scrum; recognise the tester's bug finds |
| Risk & change management | Identify, assess and control risks & change | Change request: SMS alerts added in Poush |

*ℹ️ Read the right-hand column: only one row ("Choose eSewa merchant API vs bank gateway") is technical. The other six are about people, resources and change — which is why the best programmer is not automatically the best PM.*

**📊 Depth table — Who's who — PM vs analyst vs Scrum roles vs sponsor**

| Role | Main question | Accountable for | Model College SIS |
|---|---|---|---|
| Sponsor | Is it worth the money? | Funding, final approval | Principal |
| Project manager | On time, in budget, in scope? | Plan, schedule, budget, risk | Fewa Tech's project manager |
| Systems analyst | What must it do & how? | Requirements & design specs | Analyst at Fewa Tech |
| Product Owner (Scrum) | Which feature is most valuable next? | Ranked product backlog | College IT coordinator |
| Scrum Master | Is the team working smoothly? | Scrum process, removing blockers | Fewa Tech senior developer |
| Developers / tester | How do we build & test this? | Working, tested increments | 4 developers + 1 tester |

*ℹ️ Scrum has no 'project manager' role inside a sprint, but a contract project still needs someone accountable for overall schedule and budget.*

#### Concept 3 — The Four Phases of Project Management `[THEORY]` `[~9 min]`

[SLIDE] **I-P-E-C: Initiate, Plan, Execute, Close — "I Plan Every Closing".**

> **Deliver:** Valacich & George divide project management into **four phases: initiating** (set the
> project up), **planning** (decide what, who, when, how much), **executing** (do the planned work and
> control it) and **closing down** (finish, hand over and learn). **Each phase ends with a
> deliverable** — write them in a column:
> - **Initiating → project charter & initiation plan:** team named, customer link set up, PM workbook opened.
> - **Planning → baseline project plan:** scope, WBS, estimates, schedule, budget, risks.
> - **Executing → the system itself,** plus status reports and controlled changes.
> - **Closing down → signed acceptance,** closed contract, post-project review.
>
> Give the memory hook — **"I Plan Every Closing"** — then point out that **monitoring and control run
> all through executing**; they are not a fifth phase at the end.

> 🖼️ Visual: `s7_pm_phases.png` — four coloured boxes left to right with arrows between them.
> **1 INITIATING** ("Set up the project: team, customer link, initiation plan, PM workbook" — *Weeks
> 0–1, Project charter*) → **2 PLANNING** ("Scope, WBS, estimates, schedule, budget, risks,
> communication plan" — *Weeks 1–3, Baseline project plan*) → **3 EXECUTING** ("Do the work in the
> baseline plan; monitor, manage change, report status" — *Weeks 3–38, Working SIS*) → **4 CLOSING
> DOWN** ("Hand over, close the contract, post-project review, release team" — *Week 38+, Signed
> acceptance*). A band under phases 3–4 reads "MONITOR & CONTROL runs all through executing"; a note
> says "SIS timings shown in weeks from 1 Shrawan 2083".

- 🇳🇵 **Local example (walk through it):** SIS: **initiating** in week 0–1 (PM and IT coordinator
  named, kickoff meeting); **planning** by week 3 (WBS, 38-week schedule, budget, risk list → baseline
  project plan signed by the principal); **executing** weeks 3–38 (requirements, design, sprints,
  testing, training — with weekly status and change control); **closing down** after go-live
  (acceptance sign-off, final payment, lessons-learned review).

> ❌ **Common misconception:** *"The phases happen once, strictly in order, and planning stops when
> executing starts."*
> ✅ **Correction:** "Monitoring and re-planning continue **all through executing**: when the Exam
> module slips, the plan is updated. And closing down is often **skipped** — then the contract stays
> open and nobody records the lessons."

> 🎯 **Exam-ready answer:** "Project management has four phases. Initiating establishes the project:
> team, customer relationship, initiation plan, management procedures and project workbook. Planning
> defines scope, divides work into tasks, estimates resources, builds the schedule, budget, risk and
> communication plans — producing the baseline project plan. Executing carries out that plan while
> monitoring progress, managing change and reporting status. Closing down ends the project:
> acceptance, contract closure and a post-project review."

> 🎙️ Speaker note: ~9 min. Walk the 4 phases with SIS week numbers. Point out monitoring runs all
> through executing. Key terms: initiating · planning · executing · closing down · project charter ·
> baseline project plan · post-project review.

**📊 Depth table — The four phases side by side**

| Phase | Key question | Main deliverable | SIS (weeks from 1 Shrawan) |
|---|---|---|---|
| 1 Initiating | Are we set up to start? | Charter, initiation plan, PM workbook | Wk 0–1: team named, kickoff with principal |
| 2 Planning | What, who, when, how much? | Baseline project plan | Wk 1–3: WBS, 38-wk schedule, NPR 28 L cost plan |
| 3 Executing | Is the work done to plan? | Working system + status reports | Wk 3–38: design, build, test, train, go-live |
| 4 Closing down | Is it finished and accepted? | Acceptance, closed contract, review | Wk 38+: go-live sign-off, lessons learned |

*ℹ️ Activity A in our schedule ('Initiate & plan project', 3 weeks) covers phases 1 and 2; activities B–J are executed in phase 3.*

**📊 Depth table — Which phase is this? — SIS tasks sorted**

| SIS task | Phase | Why |
|---|---|---|
| Principal names Fewa Tech PM and IT coordinator as contacts | Initiating | Setting up team & customer link |
| Breaking the SIS into a WBS of 20 work packages | Planning | Defining scope & tasks |
| Estimating Fees module at 11/14/23 weeks (PERT) | Planning | Estimating durations |
| Weekly status meeting: Exam module 2 weeks behind | Executing | Monitoring progress vs plan |
| Approving the SMS-alert change request | Executing | Managing change |
| Final payment released after acceptance test | Closing down | Closing the contract |
| Meeting: 'what would we do differently next time?' | Closing down | Post-project review |
| Writing the risk list (eSewa delay, staff leave) | Planning | Identifying & assessing risk |

*ℹ️ A quick test for any task: setting things up → initiating; deciding or estimating → planning; doing or controlling the work → executing; ending, paying, learning → closing down.*

#### Concept 4 — Inside the Phases: Key PM Activities `[THEORY]` `[~8 min]`

[SLIDE] **Planning ends in a SIGNED plan; executing compares reality with it every week.**

> **Deliver:** Each phase is a **checklist of concrete activities.** Valacich & George list them:
> initiating sets up the team and workbook; **planning has about ten activities ending in the baseline
> plan**; executing runs and controls the plan; closing down ends the work, the contract and the team.
> Walk four lines:
> - **Planning activities:** scope, WBS, estimates, schedule, communication plan, standards, risks,
>   budget, SOW — then the baseline plan.
> - **Statement of work (SOW):** a short document telling the customer **what** will be delivered,
>   **when**, and **for how much.**
> - **Executing activities:** execute the plan, monitor progress, manage changes, keep the project
>   workbook, report status.
> - **Closing activities:** close down the project, run post-project reviews, close the customer contract.
>
> Ask the class: **"Which of these would you most likely skip — and what would happen?"** Then use the
> second table to show the consequence of each skip.

- 🇳🇵 **Local example (walk through it):** Planning the SIS, the PM produces a **2-page statement of
  work** for the principal: "Six modules, live by end of Chaitra 2083, contract NPR 20 lakh, paid in 4
  instalments tied to milestones." Executing, she keeps a **project workbook** (shared folder) and sends
  a **monthly status note.** Closing, she runs a **review**: "Start eSewa merchant approval in week 1
  next time — it took 7 weeks."

> ❌ **Common misconception:** *"Planning = drawing a Gantt chart."*
> ✅ **Correction:** "The schedule is **one of about ten** planning activities. A plan without scope,
> risks, communication plan, budget and SOW is just a pretty bar chart — and **nobody has agreed to it.**"

> 🎯 **Exam-ready answer:** "Initiating: establish the initiation team, customer relationship,
> initiation plan, management procedures and project workbook. Planning: describe scope and
> feasibility, divide the project into tasks (WBS), estimate resources, develop the schedule,
> communication plan, standards, identify and assess risk, preliminary budget, statement of work, and
> baseline plan. Executing: execute the plan, monitor progress, manage changes, maintain the workbook,
> communicate status. Closing: close the project, post-project review, close the contract."

> 🎙️ Speaker note: ~8 min. Use the two tables; ask which activity students would most likely skip and
> what happens. Key terms: statement of work (SOW) · project workbook · communication plan · risk
> assessment · change control · baseline.

**📊 Depth table — Planning-phase activities — what each produces for the SIS**

| Planning activity | Produces | SIS example |
|---|---|---|
| Describe scope, alternatives, feasibility | Scope statement | 6 modules; buy-vs-build considered |
| Divide the project into tasks | WBS (S8) | 7 deliverables → 20 work packages |
| Estimate resources & durations | Estimates (PERT, S9) | E: 11 / 14 / 23 weeks → 15 |
| Develop the schedule | Gantt + network (S8–S9) | 38 weeks; critical path A-B-C-E-H-J |
| Develop a communication plan | Who hears what, when | Fortnightly demo; monthly note to principal |
| Set standards & procedures | Templates, tools, rules | Git, coding standard, ProjectLibre file |
| Identify & assess risk | Risk list | eSewa approval delay; Dashain staff leave |
| Create a preliminary budget | Cost by WBS (S10) | NPR 28 lakh one-time (contract 20 L) |
| Develop a statement of work | SOW for the customer | 2-page SOW signed by principal |
| Set a baseline project plan | The approved plan | Frozen in ProjectLibre in week 3 |

*ℹ️ Read the middle column top to bottom: it is the contents page of the baseline project plan. S8 builds the WBS row, S9 the estimate and schedule rows, S10 the budget row and the baseline itself.*

**📊 Depth table — Executing & closing activities — and what happens if you skip them**

| Activity (phase) | SIS example | If skipped → |
|---|---|---|
| Monitor progress vs baseline (Exec.) | Weekly check: E is 20% done, plan says 33% | Slip found only in Falgun — too late |
| Manage changes (Exec.) | SMS-alert request costed before 'yes' | Scope creep; go-live drifts to Jestha |
| Maintain the project workbook (Exec.) | All plans, minutes, decisions in one folder | Nobody knows why a decision was made |
| Communicate status (Exec.) | Monthly 1-page note to the principal | Sponsor surprised → trust lost |
| Close down the project (Close) | Hand over code, docs, passwords to college | College can't maintain the system |
| Post-project review (Close) | 'Start eSewa approval in week 1 next time' | Same mistakes on the next project |
| Close customer contract (Close) | Acceptance signed; final payment released | Disputes; Fewa Tech unpaid for months |

*ℹ️ Every "If skipped" cell is a real failure pattern in Nepali IT projects. The common thread: skipped executing activities cause late surprises; skipped closing activities cause disputes and repeated mistakes.*

#### 🛠 ACTIVITY — "Pay for the parent portal" `[ACTIVITY]` `[~5 min]`

[SLIDE] **The principal wants a parent portal — same date, same budget. Offer three options.**

> **Run it:** It is **Poush (week 22).** The principal asks Fewa Tech to add a full **parent portal**
> with marks and fee dues — "same go-live date, same budget". **In pairs (3 min):** use the triple
> constraint and write **THREE options** the PM could offer, each one moving a **different corner.**
> For each option, name the **phase and PM activity** that handles it (hint: executing → manage
> changes). **Share** one option per pair (2 min).

> ✅ **Expected answer (on the slide face):** (1) **Scope:** keep budget & date, move the portal to
> phase 2 after go-live. (2) **Time:** add it, go-live slips ~5 weeks (into Baisakh). (3) **Cost:** add
> a 5th developer (+~NPR 3 lakh) to keep the date. Saying "yes to all" silently cuts quality/testing.
> Handled by **change management in executing.**

> 🎙️ Speaker note: If a pair says "just work harder", ask which corner that hides in — it is cost
> (overtime) or quality (fatigue, bugs). Every honest option moves a corner.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** Which is a PROJECT rather than an operation?
a) daily fee collection  b) ✅ **migrating student records to the new SIS**  c) weekly backups  d) monthly payroll
*(Why: migration happens once, ends, and produces a unique result.)*

**MCQ 2.** The deliverable of the planning phase is the:
a) charter  b) ✅ **baseline project plan**  c) post-project review  d) working system
*(Why: the charter comes from initiating, the working system from executing, the review from closing.)*

**MCQ 3.** The principal adds a module but keeps the date and budget. By the triple constraint, what is at risk?
a) nothing  b) ✅ **quality (or the plan fails)**  c) only scope  d) the sponsor
*(Why: scope went up while time and cost stayed fixed — the triangle can only "hold" by squeezing quality.)*

**MCQ 4.** "Close the customer contract" belongs to:
a) initiating  b) planning  c) executing  d) ✅ **closing down**

**Discussion prompt:** *In a Scrum project, who plays which parts of the "project manager" role?*

> 🎙️ Speaker note: Steer toward: the **Product Owner** takes the scope/priority part, the **Scrum
> Master** the team-process and blocker-removal part, the **team** self-organises daily work — but on
> a contract like the SIS, Fewa Tech's PM still owns the overall schedule, budget, risks and reporting
> to the principal.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** every Nepali software house, bank IT team and NGO runs projects with fixed
budgets and donor or board deadlines. Being able to say **"that change costs 3 weeks or NPR 3 lakh —
pick one"** is what makes a PM trusted. In your first job, the person who can turn "can you just add…"
into a costed triangle decision is the person who gets the next project to lead.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **A project is temporary, unique and goal-bound;** scope, time and cost form a triple constraint around quality.
2. **The project manager is accountable for delivery:** leadership, customer relations, technical judgement, risk & change control.
3. **Four phases:** initiating → planning (baseline plan) → executing (monitor & control) → closing down (acceptance, review).

**Next session (S8):** break the SIS into a work breakdown structure, then draw it as a Gantt chart and a network diagram.

---
---

# S8 — WBS, Gantt Charts & Network Diagrams
**Lecture hour 2 of 4 (Unit 2) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Build the SIS" vs "Import 1,800 student records from the Excel sheets"**

> **Deliver (≈2 min):** Write two sentences on the board, one above the other. **"Build the SIS."**
> and **"Import 1,800 student records from the Excel sheets."** Then say: "The first one is impossible
> to schedule — nobody can say when it is 40% done. The second one can be **estimated, assigned to one
> person, and ticked off.** How do you get from the first sentence to the second — and then **draw** the
> result so everyone sees who does what, when?"
>
> **Run a quick reaction (≈3 min):** Ask students to call out what "Build the SIS" actually contains.
> Write their answers in a loose cloud — "database", "fee screen", "testing", "train the clerks",
> "eSewa"… Point out that the cloud has no order, no owners and no dates. Today turns the cloud into a
> **tree** (WBS), then a **list with dependencies**, then two pictures: a **Gantt chart** and a
> **network diagram.** Agenda: **WBS → activities & dependencies → Gantt → network diagram → compare.**

> 🎙️ Speaker note: Keep the student "cloud" on the board — in Solved Problem 1 you will sort it into the
> seven level-1 deliverables, and someone will notice that nobody mentioned data migration.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Work Breakdown Structure (WBS) `[THEORY]` `[~8 min]`

[SLIDE] **WBS: eat the elephant one bite at a time — and number every bite.**

> **Deliver:** Define it. **A work breakdown structure is a hierarchical decomposition of the total
> project work into smaller, manageable pieces. The top is the whole project; each level splits a piece
> further, until the lowest level — the work package — is small enough to estimate, assign to one
> owner and track.** Then four rules:
> - **Level 1 = major deliverables** (requirements, design, development, testing…); **level 2+ = work
>   packages.**
> - **The 100% rule:** the children add up to **exactly** the parent's work — nothing missing, nothing
>   extra.
> - **Work packages are nouns/deliverables** ("Fee module"), sized for **1–10 weeks**, with **one owner.**
> - **Each package gets a code** (4.1, 4.2…) and a **WBS-dictionary** entry: deliverable, owner, estimate.
>
> The analogy: you cannot eat an elephant in one bite — but you can if you cut it up, and **numbering
> every bite** is what lets you check you have eaten all of it.

> 🖼️ Visual: `s8_wbs.png` — "Work breakdown structure (WBS) — Model College SIS". The root box is
> **0 SIS PROJECT (38 weeks · NPR 28 lakh).** Under it, seven level-1 deliverables, each with its work
> packages listed below it:
> **1 Project management** → 1.1 Charter & baseline plan · 1.2 Status reporting · 1.3 Closing & review.
> **2 Requirements** → 2.1 Interview clerk, accountant · 2.2 Study registers & Excel · 2.3 Requirements sign-off.
> **3 Design** → 3.1 Database design · 3.2 UI & screen prototype · 3.3 Design review.
> **4 Development** → 4.1 Admission, Fees & Notices · 4.2 Exam, Results & Portal · 4.3 eSewa/Khalti integration.
> **5 Data migration** → 5.1 Clean Excel data · 5.2 Import to MySQL · 5.3 Verify counts.
> **6 Testing** → 6.1 Integration test · 6.2 User acceptance test.
> **7 Training & go-live** → 7.1 Train clerks & teachers · 7.2 Install on server · 7.3 Go-live & support.
> That is 7 deliverables and **20 work packages.** Caption: "Level 1 = major deliverables · Level 2 =
> WORK PACKAGES (small enough to estimate, assign to one owner, and track)." Read top-down: the codes
> become task IDs in the software (S10).

- 🇳🇵 **Local example (walk through it):** The SIS WBS: **0 SIS project → 1 Project management, 2
  Requirements, 3 Design, 4 Development, 5 Data migration, 6 Testing, 7 Training & go-live → 20 work
  packages** such as **4.3 "eSewa/Khalti integration".** Each package has one owner and an estimate, so
  the PM can ask **"is 4.3 done?"** instead of "how is the software going?".

> ❌ **Common misconception:** *"A WBS is a schedule."*
> ✅ **Correction:** "A WBS shows **WHAT** work exists (a hierarchy), not **WHEN** or in what order.
> Order and dates come next, from dependencies — drawn as a Gantt chart or network diagram. Another
> trap: listing activities as **verbs** ('coding') instead of **deliverables** ('Fee module')."

> 🎯 **Exam-ready answer:** "A work breakdown structure (WBS) is a hierarchical decomposition of the
> total work of a project into smaller deliverables and, at the lowest level, work packages that can be
> estimated, assigned to one owner and tracked. It follows the 100% rule — the lower levels contain all
> and only the work of the level above. The WBS is the basis for estimating, scheduling, budgeting and
> assigning responsibility."

> 🎙️ Speaker note: ~8 min. Then show the full SIS WBS picture. Key terms: WBS · work package · 100%
> rule · WBS dictionary · deliverable · decomposition.

**📊 Depth table — WBS dictionary — a few SIS work packages**

| Code | Work package | Deliverable | Owner | Estimate |
|---|---|---|---|---|
| 2.1 | Interview clerk, accountant, exam chief | Interview notes | Analyst | 2 wk |
| 3.1 | Database design | E-R model + table specs | Senior dev | 3 wk |
| 4.1 | Admission, Fees & Notices modules | Working, tested modules | Dev team | 15 wk |
| 4.3 | eSewa / Khalti integration | Payment API live in test | Developer 2 | 3 wk |
| 5.2 | Import records to MySQL | 1,800 students loaded | Developer 4 | 2 wk |
| 6.2 | User acceptance test | Signed UAT report | Tester + clerks | 2 wk |
| 7.1 | Train clerks & teachers | Trained users, guide | Analyst | 3 wk |

*ℹ️ The dictionary turns a box on the WBS into a commitment: what will exist, who owns it, how long it should take.*

**📊 Depth table — Bad vs good work packages — and the benefit of fixing them**

| Bad package | Problem | Better package(s) | Benefit |
|---|---|---|---|
| 'Do the software' | Too big to estimate or track | 4.1 Fees module · 4.2 Results module… | Progress becomes measurable |
| 'Work on database' | A verb, no deliverable | 3.1 Database design (E-R + specs) | Clear 'done' test |
| 'Fix bugs' | Never ends | 6.1 Integration test (report signed) | Has an end date |
| 'Fees + Results + Training' | Mixes owners & skills | Split into 3 packages | One owner each |
| 'Rename a button' | Too small to plan | Fold into 3.2 UI prototype | Plan not cluttered |
| (Data migration missing) | Breaks the 100% rule | Add 5 Data migration | No surprise work in Chaitra |
| 'Testing' counted twice | Work double-counted | One owner per package | Budget not inflated |

*ℹ️ Each "bad" row breaks one of the four WBS rules: too big, a verb, never ends, mixed owners, too small, missing (100% rule), or double-counted. The "Benefit" column is what the PM gains by fixing it.*

#### ✏️ SOLVED PROBLEM 1 — Build a WBS for the SIS `[EXAMPLE]` `[~4 min]`

[SLIDE] **Build a WBS for the SIS**

**Problem.** Model College's SIS must deliver six modules with data migrated and staff trained, in
about 9 months. Build a 2-level WBS and check it.

**Steps.**
1. Write the root: **"0 SIS project".** Everything the contract pays for must sit under it.
2. **Level 1** — list the major deliverables in life-cycle order: 1 PM, 2 Requirements, 3 Design, 4 Development, 5 Data migration, 6 Testing, 7 Training & go-live.
3. **Level 2** — split each into 2–3 work packages that one owner can finish in 1–10 weeks (e.g. 4 → 4.1 Admission/Fees/Notices, 4.2 Exam/Results/Portal, 4.3 eSewa/Khalti).
4. **Check the 100% rule:** is anything paid for but missing? (Data migration and training are often forgotten — add them.) Is anything counted twice?
5. **Check each package:** a deliverable noun, one owner, estimable. Split "Development" further if one owner cannot hold it.
6. **Number every package** (1.1 … 7.3) and start the WBS dictionary: deliverable, owner, estimate.

**Worked answer.** **7 level-1 deliverables and 20 work packages** (listed in full under the WBS
diagram above). The **10 schedule activities A–J** used from now on group these packages:
**A = 1.1, B = 2.x, C = 3.1/3.3, D = 3.2, E = 4.1+4.3, F = 4.2, G = 5.x, H = 6.x, I = 7.1, J = 7.2/7.3.**

> 🎙️ Speaker note: ~4 min. Sort the student "cloud" from the hook into the seven boxes. When nobody
> has "data migration", that *is* the 100%-rule lesson.

#### Concept 2 — Activities, Durations & Dependencies `[THEORY]` `[~8 min]`

[SLIDE] **Predecessors decide the order; parallel paths decide how short the project can be.**

> **Deliver:** To schedule, **each work package becomes an activity with a duration and a list of
> predecessors** — the activities that must happen before it. **These dependencies decide the order:
> some activities must wait, others can run in parallel.** Define the four dependency types, one line
> each, then make the key point:
> - **Finish-to-start (FS):** B can start only when A finishes — **the normal case.**
> - **Start-to-start (SS):** B can start once A starts (UI prototype alongside early requirements).
> - **Finish-to-finish (FF):** B can finish only when A finishes (documentation with coding).
> - **Activities with no dependency between them can run in parallel** — that is how projects get shorter.
>
> Then put up the SIS activity list. Tell students to **copy it** — it is the data for the rest of the
> unit. Point at E: it has **two** predecessors, C and D, so it must wait for **both.**

- 🇳🇵 **Local example (walk through it):** SIS: **E** (Admission, Fees & Notices dev, 15 wk) needs
  **BOTH C** (database design) **and D** (UI prototype) finished — two predecessors. **F** (Exam &
  Results dev) only needs **C**, so **F, E and G** (data migration) can run **in parallel from week 15.**
  Adding up all durations gives **63 weeks**, yet the project takes only **38** because of that
  parallel work.

> ❌ **Common misconception:** *"Project length = sum of all activity durations."*
> ✅ **Correction:** "Only if everything is in one line. Parallel activities overlap, so the project
> length is the **LONGEST chain of dependent activities** (the critical path, S9) — **38 weeks** here,
> not 63."

> 🎯 **Exam-ready answer:** "An activity is a unit of work with a duration and resources. Dependencies
> (precedence relationships) state which activities must come before others. The four types are
> finish-to-start (the usual), start-to-start, finish-to-finish and start-to-finish. Activities without
> a dependency between them can run in parallel, so the project's duration is set by the longest
> dependent chain, not the sum of all durations."

> 🎙️ Speaker note: ~8 min. The SIS activity table is the data for the rest of the unit — make sure
> students copy it. Key terms: activity · duration · predecessor · successor · dependency · FS / SS /
> FF / SF · parallel activities.

**📊 Depth table — The four dependency types**

| Type | Meaning | SIS example | How common |
|---|---|---|---|
| Finish-to-start (FS) | B starts after A finishes | Testing (H) starts after dev (E, F) ends | Most (default in software) |
| Start-to-start (SS) | B starts after A starts | Data cleaning starts once design starts | Common |
| Finish-to-finish (FF) | B finishes after A finishes | User guide finishes when Fees module does | Occasional |
| Start-to-finish (SF) | B finishes after A starts | Old Excel fee sheet stops when SIS starts | Rare |

*ℹ️ This unit's SIS plan uses only finish-to-start links, as Valacich & George do. PM software lets you pick the type per link.*

**📊 Depth table — The SIS activity list (weeks) — used for the rest of Unit 2**

| ID | Activity | WBS codes | Duration | Predecessors |
|---|---|---|---|---|
| A | Initiate & plan project | 1.1 | 3 wk | — |
| B | Requirements determination | 2.1–2.3 | 7 wk | A |
| C | Database & system design | 3.1, 3.3 | 5 wk | B |
| D | UI design & prototype | 3.2 | 4 wk | B |
| E | Admission, Fees & Notices dev | 4.1, 4.3 | 15 wk | C, D |
| F | Exam, Results & Portal dev | 4.2 | 12 wk | C |
| G | Data migration | 5.1–5.3 | 6 wk | C |
| H | Integration & system testing | 6.1–6.2 | 6 wk | E, F |
| I | User training | 7.1 | 3 wk | E |
| J | Install & go-live | 7.2–7.3 | 2 wk | G, H, I |

*ℹ️ Durations are PERT expected times (computed in S9). Total work = 63 weeks, but parallel activities make the project 38 weeks long.*

#### Concept 3 — Gantt Chart `[THEORY]` `[~7 min]`

[SLIDE] **Gantt = WHEN and HOW LONG, on a calendar.**

> **Deliver:** Define it. **A Gantt chart is a horizontal bar chart of a project schedule: activities
> are listed down the side, time runs across the top, and each activity is a bar whose position shows
> when it happens and whose length shows how long it takes.** Four points:
> - **Easy to read:** anyone can see what should be happening in a given week.
> - **Shows parallel work** (bars overlapping), **milestones** (◆) and **progress** (shaded part of a bar).
> - **Dependencies can be added as arrows, but they get messy** — order is not its strength.
> - **Best for communicating** the timeline to sponsors and users, and for **tracking** progress.
>
> Read a few bars aloud and ask: **"In Kartik, who is working?"**

> 🖼️ Visual: `s8_sis_gantt.png` — "Gantt chart — SIS project (each bar starts as early as its
> predecessors allow)". BS months run along the top (Shrawan, Bhadra, Asoj, Kartik, Mangsir, Poush,
> Magh, Falgun, Chaitra — about 4.35 weeks each), weeks 0–40 along the bottom. Bars (start → end, in
> weeks): **A 0→3 · B 3→10 · C 10→15 · D 10→14 · E 15→30 · F 15→27 · G 15→21 · H 30→36 · I 30→33 ·
> J 36→38**, with a **◆ "Go-live (week 38)"** milestone. Grey elbow arrows show the finish-to-start
> links. Things to point at: C and D overlap (parallel after B); E, F and G all run together in Mangsir;
> E is the longest bar. Caption: "Bar = activity, length = duration, position = when."

- 🇳🇵 **Local example (walk through it):** On the SIS Gantt the principal can see at a glance that
  **development (E, F) fills Mangsir to Magh**, that **training (I) happens in Falgun**, and that
  **go-live is the ◆ at week 38, end of Chaitra 2083.** Fewa Tech prints it on the meeting-room wall
  and **shades each bar** as work is completed.

> ❌ **Common misconception:** *"A Gantt chart shows which activities are critical."*
> ✅ **Correction:** "A **plain** Gantt does not show which bars can slip and which cannot;
> dependencies are hard to follow. You need the **network diagram + CPM (S9)** — or software that
> colours critical bars after computing them."

> 🎯 **Exam-ready answer:** "A Gantt chart is a horizontal bar chart that represents a project
> schedule: tasks are listed vertically, time runs horizontally, and each task is a bar whose position
> and length show its start, finish and duration. It clearly shows timing, overlap of parallel tasks,
> milestones and progress, which makes it good for communicating and tracking schedules, but it shows
> dependencies poorly."

> 🎙️ Speaker note: ~7 min. Read a few bars aloud: "In Kartik who is working?" (C finishing, D done, E,
> F, G starting at week 15.) Key terms: Gantt chart · bar · time scale · milestone · parallel tasks ·
> progress shading.

**📊 Depth table — Reading a Gantt chart — element by element**

| Element | What it shows | In the SIS Gantt |
|---|---|---|
| Row label | One activity (task) | 'E Admission, Fees & Notices dev' |
| Time scale | Calendar (weeks, months) | Weeks 0–40; Shrawan … Chaitra 2083 |
| Bar position | Start and finish dates | E: week 15 → week 30 |
| Bar length | Duration | E = 15 weeks — longest bar |
| Overlapping bars | Work running in parallel | E, F, G all active in Mangsir |
| Arrow (optional) | Dependency | C → E, F, G |
| Diamond ◆ | Milestone (zero-length event) | Go-live, end of week 38 |

*ℹ️ Every row is something students can point to on the SIS Gantt. The last row — the diamond — has zero length: a milestone marks a moment (go-live), not work.*

#### ✏️ SOLVED PROBLEM 2 — Draw the Gantt chart for the SIS `[EXAMPLE]` `[~5 min]`

[SLIDE] **Draw the Gantt chart for the SIS**

**Problem.** Using the SIS activity list (A–J with durations and predecessors), draw the Gantt chart
and state the earliest go-live week.

**Steps.**
1. Draw a time axis in weeks (0–40) and label BS months above it (≈ 4.35 weeks per month, starting Shrawan).
2. List A–J down the left side in the order of the activity table.
3. A has no predecessor → bar from week **0 to 3.** B follows A → **3 to 10.**
4. C and D both follow B → both start at week 10: **C 10–15, D 10–14** (they overlap — parallel).
5. E needs C **AND** D → it waits for the **LATER** one: max(15, 14) = 15 → **E 15–30.** F and G need only C → **15–27** and **15–21.**
6. H needs E and F → max(30, 27) = 30 → **30–36.** I needs E → **30–33.** J needs G, H, I → max(21, 36, 33) = 36 → **36–38.**
7. Put a **◆ milestone at week 38:** go-live.

**Worked answer.** **Earliest go-live = end of week 38 (≈ end of Chaitra 2083).** Key rule: **when an
activity has several predecessors, its bar starts at the LATEST of their finishes.** The bar positions
(listed under the Gantt diagram above) are exactly the ES/EF values the CPM forward pass will produce
in S9.

> 🎙️ Speaker note: ~5 min. Have students draw it on squared paper before you reveal it — the most
> common error is starting E at week 14 (after D) instead of 15.

#### Concept 4 — Network Diagram (Activity-on-Node) `[THEORY]` `[~8 min]`

[SLIDE] **Network = ORDER and PATHS. Gantt = TIME. Same data, two views.**

> **Deliver:** Define it. **A network diagram shows a project as boxes (nodes) for activities and
> arrows for dependencies. In the activity-on-node (AON) style each box is one activity; an arrow from
> A to B means "A must finish before B starts". It shows order and parallel paths clearly.** Four points:
> - **Read left to right:** start → activities → finish; **every path is one chain of dependent work.**
> - **Parallel paths appear as separate branches** (C, D after B; E, F, G after C).
> - **Not drawn to a time scale** — box size or position says nothing about duration.
> - **It is the input for CPM:** the forward/backward pass is done on the network (S9).
>
> Trace two paths with a finger: **A-B-C-E-H-J** and **A-B-C-G-J.** Ask which is longer.

> 🖼️ Visual: `s8_network_aon.png` — "Network diagram (activity-on-node) — SIS project". START → **A**
> (3 wk) → **B** (7 wk). From B two arrows: to **C** (5 wk, middle row) and to **D** (4 wk, top row).
> From C three arrows: to **E** (15 wk), **F** (12 wk) and **G** (6 wk, bottom). D → E. E → **H** (6 wk)
> and E → **I** (3 wk, top). F → H. G, H and I all → **J** (2 wk) → FINISH. So **E has two incoming
> arrows (C, D) and J has three (G, H, I).** The six start-to-finish paths and their lengths are:
> **A-B-C-E-H-J (38) · A-B-D-E-H-J (37) · A-B-C-F-H-J (35) · A-B-C-E-I-J (35) · A-B-D-E-I-J (34) ·
> A-B-C-G-J (23) weeks.** Caption: "Each box = one activity; each arrow = 'must finish before'."

- 🇳🇵 **Local example (walk through it):** The SIS network shows at once that **E has two incoming
  arrows (C and D)** and that **J has three (G, H, I).** Following the arrows from D: **D → E → H/I → J**,
  so a delay in UI design can reach go-live, but a delay in data migration (G) only meaches J —
  through a **short path with lots of spare time.**

> ❌ **Common misconception:** *"The bigger or lower box takes longer / comes later."*
> ✅ **Correction:** "A network diagram is **not to scale:** position shows only **order**, never time.
> Read durations from the box, and dates from the Gantt chart or the CPM numbers."

> 🎯 **Exam-ready answer:** "A network diagram represents a project as nodes and arrows. In
> activity-on-node form each node is an activity and each arrow a dependency (the predecessor must
> finish before the successor starts). It shows sequence, parallel paths and interdependencies clearly
> and is used to compute the critical path, but it is not drawn to a time scale. Gantt charts show
> timing; network diagrams show logic — they are two views of the same schedule."

> 🎙️ Speaker note: ~8 min. Trace two paths with a finger: A-B-C-E-H-J and A-B-C-G-J. Key terms:
> network diagram · activity-on-node (AON) · activity-on-arrow (AOA) · path · precedence · node.

**📊 Depth table — Gantt chart vs network diagram**

| Dimension | Gantt chart | Network diagram (AON) |
|---|---|---|
| Main message | WHEN and how long | ORDER and which activities depend on which |
| Time scale | Yes — bars on a calendar | No — boxes are not to scale |
| Dependencies | Weak (optional arrows get messy) | Strong — every arrow is a dependency |
| Parallel work | Overlapping bars | Separate branches / paths |
| Critical path | Not visible unless coloured by software | Found by CPM on the diagram |
| Best audience | Sponsor, users, wall chart | PM and team planning the logic |
| Tracking progress | Easy — shade the bars | Awkward |
| SIS use | Monthly report to the principal | Finding what can't slip (S9) |

*ℹ️ AON (boxes = activities) is used by VG and all PM software. The older activity-on-arrow (AOA) style puts activities on the arrows.*

**📊 Depth table — Which chart for which job?**

| Situation | Use | Why |
|---|---|---|
| Principal wants to know what happens in Falgun | Gantt | Calendar view, easy to read |
| PM asks 'if D is late, what else moves?' | Network | Shows D's successors (E → H, I → J) |
| Wall chart in Fewa Tech's office | Gantt | Shade bars as work completes |
| Finding the critical path by hand | Network | Forward/backward pass needs the arrows |
| Explaining why F can start before D ends | Network | F depends only on C, not D |
| Weekly status meeting: are we on track? | Tracking Gantt | Baseline vs actual bars (S10) |
| Exam question 'draw the precedence diagram' | Network (AON) | Precedence = dependencies |

*ℹ️ The pattern: questions about "when" go to the Gantt; questions about "what depends on what" go to the network. Tracking uses a special Gantt with baseline and actual bars (S10).*

#### 🛠 ACTIVITY — "Draw the result-day network" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Publishing semester results — draw the network and the Gantt**

> **Run it:** Publishing semester results at Model College has **6 activities (days):**
> **P1** collect marks from departments (4) · **P2** verify & moderate (3, after P1) · **P3** print
> mark-sheets (3, after P2) · **P4** upload results to the SIS (1, after P2) · **P5** SMS alert to
> students (1, after P4) · **P6** publish notice & hand out mark-sheets (1, after P3 and P5).
> **In pairs (4 min):** draw the AON network, then a Gantt chart. Which activities run in parallel?
> **Keep your drawing for S9.**

> ✅ **Expected answer (on the slide face):** Network: **P1 → P2 → {P3, P4}; P4 → P5; P3 and P5 → P6.**
> Parallel: **P3 runs alongside P4–P5.** Gantt: **P1 0–4, P2 4–7, P3 7–10, P4 7–8, P5 8–9, P6 10–11
> → results day = day 11.**

> 🎙️ Speaker note: We reuse this network in S9 to find the critical path. Note the unit change — this
> mini plan is in **days**, the SIS in **weeks**; the method is identical.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** The lowest level of a WBS is the:
a) milestone  b) ✅ **work package**  c) critical path  d) baseline
*(Why: a work package is the smallest item that is estimated, owned and tracked.)*

**MCQ 2.** Activity E has predecessors C (finishes wk 15) and D (finishes wk 14). E can start at week:
a) 14  b) ✅ **15**  c) 29  d) 10
*(Why: an activity waits for ALL predecessors — the latest finish.)*

**MCQ 3.** Which chart is drawn to a time scale?
a) network diagram  b) ✅ **Gantt chart**  c) WBS  d) all three
*(Why: only the Gantt places bars on a calendar; the network shows order and the WBS shows hierarchy.)*

**MCQ 4.** "B can start only when A is finished" is which dependency?
a) ✅ **finish-to-start**  b) start-to-start  c) finish-to-finish  d) start-to-finish

**Discussion prompt:** *Why do the 10 SIS activities add up to 63 weeks but the project takes 38?*

> 🎙️ Speaker note: Answer — parallel activities overlap (C ‖ D; E ‖ F ‖ G; H ‖ I), so the project is
> as long as its **longest dependent chain**, A-B-C-E-H-J = 38 weeks. That chain is S9's critical path.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** every tender response, donor proposal and software contract in Nepal asks
for a **work plan — usually a WBS and a Gantt chart.** Drawing them correctly is a directly employable
skill. A proposal with a clean WBS (nothing missing, one owner per package) and a Gantt that respects
its dependencies tells the evaluator that the bidder has actually thought the work through.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **A WBS breaks the project into deliverables and work packages** (100% rule, one owner, estimable).
2. **Activities + durations + predecessors make a schedule;** an activity starts after the **LATEST** of its predecessors.
3. **Gantt chart = when & how long** (good for communicating & tracking); **network diagram = order & paths** (basis for CPM).

**Next session (S9):** put numbers on the network — PERT estimates, the CPM forward & backward pass, slack and the critical path.

---
---

# S9 — Scheduling: PERT, CPM, Slack & the Critical Path
**Lecture hour 3 of 4 (Unit 2) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"About 14 weeks" — or two months late?**

> **Deliver (≈2 min):** "Fewa Tech says the Admission & Fees module takes **'about 14 weeks'.** The
> accountant warns that **eSewa merchant approval alone took a cooperative two months.** Which number
> goes into the plan? And of the ten SIS activities, **which ones can slip by a week without anyone
> noticing — and which ones move the go-live date the moment they slip?**"
>
> **Run a quick reaction (≈3 min):** Show of hands: "Who would put 14 in the plan? Who would put
> something bigger? How much bigger?" You will get a spread of answers — that spread *is* uncertainty,
> and PERT is a disciplined way to price it. Then ask: "If data migration slips a week, does go-live
> slip?" Most will say yes. By the end of the hour they will know it can slip **15 weeks** for free.
> Agenda: **PERT estimates → forward pass → backward pass → slack & critical path → what if it slips?**

> 🎙️ Speaker note: S9 is the arithmetic-heavy session. Keep the S8 activity list and network on the
> board all hour; every number today is computed from them.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Estimating Durations: the PERT Three-Point Estimate `[THEORY]` `[~8 min]`

[SLIDE] **te = (o + 4m + p) / 6 — "one, four, one, over six".**

> **Deliver:** Define it. **PERT (Program Evaluation and Review Technique) estimates each activity's
> duration from three guesses — optimistic (o), most likely (m) and pessimistic (p) — and
> combines them into an expected time: te = (o + 4m + p) / 6.** Then four points:
> - **o = everything goes right; p = bad luck (but no disaster); m = the most likely case.**
> - **The most-likely estimate gets weight 4; the extremes 1 each → total weight 6.**
> - **A long pessimistic tail pulls te above m** — PERT builds in realistic caution.
> - **Spread (range) = p − o; standard deviation σ = (p − o) / 6; variance σ² = ((p − o) / 6)²:** the wider the range, the less certain the estimate.
>
> Do E on the board: **(11 + 4×14 + 23) / 6 = (11 + 56 + 23) / 6 = 90 / 6 = 15 weeks.** So the hook's
> answer is: the plan says **15**, not 14 — the eSewa risk is priced in.

- 🇳🇵 **Local example (walk through it):** Requirements (**B**): Fewa Tech's analyst says **o = 5,
  m = 6, p = 13 weeks** — p is high because the exam chief is busy during board exams.
  **te = (5 + 24 + 13)/6 = 42/6 = 7 weeks.** The plan uses **7, not the hopeful 6:** the long tail of
  risk is priced in. All ten SIS durations (**3, 7, 5, 4, 15, 12, 6, 6, 3, 2**) were made this way.

> ❌ **Common misconception:** *"te is just the average of o, m and p."*
> ✅ **Correction:** "The simple average of 5, 6, 13 is **8**; PERT gives **7** because the most-likely
> value is weighted **4×.** Another trap: using **only m** — that ignores risk and produces plans that
> are always late."

> 🎯 **Exam-ready answer:** "PERT estimates an activity's duration from three values: optimistic (o),
> most likely (m), and pessimistic (p). The expected time is te = (o + 4m + p)/6, a
> weighted average that gives the most-likely estimate four times the weight of each extreme. The
> standard deviation (p − o)/6 measures uncertainty. Using te instead of a single guess builds
> realistic caution into the schedule."

> 🎙️ Speaker note: ~8 min. Do E on the board: (11 + 56 + 23)/6 = 15. Key terms: PERT · optimistic ·
> most likely (m) · pessimistic · expected time te · standard deviation σ.

**📊 Depth table — Optimistic vs most likely vs pessimistic — activity E (Fees module)**

| Estimate | Meaning | E: Admission, Fees & Notices | Weight |
|---|---|---|---|
| Optimistic (o) | Shortest time if all goes well | 11 wk — eSewa approval quick, no rework | 1 |
| Most likely (m) | Most likely time | 14 wk — normal approvals, some rework | 4 |
| Pessimistic (p) | Longest reasonable time (no disaster) | 23 wk — approval 2 months late, staff leave | 1 |
| Expected (te) | Weighted average | (11 + 4×14 + 23) / 6 = 90 / 6 = 15 wk | — |
| Spread (range) | Best-to-worst gap | 23 − 11 = 12 wk | — |
| Std. deviation (σ) | Uncertainty of the estimate | (23 − 11) / 6 = 2 wk | — |
| Variance (σ²) | σ squared — variances add along a path | ((23 − 11) / 6)² = 2² = 4 | — |

*ℹ️ Ask the people who will do the work for o, m and p — and ask about past projects (the cooperative's eSewa story is evidence for p).*

#### ✏️ SOLVED PROBLEM 1 — PERT expected times for all ten SIS activities `[EXAMPLE]` `[~6 min]`

[SLIDE] **PERT expected times for all ten SIS activities**

**Problem.** Fewa Tech gives o / m / p (weeks) for each activity: **A 2/3/4 · B 5/6/13 · C 4/5/6 ·
D 2/4/6 · E 11/14/23 · F 9/12/15 · G 3/5/13 · H 4/5/12 · I 2/3/4 · J 1/2/3.** Compute te for each.

**Steps.**
1. Write the formula: **te = (o + 4m + p) / 6.**
2. A = (2 + 12 + 4)/6 = 18/6 = **3** · B = (5 + 24 + 13)/6 = 42/6 = **7** · C = (4 + 20 + 6)/6 = 30/6 = **5.**
3. D = (2 + 16 + 6)/6 = 24/6 = **4** · E = (11 + 56 + 23)/6 = 90/6 = **15** · F = (9 + 48 + 15)/6 = 72/6 = **12.**
4. G = (3 + 20 + 13)/6 = 36/6 = **6** · H = (4 + 20 + 12)/6 = 36/6 = **6** · I = (2 + 12 + 4)/6 = **3** · J = (1 + 8 + 3)/6 = **2.**
5. Notice **B, G, H: te > m**, because their pessimistic tails are long (exam season, messy Excel data, integration bugs).
6. *(Going further)* σ on the critical path A, B, C, E, H, J: variances 0.11 + 1.78 + 0.11 + 4 + 1.78 + 0.11 = **7.89 → σ ≈ 2.8 wk.**

**Worked answer.** te (weeks): **A 3 · B 7 · C 5 · D 4 · E 15 · F 12 · G 6 · H 6 · I 3 · J 2.** These are
the durations in the SIS activity list. **Going further:** with σ ≈ 2.8 weeks, finishing within 40
weeks (z = 2/2.8 ≈ 0.71) is about **76% likely** — so promising 38 weeks exactly is only a **50%
promise.**

> 🎙️ Speaker note: ~6 min. The σ step is optional (beyond VG). If you do it, show where each variance
> comes from: σ² = ((p − o)/6)², e.g. E: ((23 − 11)/6)² = 2² = 4. Variances add along a path; σ is the
> square root of the sum.

**📊 Depth table — PERT table — the SIS (weeks)**

| ID · Activity | o / m / p | te = (o+4m+p)/6 | σ = (p−o)/6 |
|---|---|---|---|
| A · Initiate & plan project | 2 / 3 / 4 | 18 / 6 = 3 | 0.33 |
| B · Requirements determination | 5 / 6 / 13 | 42 / 6 = 7 | 1.33 |
| C · Database & system design | 4 / 5 / 6 | 30 / 6 = 5 | 0.33 |
| D · UI design & prototype | 2 / 4 / 6 | 24 / 6 = 4 | 0.67 |
| E · Admission, Fees & Notices dev | 11 / 14 / 23 | 90 / 6 = 15 | 2.00 |
| F · Exam, Results & Portal dev | 9 / 12 / 15 | 72 / 6 = 12 | 1.00 |
| G · Data migration | 3 / 5 / 13 | 36 / 6 = 6 | 1.67 |
| H · Integration & system testing | 4 / 5 / 12 | 36 / 6 = 6 | 1.33 |
| I · User training | 2 / 3 / 4 | 18 / 6 = 3 | 0.33 |
| J · Install & go-live | 1 / 2 / 3 | 12 / 6 = 2 | 0.33 |

*ℹ️ Read the σ column: E (2.00), G (1.67), B and H (1.33 each) are the uncertain activities — exactly the ones with long pessimistic tails. Three of them (B, E, H) are on the critical path, which is why the whole project's σ is ≈ 2.8 weeks.*

#### Concept 2 — CPM: the Forward Pass and the Backward Pass `[THEORY]` `[~9 min]`

[SLIDE] **Forward = earliest, take the MAX. Backward = latest, take the MIN.**

> **Deliver:** Define it. **The Critical Path Method (CPM) computes, for every activity, the earliest
> and latest times it can start and finish without delaying the project. A forward pass (left to right)
> gives the earliest times; a backward pass (right to left) gives the latest times.** Then the four
> rules — write them in a box on the board and leave them there:
> - **Forward:** ES = **largest** EF of all predecessors (0 at the start); **EF = ES + duration.**
> - **Project duration = the largest EF** of all activities.
> - **Backward:** LF = **smallest** LS of all successors (= project duration at the end); **LS = LF − duration.**
> - **Merge rule:** going forward take the **MAX**; going backward take the **MIN.**
>
> Why max forward? An activity can't start until **all** its predecessors are done — the slowest one
> decides. Why min backward? An activity must finish in time for its **most urgent** successor.

> 🖼️ Visual: `s9_node_legend.png` — "Reading an activity-on-node box (the CPM 'node')". Left: a
> **TEMPLATE** box with a top row **ES | Dur | EF**, the activity ID & name in the middle, and a bottom
> row **LS | Slack | LF** ("top row ← FORWARD pass; bottom row ← BACKWARD pass"). Centre: the rules
> ES = earliest start · EF = ES + Dur · LF = latest finish · LS = LF − Dur · Slack = LS − ES ·
> **Slack 0 → CRITICAL.** Right: an **EXAMPLE — activity F (SIS)** box: top row **15 | 12 | 27**,
> bottom row **18 | 3 | 30**, with the note "F can start in week 15 at the earliest, but may wait until
> week 18 → slack 3".

- 🇳🇵 **Local example (walk through it):** **Forward** on the SIS: A 0–3, B 3–10, C 10–15, D 10–14,
  **E starts at max(15, 14) = 15** → 30, F 15–27, G 15–21, **H max(30, 27) = 30** → 36, I 30–33,
  **J max(21, 36, 33) = 36** → 38. **Backward from 38:** J LS 36; H LF 36 → LS 30; I LF 36 → LS 33;
  **E LF = min(30, 33) = 30** → LS 15 … **C LF = min(E 15, F 18, G 30) = 15.**

> ❌ **Common misconception:** *"Going backward, take the LARGEST successor value too."*
> ✅ **Correction:** "No — backward you take the **SMALLEST** LS of the successors, because the
> activity must finish in time for the **most urgent** one. Using max for C would give LF 30 and **hide
> that C is critical.**"

> 🎯 **Exam-ready answer:** "CPM computes earliest and latest times for each activity. In the forward
> pass, ES of an activity is the maximum EF of its predecessors (0 for the first) and EF = ES +
> duration; the largest EF is the project duration. In the backward pass, LF is the minimum LS of its
> successors (the project duration for the last) and LS = LF − duration. The difference LS − ES is the
> activity's slack."

> 🎙️ Speaker note: ~9 min. Use the node box: top row forward, bottom row backward. Key terms: CPM ·
> forward pass · backward pass · ES · EF · LS · LF · merge (max / min) rule.

**📊 Depth table — ES, EF, LS, LF — four numbers, one box**

| Term | Meaning | Rule | SIS example (activity E) |
|---|---|---|---|
| ES — earliest start | Soonest it can begin | Max EF of predecessors | max(C 15, D 14) = 15 |
| EF — earliest finish | Soonest it can end | ES + duration | 15 + 15 = 30 |
| LF — latest finish | Latest end without delaying project | Min LS of successors | min(H 30, I 33) = 30 |
| LS — latest start | Latest begin without delaying project | LF − duration | 30 − 15 = 15 |
| Slack | Spare time | LS − ES (= LF − EF) | 15 − 15 = 0 → critical |

*ℹ️ Forward pass fills ES/EF (top row of the node). Backward pass fills LS/LF (bottom row). Slack sits in the bottom middle.*

#### Concept 3 — Slack & the Critical Path `[THEORY]` `[~8 min]`

[SLIDE] **Critical = zero slack = longest path. Not "most important" — just no spare time.**

> **Deliver:** Define both. **Slack (float) is how long an activity can be delayed without delaying
> the whole project: slack = LS − ES. Activities with zero slack form the critical path — the longest
> path through the network, whose length is the project duration.** Four consequences:
> - **Any delay on a critical activity delays go-live by the same amount.**
> - **A non-critical activity can slip up to its slack** with no effect on the finish date.
> - **Free slack:** the delay possible without delaying even the **NEXT** activity's earliest start.
> - **The critical path can change:** if a slack activity slips past its slack, it becomes critical.
>
> Ask: **"Which SIS activities can slip a week safely?"** (D, F, G, I.)

- 🇳🇵 **Local example (walk through it):** SIS critical path: **A → B → C → E → H → J = 3 + 7 + 5 + 15
  + 6 + 2 = 38 weeks** — the longest of the six paths. **G** (data migration) has **15 weeks of slack**,
  so it can be scheduled whenever the server room is free. **D** has only **1 week** — it is
  **"near-critical"**, and the PM watches it almost as closely as E.

> ❌ **Common misconception:** *"The critical path is the most important or most difficult work."*
> ✅ **Correction:** "Critical means only **'zero slack'** — no spare time. Data migration may be hard
> and vital, yet it is **not critical here.** Also: the critical path is **not fixed** — delays can
> create a new one."

> 🎯 **Exam-ready answer:** "Slack (float) is the amount of time an activity can be delayed without
> delaying the project: slack = LS − ES = LF − EF. The critical path is the sequence of activities with
> zero slack; it is the longest path through the network and its length equals the minimum project
> duration. Any delay in a critical activity delays the whole project, so the project manager monitors
> critical activities most closely."

> 🎙️ Speaker note: ~8 min. Ask: which SIS activities can slip a week safely? Key terms: slack / float ·
> total slack · free slack · critical path · critical activity · near-critical.

**📊 Depth table — Zero slack vs total slack vs free slack**

| Type | Definition | Formula | Example |
|---|---|---|---|
| Zero slack (critical) | No spare time at all | LS − ES = 0 | SIS: A, B, C, E, H, J |
| Total slack | Delay possible without delaying the PROJECT | LS − ES | SIS: G = 30 − 15 = 15 weeks |
| Free slack | Delay possible without delaying the NEXT activity | min ES(successors) − EF | Result day: P4 total 1, free 0 |
| Negative slack | Plan already misses the deadline | LS − ES < 0 | SIS promised in 36 wk → −2 on critical path |

*ℹ️ Valacich & George use 'slack' = total slack. Free slack is beyond VG but appears in PM software (ProjectLibre shows both).*

**📊 Depth table — Critical vs non-critical SIS activities — what a 1-week delay does**

| Activity | Slack | 1-week delay → go-live | What the PM does |
|---|---|---|---|
| B Requirements | 0 (critical) | Week 39 | Protect: book the exam chief's time early |
| C Database & system design | 0 (critical) | Week 39 | Senior dev full-time on C |
| E Admission, Fees & Notices | 0 (critical) | Week 39 | Start eSewa approval in week 1 |
| D UI design & prototype | 1 | Week 38 (uses all slack) | Watch closely — no spare left |
| F Exam, Results & Portal | 3 | Week 38 | Can lend a developer to E for 2 wk |
| I User training | 3 | Week 38 | Can move training around Holi |
| G Data migration | 15 | Week 38 | Do it in a quiet period; low priority |

*ℹ️ The "What the PM does" column follows from the slack column: protect zero-slack activities, watch near-critical ones (D), and use the slack of the others (F, I, G) as a reserve of people and time.*

#### ✏️ SOLVED PROBLEM 2 — Full CPM for the SIS: the forward pass `[EXAMPLE]` `[~5 min]`

[SLIDE] **Full CPM for the SIS — forward pass**

**Problem.** Using the SIS activity list (durations **A3 B7 C5 D4 E15 F12 G6 H6 I3 J2**; predecessors as
listed), compute ES and EF for every activity and the project duration.

**Steps.**
1. A: no predecessor → **ES 0, EF 0 + 3 = 3.**
2. B (after A): **ES 3, EF 10.**   C (after B): **ES 10, EF 15.**   D (after B): **ES 10, EF 14.**
3. E (after C, D): ES = max(15, 14) = **15**, EF = **30.**
4. F (after C): **ES 15, EF 27.**   G (after C): **ES 15, EF 21.**
5. H (after E, F): ES = max(30, 27) = **30**, EF **36.**   I (after E): **ES 30, EF 33.**
6. J (after G, H, I): ES = max(21, 36, 33) = **36**, EF **38.**
7. Project duration = largest EF = **38 weeks.**

**🧮 Worked table — forward pass, SIS (weeks)**

| Activity | Predecessors | Duration | ES = max EF of predecessors | EF = ES + duration |
|---|---|---|---|---|
| A · Initiate & plan project | — | 3 | 0 (start) | 0 + 3 = 3 |
| B · Requirements determination | A | 7 | EF(A) = 3 | 3 + 7 = 10 |
| C · Database & system design | B | 5 | EF(B) = 10 | 10 + 5 = 15 |
| D · UI design & prototype | B | 4 | EF(B) = 10 | 10 + 4 = 14 |
| E · Admission, Fees & Notices dev | C, D | 15 | max(C 15, D 14) = 15 | 15 + 15 = 30 |
| F · Exam, Results & Portal dev | C | 12 | EF(C) = 15 | 15 + 12 = 27 |
| G · Data migration | C | 6 | EF(C) = 15 | 15 + 6 = 21 |
| H · Integration & system testing | E, F | 6 | max(E 30, F 27) = 30 | 30 + 6 = 36 |
| I · User training | E | 3 | EF(E) = 30 | 30 + 3 = 33 |
| J · Install & go-live | G, H, I | 2 | max(G 21, H 36, I 33) = 36 | 36 + 2 = 38 |

**Worked answer.** ES–EF: **A 0–3 · B 3–10 · C 10–15 · D 10–14 · E 15–30 · F 15–27 · G 15–21 · H 30–36 ·
I 30–33 · J 36–38.** Project duration = **38 weeks** → go-live at the end of week 38 (≈ end of Chaitra
2083). These are exactly the Gantt bar positions from S8.

> 🎙️ Speaker note: ~5 min. Fill the top row of each node on the board network as you go. The three
> "max" rows (E, H, J) are where marks are won or lost.

#### ✏️ SOLVED PROBLEM 3 — Full CPM for the SIS: backward pass, slack, critical path `[EXAMPLE]` `[~6 min]`

[SLIDE] **Full CPM for the SIS — backward pass, slack, critical path**

**Problem.** Continue from the forward pass (duration 38). Compute LF, LS and slack for every activity
and identify the critical path.

**Steps.**
1. Start at the end: **J LF = 38, LS = 38 − 2 = 36.**
2. H (successor J): **LF 36, LS 30.**   I (successor J): **LF 36, LS 33.**   G (successor J): **LF 36, LS 30.**
3. F (successor H): **LF 30, LS 18.**   E (successors H, I): LF = min(30, 33) = **30**, LS **15.**
4. D (successor E): **LF 15, LS 11.**   C (successors E, F, G): LF = min(15, 18, 30) = **15**, LS **10.**
5. B (successors C, D): LF = min(10, 11) = **10**, LS **3.**   A (successor B): **LF 3, LS 0.**
6. Slack = LS − ES: **A 0 · B 0 · C 0 · D 1 · E 0 · F 3 · G 15 · H 0 · I 3 · J 0.**
7. Critical path = zero-slack chain: **A → B → C → E → H → J;** check 3 + 7 + 5 + 15 + 6 + 2 = 38 ✓.

**🧮 Worked table — backward pass, SIS (weeks), worked right to left**

| Activity (right to left) | Successors | LF = min LS of successors | LS = LF − duration | Slack = LS − ES | Free slack | Critical? |
|---|---|---|---|---|---|---|
| J · Install & go-live | — (finish) | 38 (project end) | 38 − 2 = 36 | 36 − 36 = 0 | 0 | ✅ yes |
| I · User training | J | LS(J) = 36 | 36 − 3 = 33 | 33 − 30 = 3 | 3 | no |
| H · Integration & system testing | J | LS(J) = 36 | 36 − 6 = 30 | 30 − 30 = 0 | 0 | ✅ yes |
| G · Data migration | J | LS(J) = 36 | 36 − 6 = 30 | 30 − 15 = 15 | 15 | no |
| F · Exam, Results & Portal dev | H | LS(H) = 30 | 30 − 12 = 18 | 18 − 15 = 3 | 3 | no |
| E · Admission, Fees & Notices dev | H, I | min(H 30, I 33) = 30 | 30 − 15 = 15 | 15 − 15 = 0 | 0 | ✅ yes |
| D · UI design & prototype | E | LS(E) = 15 | 15 − 4 = 11 | 11 − 10 = 1 | 1 | no |
| C · Database & system design | E, F, G | min(E 15, F 18, G 30) = 15 | 15 − 5 = 10 | 10 − 10 = 0 | 0 | ✅ yes |
| B · Requirements determination | C, D | min(C 10, D 11) = 10 | 10 − 7 = 3 | 3 − 3 = 0 | 0 | ✅ yes |
| A · Initiate & plan project | B | LS(B) = 3 | 3 − 3 = 0 | 0 − 0 = 0 | 0 | ✅ yes |

*(Free slack = min ES of successors − EF. In the SIS it equals total slack for every activity, because
each slack activity feeds straight into a critical one. The capstone shows a case where they differ.)*

**Worked answer.** **Critical path A → B → C → E → H → J, duration 38 weeks. Slack: D 1, F 3, I 3,
G 15 weeks; all others 0.** Check: the critical path length equals the forward-pass duration, and every
critical activity has ES = LS.

> 🎙️ Speaker note: ~6 min. The common error is C: students take max(15, 18, 30) = 30 and conclude C has
> 20 weeks of slack. Point at the box rule: backward = MIN.

**📊 Depth table — CPM results table — the SIS (weeks)**

| Activity | ES – EF | LS – LF | Slack | Critical? |
|---|---|---|---|---|
| A · Initiate & plan project | 0 – 3 | 0 – 3 | 0 | ✅ yes |
| B · Requirements determination | 3 – 10 | 3 – 10 | 0 | ✅ yes |
| C · Database & system design | 10 – 15 | 10 – 15 | 0 | ✅ yes |
| D · UI design & prototype | 10 – 14 | 11 – 15 | 1 | no |
| E · Admission, Fees & Notices dev | 15 – 30 | 15 – 30 | 0 | ✅ yes |
| F · Exam, Results & Portal dev | 15 – 27 | 18 – 30 | 3 | no |
| G · Data migration | 15 – 21 | 30 – 36 | 15 | no |
| H · Integration & system testing | 30 – 36 | 30 – 36 | 0 | ✅ yes |
| I · User training | 30 – 33 | 33 – 36 | 3 | no |
| J · Install & go-live | 36 – 38 | 36 – 38 | 0 | ✅ yes |

*ℹ️ This is the one table students should be able to reproduce from memory of the method: two passes, one subtraction, read off the zeros.*

> 🖼️ Visual: `s9_cpm_network.png` — "Solved CPM network — SIS project (critical path in red, 38
> weeks)". The S8 network with every node filled in (top = ES | Dur | EF, bottom = LS | Slack | LF):
> **A 0|3|3 / 0|0|3 · B 3|7|10 / 3|0|10 · C 10|5|15 / 10|0|15 · D 10|4|14 / 11|1|15 · E 15|15|30 /
> 15|0|30 · F 15|12|27 / 18|3|30 · G 15|6|21 / 30|15|36 · H 30|6|36 / 30|0|36 · I 30|3|33 / 33|3|36 ·
> J 36|2|38 / 36|0|38.** Boxes and arrows on A → B → C → E → H → J are red (critical); D, F, G, I are
> blue. Caption: "Critical path A → B → C → E → H → J (slack 0). Slack: D 1 · F 3 · I 3 · G 15."

> 🖼️ Visual: `s9_gantt_critical.png` — "Critical-path Gantt — red bars have zero slack; hatched = how
> far a bar may slide". Same bars as the S8 Gantt; **A, B, C, E, H, J are red.** Blue bars carry a
> hatched extension showing their slack: **D 14→15 (slack 1), F 27→30 (slack 3), I 33→36 (slack 3),
> G 21→36 (slack 15).** Caption: "Delay any RED bar by a week and go-live moves a week. A blue bar can
> slip up to its hatched slack with no effect on the finish date."

#### ✏️ SOLVED PROBLEM 4 — What if D (UI design & prototype) slips 3 weeks? `[EXAMPLE]` `[~6 min]`

[SLIDE] **What if D slips 3 weeks?**

**Problem.** In Asoj the IT coordinator rejects the first screen prototype; **D will now take 7 weeks
instead of 4.** What happens to go-live and the critical path? Compare with G or F slipping 3 weeks.

**Steps.**
1. D's slack is **1 week.** A slip of 3 uses up the 1 week of slack; the other **2 weeks** push D's successor.
2. New forward pass: **D 10–17.** E needs C (15) and D (17) → **ES = 17, EF 32.**
3. H = max(E 32, F 27) = 32 → **38.** I **32–35.** J = max(G 21, H 38, I 35) = 38 → **40.**
4. Go-live moves from week 38 to **week 40 (+2, not +3).**
5. Backward pass: the zero-slack chain is now **A → B → D → E → H → J.** C now has **2 weeks of slack** (and 0 free slack).
6. Compare: **G slips 3** → 15 slack absorbs it → still 38. **F slips 3** → slack 3 used up → still 38, but **F becomes critical.**
7. Rule: **delay to project = slip − slack** (if positive).

**🧮 Worked table — forward pass with D = 7 weeks**

| Activity | Predecessors | Duration | ES = max EF of predecessors | EF = ES + duration |
|---|---|---|---|---|
| A · Initiate & plan project | — | 3 | 0 (start) | 0 + 3 = 3 |
| B · Requirements determination | A | 7 | EF(A) = 3 | 3 + 7 = 10 |
| C · Database & system design | B | 5 | EF(B) = 10 | 10 + 5 = 15 |
| D · UI design & prototype | B | 7 | EF(B) = 10 | 10 + 7 = 17 |
| E · Admission, Fees & Notices dev | C, D | 15 | max(C 15, D 17) = 17 | 17 + 15 = 32 |
| F · Exam, Results & Portal dev | C | 12 | EF(C) = 15 | 15 + 12 = 27 |
| G · Data migration | C | 6 | EF(C) = 15 | 15 + 6 = 21 |
| H · Integration & system testing | E, F | 6 | max(E 32, F 27) = 32 | 32 + 6 = 38 |
| I · User training | E | 3 | EF(E) = 32 | 32 + 3 = 35 |
| J · Install & go-live | G, H, I | 2 | max(G 21, H 38, I 35) = 38 | 38 + 2 = 40 |

**🧮 Worked table — backward pass with D = 7 weeks**

| Activity (right to left) | Successors | LF = min LS of successors | LS = LF − duration | Slack = LS − ES | Free slack | Critical? |
|---|---|---|---|---|---|---|
| J · Install & go-live | — (finish) | 40 (project end) | 40 − 2 = 38 | 38 − 38 = 0 | 0 | ✅ yes |
| I · User training | J | LS(J) = 38 | 38 − 3 = 35 | 35 − 32 = 3 | 3 | no |
| H · Integration & system testing | J | LS(J) = 38 | 38 − 6 = 32 | 32 − 32 = 0 | 0 | ✅ yes |
| G · Data migration | J | LS(J) = 38 | 38 − 6 = 32 | 32 − 15 = 17 | 17 | no |
| F · Exam, Results & Portal dev | H | LS(H) = 32 | 32 − 12 = 20 | 20 − 15 = 5 | 5 | no |
| E · Admission, Fees & Notices dev | H, I | min(H 32, I 35) = 32 | 32 − 15 = 17 | 17 − 17 = 0 | 0 | ✅ yes |
| D · UI design & prototype | E | LS(E) = 17 | 17 − 7 = 10 | 10 − 10 = 0 | 0 | ✅ yes |
| C · Database & system design | E, F, G | min(E 17, F 20, G 32) = 17 | 17 − 5 = 12 | 12 − 10 = 2 | 0 | no |
| B · Requirements determination | C, D | min(C 12, D 10) = 10 | 10 − 7 = 3 | 3 − 3 = 0 | 0 | ✅ yes |
| A · Initiate & plan project | B | LS(B) = 3 | 3 − 3 = 0 | 0 − 0 = 0 | 0 | ✅ yes |

**Worked answer.** **D slipping 3 weeks delays go-live by 2 weeks** (week 40, into Baisakh 2084) and
makes **A-B-D-E-H-J the new critical path.** G or F slipping 3 weeks costs nothing (slack ≥ 3), but F
then has zero slack. **Any critical activity slipping 3 weeks → week 41.**

> 🖼️ Visual: `s9_whatif_gantt.png` — "What if D (UI design & prototype) slips 3 weeks? 4 → 7 weeks".
> Bars after re-running CPM: A 0–3, B 3–10, C 10–15, **D 10–17 (now red)**, E 17–32, **F 15–27** (F
> still needs only C, so it does not move), G 15–21, H 32–38, I 32–35, **J 38–40.** Red (critical): A, B, D,
> E, H, J. Hatched slack: **C 2**, F 5, G 17, I 3. A dashed amber line marks the **promised go-live
> (week 38)**; the ◆ now sits at **week 40.** Caption: "D had only 1 week of slack: it absorbs 1 week,
> the other 2 push E, H and J → go-live week 40. D is now critical; C gains 2 weeks of slack."

> 🎙️ Speaker note: ~6 min. The punchline is "+2, not +3" — slack is a shock absorber. Then run the
> table below: students predict each row before you reveal it.

**📊 Depth table — Each activity slips 3 weeks — effect on go-live**

| Activity slips 3 wk | Its slack | New go-live | Consequence |
|---|---|---|---|
| A · Initiate & plan project | 0 | week 41 | +3: everything after shifts |
| B · Requirements determination | 0 | week 41 | +3: exam-season interviews hurt |
| C · Database & system design | 0 | week 41 | +3: whole dev phase late |
| D · UI design & prototype | 1 | week 40 | +2: D becomes critical (A-B-D-E-H-J) |
| E · Admission, Fees & Notices dev | 0 | week 41 | +3: biggest risk — watch eSewa |
| F · Exam, Results & Portal dev | 3 | week 38 | 0: slack used, F becomes critical |
| G · Data migration | 15 | week 38 | 0: 12 weeks of slack still left |
| H · Integration & system testing | 0 | week 41 | +3: testing squeezed or go-live late |
| I · User training | 3 | week 38 | 0: slack used, I becomes critical |
| J · Install & go-live | 0 | week 41 | +3: go-live into Baisakh 2084 |

*ℹ️ Computed by re-running CPM with the longer duration. Delay to go-live = slip − slack, never less than 0.*

**📊 Depth table — Getting back on schedule — options, SIS example, price**

| Option | How | SIS example | Price / risk |
|---|---|---|---|
| Crashing | Add resources to a CRITICAL activity | 5th developer on E for 4 weeks | Cost ↑ (≈ NPR 1 lakh) |
| Fast-tracking | Overlap activities planned in sequence | Start H testing on finished parts of E | Rework risk ↑ |
| Move people from slack | Borrow from non-critical work | Developer from F (slack 3) helps E | F loses its slack |
| Reduce scope | Push a feature to phase 2 | Parent portal after go-live | Users wait longer |
| Overtime | Same team, longer hours | Saturday work in Poush | Fatigue, more bugs |
| Accept the delay | Re-baseline with sponsor | Go-live in Baisakh, not Chaitra | Clashes with admissions |

*ℹ️ Only spending on CRITICAL activities shortens the project. Crashing G (slack 15) would waste money.*

#### Wrap-up — PERT vs CPM `[THEORY]` `[~1 min]`

[SLIDE] **PERT vs CPM — partners, not rivals**

> **Deliver:** "Students often ask which one to use. The answer is **both.** PERT answers 'how long
> will it **probably** take?' — it gave us the ten durations. CPM answers 'which activities **can't
> slip**?' — it gave us A-B-C-E-H-J and the slack. In practice they are combined and called PERT/CPM."

**📊 Depth table — PERT vs CPM — partners, not rivals**

| Dimension | PERT | CPM |
|---|---|---|
| Origin | US Navy Polaris project, 1958 | DuPont chemical plants, 1957 |
| Durations | Uncertain → three estimates (o, m, p) | Known → one estimate per activity |
| Main output | Expected time te and its uncertainty σ | ES/EF/LS/LF, slack, critical path |
| Best for | New, uncertain work (software, research) | Repeated, well-known work (construction) |
| Question answered | How long will it PROBABLY take? | Which activities can't slip? |
| In the SIS | Estimated all 10 durations | Found A-B-C-E-H-J, 38 weeks |

*ℹ️ In practice they are combined (often called PERT/CPM): PERT gives the durations, CPM schedules them.*

#### 🛠 ACTIVITY — "Find the critical path for result day" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Use your S8 result-day network — forward, backward, slack, critical path**

> **Run it:** Use your S8 result-day network (days): **P1 4 · P2 3 (P1) · P3 3 (P2) · P4 1 (P2) ·
> P5 1 (P4) · P6 1 (P3, P5).** In pairs (4 min): **forward pass** (ES and EF for each), **backward
> pass** (LF and LS), then **slack.** Name the **critical path** and the **earliest results day.**
> **Bonus:** P4 and P5 have the same total slack — do they have the same **FREE** slack?

> ✅ **Expected answer (on the slide face):** ES–EF: P1 0–4, P2 4–7, P3 7–10, P4 7–8, P5 8–9, P6 10–11.
> LS–LF: P1 0–4, P2 4–7, P3 7–10, P4 8–9, P5 9–10, P6 10–11. **Slack P4 1, P5 1, others 0 → critical
> path P1-P2-P3-P6, 11 days.** Free slack: **P4 = 0** (delaying it delays P5), **P5 = 1.**

**🧮 Worked table — result day, forward pass (days)**

| Activity | Predecessors | Duration | ES = max EF of predecessors | EF = ES + duration |
|---|---|---|---|---|
| P1 | — | 4 | 0 (start) | 0 + 4 = 4 |
| P2 | P1 | 3 | EF(P1) = 4 | 4 + 3 = 7 |
| P3 | P2 | 3 | EF(P2) = 7 | 7 + 3 = 10 |
| P4 | P2 | 1 | EF(P2) = 7 | 7 + 1 = 8 |
| P5 | P4 | 1 | EF(P4) = 8 | 8 + 1 = 9 |
| P6 | P3, P5 | 1 | max(P3 10, P5 9) = 10 | 10 + 1 = 11 |

**🧮 Worked table — result day, backward pass (days)**

| Activity (right to left) | Successors | LF = min LS of successors | LS = LF − duration | Slack = LS − ES | Free slack | Critical? |
|---|---|---|---|---|---|---|
| P6 | — (finish) | 11 (project end) | 11 − 1 = 10 | 10 − 10 = 0 | 0 | ✅ yes |
| P5 | P6 | LS(P6) = 10 | 10 − 1 = 9 | 9 − 8 = 1 | 1 | no |
| P4 | P5 | LS(P5) = 9 | 9 − 1 = 8 | 8 − 7 = 1 | 0 | no |
| P3 | P6 | LS(P6) = 10 | 10 − 3 = 7 | 7 − 7 = 0 | 0 | ✅ yes |
| P2 | P3, P4 | min(P3 7, P4 8) = 7 | 7 − 3 = 4 | 4 − 4 = 0 | 0 | ✅ yes |
| P1 | P2 | LS(P2) = 4 | 4 − 4 = 0 | 0 − 0 = 0 | 0 | ✅ yes |

> 🎙️ Speaker note: The bonus is the whole idea of free slack in one line: P4 and P5 share one day of
> spare time. If P4 uses it, P5 has none left — so P4's *free* slack is 0 even though its *total*
> slack is 1.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** o = 4, m = 7, p = 16 weeks. The PERT expected time is:
a) 7  b) ✅ **8**  c) 9  d) 27
*(Why: (4 + 28 + 16) / 6 = 48 / 6 = 8.)*

**MCQ 2.** In the backward pass, an activity's LF is the ___ LS of its successors.
a) largest  b) ✅ **smallest**  c) average  d) sum
*(Why: it must finish in time for its most urgent successor.)*

**MCQ 3.** In the SIS, G (data migration) has slack 15. If G slips 5 weeks, go-live is:
a) ✅ **still week 38**  b) week 43  c) week 40  d) week 33
*(Why: delay to project = slip − slack = 5 − 15 < 0 → no delay.)*

**MCQ 4.** The critical path is the:
a) shortest path  b) ✅ **longest path (zero slack)**  c) most expensive path  d) path with most activities

**Discussion prompt:** *Why is spending money to speed up a non-critical activity usually wasted?*

> 🎙️ Speaker note: Because the project's length is set by the critical path. Shortening G (slack 15)
> just gives G more slack; go-live stays at 38. Money helps only on a critical activity such as E —
> and only until another path becomes the longest.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** when a client in Kathmandu asks **"can you go live a month earlier?"**, the
critical path tells you exactly where extra money helps (**E**) and where it is wasted (**G**). A PM
who can answer that question with numbers — instead of "we'll try" — is the one clients trust with the
next contract.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **PERT:** te = (o + 4m + p) / 6 turns three guesses into one realistic duration; σ = (p − o) / 6 shows uncertainty.
2. **CPM:** forward pass (ES = max EF of predecessors) and backward pass (LF = min LS of successors); **slack = LS − ES.**
3. **Critical path = zero-slack, longest path** (SIS: A-B-C-E-H-J, 38 wk). **Delay to project = slip − slack.**

**Next session (S10):** let the software do this arithmetic — enter the SIS plan in ProjectLibre, add resources, save a baseline and track it (Lab 1).

---
---

# S10 — Using Project Management Software
**Lecture hour 4 of 4 (Unit 2) · 50 minutes · + Lab practical 1**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Nobody recomputes CPM by hand every Friday."**

> **Deliver (≈2 min):** "In S9 you computed **40 numbers by hand for 10 activities.** Fewa Tech's real
> plan has **120 tasks**, and something changes every week — a developer is sick, eSewa replies late,
> the principal adds a report. **Nobody recomputes CPM by hand every Friday.** The software does the
> arithmetic; **your job is to give it the right logic and keep it honest.**"
>
> **Run a quick reaction (≈3 min):** If the lab or projector is available, open ProjectLibre and type
> two tasks with a link — let students watch the second task's date move when you change the first
> one's duration. Otherwise ask: "What tools have you seen people use to plan projects?" (Excel,
> Trello, Jira, MS Project, a whiteboard…) and sort the answers into "can compute a critical path" and
> "cannot". Agenda: **tools → workflow → resources & costs → baseline & tracking → Lab 1.**

> 🎙️ Speaker note: The theme of the hour is "garbage in, garbage Gantt out". Everything students
> learned in S8–S9 is what makes the software's output trustworthy.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — What Project Management Software Does `[THEORY]` `[~7 min]`

[SLIDE] **Software does the arithmetic; the PM supplies the logic. Garbage in, garbage Gantt out.**

> **Deliver:** Define it. **Project management software stores a project's tasks, durations,
> dependencies, resources and costs, and automatically calculates the schedule — Gantt chart, network
> diagram, ES/EF/LS/LF, slack and critical path — then tracks progress against the approved plan.**
> Four points:
> - **You enter the logic** (tasks, durations, links); **the software computes** dates and the critical path.
> - **Change one duration and every dependent date updates instantly** — "what-if" in seconds.
> - **It adds resources, costs, calendars (holidays) and reports** that hand calculation can't manage.
> - **Desktop schedulers** (ProjectLibre, MS Project) **vs agile boards** (Jira, Trello) serve different needs.
>
> Mention that **ProjectLibre is free** and is what the lab uses.

- 🇳🇵 **Local example (walk through it):** Fewa Tech's PM keeps the 38-week SIS plan in
  **ProjectLibre.** When the eSewa approval slips, she changes **E's duration from 15 to 18 weeks;** the
  software instantly moves H, I and J and shows **go-live at week 41** with the critical path in red —
  the same answer that took 10 minutes by hand in S9.

> ❌ **Common misconception:** *"The software makes the plan."*
> ✅ **Correction:** "It only **calculates from what you type.** Wrong links (e.g. forgetting that E
> needs D) give a **confident, wrong** critical path. You must still build the WBS, estimate durations
> and set dependencies yourself."

> 🎯 **Exam-ready answer:** "Project management software (e.g. Microsoft Project, ProjectLibre,
> GanttProject) records tasks, durations, dependencies, resources and costs, and automatically produces
> the schedule: Gantt chart, network diagram, early and late dates, slack and the critical path. It
> recalculates instantly when anything changes, supports what-if analysis, resource management,
> baselines and progress tracking, and produces reports. The project manager still supplies the logic."

> 🎙️ Speaker note: ~7 min. Show the tool table; mention ProjectLibre is free and is what the lab uses.
> Key terms: PM software · ProjectLibre · MS Project · GanttProject · Jira · what-if analysis · task list.

**📊 Depth table — PM tools compared — which one when**

| Tool | Cost / platform | Gantt + CPM? | Best for |
|---|---|---|---|
| ProjectLibre | Free, open source; Win/Mac/Linux | Yes — Gantt, network, critical path | Lab 1; MS-Project-style planning |
| Microsoft Project | Paid licence / cloud; Windows | Yes — industry standard | Large firms, donor-funded projects |
| GanttProject | Free; Win/Mac/Linux | Gantt + critical path, simpler | Quick student plans |
| Jira | Free tier, then paid; web | Boards, sprints; limited CPM | Scrum teams (Fewa Tech's sprints) |
| Trello / ClickUp | Free tier; web & mobile | Kanban; Gantt in add-ons | Small teams, simple task lists |
| Excel / Google Sheets | Usually available | Manual only | Tiny projects; error-prone |

*ℹ️ Fewa Tech uses BOTH: ProjectLibre for the 38-week contract plan the principal sees, Jira for the 2-week sprints inside E and F.*

#### Concept 2 — The 8-Step Workflow in PM Software `[THEORY]` `[~8 min]`

[SLIDE] **Calendar → tasks → durations → links → resources → baseline → track → report.**

> **Deliver:** "Every scheduling tool follows the **same workflow:** set the project calendar, enter
> the tasks (the WBS), give durations, link the dependencies, add resources and costs, save a baseline,
> track actual progress, and report." Then four points:
> - **Steps 1–4 build the schedule;** the critical path appears **as soon as tasks are linked.**
> - **Summary tasks (indented) mirror the WBS;** leaf tasks are the work packages.
> - **Set the calendar first** — holidays like Dashain–Tihar change every date after them.
> - **Save the baseline only after the sponsor approves the plan;** never re-save it silently.
>
> If possible, demo steps 1–4 live.

> 🖼️ Visual: `s10_pm_software_workflow.png` — "Using PM software (ProjectLibre / MS Project /
> GanttProject) — the 8-step workflow", two rows of four boxes with arrows. Row 1: **1 Project info &
> calendar** (start 1 Shrawan, 5-day weeks, Dashain holidays) → **2 Enter tasks (the WBS)** (indent
> work packages under summary tasks) → **3 Durations** (3, 7, 5, 4, 15… weeks — PERT te) → **4 Link
> tasks** (predecessors: E ← C, D, finish-to-start). Row 2: **5 Resources & costs** (4 devs, 1 tester,
> rates in NPR) → **6 Save the BASELINE** (freeze the approved plan) → **7 Track progress** (% complete,
> actual dates each week) → **8 Report** (critical path, variance, cost → principal). Banner between
> the rows: "steps 1–4 = the plan · 5–8 = resources & control · the software CALCULATES ES/EF/LS/LF,
> slack & critical path".

- 🇳🇵 **Local example (walk through it):** In the lab you type the 10 SIS activities, give durations
  in weeks, and in the **Predecessors** column type **"C;D" for E.** The moment the links are in,
  ProjectLibre shows **go-live at the end of week 38** and colours **A, B, C, E, H, J red** — matching
  your hand calculation from S9. Then you **save the baseline.**

> ❌ **Common misconception:** *"Type fixed start dates for each task."*
> ✅ **Correction:** "That **breaks the logic:** if C slips, a task with a typed date doesn't move.
> Enter **durations and links** and let the software calculate dates. Use date constraints only for
> real fixed events (e.g. 'go-live not before 1 Chaitra')."

> 🎯 **Exam-ready answer:** "Using PM software follows a standard workflow: (1) define project
> information and calendar; (2) enter tasks, structured as the WBS with summary tasks; (3) enter
> durations; (4) link tasks with their dependencies, after which the software computes the schedule and
> critical path; (5) define and assign resources and costs; (6) save a baseline; (7) record actual
> progress; (8) produce Gantt, network and status reports."

> 🎙️ Speaker note: ~8 min. Demo steps 1–4 live if possible. Key terms: project calendar · summary task ·
> predecessor column · link · constraint · baseline · view.

**📊 Depth table — The workflow in ProjectLibre — what you enter for the SIS**

| Step | Where in ProjectLibre | What you enter for the SIS |
|---|---|---|
| 1 Project & calendar | File › New; Project › Project info; calendar | Start 1 Shrawan 2083; 5-day week; Dashain holidays |
| 2 Tasks (WBS) | Gantt view: type names; Indent ⇥ | 7 summary tasks, A–J under them |
| 3 Durations | Duration column ('3w') | 3w, 7w, 5w, 4w, 15w, 12w, 6w, 6w, 3w, 2w |
| 4 Links | Predecessors column (or drag) | E: 'C;D' · H: 'E;F' · J: 'G;H;I' |
| 5 Resources | Resource sheet; assign in task form | PM, 4 developers, tester, analyst |
| 6 Baseline | Project › Save baseline | Once the principal signs the plan |
| 7 Track | Tracking Gantt; % complete; actual start | Every Friday status update |
| 8 Report / views | Network view; Reports; critical path | Monthly PDF to the principal |

*ℹ️ Menu names differ slightly between versions and MS Project — the order of steps is what matters.*

#### Concept 3 — Resources, Costs & Levelling `[THEORY]` `[~8 min]`

[SLIDE] **Level with slack first: move the task that can wait, not the critical one.**

> **Deliver:** Define the terms. **A resource is anyone or anything needed to do the work — people,
> equipment, money. Assigning resources to tasks lets the software compute cost and spot
> over-allocation: a person given more work than their available time in some week.** Four points:
> - **Resource sheet:** name, type (work/material/cost), **max units** (100% = full-time), rate.
> - **Assigning a resource to a task gives that task a cost;** the software adds them up by WBS.
> - **Over-allocation:** one developer on E and F full-time in the same week = **200% → flagged red.**
> - **Levelling:** delay or re-assign **non-critical** work (use its slack) to remove over-allocation.
>
> Then show the budget table and connect forward: "This is the **same NPR 28 lakh one-time cost** that
> Unit 4 tests for feasibility (NPV +2,32,560)."

- 🇳🇵 **Local example (walk through it):** When the PM assigns **Developer 4 to both F** (Exam module)
  **and G** (data migration) from week 15, ProjectLibre shows him at **200%** and flags the row red.
  Because **G has 15 weeks of slack**, she levels by **moving G to weeks 22–27:** the over-allocation
  disappears and **go-live stays at week 38.** Costs roll up to **NPR 28 lakh** across the WBS.

> ❌ **Common misconception:** *"Over-allocation means hire more people."*
> ✅ **Correction:** "Usually you **level first:** delay a **NON-critical** task within its slack or
> re-assign it. Hiring is for over-allocation **on the critical path.** Also, a plan without resources
> looks feasible on paper but may need the same person in two places."

> 🎯 **Exam-ready answer:** "Resources are the people, equipment and materials needed to carry out
> tasks. PM software keeps a resource sheet (name, type, availability, rate), lets you assign resources
> to tasks, and computes task and project costs. It flags over-allocation when a resource is assigned
> more work than its availability; resource levelling resolves this by delaying non-critical tasks
> within their slack or reassigning work."

> 🎙️ Speaker note: ~8 min. Show the budget table: it is the same NPR 28 lakh one-time cost Unit 4 tests
> (NPV +2,32,560). Key terms: resource · resource sheet · assignment · max units · cost ·
> over-allocation · resource levelling.

**📊 Depth table — SIS resource sheet (Fewa Tech + college)**

| Resource | Type | Max units | Used on |
|---|---|---|---|
| Project manager (Fewa Tech) | Work | 50% | A, status, closing |
| Systems analyst | Work | 100% | B, D, I |
| Senior developer / Scrum Master | Work | 100% | C, E, H |
| Developers 1–4 | Work | 100% each | E, F, G |
| Tester | Work | 100% | H (and sprint testing) |
| IT coordinator (college, PO) | Work | 30% | B, D, sprint reviews, H |
| Server & receipt printer | Material / cost | — | J (bought by college) |

*ℹ️ "Max units" is availability: the PM is half-time on this project and the college's IT coordinator can give only 30% — that number is what later reveals the UAT under-planning in the over-allocation table.*

**📊 Depth table — SIS one-time cost — NPR 28 lakh, mapped to the WBS and activities**

| Cost item (Unit 4 figures) | NPR | Share | WBS / activity it pays for |
|---|---|---|---|
| Planning study | 50,000 | 2% | 1 Project management · A |
| Development contract (Fewa Tech) | 20,00,000 | 71% | 2–4, 6 · B, C, D, E, F, H (team, PM, tester) |
| Data conversion | 1,50,000 | 5% | 5 Data migration · G |
| Training | 1,50,000 | 5% | 7.1 Train clerks & teachers · I |
| Server (hardware) | 3,50,000 | 13% | 7.2 Install on server · J |
| Site preparation | 1,00,000 | 4% | Server room, network points · J |
| TOTAL one-time | 28,00,000 | 100% | = Unit 4 development (one-time) cost |

*ℹ️ Recurring NPR 4 lakh/yr (maintenance 2 L, hosting 0.6 L, SMS 0.6 L, gateway 0.3 L, IT support 0.5 L) and benefits NPR 12 lakh/yr are Unit 4 numbers, not project costs.*

**📊 Depth table — Over-allocation in the SIS — and how levelling fixes it**

| Problem the software flags | Why | Levelling fix | Effect |
|---|---|---|---|
| Dev 1 on E and F, weeks 15–27 | 200% allocated | Dev 1 on E only; Dev 3 on F | No delay |
| Analyst on B sign-off and D in week 10 | B overruns into D | D starts week 11 (slack 1) | No delay — slack used |
| Dev 4 on F and G, weeks 15–21 | G overlaps F | Push G to weeks 22–27 (slack 15) | No delay |
| Tester on H and on sprint tests | Double duty in wk 30 | Sprint tests end before H | No delay |
| Senior dev on C and E in week 15 | C overruns 1 week | No slack on C or E | Go-live +1 wk or add help |
| IT coordinator at 30% but UAT needs 80% | Under-planned | Free her from timetable duty | No delay; plan earlier |

*ℹ️ Levelling with slack is free. When the over-allocated work is critical, only extra people or a later go-live will do.*

#### Concept 4 — Baseline & Tracking Progress `[THEORY]` `[~7 min]`

[SLIDE] **Baseline = promise, actual = reality, variance = the gap.**

> **Deliver:** Define it. **A baseline is a saved snapshot of the approved plan — dates, durations and
> costs. During executing, actual progress is entered and the software compares it with the baseline,
> showing variance and a forecast finish date.** Four points:
> - **Baseline = the promise. Actual = what happened. Forecast = what will happen if trends continue.**
> - **Variance = forecast/actual − baseline** (positive finish variance = late).
> - **Enter actual start/finish and % complete weekly;** the software re-forecasts successors.
> - **The tracking Gantt shows baseline bars (grey) under actual bars** — slips are visible at a glance.

> 🖼️ Visual: `s10_tracking_gantt.png` — "Tracking Gantt at week 20 — baseline (grey) vs actual /
> forecast (blue)". For each activity a thin **grey baseline bar** (the S8 positions) sits above a
> **blue actual/forecast bar** whose filled part is % complete. Actual/forecast bars: **A 0–3, B 3–10,
> D 10–14** (100%, on time); **C 10–16** (100%, one week late); **E 16–32 (20% filled)**, **F 16–28
> (33%)**, **G 16–22 (50%)**; forecast **H 32–38, I 32–35, J 38–40.** A red vertical line marks the
> **STATUS DATE: end of week 20**; a grey dashed line marks **baseline finish 38**; a red dashed line
> marks **forecast 40.** Reading: C finished 1 week late; E, F, G started a week late; E is only 20%
> done → forecast go-live week 40 vs baseline 38.

- 🇳🇵 **Local example (walk through it):** **Week 3:** the principal signs the plan and the PM saves the
  baseline (go-live 38). **Week 20 (Mangsir):** C finished a week late and **E is only 20% done.** The
  tracking Gantt shows E's blue bar ending at **32** against a grey baseline at **30**, and forecast
  go-live at **40** — a **+2 week variance** the principal hears about **in Mangsir, not in Chaitra.**

> ❌ **Common misconception:** *"Update the baseline whenever the plan changes."*
> ✅ **Correction:** "Then variance is always zero and the plan can **never** be 'late'. The baseline
> changes only by an **approved decision** (re-baselining); actuals and forecasts change every week."

> 🎯 **Exam-ready answer:** "A baseline is a saved copy of the approved project plan (dates, durations,
> costs) against which performance is measured. During execution, actual start and finish dates and
> percent complete are recorded; the software recalculates forecast dates and shows variances from the
> baseline, often in a tracking Gantt chart. Tracking lets the project manager detect slippage early
> and take corrective action."

> 🎙️ Speaker note: ~7 min. Then the tracking solved problem. Key terms: baseline · actual · forecast ·
> variance · % complete · tracking Gantt · re-baselining.

**📊 Depth table — Baseline vs actual vs forecast vs variance**

| Term | Meaning | Changes when? | SIS example (week 20) |
|---|---|---|---|
| Baseline | Approved plan, frozen | Only with sponsor approval | E 15–30; go-live 38 |
| Actual | What really happened | Entered weekly | C took 6 wk (10–16) |
| Forecast | Expected finish if trends hold | Recalculated each update | E ends 32; go-live 40 |
| Variance | Forecast/actual − baseline | Every update | Go-live +2 weeks |
| % complete | Share of the work done | Entered weekly | E: 20% (3 of 15 wk of work) |

*ℹ️ Only the first row is frozen. Everything else is re-entered or recalculated at every weekly update — which is exactly why the baseline must not be re-saved casually.*

**📊 Depth table — Status situations — what tracking shows and what the PM does**

| Situation (SIS) | Tracking shows | PM action |
|---|---|---|
| G (migration) 2 weeks behind | Variance on G; slack 15 absorbs it | Note it; no escalation |
| E 20% done at week 20 (plan 33%) | Go-live forecast slips to week 40 | Crash E; tell principal now |
| F ahead of plan | Positive progress on F | Lend an F developer to E |
| Principal approves SMS-alert change | New task added; dates move | Re-baseline WITH sign-off |
| Tester sick for 2 weeks in H | H, J slip 2 weeks | Borrow tester / extend; report |
| All tasks on time, cost 10% over | Cost variance, no schedule variance | Review rates; tell sponsor early |
| Nobody updated the plan for a month | Plan shows 'on time' — falsely | Weekly update rule, owner per task |

*ℹ️ Notice the last row: a plan nobody updates always looks on time. Tracking is only as honest as the weekly update rule behind it.*

#### ✏️ SOLVED PROBLEM 1 — Lab practical 1: schedule the SIS in ProjectLibre `[LAB 1]` `[~8 min demo]`

[SLIDE] **Lab practical 1 — schedule the SIS in ProjectLibre**

**Problem.** Enter the SIS plan (activities A–J, durations, predecessors) into ProjectLibre, check the
software agrees with your hand CPM, add resources and save a baseline. Submit screenshots of the Gantt
and network views.

**Steps.**
1. **File › New:** name "Model College SIS", start date 1 Shrawan 2083 (17 July 2026). Set a 5-day week; add Dashain–Tihar holidays to the calendar.
2. **Gantt view:** type the 7 WBS summary names, then A–J under them; select A–J and click **Indent.**
3. **Duration column:** 3w, 7w, 5w, 4w, 15w, 12w, 6w, 6w, 3w, 2w (the PERT te values).
4. **Predecessors column:** B "1" (A's row number), C/D "B", E "C;D", F/G "C", H "E;F", I "E", J "G;H;I" — use row numbers.
5. **Check:** project finish = end of week 38 (later if holidays fall on working days); critical tasks shown red = **A, B, C, E, H, J.**
6. Open the **Network view:** compare each box's early/late dates and slack with your S9 table.
7. **Resource sheet:** add PM, analyst, senior dev, Dev 1–4, tester; assign them; fix any red over-allocation by **levelling G.**
8. **Project › Save baseline.** Export/screenshot Gantt, network and resource views for submission.

**Worked answer.** Expected: ProjectLibre shows the **same 38-week critical path A-B-C-E-H-J** and
**slack D 1, F 3, I 3, G 15 weeks** (shown as days/dates). If yours differs, **a link is wrong** — most
often **E missing D**, or **J missing G/I.** Holidays only shift calendar dates, not the logic.

> 🎙️ Speaker note: ~8 min demo; full practical in the lab session. In the Predecessors column
> ProjectLibre expects **row numbers**, so "C;D" becomes the row numbers of C and D once the summary
> rows are in — tell students to check the numbering after indenting.

#### ✏️ SOLVED PROBLEM 2 — Tracking at week 20: how late are we? `[EXAMPLE]` `[~5 min]`

[SLIDE] **Tracking at week 20 — how late are we?**

**Problem.** Status at end of week 20: A, B, D finished on time. **C took 6 weeks (weeks 10–16).** E, F,
G started at week 16. **E (15 wk of work) is 20% complete; F 33%; G 50%.** Forecast go-live and the
variance. What should the PM do?

**Steps.**
1. C finished at 16 (baseline 15) → E, F, G could only start at 16: **1 week lost on the critical path.**
2. E: 20% of 15 weeks = **3 weeks of work done → 12 weeks remain** → forecast finish 20 + 12 = **32** (baseline 30).
3. F: 33% of 12 = 4 done, 8 remain → **28** (H needs E, so F is not the problem). G: 3 remain → **23** (slack covers it).
4. H starts at max(E 32, F 28) = 32 → **38.** I **32–35.** J starts max(G 23, H 38, I 35) = 38 → **40.**
5. Variance on go-live = 40 − 38 = **+2 weeks.** Critical activity **E** causes it.
6. **Recovery:** crash E (move a developer from F, which has slack) and/or fast-track H; report to the principal now.

**🧮 Worked table — status at end of week 20 (weeks)**

| Activity | Baseline (S9) | Status at week 20 | Work remaining | Forecast |
|---|---|---|---|---|
| A · Initiate & plan project | 0–3 | Finished on time | 0 | 0–3 |
| B · Requirements determination | 3–10 | Finished on time | 0 | 3–10 |
| C · Database & system design | 10–15 | Finished at 16 (took 6 wk) | 0 | 10–16 (+1) |
| D · UI design & prototype | 10–14 | Finished on time | 0 | 10–14 |
| E · Admission, Fees & Notices dev | 15–30 | Started 16; 20% of 15 wk = 3 done | 12 | 16–32 (+2) |
| F · Exam, Results & Portal dev | 15–27 | Started 16; 33% of 12 wk = 4 done | 8 | 16–28 |
| G · Data migration | 15–21 | Started 16; 50% of 6 wk = 3 done | 3 | 16–23 |
| H · Integration & system testing | 30–36 | Not started; needs E, F | 6 | max(32, 28) = 32 → 38 |
| I · User training | 30–33 | Not started; needs E | 3 | 32–35 |
| J · Install & go-live | 36–38 | Not started; needs G, H, I | 2 | max(23, 38, 35) = 38 → 40 (+2) |

**Worked answer.** **Forecast go-live = week 40 (+2 weeks vs baseline 38):** 1 week from C's overrun,
1 week from E's slow progress. **Fix on the critical path only** — move a developer from F to E, start
testing finished parts of E early — and **tell the sponsor this month.** Do not re-save the baseline
unless the principal approves a new date.

> 🎙️ Speaker note: ~5 min. Students often add up all the slips (C +1, F late, G late…) and get a bigger
> number. Only the slips that reach the critical path count — G's lateness is absorbed by its slack.

#### 🛠 ACTIVITY — Lab 1 brief: "Your own project plan" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Lab 1 brief — plan a small Model College project end to end**

> **Run it:** Brief the lab task (students start it in the lab session):
> 1. Choose a small project at Model College: e.g. **"Annual sports week"**, **"Library automation"**,
>    or **"Biometric attendance module"** (the capstone data below).
> 2. Write a **WBS with 8–12 work packages**, **PERT estimates (o/m/p)** and **predecessors.**
> 3. Enter it in **ProjectLibre:** durations, links, 3–5 resources; level any over-allocation; save the baseline.
> 4. **Submit:** WBS, PERT table, Gantt + network screenshots, critical path and duration, one "what if X slips" answer.

> ✅ **What a good submission looks like (on the slide face):** the hand-calculated and software
> critical paths **match**; every work package has an **owner**; the what-if answer uses
> **"delay = slip − slack".** This lab is the first practical in the course (syllabus: "use PM software
> to represent and schedule project plans").

> 🎙️ Speaker note: Give students 2 minutes to pick a project and name its first three work packages
> before they leave — it makes the lab start faster.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** In PM software, the critical path appears as soon as you enter:
a) resources  b) ✅ **durations and task links**  c) costs  d) the baseline
*(Why: CPM needs only durations and dependencies — steps 3–4 of the workflow.)*

**MCQ 2.** A saved copy of the approved plan used to measure progress is the:
a) forecast  b) ✅ **baseline**  c) WBS  d) resource sheet

**MCQ 3.** A developer is 200% allocated on F and G (G has slack 15). Best first fix?
a) hire another developer  b) ✅ **delay G within its slack (levelling)**  c) delay F  d) ignore it
*(Why: levelling with slack is free; F has only 3 weeks of slack and is closer to critical.)*

**MCQ 4.** Baseline go-live 38, forecast 40. The finish variance is:
a) −2 weeks  b) ✅ **+2 weeks (late)**  c) 0  d) 78 weeks
*(Why: variance = forecast − baseline = 40 − 38 = +2; positive = late.)*

**Discussion prompt:** *Fewa Tech uses ProjectLibre AND Jira. Why might a Scrum team still need a Gantt chart?*

> 🎙️ Speaker note: Jira plans the **next two weeks** for the team; the principal's contract needs the
> **whole 38 weeks** — milestones, payment instalments, the training and go-live dates, and which
> activities can't slip. The sprints live *inside* activities E and F of the Gantt.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** Nepali software houses, banks and INGOs ask for **MS Project or ProjectLibre
plans** in every proposal and progress report. **Lab 1 gives you a portfolio piece:** a real,
resource-loaded, baselined plan. Bringing one printed Gantt and one tracking report to an interview
shows, in two pages, that you can do what this unit teaches.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **PM software** (ProjectLibre, MS Project, GanttProject) computes dates, slack and the critical path from **YOUR** tasks, durations and links.
2. **Workflow:** calendar → tasks (WBS) → durations → links → resources → baseline → track → report.
3. **Resources reveal over-allocation** (level with slack first); **baseline vs actual shows variance** early enough to act.

**Next unit (Unit 4 — Planning):** identifying and selecting projects, feasibility (is NPR 28 lakh
worth it?) and the baseline project plan. *(The official syllabus has no Unit 3, so Unit 4 follows
Unit 2 directly.)*

---
---

# 🏁 UNIT 2 — CAPSTONE SOLVED PROBLEM

#### ✏️ CAPSTONE — SIS add-on: biometric attendance module — plan it end to end `[EXAMPLE]` `[~8 min]`

[SLIDE] **SIS add-on: biometric attendance module — plan it end to end**

**Problem.** After go-live Model College wants a **biometric attendance module.** Activities (weeks,
o/m/p, predecessors): **P** requirements 1/2/3 (—) · **Q** design screens 2/3/4 (P) · **R** buy &
install devices 2/3/10 (P) · **S** develop module 4/6/8 (Q) · **T** integrate devices 2/3/4 (Q, R) ·
**U** test & launch 1/2/3 (S, T).

**Steps.**
1. **PERT te:** P (1+8+3)/6 = **2** · Q (2+12+4)/6 = **3** · R (2+12+10)/6 = **4** · S (4+24+8)/6 = **6** · T **3** · U **2.**
2. **Forward:** P 0–2 · Q 2–5 · R 2–6 · S 5–11 · T = max(Q 5, R 6) = 6 → 9 · U = max(S 11, T 9) = 11 → **13.**
3. **Backward from 13:** U LS 11 · S LF 11, LS 5 · T LF 11, LS 8 · R LF = LS(T) 8, LS 4 · Q LF = min(S 5, T 8) = 5, LS 2 · P LF 2, LS 0.
4. **Slack:** P 0 · Q 0 · R 2 · S 0 · T 2 · U 0 → **critical path P → Q → S → U = 2 + 3 + 6 + 2 = 13 weeks.**
5. **Free slack:** R = ES(T) − EF(R) = 6 − 6 = **0** (any delay pushes T) although its total slack is 2; T's free slack = 11 − 9 = **2.**
6. **What if R's supplier is 3 weeks late?** Slip 3 − slack 2 = **+1 → 14 weeks;** new critical path **P-R-T-U.**
7. **In ProjectLibre:** 6 tasks, links "P", "P", "Q", "Q;R", "S;T"; baseline before ordering devices.

**🧮 Worked table — capstone forward pass (weeks)**

| Activity | Predecessors | Duration | ES = max EF of predecessors | EF = ES + duration |
|---|---|---|---|---|
| P · Requirements | — | 2 | 0 (start) | 0 + 2 = 2 |
| Q · Design screens | P | 3 | EF(P) = 2 | 2 + 3 = 5 |
| R · Buy & install devices | P | 4 | EF(P) = 2 | 2 + 4 = 6 |
| S · Develop module | Q | 6 | EF(Q) = 5 | 5 + 6 = 11 |
| T · Integrate devices | Q, R | 3 | max(Q 5, R 6) = 6 | 6 + 3 = 9 |
| U · Test & launch | S, T | 2 | max(S 11, T 9) = 11 | 11 + 2 = 13 |

**🧮 Worked table — capstone backward pass (weeks), worked right to left**

| Activity (right to left) | Successors | LF = min LS of successors | LS = LF − duration | Slack = LS − ES | Free slack | Critical? |
|---|---|---|---|---|---|---|
| U · Test & launch | — (finish) | 13 (project end) | 13 − 2 = 11 | 11 − 11 = 0 | 0 | ✅ yes |
| T · Integrate devices | U | LS(U) = 11 | 11 − 3 = 8 | 8 − 6 = 2 | 2 | no |
| S · Develop module | U | LS(U) = 11 | 11 − 6 = 5 | 5 − 5 = 0 | 0 | ✅ yes |
| R · Buy & install devices | T | LS(T) = 8 | 8 − 4 = 4 | 4 − 2 = 2 | 0 | no |
| Q · Design screens | S, T | min(S 5, T 8) = 5 | 5 − 3 = 2 | 2 − 2 = 0 | 0 | ✅ yes |
| P · Requirements | Q, R | min(Q 2, R 4) = 2 | 2 − 2 = 0 | 0 − 0 = 0 | 0 | ✅ yes |

**Worked answer.** **Duration 13 weeks; critical path P-Q-S-U; R and T each have 2 weeks of total
slack (R's free slack 0). A 3-week device delay costs 1 week.** Phases: **initiating** (sponsor =
principal), **planning** (this table), **executing** (track weekly), **closing** (acceptance + review).

> 🎙️ Speaker note: ~8 min. Synthesises S7–S10. The free-slack row for R is the one new idea: R and T
> share the same 2 weeks of spare time, so if R uses them, T has none left.

---
---

# 📄 UNIT 2 — CHEAT SHEET
*One-page revision reference — what to read the night before the exam.*

| Topic | The compressed essentials |
|---|---|
| **Project & PM (S7)** | Project = temporary, unique, goal. Triple constraint: scope–time–cost (quality in middle). PM skills: leadership, management, customer relations, technical problem solving, conflict, team, risk & change. Phases: Initiating → Planning (baseline plan) → Executing (monitor, change control) → Closing down (contract, review). |
| **WBS, Gantt, network (S8)** | WBS: hierarchy → work packages (100% rule, one owner). Dependencies FS (default), SS, FF, SF. Gantt = bars on a calendar (when/how long; tracking). Network (AON) = boxes + arrows (order/paths; CPM). Activity starts after the LATEST predecessor finishes. |
| **PERT & CPM (S9)** | te = (o + 4m + p)/6 · σ = (p − o)/6. Forward: ES = max EF(pred), EF = ES + d. Backward: LF = min LS(succ), LS = LF − d. Slack = LS − ES. Critical path = zero slack = longest path. Delay to project = slip − slack. Free slack = min ES(succ) − EF. |
| **SIS numbers** | A3 B7 C5 D4 E15 F12 G6 H6 I3 J2 wk. Critical A-B-C-E-H-J = 38 wk (end Chaitra 2083). Slack D1 F3 I3 G15. D +3 → 40 wk, new path A-B-D-E-H-J. One-time cost NPR 28 L (Fewa Tech contract 20 L). |
| **PM software (S10)** | Calendar → tasks (WBS) → durations → links → resources → BASELINE → track → report. Over-allocation → level with slack. Variance = forecast − baseline. ProjectLibre (free), MS Project, GanttProject; Jira for sprints. |

---

# 📖 UNIT 2 — GLOSSARY
*Key terms — quick reference.*

| Term | Definition |
|---|---|
| **Project** | Temporary, unique set of activities with a goal, start and end. |
| **Project management** | Initiating, planning, executing and closing down a project. |
| **Triple constraint** | Scope, time and cost — change one, another must move. |
| **Project manager** | Person accountable for delivering the project. |
| **Initiating** | Phase that sets up the team, customer link and workbook. |
| **Baseline project plan** | The approved plan produced by the planning phase. |
| **Statement of work (SOW)** | Document telling the customer what, when, how much. |
| **Project workbook** | Central store of all project documents. |
| **Closing down** | Acceptance, contract closure and post-project review. |
| **WBS** | Hierarchical breakdown of project work into work packages. |
| **Work package** | Lowest WBS item: estimable, one owner, trackable. |
| **Predecessor** | Activity that must finish before another can start. |
| **Finish-to-start** | Default dependency: B starts after A finishes. |
| **Gantt chart** | Bar chart of tasks against a time scale. |
| **Milestone** | Zero-duration event marking a key point (◆). |
| **Network diagram** | Nodes (activities) linked by dependency arrows. |
| **Activity-on-node (AON)** | Network style where each box is an activity. |
| **PERT** | Three-point estimate: te = (o + 4m + p)/6. |
| **CPM** | Critical path method: early/late times, slack, critical path. |
| **ES / EF** | Earliest start / earliest finish (forward pass). |
| **LS / LF** | Latest start / latest finish (backward pass). |
| **Slack (float)** | Delay possible without delaying the project: LS − ES. |
| **Free slack** | Delay possible without delaying the next activity. |
| **Critical path** | Zero-slack, longest path; sets project duration. |
| **Crashing** | Adding resources to shorten a critical activity. |
| **Fast-tracking** | Overlapping activities planned in sequence. |
| **Resource levelling** | Removing over-allocation, usually by using slack. |
| **Baseline** | Saved approved plan used to measure variance. |
| **Variance** | Difference between actual/forecast and baseline. |

---

# 📋 UNIT 2 — END-OF-UNIT QUIZ
*Use as a 15–20 min in-class quiz or a take-home review. Answer key at the end.*
*(Note: no IT 242 past paper was available — these are built from the syllabus and Valacich & George ch3.)*

### Section A — Multiple Choice (1 mark each)
1. A project is distinguished from ongoing operations by being:
   a) repeated every semester  b) temporary and unique  c) run by the IT department  d) longer than one year
2. Scope, time and cost together are called the:
   a) work breakdown structure  b) critical path  c) baseline  d) triple constraint
3. The deliverable of the planning phase is the:
   a) baseline project plan  b) project charter  c) signed acceptance  d) post-project review
4. The post-project review happens in the phase called:
   a) initiating  b) planning  c) closing down  d) executing
5. The lowest level of a WBS is the:
   a) milestone  b) critical activity  c) summary task  d) work package
6. Which chart is drawn to a time scale?
   a) network diagram  b) Gantt chart  c) WBS  d) activity-on-node diagram
7. o = 2, m = 5, p = 14 weeks. The PERT expected time te is:
   a) 5  b) 7  c) 6  d) 21
8. In the forward pass, the ES of an activity with several predecessors (a merge activity) is the:
   a) largest EF of its predecessors  b) smallest EF of its predecessors  c) sum of its predecessors' EFs  d) LS of its successor
9. In the backward pass, the LF of an activity with several successors (a burst activity) is the:
   a) largest LS of its successors  b) average LS of its successors  c) project duration, always  d) smallest LS of its successors
10. Slack is calculated as:
    a) ES − LS  b) EF + duration  c) LS − ES (or LF − EF)  d) LF − ES
11. An activity with slack 3 weeks slips 5 weeks. The project is delayed by:
    a) 2 weeks  b) 5 weeks  c) 0 weeks  d) 8 weeks
12. A saved copy of the approved plan, used to measure progress, is the:
    a) forecast  b) baseline  c) resource sheet  d) WBS dictionary

### Section B — Short Answer (2 marks each)
13. **Define project management** and explain the **triple constraint.**
14. List the **skills of a project manager.**
15. Describe the **four PM phases** with **one activity each.**
16. What is a **WBS**? State the **100% rule.**
17. Differentiate a **Gantt chart** and a **network diagram** (four points).
18. Define **slack** and **critical path.**

### Section C — Applied (3 marks each)
19. Activities (weeks, predecessors): **A 4 (—), B 3 (A), C 5 (A), D 1 (B), E 4 (C, D), F 2 (E).** Draw the AON network; find ES/EF/LS/LF, slack, critical path and duration.
20. For the SIS, what happens if **I (training) slips 4 weeks?** If **C slips 1 week?** Explain with slack.
21. List the **steps to schedule a project in ProjectLibre** and explain the **purpose of a baseline.**

### Section D — Discussion (open-ended)
22. "**With Scrum we don't need Gantt charts or a critical path.**" Argue for and against, using the SIS (ProjectLibre + Jira).

---

### ✅ Answer Key (Section A)
1-b · 2-d · 3-a · 4-c · 5-d · 6-b · 7-c · 8-a · 9-d · 10-c · 11-a · 12-b

*(Working for the calculation items: **Q7** (2 + 20 + 14)/6 = 36/6 = **6** — the simple average 7 is
the trap. **Q11** delay = slip − slack = 5 − 3 = **2 weeks.**)*

### Model answers — Section C (calculations)

**Q19.** Network: **A → B → D → E** and **A → C → E**, then **E → F.**

**🧮 Worked table — Q19 forward pass (weeks)**

| Activity | Predecessors | Duration | ES = max EF of predecessors | EF = ES + duration |
|---|---|---|---|---|
| A | — | 4 | 0 (start) | 0 + 4 = 4 |
| B | A | 3 | EF(A) = 4 | 4 + 3 = 7 |
| C | A | 5 | EF(A) = 4 | 4 + 5 = 9 |
| D | B | 1 | EF(B) = 7 | 7 + 1 = 8 |
| E | C, D | 4 | max(C 9, D 8) = 9 | 9 + 4 = 13 |
| F | E | 2 | EF(E) = 13 | 13 + 2 = 15 |

**🧮 Worked table — Q19 backward pass (weeks), worked right to left**

| Activity (right to left) | Successors | LF = min LS of successors | LS = LF − duration | Slack = LS − ES | Free slack | Critical? |
|---|---|---|---|---|---|---|
| F | — (finish) | 15 (project end) | 15 − 2 = 13 | 13 − 13 = 0 | 0 | ✅ yes |
| E | F | LS(F) = 13 | 13 − 4 = 9 | 9 − 9 = 0 | 0 | ✅ yes |
| D | E | LS(E) = 9 | 9 − 1 = 8 | 8 − 7 = 1 | 1 | no |
| C | E | LS(E) = 9 | 9 − 5 = 4 | 4 − 4 = 0 | 0 | ✅ yes |
| B | D | LS(D) = 8 | 8 − 3 = 5 | 5 − 4 = 1 | 0 | no |
| A | B, C | min(B 5, C 4) = 4 | 4 − 4 = 0 | 0 − 0 = 0 | 0 | ✅ yes |

**Answer:** ES–EF A 0–4, B 4–7, C 4–9, D 7–8, E 9–13, F 13–15; **slack B 1, D 1, others 0 → critical
path A-C-E-F = 15 weeks.** (Path A-B-D-E-F = 4 + 3 + 1 + 4 + 2 = 14, one week shorter — hence the 1
week of slack shared by B and D; B's free slack is 0 because delaying B delays D.)

**Q20.** **I has slack 3 → 4 − 3 = +1 → week 39** (I becomes critical). **C is critical → +1 → week 39.**
Rule: delay to project = slip − slack, never less than 0.

> **Sections B–D: grade on key terms.** **Q13** — controlled process of initiating, planning,
> executing and closing down a project to deliver scope on time and within budget + scope, time, cost
> linked (change one → another moves, or quality suffers). **Q14** — leadership, management, customer
> relations, technical problem solving, conflict management, team management, risk & change
> management. **Q15** — initiating (set up team, workbook, initiation plan) → planning (WBS, estimates,
> schedule, budget, risks, SOW → baseline plan) → executing (monitor progress, manage change, report
> status) → closing down (close contract, post-project review). **Q16** — hierarchical decomposition
> of project work into deliverables and work packages; 100% rule = the children contain all and only
> the parent's work. **Q17** — any four from the Gantt-vs-network table: time scale (Gantt yes,
> network no); dependencies (weak vs strong); critical path (not visible vs found by CPM); best
> audience (sponsor vs planning team); tracking (easy vs awkward). **Q18** — slack = LS − ES, delay
> possible without delaying the project; critical path = zero-slack chain, longest path, sets the
> project duration. **Q21** — calendar → tasks (WBS, summary tasks) → durations → links → resources →
> baseline → track → report; the baseline is the frozen approved plan against which variance is
> measured, changed only by an approved re-baseline. **Q22** — *for:* Scrum plans in 2-week sprints
> and re-ranks the backlog, so a fixed 38-week Gantt can feel like waterfall; *against:* the SIS
> contract still has a fixed go-live, milestone payments, data migration, training and installation
> that sit outside sprints, and the principal needs to know which activities cannot slip — so Fewa
> Tech uses ProjectLibre for the contract-level plan and Jira for the sprints inside E and F. Reward a
> balanced answer that names both tools' jobs.

---

## ✅ Unit 2 complete (full lecturer-ready depth)
The deck is built: **IT242_Unit2.pptx** — self-contained and PDF-safe, carrying all **32 §7A depth
tables** (the running-case table plus comparison, concrete-example, scaffolding, data, results and
decision-aid tables) across 4 sessions and 16 concepts, **9 solved problems** (S8 WBS and Gantt; S9
PERT, CPM forward pass, CPM backward pass & critical path, "D slips 3 weeks"; S10 Lab 1 in ProjectLibre
and tracking at week 20; the biometric-attendance capstone), and **11 diagrams** (triple constraint,
PM phases, SIS WBS, SIS Gantt, AON network, CPM node anatomy, solved CPM network, critical-path Gantt,
what-if Gantt, PM-software workflow, tracking Gantt). This Markdown source carries those **same 32 depth
tables inline**, in deck order, plus 🧮 worked forward/backward-pass tables for every CPM problem. One
verified schedule throughout: **critical path A-B-C-E-H-J, 38 weeks; slack D 1, F 3, I 3, G 15.**
Regenerate with `/usr/bin/python3 build_unit2_images.py` then `/usr/bin/python3 build_unit2_pptx.py` →
`IT242_Unit2.pptx` (imports `deckkit.py`). Built to **COURSE_MATERIAL_STANDARD.md**, Nepal-localised
throughout; Model College, its SIS and Fewa Tech are fictional. **Next: Unit 4 — Planning** (the
syllabus has no Unit 3).
