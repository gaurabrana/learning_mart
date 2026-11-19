# IT 242 — Unit 7: Implementation and Maintenance
### Full Lecturer-Ready Session Material (S36–S40)

**Program:** BIM, 5th Semester · **Course:** IT 242 Software Design and Development · **Unit weight:** 5 lecture hours
**Sessions:** S36–S40 (50 min each, one session per lecture hour) · **Local context:** Nepal / South Asia
**Format:** Markdown — source of truth; the built deck is `IT242_Unit7.pptx`, regenerated via `/usr/bin/python3 build_unit7_pptx.py` → `IT242_Unit7.pptx` (imports `deckkit.py`). Diagrams are built by `/usr/bin/python3 build_unit7_images.py` into `images/`. Built to **COURSE_MATERIAL_STANDARD.md** — self-contained, PDF-safe, and carrying the **§7A depth tables** (every confusable set → a comparison table; every "X vs not-X" idea → a concrete-example table; every claim → a scaffolding table). Localised to Nepal's IT and organisational landscape.
**Sources:** **Valacich & George**, *Modern Systems Analysis and Design* 9e (lead text — ch12 implementation, testing, installation, documentation, training & support, organisational issues; ch13 maintenance) · **Sommerville**, *Software Engineering* 10e (verification & validation, equivalence partitions, boundary values, software evolution) · **Dennis, Wixom & Roth**, *Systems Analysis and Design* 7e (conversion, change management). Topic-by-topic mapping is in `Unit7_content_outline.md` §0. There are no instructor lecture PDFs for IT 242.

> **How to read this file.** This is written to **carry a full 50 minutes on its own.** Each session has **minute
> markers** `[~X min]`, the actual **explanation to deliver** (prose, not just bullets), a **worked Nepal
> example**, a **common misconception + correction**, a **🎯 exam-ready answer**, an embedded **§7A depth table**,
> a **timed in-class activity**, and lecturer cue cards in `> 🎙️` blocks. `[SLIDE]` marks slide-ready blocks; `🖼️`
> marks diagram cues. Pace tags: `[THEORY] [EXAMPLE] [ACTIVITY] [QUIZ]`. Total per session: **5 + 35 + 5 + 3 + 2 =
> 50 min.** The 36 depth tables below (including the running-case table) are the SAME ones generated in
> `build_unit7_pptx.py`, in the same order, so this source and the deck stay in sync. Every number in the solved
> problems (late-fee test cases, MTBF, MTTR, availability) was recomputed in Python.

> ⚠️ **Exam-alignment note.** **No IT 242 past paper was available.** Every **🎯 exam-ready answer** and the
> end-of-unit quiz are derived from the **syllabus wording + the prescribed textbooks** (Valacich & George as the
> lead text), not from a real past paper. Treat the framings as strong model answers, and replace them with
> real-paper phrasing if a TU/BIM IT 242 paper surfaces.

> 📌 **Numbering note.** The official IT 242 syllabus has **no Unit 3** — the units run 1, 2, 4, 5, 6, 7, 8 and
> total **48 lecture hours.** Unit 7 is the **last SDLC phase** from Unit 1 — Implementation & Maintenance. Unit 8
> (Object-Oriented Development, UML) follows.

> 🏫 **Running case — FICTIONAL.** *Model College* (Lakeside Road, Pokhara), its *Student Information System (SIS)*
> and its builder *Fewa Tech* are invented for teaching. The college, its people, its numbers and its project are
> fictional; real Nepali services named alongside it (eSewa, Khalti, TU, banks, cooperatives) are used only as
> familiar context.

> 📏 **Hedged figures.** Three numbers in this unit are recalled from the literature, not measured: the share of
> lifetime cost spent on maintenance (**commonly quoted** as 60–80%), the **Lientz & Swanson** split of
> maintenance effort (perfective ≈ 50%, adaptive ≈ 25%, corrective ≈ 21%, preventive ≈ 4%), and the share of
> defects that **inspections** catch (often quoted as 60–90%). Say every time you use them: **"commonly quoted —
> figures differ by study."**

---

## Unit 7 — Learning Outcomes
By the end of this unit, students will be able to:
1. **Describe** the implementation process and its deliverables; **classify** tests (static/dynamic, manual/automated) and test levels (S36).
2. **Write** a test plan and test cases using partitions & boundary values; **explain** alpha vs beta and verification vs validation (S37).
3. **Compare** direct, parallel, pilot and phased installation and **justify** a choice; **distinguish** system vs user documentation (S38).
4. **Plan** training for each user group, **describe** user-support options, and **explain** why implementations fail or succeed (S39).
5. **Classify** maintenance (corrective, adaptive, perfective, preventive), **explain** its cost, **compute** MTBF, and **control** change (S40).

> Unit 7 is the last phase of the SDLC from Unit 1: Implementation & Maintenance. Everything planned in Unit 4,
> analysed in Unit 5 and designed in Unit 6 now has to be built, proved, switched on, and kept alive for years.

### Unit 7 — Roadmap
| This unit (S36–S40) | Where the rest of the course sits |
|---|---|
| S36 The implementation process & kinds of testing | Unit 1 — Systems development environment (SDLC) |
| S37 Test plans, test cases & acceptance testing | Unit 2 — Project management · Unit 4 — Planning |
| S38 Installation strategies & documenting the system | Unit 5 — Analysis (requirements, DFDs, E-R) |
| S39 Training & supporting users; why implementation fails | Unit 6 — Design (database, forms, interfaces) |
| S40 Maintaining information systems (+ unit capstone) | Unit 8 — Object-oriented development (UML) · *(no Unit 3 in the syllabus)* |

### The running case used in every session

[SLIDE] **Our running case at go-live time — Model College SIS (fictional)**

> **Deliver (≈2 min, at the start of S36 or as pre-reading):** "For five units we have planned, analysed and
> designed one system — the Student Information System for Model College in Pokhara. Remember: the college is
> fictional, but every problem it has is one you will recognise. In Unit 7 the code is nearly finished. We will
> follow this one system from 'code finished' to 'year 3 of maintenance'." Walk the table row by row and stop on
> **Key rules to test** — the late fee of NPR 50 per day with a NPR 1,000 cap, and the 'dues must be zero'
> exam-form rule. Those two rules will be tested, broken, fixed and maintained all through the unit.

**📊 Depth table — Our running case at go-live time — Model College SIS (fictional)**

| Item | Detail |
|---|---|
| Organisation | Model College, Lakeside Road, Pokhara — ~1,800 BIM/BBA/BBS students |
| System | SIS: Admission · Fees (cash + eSewa/Khalti) · Exam forms · Marks & Results · Notices/SMS · Parent portal |
| Builder | Fewa Tech, Pokhara — Scrum team: 4 developers + 1 tester; Laravel/PHP + MySQL web app |
| Deadline | ~9 months from Shrawan 2083; must go live BEFORE the next admission season |
| Today (old system) | Paper admission register, fees in Excel, marks in separate Excel sheets per department |
| Key rules to test | Late fee NPR 50/day after due date, max NPR 1,000 · dues must be zero before an exam form is accepted |
| People | Principal (sponsor), IT coordinator (Product Owner), admission clerk, accountant, exam chief, teachers, campus IT officer |

*ℹ️ Unit 7 follows this one system from 'code finished' to 'year 3 of maintenance'. Every example, solved problem and activity uses it.*

> 🎙️ Speaker note: Ask students to copy the two business rules into their notebooks now — they are the raw
> material for the S37 test-case problem and the S40 change requests.

---
---

# S36 — The Implementation Process & Kinds of Testing
**Lecture hour 1 of 5 (Unit 7) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"The code is finished!" — so we switch over tomorrow?**

> **Deliver (≈2 min):** Read the story aloud. "Fewa Tech emails the principal: *'The SIS code is finished!'* The
> principal replies: *'Great — we switch everything over tomorrow morning?'* The IT coordinator says **no.**
> Nothing has been tested with the real fee rules, no clerk has been trained, the old Excel data isn't loaded, and
> there is no user manual."
>
> **Run a quick reaction (≈3 min):** "What still has to happen between *code finished* and *college runs on it*?"
> Take answers and list them on the board — testing, loading data, training, manuals, someone to call when it
> breaks, deciding the switch-over day. Then group them: you have just rebuilt the **six implementation
> activities** — coding, testing, installation, documentation, training, support. Land the agenda: **the
> implementation process → classifying tests → reviews without running the code → test levels and stubs.**

> 🎙️ Speaker note: Keep the board list. Every item on it maps to one session of this unit; point back to it at the
> start of S37, S38 and S39.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — The Implementation Process `[THEORY]` `[~8 min]`

[SLIDE] **Code finished ≠ system implemented. Six activities, six deliverables.**

> **Deliver:** Give the definition first. **Implementation is the SDLC phase that turns the design into a working
> system the organisation actually uses.** It has **six activities — coding, testing, installation, documentation,
> training, and support** — and each produces a deliverable you can check: the code, the test results, the
> installed system, the documents, the trained users, and a support plan. Then make four points:
> - **Coding and testing overlap.** They are not two separate stages: every defect found is fixed and re-tested,
>   again and again, until the code is stable.
> - **Installation switches the organisation** from the old system to the new one. It is an organisational
>   changeover, not just copying files to a server (S38).
> - **Documentation, training and support start BEFORE go-live**, not after complaints arrive. A help desk set up
>   after users are already angry is too late.
> - **Valacich & George** state the purpose in two parts: to **convert the design into a working system** AND to
>   **help users cope with it.** Half the job is about people.
>
> Close with the sentence for the board: **"Code finished ≠ system implemented."**

> 🖼️ Visual: `s36_impl_process.png` — **"The six implementation activities and what each delivers."** *Read left
> to right: each activity produces a deliverable you can check — that is how a manager knows implementation is
> really progressing.*

- 🇳🇵 **Local example (walk through it):** At Model College, "implementation" is a **10-week plan, not a switch.**
  Fewa Tech finishes coding and testing; the college loads 3 years of student data; the IT coordinator writes
  quick-reference cards; the accountant and clerks get hands-on training; the campus IT officer sets up a help
  desk — and **only then** does the SIS replace the register and Excel.

> ❌ **Common misconception:** *"Implementation = coding."*
> ✅ **Correction — say it out loud:** "Coding is only the **first of six activities.** A system with perfect code
> but no data loaded, no trained users and no support is **not implemented** — users will quietly go back to
> Excel."

> 🎯 **Exam-ready answer:** "Implementation is the SDLC phase in which the design is converted into a working
> information system that users actually use. It consists of six activities: coding, testing, installation,
> documentation, training and support. Deliverables include the code, the test plan and results, the installed
> system, system and user documentation, a training plan with trained users, and a user-support plan."

> 🎙️ Speaker note: ~8 min. Show the full-width process picture, then the deliverables table. Key terms:
> implementation · coding · testing · installation · documentation · training · support · deliverable.

**📊 Depth table — Implementation activities → deliverables → the SIS**

| Activity | What happens | Deliverable | In the SIS project |
|---|---|---|---|
| Coding | Programs written from design specs | Code, program docs | Fewa Tech codes the Fees module in Laravel |
| Testing | Find & fix defects before users do | Test plan, test cases, results | Late-fee rule tested at 0, 1, 20, 21 days |
| Installation | Switch from old to new system | Working system on the server | SIS live on the college server, Excel retired |
| Documentation | Write system & user documents | Manuals, design docs, help | Clerk's quick-reference card for admission |
| Training | Teach each user group its tasks | Training plan, trained users | Accountant practises eSewa reconciliation |
| Support | Help users after go-live | Help desk, FAQ, fix process | Campus IT officer runs a help desk |

*ℹ️ Read the last column top to bottom: it is the SIS project plan for the next ten weeks. If any row has no owner and no date, that activity will not happen.*

#### Concept 2 — Classifying Tests: Static vs Dynamic, Manual vs Automated `[THEORY]` `[~7 min]`

[SLIDE] **Two questions: is the code RUN? Is a PERSON or a TOOL doing it?**

> **Deliver:** Every test can be classified with **two questions.**
> 1. **Is the code executed?** **Static testing** examines code *without* running it; **dynamic testing** runs it
>    with test data.
> 2. **Who does it?** **Manual testing** is done by people; **automated testing** is done by software tools.
>
> Put the two questions together and you get a **2 × 2 grid** (Valacich & George). Point at each cell:
> - **Static + manual:** **inspections** — people read the code against a checklist.
> - **Dynamic + manual:** **walkthroughs and desk checking** — the code is "run" on paper by people.
> - **Static + automated:** **syntax checking** by the compiler or a linter.
> - **Dynamic + automated:** **unit, integration and system tests** run by test tools.
>
> Then the practical point: real projects use **all four cells.** Static checks are cheap and early; dynamic
> checks prove the program actually behaves. Tools are good at repetition; people are good at judgement.

> 🖼️ Visual: `s36_test_grid.png` — the 2 × 2 grid (static/dynamic × manual/automated) with the technique in each
> cell.

- 🇳🇵 **Local example (walk through it):** In the SIS Fees module, all four cells happen in one week. The IDE flags
  a missing semicolon (**static, automated**). Two Fewa Tech developers read the fee code line by line against a
  checklist (**static, manual**). The tester traces a 21-day-late payment on paper (**dynamic, manual**). PHPUnit
  runs the late-fee tests after every commit (**dynamic, automated**).

> ❌ **Common misconception:** *"Testing means running the program."*
> ✅ **Correction:** "Running it is only **dynamic** testing. **Static** testing — inspections and syntax checks —
> finds many defects **before the code ever runs**, and those are the cheapest defects to fix."

> 🎯 **Exam-ready answer:** "Tests are classified by two questions: whether the code is executed (static = examined
> without running, e.g. inspections and syntax checking; dynamic = executed, e.g. unit, integration and system
> tests) and whether it is done by people or tools (manual vs automated). This gives four groups: manual-static
> (inspections), manual-dynamic (walkthroughs, desk checking), automated-static (syntax checking) and
> automated-dynamic (unit, integration, system tests)."

> 🎙️ Speaker note: ~7 min. Point at each cell of the grid with an SIS example. Key terms: static testing · dynamic
> testing · manual testing · automated testing · regression test.

**📊 Depth table — Static vs dynamic testing**

| Dimension | Static testing | Dynamic testing |
|---|---|---|
| Is the code executed? | No — it is read / analysed | Yes — it runs with test data |
| When it can start | As soon as code (or a design) exists | Only when runnable code exists |
| Typical defects found | Wrong logic, missed cases, bad style, syntax | Wrong outputs, crashes, slow responses |
| Examples | Inspection, syntax check, code review | Unit, integration, system, acceptance tests |
| SIS example | Reviewer spots the late-fee cap is missing | Test: 21 days late → system shows NPR 1,050 |
| Cost per defect | Very low — found before running | Higher — needs setup, data, re-runs |

*ℹ️ Look at the SIS row: the reviewer who notices the missing cap (static) saves the college from the receipt that shows NPR 1,050 (dynamic — or worse, a parent at the counter). The same defect is cheaper the earlier it is seen.*

**📊 Depth table — Manual vs automated testing**

| Dimension | Manual | Automated |
|---|---|---|
| Who does it | A person (developer, reviewer, user) | A tool or script (PHPUnit, Selenium, compiler) |
| Speed of repeating | Slow — repeat by hand | Fast — re-run hundreds of tests in minutes |
| Good at | Judgement: usability, 'does this make sense?' | Repetition: regression after every change |
| Weakness | Tiring, inconsistent, skips steps | Only checks what it was programmed to check |
| SIS example | Accountant checks a receipt 'looks right' | Script re-runs all 8 late-fee tests nightly |
| Other Nepal example | Bank teller trying a new mobile-banking screen | Wallet app's payment API tested by scripts |

*ℹ️ Real projects use both: automate the repetitive checks, keep humans for judgement.*

#### Concept 3 — Inspections, Walkthroughs, Desk Checking & Syntax Checking `[THEORY]` `[~6 min]`

[SLIDE] **Inspect with a checklist · walk through with peers · desk-check in your head · syntax-check by tool.**

> **Deliver:** These four techniques **find defects WITHOUT a full test run.** Describe each one and say who does
> it:
> - **Inspection** — a **team** of 3–5 people with assigned roles (moderator, reader…) checks the code **against a
>   list of common errors.** It is formal: there is a checklist, a meeting, and a record of the defects found.
> - **Walkthrough** — the **author leads** a few peers through the code and they question it: "what if the student
>   pays before the due date?" Less formal than an inspection; good at finding logic and design gaps.
> - **Desk checking** — **one reviewer "plays computer"**: takes one test value and executes the code in their
>   head, line by line, writing down each variable.
> - **Syntax checking** — **automatic**: the compiler or linter catches typing and grammar errors of the language.
>   It cannot find wrong logic.
>
> Then the cost argument: Valacich & George report that inspections alone can catch a large share of all defects —
> **often quoted as 60–90%** — before any test run. Hedge it out loud: **that figure is commonly quoted, and
> figures differ by study** — but every study agrees that reviews are cheap and early.

- 🇳🇵 **Local example (walk through it):** Before the Fees module is tested, Fewa Tech holds a **45-minute
  inspection.** Checklist item 7 — *"are all limits applied?"* — makes the reader look for the NPR 1,000 cap. **It
  is missing.** Fixing it now takes 5 minutes; finding it after go-live would mean wrong receipts, angry parents,
  and refunds for every student who paid more than 20 days late.

> ❌ **Common misconception:** *"Walkthroughs and inspections are the same thing."*
> ✅ **Correction:** "An **inspection** is formal, uses a **checklist of known error types** and **assigned
> roles**; a **walkthrough** is a less formal peer review **led by the author.** Both are manual and static."

> 🎯 **Exam-ready answer:** "Inspections are formal team reviews in which participants examine code against a
> checklist of common, predictable errors; walkthroughs are peer reviews led by the author; desk checking is an
> informal technique in which a reviewer manually executes each instruction with test data; syntax checking is
> done automatically by a compiler to detect language errors. All find defects without a full program run, which
> makes them cheap."

> 🎙️ Speaker note: ~6 min. Use the late-fee code as the running sample; do the desk check on the board (21 × 50 =
> 1,050 — no cap). Key terms: inspection · walkthrough · desk checking · syntax checking · code review ·
> checklist.

**📊 Depth table — Four ways to find defects without a full test run**

| Technique | Who | How | Best at finding | SIS example |
|---|---|---|---|---|
| Inspection | Team of 3–5 with roles (moderator, reader…) | Read code against an error checklist | Common, predictable mistakes | Checklist item 'are all limits/caps applied?' |
| Walkthrough | Author + a few peers | Author explains; peers ask 'what if…?' | Logic & design gaps | 'What if a student pays before the due date?' |
| Desk checking | One reviewer | Trace code by hand with one test value | Wrong calculations | Trace 21 days: 21×50 = 1,050 — cap missing! |
| Syntax checking | Compiler / linter (tool) | Automatic on save or build | Typos, grammar of the language | Laravel build fails: undefined variable $dueDate |

*ℹ️ Valacich & George report that inspections alone can catch a large share of all defects (often quoted as 60–90%) — before any test run. Figures differ by study — treat the range as commonly quoted, not measured.*

#### Concept 4 — Test Levels: Unit, Integration, System (and Stubs) `[THEORY]` `[~8 min]`

[SLIDE] **Unit → integration → system → acceptance: small pieces first, then bigger wholes.**

> **Deliver:** Testing **climbs in levels.** Each level checks a bigger whole:
> - **Unit (module) testing** checks **one module alone**, usually by its own programmer. It finds coding errors
>   inside that module.
> - **Integration testing** **joins modules** of a program and checks they work together — usually **top-down**,
>   adding one module at a time. It finds **interface errors**: one module sends data in a form the other does not
>   expect.
> - **System testing** checks **all programs of the whole system together**, end to end — the whole SIS from
>   admission to result — including non-functional qualities such as speed under load.
> - **Acceptance testing** (S37) is the last level, done **by the users**.
>
> Then explain the **stub.** When a module calls one that is **not yet written**, programmers write a **stub** — a
> few lines of dummy code that pretend to be the missing lower module (it might just return a fixed value). The
> higher module can then be tested early, and the stub is replaced when the real module arrives.
>
> Finish with the cost rule: **the later the level at which a defect is found, the more expensive it is.** That is
> why testing starts small (unit) and early (inspections).

> 🖼️ Visual: `s36_testing_levels.png` — the V-model: each design level on the left is checked by the matching test
> level on the right.

- 🇳🇵 **Local example (walk through it):** Fewa Tech builds the Exam-form module before the Fees module is ready.
  To test it, they write a **stub** `getBalance()` that simply returns 0 or 500. The exam-form logic is
  unit-tested against both values. When the real Fees module arrives, **integration testing** replaces the stub
  and finds that the real module returns a **string "0.00"** — a defect no unit test could see.

> ❌ **Common misconception:** *"If every unit test passes, the system works."*
> ✅ **Correction:** "Units can each be correct and **still fail together** — wrong data formats, wrong order of
> calls. That's exactly why integration and system testing exist."

> 🎯 **Exam-ready answer:** "Unit (module) testing tests each module alone to find coding errors. Integration
> testing combines the modules of a program, usually top-down and incrementally, to find interface errors. System
> testing combines all programs of the system to test it as a whole. Stub testing uses a few lines of code to
> substitute for subordinate modules not yet written, so higher modules can be tested early."

> 🎙️ Speaker note: ~8 min. Walk the V: each design level is checked by the matching test level. Key terms: unit
> test · integration test · system test · stub · top-down · interface error.

**📊 Depth table — Unit vs integration vs system vs acceptance testing**

| Dimension | Unit | Integration | System | Acceptance |
|---|---|---|---|---|
| Scope | One module | Modules of one program joined | All programs of the system | Whole system vs user needs |
| Who tests | The module's programmer | Developers / tester | Tester (Fewa Tech QA) | Users (college staff) |
| Finds | Coding errors in a module | Interface errors between modules | End-to-end & non-functional errors | 'Not what we need' problems |
| Data used | Small test values | Test data across modules | Realistic test data | Simulated (alpha), real (beta) |
| SIS example | Late-fee function alone | Fees ↔ Exam-form 'dues = 0' check | Admit → pay → exam form → result | Accountant runs a real fee day |

*ℹ️ Read the "Who tests" row left to right: responsibility moves from the programmer, to the tester, to the users. Acceptance is the only level where the college, not Fewa Tech, decides.*

**📊 Depth table — SIS defects — which level catches them, and the cost if missed**

| Defect | Level that should catch it | Why that level | Cost if it reaches users |
|---|---|---|---|
| Late fee not capped at NPR 1,000 | Unit | Bug inside one function | Overcharged students, refunds |
| Fees module says 'paid'; Exam module still sees dues | Integration | Two modules disagree on data | Valid students blocked from exam |
| eSewa payment saved twice on callback retry | Integration | Fees ↔ payment gateway interface | Double charge, parent complaints |
| Result page takes 40 s with 1,800 students | System (performance) | Only visible with full load | Result-day crash, public anger |
| Receipt shows AD date, not BS date | Acceptance | Users know the rule; testers didn't | Receipts rejected by auditors |
| Admission form misses guardian's phone | Acceptance | Requirement gap, not code error | Can't SMS parents |
| Marks module crashes on a blank cell | Unit | Input handling in one module | Result processing stops |
| Admission → fee → exam form flow breaks after step 2 | System | End-to-end path | Whole admission season stalls |

*ℹ️ Pattern: the later the level, the more expensive the defect. That is why testing starts small (unit) and early (inspections).*

#### 🛠 ACTIVITY — "Which test is this?" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Classify six SIS activities — static/dynamic, manual/automated, and level**

> **Run it:** In pairs, classify each SIS activity as **static/dynamic AND manual/automated**, and name the
> **level** if it's a test run: (a) VS Code underlines an undefined variable. (b) Tester traces a 3-day-late
> payment on paper. (c) 4 developers read the marks module with an error checklist. (d) PHPUnit runs the late-fee
> function alone. (e) Tester runs admit → pay → exam form → result on test data. (f) Exam-form module tested with
> a fake `getBalance()`.
>
> **Expected answers:** (a) static, automated — syntax checking. (b) dynamic, manual — desk checking. (c) static,
> manual — inspection. (d) dynamic, automated — unit test. (e) dynamic — system test. (f) dynamic —
> unit/integration with a **STUB**.

> 🎙️ Speaker note: (e) is the one most pairs get wrong — they say "integration". Ask: does it cross ALL the
> modules from admission to result? Then it is system testing.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** Which is NOT one of the six implementation activities?
a) training  b) installation  c) ✅ **feasibility study**  d) support
*(Why: feasibility belongs to Planning (Unit 4). Implementation = coding, testing, installation, documentation, training, support.)*

**MCQ 2.** A compiler finding a missing bracket is:
a) manual-static  b) ✅ **automated-static**  c) manual-dynamic  d) automated-dynamic
*(Why: the code isn't run (static) and a tool does it (automated).)*

**MCQ 3.** Dummy code that stands in for a module not yet written is a:
a) driver  b) baseline  c) ✅ **stub**  d) patch
*(Why: a stub replaces a missing lower module so the module above it can be tested early.)*

**Discussion prompt:** *Why can two correct modules still fail when joined? Give an SIS example.*

> 🎙️ Speaker note: Best answer — the `getBalance()` story: Fees returns "0.00" as text, Exam-form expects the
> number 0, so a student with zero dues may be blocked. Each module is right on its own; the interface between
> them is wrong.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** software houses in Kathmandu and Pokhara are judged by the defects that
reach the client. Knowing **which test catches which defect** is how you keep a client like Model
College happy. In your first job you will be asked, "how was this tested?" — the answer is never just
"I ran it"; it is "inspected, unit-tested, integrated, system-tested, and accepted by users."

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Implementation = coding, testing, installation, documentation, training, support** — each with a deliverable.
2. **Tests are static or dynamic, manual or automated:** inspections, walkthroughs, desk checking, syntax checks, test runs.
3. **Levels climb from unit → integration (with stubs) → system → acceptance;** later defects cost more.

**Next session (S37):** writing a test plan and test cases (with the late-fee rule), and acceptance
testing: alpha vs beta.

---
---

# S37 — Test Plans, Test Cases & Acceptance Testing
**Lecture hour 2 of 5 (Unit 7) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Every test passed — so why is a father at the principal's door?"**

> **Deliver (≈2 min):** "A BIM student pays her semester fee **21 days late.** The SIS charges a late fee of **NPR
> 1,050.** The college rule says NPR 50 per day, **maximum NPR 1,000.** Her father brings the receipt to the
> principal. Every test Fewa Tech ran had passed — they tested **3 days** and **10 days** late."
>
> **Run a quick reaction (≈3 min):** "Which test should have existed — and how would anyone know to write it?" Let
> students guess numbers. Steer toward the answer: a test **at the boundary** — 20 days (the last uncapped day)
> and 21 days (the first capped day). Both 3 and 10 sit in the same range, so they prove the same thing twice.
> Land the agenda: **the test plan → designing test cases with partitions and boundaries → acceptance testing
> (alpha vs beta) → verification vs validation.**

> 🎙️ Speaker note: Write "3, 10" on the board and cross them out at the end of Concept 2 when you replace them
> with the eight designed values.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — The Test Plan `[THEORY]` `[~6 min]`

[SLIDE] **No plan → testers test what's easy, not what's risky.**

> **Deliver:** Define it. **A test plan is the document that says what will be tested, how, by whom, when, with
> what data, and how you will know you are finished.** The key fact is **when** it is written: **early — during
> analysis and design — from the requirements.** Testing is then planned work, not whatever the tester thinks of
> on the day. Four points:
> - A **master test plan** covers **all levels**: unit, integration, system and acceptance.
> - **Traceability:** each requirement maps to **at least one test case.** If a requirement has no test, nobody
>   has proved it works.
> - **Entry and exit criteria** say when testing can start and when it may stop — for example, "no critical
>   defects open".
> - Valacich & George: testing is **planned in analysis, done in implementation.**

- 🇳🇵 **Local example (walk through it):** Model College's contract says Fewa Tech must deliver a master test plan
  **by the end of design.** Because the plan lists *"every money rule gets boundary tests"* and *"the accountant
  signs off fee tests"*, the late-fee cap **cannot be skipped** — someone is named as responsible for it, and
  go-live is blocked until it passes.

> ❌ **Common misconception:** *"A test plan is a list of tests written after coding."*
> ✅ **Correction:** "A plan is written **early, from the requirements,** and covers scope, levels,
> responsibilities, schedule, environment and exit criteria — the individual test cases are **only one part** of
> it."

> 🎯 **Exam-ready answer:** "A test plan is a document, prepared during analysis and design from the requirements,
> that specifies the objectives and scope of testing, the test levels, the items to be tested, the approach,
> responsibilities, schedule, test environment and data, and the entry and exit criteria. It makes testing
> systematic and traceable to requirements rather than ad hoc."

> 🎙️ Speaker note: ~6 min. Walk the plan sections using the SIS. Key terms: test plan · master test plan ·
> traceability · entry criteria · exit criteria · test environment.

**📊 Depth table — Sections of the SIS master test plan**

| Section | What it states | SIS test plan entry |
|---|---|---|
| Objectives & scope | What is / isn't tested | All 6 modules; SMS gateway itself out of scope |
| Test levels | Unit, integration, system, acceptance | Unit by devs; system by tester; alpha & beta by college |
| Test items / features | Which functions & rules | Late fee, dues-zero exam rule, scholarships, BS receipts |
| Approach | Techniques used | Boundary values for every number rule; inspections on fees |
| Responsibilities | Who does what | Tester writes cases; accountant signs off fee tests |
| Schedule | When each level runs | Unit in sprints; system 3 wk; alpha 1 wk; beta 2 wk |
| Environment & data | Servers, test data | Test server copy; 200 fake students; eSewa sandbox |
| Entry / exit criteria | When to start / stop | Exit: 0 critical, ≤ 5 minor open defects; principal signs |

*ℹ️ The last row is the one managers care about: an exit criterion turns "are we done testing?" from an opinion into a rule — 0 critical, ≤ 5 minor open defects, and the principal signs.*

#### Concept 2 — Test Cases: Partitions & Boundary Values `[THEORY]` `[~8 min]`

[SLIDE] **One value per partition + both sides of every boundary + one invalid input.**

> **Deliver:** **A test case is one specific check: given this input and starting state, the system must produce
> this expected result.** Good test cases are **designed, not guessed.** Teach the method (from Sommerville) in
> four moves:
> - **Write the EXPECTED result before running** — or you will accept whatever appears on screen.
> - **Equivalence partition:** split the input into ranges where every value should behave the same. Testing one
>   value per range is enough — a second value in the same range proves nothing new.
> - **Boundary value:** test the first and last value of each partition (0|1, 20|21 days). **Bugs cluster at
>   boundaries** — `>` written instead of `>=`, a cap forgotten, a loop that stops one early.
> - **Include invalid input too** — letters, a blank — the system must reject it politely, not crash or charge
>   money.

> 🖼️ Visual: `s37_late_fee_boundaries.png` (shown with the solved problem) — the late-fee graph with the correct
> rule, the buggy line, and the chosen test values as dots.

- 🇳🇵 **Local example (walk through it):** The late-fee rule has **three partitions**: paid on time or early (fee
  0), 1–20 days late (50 × days), 21+ days late (capped at 1,000). Fewa Tech had tested 3 and 10 days — **both
  inside one partition.** Boundary analysis demands **0, 1, 20 and 21**: the 21-day test fails at once and the
  missing cap is found before any parent sees a receipt.

> ❌ **Common misconception:** *"More test cases = better testing."*
> ✅ **Correction:** "A hundred tests inside the 1–20 range all prove the **same thing.** A few well-chosen values
> — **one per partition plus each boundary** — find more defects with less effort."

> 🎯 **Exam-ready answer:** "A test case specifies a test ID, the requirement tested, pre-conditions, input or
> steps, the expected result decided in advance, and the actual result with pass/fail. Test inputs are chosen by
> equivalence partitioning (one representative value per range that should behave the same) and boundary-value
> analysis (values on and either side of each partition edge), plus invalid inputs, because defects cluster at
> boundaries."

> 🎙️ Speaker note: ~8 min. Then the template and the late-fee plot. Key terms: test case · expected result ·
> equivalence partition · boundary value · invalid input · traceability.

**📊 Depth table — Anatomy of a test case (template)**

| Field | Meaning | Example — SIS TC-06 |
|---|---|---|
| Test case ID | Unique reference | TC-06 |
| Requirement | Which rule it checks | FEE-07: late fee 50/day, max 1,000 |
| Pre-condition | State before the test | Invoice INV-2084-311 due 1 Baisakh, unpaid |
| Input / steps | What the tester does | Record payment on 22 Baisakh (21 days late) |
| Expected result | Correct output, decided in advance | Late fee = NPR 1,000 |
| Actual result | What the system did | NPR 1,050 |
| Pass / fail | Expected = actual? | FAIL → defect logged to Fewa Tech |

*ℹ️ Note the order of the rows: the expected result (NPR 1,000) is written BEFORE the actual result (NPR 1,050) is seen. That ordering is what makes TC-06 a FAIL instead of "looks fine".*

#### ✏️ SOLVED PROBLEM 1 — Write test cases for the SIS late-fee rule `[EXAMPLE]` `[~6 min]`

[SLIDE] **Write test cases for the SIS late-fee rule**

**Problem.** Rule **FEE-07**: late fee = NPR 50 per day paid after the due date, maximum NPR 1,000;
no fee if paid on or before the due date. Input = days late (whole number). Write **8 test cases**
with expected outputs, covering every partition, every boundary, and invalid input.

**Steps.**
1. **Find partitions:** A = ≤ 0 days (on time/early) → 0; B = 1–20 days → 50 × days; C = ≥ 21 days → 1,000 (cap).
2. **Find where the cap starts:** 50 × d = 1,000 → d = 20. So 20 days is the LAST value of B and 21 the FIRST of C.
3. **Boundaries to test on both sides:** 0 | 1 (A→B) and 20 | 21 (B→C). Add 19 (just inside B) to catch an off-by-one.
4. **Add one value deep inside each partition:** −5 (early) for A, 30 for C.
5. **Add one invalid input:** 'abc' (not a number) → must be rejected with an error, not crash or charge.
6. **Compute expected results with the rule** (checked in Python): −5→0, 0→0, 1→50, 19→950, 20→1,000, 21→1,000, 30→1,000.

**Worked answer.** 8 test cases: **TC-01** −5 days → 0 · **TC-02** 0 → 0 · **TC-03** 1 → 50 ·
**TC-04** 19 → 950 · **TC-05** 20 → 1,000 · **TC-06** 21 → 1,000 · **TC-07** 30 → 1,000 · **TC-08**
'abc' → error *'days must be a whole number'*. **TC-06 is the case that exposes the buggy NPR 1,050.**
(The buggy code, with no cap, gives 1,050 at 21 days and 1,500 at 30 days — so TC-07 fails too; every
value up to 20 days gives the same answer under both versions, which is why tests at 3 and 10 days
passed.)

> 🎙️ Speaker note: ~6 min. Let pairs propose values before revealing steps 3–5. Ask: "which single test would you
> keep if you could only keep one?" — TC-06.

**📊 Depth table — The 8 late-fee test cases (expected values verified in Python)**

| ID | Days late | Partition / boundary | Expected fee (NPR) | Catches… |
|---|---|---|---|---|
| TC-01 | −5 (paid early) | A — inside | 0 | Charging early payers |
| TC-02 | 0 (on due date) | A — upper boundary | 0 | '≥ 0' instead of '> 0' bug |
| TC-03 | 1 | B — lower boundary | 50 | Fee starting a day late |
| TC-04 | 19 | B — just inside upper edge | 950 | Off-by-one near the cap |
| TC-05 | 20 | B — upper boundary | 1,000 | Cap applied too early |
| TC-06 | 21 | C — lower boundary | 1,000 | Missing cap (shows 1,050) |
| TC-07 | 30 | C — inside | 1,000 | Cap not applied for long delays |
| TC-08 | 'abc' | Invalid input | Error message, no charge | Crash / garbage on bad input |

*ℹ️ Every expected value in the fourth column was computed by code from the rule, not typed by hand: min(50 × days, 1,000) for days > 0, else 0.*

> 🖼️ Visual: `s37_late_fee_boundaries.png` — **"Why those 8 values? — partitions and boundaries on the late-fee
> graph."** *Dots = chosen test values. The dashed line is the buggy code: it only separates from the correct rule
> after day 20 — so only a test at 21+ can see it.*

#### Concept 3 — Acceptance Testing: Alpha and Beta `[THEORY]` `[~7 min]`

[SLIDE] **Alpha = users + fake data in a safe place. Beta = users + real data in the real place.**

> **Deliver:** **Acceptance testing is when the USERS test the completed system to decide whether to accept it.**
> Until now Fewa Tech has tested against its own understanding; now the college tests against its real work. Two
> stages:
> - **Alpha testing** — users with **simulated data**, on a **test server**, in a controlled setting where it is
>   safe to break things. Alpha includes four special tests: **recovery** (does it recover after a forced
>   failure?), **security** (do protections work?), **stress** (what happens under extreme load — we *try* to
>   break it), and **performance** (is it fast enough on real hardware and networks?).
> - **Beta testing** — **real users, real data, in the real office.** It finds what simulations miss: real habits,
>   real names, real power cuts, real auditors.
>
> Acceptance ends with a **formal sign-off by the sponsor** — at Model College, the principal.

> 🖼️ Visual: `s37_acceptance_flow.png` — **"From the developer's tests to the users' acceptance."** *Fewa Tech's
> system test proves the SIS works as built; the college's alpha and beta tests prove it works for the college.*

- 🇳🇵 **Local example (walk through it):** **Alpha:** for one week, the accountant, admission clerk and exam chief
  use the SIS on Fewa Tech's test server with 200 fake students; testers also pull the plug mid-payment and fire
  1,800 simulated exam forms. **Beta:** for two weeks only the BIM department uses the SIS for real — and
  discovers that receipts need the **BS date** and the **college PAN** for the auditor.

> ❌ **Common misconception:** *"Beta testing means the software is unfinished and buggy."*
> ✅ **Correction:** "In systems development, beta testing is the **planned final check of a COMPLETED system**
> with real data in the real environment — it catches problems that only appear in real use."

> 🎯 **Exam-ready answer:** "Acceptance testing is testing of the completed system by its users to decide whether
> to accept it. Alpha testing is user testing with simulated data, typically in a controlled environment, and
> includes recovery, security, stress and performance testing. Beta testing is user testing with real data in the
> real user environment. Acceptance ends with a formal sign-off by the system's owner."

> 🎙️ Speaker note: ~7 min. Then the flow picture and the two tables. Key terms: acceptance testing · alpha · beta
> · recovery · security · stress · performance testing · sign-off.

**📊 Depth table — Alpha vs beta testing**

| Dimension | Alpha testing | Beta testing |
|---|---|---|
| Data | Simulated / test data | Real, live data |
| Environment | Controlled (test server) | Real user environment (actual office) |
| Who | Users, with developers close by | Real users doing real work |
| Includes | Recovery, security, stress, performance tests | Everyday use, real volumes & habits |
| Risk if it fails | Low — nothing real is harmed | Higher — real records involved |
| SIS example | Accountant enters 200 fake fee payments | BIM department uses SIS for real exam forms |
| Other example | Bank staff try a new app on a test server | Wallet app released to a small user group first |

*ℹ️ The "Risk if it fails" row explains the order: alpha first, because breaking a test server harms nobody; beta second, once the system has survived the attacks.*

**📊 Depth table — The four alpha tests — on the SIS**

| Alpha test | What it checks | SIS test | Consequence if skipped |
|---|---|---|---|
| Recovery | System recovers correctly after a forced failure | Pull the power mid-payment; is the payment saved once? | Lost or duplicate fee records |
| Security | Protection mechanisms work | Can a student open another student's marks URL? | Privacy breach, marks tampering |
| Stress | Behaviour under extreme load (tries to break it) | 1,800 students submit exam forms in the last hour | Crash on the deadline day |
| Performance | Speed across real hardware/network conditions | Result page on campus Wi-Fi and on mobile data | Slow pages; users give up |

*ℹ️ Each consequence in the last column would land on real students or real money. Alpha testing is cheap insurance against exactly those headlines.*

**📊 Depth table — SIS problems found in acceptance — alpha or beta?**

| Problem found | Found in | Why there | Consequence avoided |
|---|---|---|---|
| Payment duplicated after server restart | Alpha (recovery) | Failure forced deliberately | Double charges after a power cut |
| Student can view others' marks by changing URL | Alpha (security) | Testers attack on purpose | Privacy scandal |
| Exam-form page times out at 1,500 users | Alpha (stress) | Simulated deadline rush | Deadline-day crash |
| Receipts need BS date + college PAN number | Beta | Auditor saw real receipts | Rejected receipts at audit |
| Clerks type Nepali names; search fails on Unicode | Beta | Real names, real habits | Students 'missing' from search |
| Load-shedding hours: office works offline 2 h/day | Beta | Real office conditions | Work stops daily |
| Result page slow on mobile data in villages | Alpha (performance) | Tested on 3G profile | Parents can't see results |

*ℹ️ Pattern: alpha finds what testers can deliberately provoke (failures, attacks, load); beta finds what only real people in a real office produce (Nepali names, auditors, load-shedding).*

#### Concept 4 — Verification vs Validation `[THEORY]` `[~5 min]`

[SLIDE] **Verification: built it RIGHT? Validation: built the RIGHT thing?**

> **Deliver:** Give Sommerville's two questions and write them side by side on the board.
> - **Verification:** *"Are we building the product right?"* — does the software meet its **specification**?
>   Checked by inspections and unit, integration and system tests.
> - **Validation:** *"Are we building the right product?"* — does it meet what users **actually need**? Checked by
>   prototype reviews and acceptance (alpha/beta) tests.
>
> Then the key insight: **a system can pass verification and still fail validation** — if the specification itself
> was wrong. Both are needed: a right spec built wrongly fails, and a wrong spec built perfectly also fails. Close
> with Dijkstra's rule: **testing shows the presence of bugs, never their absence.**

- 🇳🇵 **Local example (walk through it):** The SIS passes **every verification test**: receipts are produced
  exactly as the design document describes. In beta, the college **auditor rejects them** — the design never asked
  for the BS date and the college PAN. **Verification was perfect; validation failed** because the specification
  itself was incomplete.

> ❌ **Common misconception:** *"If all tests pass, the software has no bugs."*
> ✅ **Correction:** "Passing tests only shows that **no defect was found by THOSE tests** — and only against the
> spec. Testing shows the presence of bugs, never their absence; **validation** asks whether the spec was right at
> all."

> 🎯 **Exam-ready answer:** "Verification checks that the software conforms to its specification — 'are we building
> the product right?' — using inspections and unit, integration and system tests. Validation checks that the
> software meets the users' actual needs — 'are we building the right product?' — using prototypes and acceptance
> (alpha and beta) testing. Both are required because a correctly built system can still be the wrong system."

> 🎙️ Speaker note: ~5 min. Use the comparison then the classification table. Key terms: verification · validation
> · specification · product right vs right product · Dijkstra's rule.

**📊 Depth table — Verification vs validation**

| Dimension | Verification | Validation |
|---|---|---|
| Question | Are we building the product right? | Are we building the right product? |
| Checks against | Specification / design | Users' real needs & environment |
| Typical methods | Inspections, unit, integration, system tests | Prototype reviews, alpha & beta tests |
| Done mainly by | Developers & testers | Users & customer |
| Fails when | Code doesn't match the spec | Spec doesn't match reality |
| SIS example | Late fee = 50/day, cap 1,000 as specified? | Do receipts satisfy the auditor (BS date, PAN)? |

*ℹ️ The "Fails when" row is the quickest way to tell them apart in an exam: verification fails when code ≠ spec; validation fails when spec ≠ reality.*

**📊 Depth table — SIS checks — verification or validation?**

| Check | V or V? | Why | If skipped |
|---|---|---|---|
| Inspection of fee code against spec FEE-07 | Verification | Compares code to spec | Cap bug reaches users |
| Unit test: 20 days → 1,000 | Verification | Spec value tested | Wrong fees |
| Accountant tries a real fee day in beta | Validation | Real work, real need | Unusable daily workflow |
| Clerks review admission-form prototype | Validation | Do screens fit their job? | Form rejected after go-live |
| System test: admit → pay → exam form | Verification | End-to-end vs design | Broken flow |
| Auditor checks sample receipts | Validation | Meets a real legal need | Receipts rejected |
| Security test against the access spec | Verification | Spec says 'own marks only' | Privacy breach |

*ℹ️ Rule of thumb from the "Why" column: if the check compares against a document, it is verification; if it compares against a real person's need, it is validation.*

#### 🛠 ACTIVITY — "Write the exam-form tests" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Rule EXF-02 — design the partitions, boundaries and test cases**

> **Run it:** Rule **EXF-02**: an exam form is accepted only if the student's fee dues are **exactly NPR 0.** In
> pairs: (1) find the **partitions** of "dues" (think: negative = advance paid? zero? positive?); (2) write **4
> test cases** — ID, input (dues), expected result (accept/reject); (3) say which value is the **boundary**, and
> which one you would add as **invalid input**.
>
> **Expected answer:** Partitions: dues < 0 (advance/credit) → accept; dues = 0 → accept; dues > 0 → reject.
> Boundaries: **−1 | 0 | 1.** Cases: dues −1 → accept, 0 → accept, 1 → reject, 5,000 → reject; invalid: blank dues
> → reject with message. Ask the college whether credit (−1) is really allowed — **a validation question!**

> 🎙️ Speaker note: The best moment is when a pair asks "is a negative balance even allowed?" — praise it: that is
> validation thinking, a question about the spec, not the code.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** For the rule "50/day, cap 1,000", which pair is a boundary?
a) 3 and 10  b) ✅ **20 and 21**  c) 30 and 40  d) 5 and 15
*(Why: the cap is reached at 20 days; 21 is the first capped value — bugs live at that edge.)*

**MCQ 2.** Users testing the completed SIS with SIMULATED data is:
a) beta  b) ✅ **alpha**  c) unit  d) integration
*(Why: alpha = users + simulated data in a controlled setting; beta = real data in the real place.)*

**MCQ 3.** "Are we building the right product?" is:
a) verification  b) ✅ **validation**  c) inspection  d) stub testing
*(Why: validation compares the system with real user needs, not with the spec.)*

**Discussion prompt:** *Why must the expected result be written BEFORE the test is run?*

> 🎙️ Speaker note: Answer — otherwise the tester sees NPR 1,050 on screen and thinks "seems reasonable". A
> pre-written expected value turns judgement into a comparison.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** one missed boundary — 21 days late — becomes a parent at the principal's
door. **Boundary thinking is the cheapest quality skill a developer or analyst can have.** Every bank
interest slab, every tax band, every fine schedule, every "maximum" in a Nepali business rule has
edges — and every one of those edges deserves two test cases.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **A test plan (written early)** fixes scope, levels, responsibilities, schedule, data and exit criteria.
2. **Design test cases** with partitions + boundaries + invalid input; write expected results first.
3. **Alpha = users + simulated data** (recovery, security, stress, performance); **beta = real data, real place;** verification ≠ validation.

**Next session (S38):** switching the college over — direct, parallel, pilot or phased installation,
and documenting the system.

---
---

# S38 — Installation & Documenting the System
**Lecture hour 3 of 5 (Unit 7) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Admission opens in three weeks. How do we switch?"**

> **Deliver (≈2 min):** "Admission season opens in three weeks. The SIS has passed alpha and beta. You have four
> options. **Option 1:** on Sunday morning every office switches to the SIS and the register and Excel are locked
> away. **Option 2:** run Excel and the SIS side by side for a month. **Option 3:** start with one department.
> **Option 4:** start with one module."
>
> **Run a quick vote (≈3 min):** "Which would you choose — and what will it cost if you are wrong?" Count hands
> for each option and write the vote on the board. Don't reveal an answer; you will revisit the vote at the solved
> problem. Land the agenda: **the four installation strategies → planning the installation (data, timing,
> fallback) → system vs user documentation → types of user documentation.**

> 🎙️ Speaker note: Most classes vote for Option 1 (it sounds decisive) or Option 2 (it sounds safe). Both turn out
> to be wrong for the whole SIS — that surprise is the lesson.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Four Installation Strategies `[THEORY]` `[~8 min]`

[SLIDE] **Direct = jump. Parallel = both. Pilot = one place first. Phased = one piece at a time.**

> **Deliver:** Define installation first: **installation is the organisational changeover from the old system to
> the new one.** Valacich & George name **four strategies**. For each, give how it works and its price:
> - **Direct ("cold turkey")** — the old system is switched off and the new one on, the same day, for everyone.
>   **Cheapest and fastest, but no fallback** if it fails.
> - **Parallel** — old and new **run together**; outputs are compared until users are satisfied. **Safest
>   comparison, but users do every job twice** — costly and tiring.
> - **Single-location (pilot)** — the system goes live at **one site or department first**, then the rest. Risk is
>   limited to the pilot site, and lessons are used for the others.
> - **Phased (staged)** — the system is switched over **one module or function at a time.** Each step is small,
>   but the full rollout is long and old and new must work side by side for a while.
>
> Stress the trade-off: **cost and risk pull in opposite directions.** Direct is cheap and risky; parallel is safe
> and expensive; pilot and phased sit in between. And strategies can be **combined.**

> 🖼️ Visual: `s38_installation_timelines.png` — **"The four installation strategies on a timeline."** *Grey = old
> way of working (register + Excel). Colour = new SIS. Where the bars overlap, the college pays for both.*

- 🇳🇵 **Local example (walk through it):** Model College **cannot risk direct installation** of everything three
  weeks before admission: if the SIS failed, there would be no register to fall back on. A **full parallel** run
  of all six modules would make clerks type every admission twice during the busiest month. So the college
  **phases** the rollout, with a **pilot** for the parent portal and a **short parallel run for fees.**

> ❌ **Common misconception:** *"Parallel is always safest, so always use it."*
> ✅ **Correction:** "Parallel is safest **per day** but **most expensive**: staff do double work, tired staff make
> mistakes in **both** systems, and it is impossible when the old system can't produce comparable outputs. Use it
> where the data justifies the cost — usually **money.**"

> 🎯 **Exam-ready answer:** "Installation is the organisational process of changing over from the current system to
> the new one. Direct installation switches everyone at once (cheap, high risk); parallel installation runs old
> and new together until users are satisfied (safe, costly); single-location or pilot installation tries the
> system at one site first (risk limited to that site); phased installation changes over one module or function at
> a time (small steps, long rollout)."

> 🎙️ Speaker note: ~8 min. Then the timeline picture and the tables. Key terms: installation · direct · parallel ·
> single-location / pilot · phased / staged · changeover · fallback.

**📊 Depth table — Direct vs parallel vs pilot vs phased installation**

| Strategy | How it works | Cost | Risk | Best when |
|---|---|---|---|---|
| Direct | Old off, new on, same day for everyone | Lowest | Highest — no fallback | Simple system, or old one can't run |
| Parallel | Old and new both run; outputs compared | Highest — double work | Lowest — old still works | Money/critical data; staff time available |
| Single-location (pilot) | One site/department first, then all | Medium | Low — limited to pilot site | Many similar sites or departments |
| Phased (staged) | One module/function at a time | Medium (long rollout) | Low per step | System splits into modules |

*ℹ️ Read the Cost and Risk columns together: no strategy is lowest on both. The "Best when" column is what an exam answer must use to justify a choice.*

**📊 Depth table — Installation choices — the SIS and other Nepal situations**

| Situation | Best strategy | Why | Consequence / benefit |
|---|---|---|---|
| SIS Fees module (money!) | Parallel, short (1 cycle) | Compare SIS dues with Excel | Mismatches caught before receipts go out |
| SIS overall, 6 modules, deadline | Phased | Admission first, before the season | Each step small; staff learn gradually |
| SIS parent portal | Pilot (BIM parents) | Test on one programme's parents | SMS/login issues fixed before 1,800 families |
| College notice board → SIS notices | Direct | Simple, low risk, old method trivial | Fast, cheap switch |
| A bank's new core system, 100 branches | Pilot then phased by branch | One branch proves it | Problems don't hit every branch |
| A cooperative's new savings software | Parallel for one month | Members' money at stake | Interest errors caught early |
| A hospital billing system | Phased (OPD first, then wards) | 24/7 operation can't stop | Wards keep working during changeover |
| Old server dies; nothing to fall back on | Direct (forced) | Old system can't run | Risky — extra support needed |

*ℹ️ Strategies can be COMBINED: e.g. phased by module, with a short parallel run for the money module only.*

#### Concept 2 — Planning the Installation: Data, Timing, Fallback `[THEORY]` `[~5 min]`

[SLIDE] **Load the data, pick a quiet week, keep a way back.**

> **Deliver:** **Installation is planned like a project.** Four things must be ready before the switch:
> - **Data conversion** — move the register and Excel data into the SIS tables, then **verify** it: record counts
>   and money totals must match the old source.
> - **Timing** — avoid the organisation's busiest days: admission week, the exam-form deadline and result day.
> - **Fallback (rollback)** — know exactly how to return to the old way if go-live fails: Excel templates kept
>   ready, daily SIS backups.
> - **Readiness** — trained users, printed quick-reference cards, a staffed help desk.
>
> The choice of strategy — direct, parallel, pilot or phased — is itself part of this plan.

- 🇳🇵 **Local example (walk through it):** During data conversion the IT coordinator finds **1,812 students in the
  register but only 1,797 in Excel** — 15 students had been typed only on paper. The accountant also finds **9
  opening dues** that don't match. Both are fixed before go-live; otherwise 15 students would have been unable to
  pay fees and 9 would have been wrongly blocked from exam forms.

> ❌ **Common misconception:** *"Installation = copying the software onto the server."*
> ✅ **Correction:** "Copying files takes an hour. Real installation is the **organisational changeover**:
> converting and checking data, timing, fallback, and making sure people are ready."

> 🎯 **Exam-ready answer:** "Planning installation means managing the changeover as a project: converting existing
> data into the new system and verifying it (counts, totals), timing go-live away from peak business periods,
> preparing a fallback (rollback) plan, and confirming that trained users, documentation and support are ready.
> The choice of strategy — direct, parallel, pilot or phased — is part of this plan."

> 🎙️ Speaker note: ~5 min. The checklist table, then the solved problem. Key terms: data conversion · opening
> balances · cut-over · fallback / rollback · go-live readiness.

**📊 Depth table — SIS go-live readiness checklist**

| Item | Check | Owner | If missed |
|---|---|---|---|
| Data conversion | 3 years of students loaded; record counts match Excel | IT coordinator | Students 'missing' in SIS |
| Opening balances | Each student's dues in SIS = accountant's Excel total | Accountant | Wrong dues; exam forms wrongly blocked |
| Timing | Go-live ≥ 2 weeks before admission opens | Principal | Teething problems during peak |
| Fallback plan | Excel templates kept ready; daily SIS backup | Campus IT officer | No way back if SIS fails |
| Users trained | Every clerk completed hands-on practice | IT coordinator | Errors, workarounds, Excel returns |
| Documents ready | Quick-reference card on every desk | Fewa Tech + coordinator | Help desk flooded |
| Support ready | Help-desk phone & Fewa Tech on call in week 1 | Campus IT officer | Small issues become crises |

*ℹ️ Every row has a named owner. A readiness item without an owner is the one that is still undone on go-live morning.*

#### ✏️ SOLVED PROBLEM 1 — Choose the installation strategy for the SIS go-live `[EXAMPLE]` `[~7 min]`

[SLIDE] **Choose the installation strategy for the SIS go-live**

**Problem.** Model College must go live before admission season (3–4 weeks away). Six modules:
Admission, Fees, Exam forms, Marks & Results, Notices, Parent portal. Staff: 1 admission clerk, 1
accountant, exam section, ~60 teachers. Choose a strategy, comparing **cost** and **risk**, and
justify it.

**Steps.**
1. **Score each strategy** for the WHOLE SIS on cost (staff effort, time) and risk (harm if it fails) — see the scoring table below.
2. **Direct:** cheapest, but if fees or admission fail during the season there is no fallback → risk unacceptable.
3. **Parallel (all modules):** safest, but clerks double-type every admission in peak month → cost and error risk too high.
4. **Pilot (one department):** useful for the parent portal, but Fees and Admission are college-wide — they can't be piloted per programme.
5. **Phased:** Admission first (needed first, before the season), then Fees, then Exam forms + Marks, then Parent portal → small steps.
6. **Money is special:** run Fees in parallel with Excel for ONE fee cycle and compare dues daily; then retire Excel.

**Worked answer.** **Phased installation by module** (Admission → Fees → Exam forms & Marks → Notices
& Parent portal), with a **short parallel run for Fees** (one cycle) and a **pilot of the parent
portal** with BIM parents. **Justification:** low risk per step, staff learn gradually, admission is
ready before the season, and double work is limited to the one module where money makes it worth the
cost.

> 🎙️ Speaker note: ~7 min. Revisit the class vote from the hook. Point out that the winning answer is a
> **combination** — exam answers that combine strategies with reasons score highest.

**📊 Depth table — Cost × risk scoring for the SIS go-live (1 = low, 5 = high)**

| Strategy | Cost | Risk | Fit with deadline & staff | Verdict |
|---|---|---|---|---|
| Direct (all at once) | 1 | 5 | Fast, but no fallback in admission season | Reject |
| Parallel (all modules) | 5 | 1 | Double typing in peak month; tired clerks | Reject (too costly) |
| Pilot (one department) | 3 | 2 | Fees/admission are college-wide, can't pilot | Only for parent portal |
| Phased (by module) | 3 | 2 | Admission first, ready before season | ✅ Choose |
| Phased + short parallel for Fees | 3–4 | 1–2 | Extra effort only where money is involved | ✅ Recommended |

*ℹ️ Scores are judgements, not formulas — exam answers earn marks for the REASONS (cost, risk, deadline, users), not the numbers.*

#### Concept 3 — System Documentation vs User Documentation `[THEORY]` `[~6 min]`

[SLIDE] **System docs = how it WORKS. User docs = how to USE it.**

> **Deliver:** Two kinds of documentation, for two different audiences:
> - **System documentation** describes **how the system works** — its design, code and structure — for the people
>   who will **maintain** it: developers and IT staff. Its purpose is to let someone change the system safely
>   later. It is either **internal** (comments and listings inside the code) or **external** (DFDs, E-R diagrams,
>   data dictionary, design specs — exactly what students produced in Units 5–6).
> - **User documentation** describes **how to use the system to do a job**, for the people who operate it —
>   clerks, accountant, students, parents. It is written in plain, task-based language with screenshots.
>
> One rule for both: **they must be updated with every change**, or they become misleading — and a wrong document
> is worse than none.

> 🖼️ Visual: `s38_documentation_tree.png` — documentation splits into system (internal / external) and user
> documentation, with examples under each branch.

- 🇳🇵 **Local example (walk through it):** **Two years after go-live, Fewa Tech's lead developer leaves.** A new
  developer must change the scholarship rule. Because the SIS has an up-to-date E-R diagram, data dictionary and
  commented fee code (**system documentation**), it takes **two days.** The accountant meanwhile learns the new
  rule from a one-page update to her user guide (**user documentation**).

> ❌ **Common misconception:** *"Documentation = the user manual."*
> ✅ **Correction:** "That's only **user** documentation. **System** documentation — design models, data
> dictionary, code comments — is what lets a future developer maintain the system, and it is a big factor in
> maintenance cost (S40)."

> 🎯 **Exam-ready answer:** "System documentation is detailed information about a system's design, inner workings
> and functionality, intended for developers and maintainers; it is internal (code comments, compiler-generated
> listings) or external (DFDs, E-R diagrams, design specifications, data dictionary). User documentation is
> written or visual information about an application system, how it works and how to use it, intended for end
> users."

> 🎙️ Speaker note: ~6 min. Point out that their Unit 5–6 diagrams ARE system documentation. Key terms: system
> documentation · internal · external · user documentation · data dictionary · audience.

**📊 Depth table — System documentation vs user documentation**

| Dimension | System documentation | User documentation |
|---|---|---|
| Audience | Developers, maintainers, IT staff | End users: clerks, accountant, students, parents |
| Answers | How does the system work inside? | How do I do my task with it? |
| Forms | Code comments, DFDs, E-R diagrams, data dictionary, specs | Manuals, quick-reference cards, tutorials, online help |
| Written in | Technical language & models | Plain, task-based language with screenshots |
| Needed for | Maintenance, fixing, extending | Training, daily use, support |
| SIS example | E-R diagram of FEE_INVOICE & PAYMENT | 'How to issue a receipt' one-page card |

*ℹ️ The "Audience" row decides everything else: who reads it determines the language, the form, and when it is needed.*

#### Concept 4 — Types of User Documentation `[THEORY]` `[~5 min]`

[SLIDE] **Match the document to the moment: learning, doing, looking up, or changing.**

> **Deliver:** Different users need different documents at different moments. Valacich & George list the main
> types:
> - **Reference guide** — every function in detail; for looking something up.
> - **Quick-reference card** — the few most common tasks on one page; kept on the desk.
> - **User's guide / tutorial** — step-by-step learning of one role's main tasks.
> - **Release description** — what is new or changed in a version.
> - **System administrator's guide** — how to install, back up and manage users.
> - **Acceptance sign-off** — the formal record that users accept the system.
>
> Today much of this is delivered as **online help, FAQs and short videos** — but the types and their purposes are
> the same.

- 🇳🇵 **Local example (walk through it):** The SIS help desk logs **40 calls in week 1**; **25** are "how do I
  issue a receipt?". The IT coordinator prints a **quick-reference card** for the fee counter and adds a
  **2-minute video** to the student portal. Calls in week 2 drop to **12** — documentation matched to the moment
  did the support work.

> ❌ **Common misconception:** *"One big manual is enough documentation."*
> ✅ **Correction:** "Nobody reads a 120-page manual at a busy fee counter. Users need a **quick-reference card**
> for daily tasks, a **tutorial** for learning, a **reference guide** for rare tasks, and **release notes** when
> things change."

> 🎯 **Exam-ready answer:** "User documentation types include the reference guide (complete description of
> functions), quick-reference guide (essential commands on a card), user's guide or tutorial (step-by-step for
> typical tasks), release description (what is new in a version), system administrator's guide (installation and
> administration) and acceptance sign-off (formal user acceptance); today much of it is delivered as online help,
> FAQs and videos."

> 🎙️ Speaker note: ~5 min. Ask which document each SIS user would actually open. Key terms: reference guide ·
> quick-reference guide · user's guide · release description · administrator's guide · acceptance sign-off.

**📊 Depth table — Types of user documentation — with the SIS**

| Document | Purpose | Main reader | SIS example |
|---|---|---|---|
| Reference guide | Complete description of every function | Power users, help desk | Full SIS manual (all 6 modules) |
| Quick-reference guide | Common tasks on one page | Daily users | 'Issue a fee receipt in 4 steps' card |
| User's guide / tutorial | Step-by-step learning for a role | New users | Accountant's guide: daily eSewa reconciliation |
| Release description | What's new or changed in a version | All users | 'v1.2: scholarships now reduce invoices' |
| System administrator's guide | Install, back up, manage users | Campus IT officer | Nightly backup & user-account steps |
| Acceptance sign-off | Formal record that users accept | Principal, Fewa Tech | Signed after beta, before go-live |
| Online help / FAQ / video | Help inside the screen, any time | Students & parents | 'How do I pay by Khalti?' 2-min video |

*ℹ️ Read the "Main reader" column: no single document serves everyone. The campus IT officer and a parent need completely different pages.*

#### 🛠 ACTIVITY — "Plan the switch" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Model College adds a LIBRARY module — plan its installation**

> **Run it:** Groups of 3. Scenario: Model College adds a **LIBRARY module** (2,000 books, 1 librarian, issued
> books in a paper register). (1) Choose an installation strategy and give **ONE cost reason** and **ONE risk
> reason**. (2) List **2 items to convert and verify** (data), and the best week to go live. (3) Name the **ONE
> user document** the librarian needs on day 1.
>
> **Reasonable answer:** **direct installation during a semester break** (simple module, one user, low risk) after
> converting book records and currently-issued loans, checking counts against the register; or a short parallel
> week if loans are many. Day-1 document: a **quick-reference card** for issue/return.

> 🎙️ Speaker note: This activity is designed so that **direct** is a defensible answer — it shows students that no
> strategy is always wrong.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** Running Excel and the SIS together and comparing outputs is:
a) direct  b) ✅ **parallel**  c) pilot  d) phased
*(Why: parallel = old and new both run, outputs compared.)*

**MCQ 2.** Switching the Admission module first, then Fees, then Exams is:
a) direct  b) parallel  c) single-location  d) ✅ **phased**
*(Why: phased = one module/function at a time; pilot = one site/department at a time.)*

**MCQ 3.** An E-R diagram kept for future developers is:
a) user documentation  b) ✅ **external system documentation**  c) a release description  d) a quick-reference card
*(Why: it explains how the system works, for maintainers, and lives outside the code.)*

**Discussion prompt:** *When is direct installation actually the right choice?*

> 🎙️ Speaker note: Good answers — a simple, low-risk system (the notice board, the library); a semester break with
> time to recover; or when the old system can't run at all (a dead server — then direct is forced and extra
> support is needed).

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** many failed go-lives in Nepal — new billing, new attendance, new records
systems — were **technically fine but switched on at the wrong time, the wrong way, with no
fallback.** As the person between the software firm and the office, you will be the one asked "when
do we switch, and how?" — and the right answer is a strategy plus a reason.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Installation:** direct (cheap, risky), parallel (safe, costly), pilot (one site first), phased (one module at a time).
2. **Plan it:** convert & verify data, time it away from peak days, keep a fallback, confirm readiness.
3. **System docs explain how it works** (for maintainers); **user docs explain how to use it** (for users).

**Next session (S39):** training and supporting users, and why implementations fail even when the
software works.

---
---

# S39 — Training & Supporting Users; Why Implementation Fails
**Lecture hour 4 of 5 (Unit 7) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Nothing is broken in the code. So what failed?"**

> **Deliver (≈2 min):** "Six months after go-live, the SIS works perfectly in every test. Yet the **accountant
> still keeps fees in Excel** 'just in case', **teachers email marks** to the exam section instead of entering
> them, and **parents call the office** instead of using the portal. Nothing is broken in the code."
>
> **Run a quick reaction (≈3 min):** "So what failed — and whose job was it to prevent it?" Collect causes on the
> board, then sort them into three columns: **training** (they never learned it), **support** (no one helped when
> they got stuck), and **organisational issues** (nobody made them stop using Excel; they didn't want to). Land
> the agenda: **training users → supporting users → why implementation fails → factors in success.**

> 🎙️ Speaker note: Students usually blame the users ("they're lazy"). Push back: every cause on the board was
> something the project could have planned for.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Training Users: What and How `[THEORY]` `[~7 min]`

[SLIDE] **Train each role for its own tasks, on real screens, just before go-live.**

> **Deliver:** **Training gives each user group the skills to do its own job with the new system.** Topics range
> from using the system itself, to general computer and IS concepts, organisational procedures, and — for IT staff
> — system management and installation. Then the methods (Valacich & George), one line each:
> - **Resident expert** — one trained colleague in each office who helps others on the job.
> - **Instructor-led classes** — a trainer teaches a group in a lab.
> - **E-learning** — self-paced online lessons and videos.
> - **Blended learning** — a short class + practice + video/online help afterwards.
> - **Software help** — tooltips, help screens and guided tours inside the application.
> - **External (vendor) training** — the developer trains the trainers.
>
> Three rules make training work: **train by ROLE** (the accountant needs reconciliation, not exam-form setup);
> **train on the real screens with practice data**; and **train close to go-live**, because people forget what
> they don't use within days.

- 🇳🇵 **Local example (walk through it):** Fewa Tech first trains the **campus IT officer** and one **resident
  expert per office** (train-the-trainer). One week before Admission goes live, the clerk practises **20 fake
  admissions** in the lab. Teachers get a **1-hour class plus a 3-minute marks-entry video.** Students and parents
  get **only a video and in-app help** — they use one or two screens.

> ❌ **Common misconception:** *"One big training session for everyone before go-live is enough."*
> ✅ **Correction:** "Different roles need different skills, and people forget what they don't use within days.
> **Train by role, close to use, with practice and a refresher** (video, help, resident expert)."

> 🎯 **Exam-ready answer:** "Training prepares users to use the new system in their jobs. Topics include use of the
> system, general computer and IS concepts, organisational procedures, IS management and installation. Methods
> include resident experts, instructor-led classroom training, e-learning and distance learning, blended learning,
> software help components and external (vendor) training. Effective training is role-based, hands-on and timed
> close to go-live."

> 🎙️ Speaker note: ~7 min. Then methods table and the solved training plan. Key terms: training · resident expert
> · instructor-led · e-learning · blended learning · train-the-trainer.

**📊 Depth table — Training methods compared**

| Method | How it works | Strength | Weakness | SIS fit |
|---|---|---|---|---|
| Resident expert | Trained colleague helps others on the job | Help is next door, in context | Expert's own work suffers | One power user per office |
| Instructor-led class | Trainer teaches a group in a lab | Hands-on, questions answered | Fixed time; forgotten if not used | Clerks & accountant, 1 week before |
| E-learning / video | Self-paced online lessons | Any time, repeatable, scales | Low engagement, no questions | Students & parents (portal) |
| Blended | Class + practice + online refresher | Best retention | More planning effort | Teachers' marks entry |
| Software help | Help, tooltips, guided tours in the app | At the moment of need | Only for simple tasks | Every screen |
| External / vendor | Fewa Tech trains the trainers | Experts in the system | Cost; may ignore local practice | Campus IT officer |

*ℹ️ Read the "SIS fit" column: depth of training follows depth of use. Heavy daily users get a lab; light users get a video.*

#### ✏️ SOLVED PROBLEM 1 — Plan training for every SIS user group `[EXAMPLE]` `[~6 min]`

[SLIDE] **Plan training for every SIS user group**

**Problem.** Plan SIS training for Model College: admission clerk, accountant, exam section, ~60
teachers, ~1,800 students, parents, campus IT officer, principal. For each group give the **needs,
method and timing.** Budget is limited; go-live is phased (Admission → Fees → Exams).

**Steps.**
1. **List groups and what each actually DOES** in the SIS (tasks, not modules).
2. **Rank by depth:** heavy daily users (clerk, accountant, exam section) need hands-on practice; light users need short help.
3. **Match the method:** deep → instructor-led lab + resident expert; wide & light → video + in-app help.
4. **Time it to the phase:** train each group just before ITS module goes live (not all on day 1).
5. **Plan support after training:** quick-reference card, help desk, refresher.

**Worked answer.** **Clerk & accountant:** hands-on lab (3–4 h each) 1 week before their module +
quick-reference card + resident expert. **Exam section:** lab before exam-form phase. **Teachers:** 1-h
blended class + video before marks entry. **Students & parents:** 3-min videos + in-app help + FAQ.
**Campus IT officer:** vendor (Fewa Tech) admin training first. **Principal:** 30-min dashboard demo.
The full plan is in the table below.

> 🎙️ Speaker note: ~6 min. Ask why the campus IT officer is trained FIRST — because he becomes the first line of
> support for everyone trained after him.

**📊 Depth table — SIS training plan by user group**

| User group | What they need | Method | When |
|---|---|---|---|
| Campus IT officer | Admin, backups, user accounts, first-line fixes | Vendor training by Fewa Tech | First — 3 weeks before go-live |
| Admission clerk | Admit student, edit records, print ID | Hands-on lab (4 h) + resident expert | 1 week before Admission phase |
| Accountant | Invoices, receipts, eSewa/Khalti reconciliation | Hands-on lab (4 h) + quick-ref card | 1 week before Fees phase |
| Exam section | Exam forms, dues check, marks import, results | Hands-on lab + tutorial guide | Before Exam-form phase |
| Teachers (~60) | Enter & submit marks | 1-h blended class + 3-min video | Before first marks entry |
| Students (~1,800) | Pay fees, fill exam form, view results | Video + in-app help + FAQ | At each phase launch |
| Parents | Log in, view dues & results | Short video, SMS link, FAQ | With the parent-portal pilot |
| Principal | Dashboards, approvals | 30-min one-to-one demo | Before Admission phase |

*ℹ️ Read the "When" column top to bottom: training follows the phased go-live from S38, so nobody is trained weeks before they can use what they learned.*

#### Concept 2 — Supporting Users After Go-Live `[THEORY]` `[~6 min]`

[SLIDE] **Self-help first, help desk next, experts and vendor last.**

> **Deliver:** **User support is ongoing help after training:** answering questions, solving problems and passing
> real defects to developers. Present it as tiers, cheapest first:
> - **Automated support** — online help, FAQs, knowledge bases and videos answer **repeated questions cheaply, any
>   time.**
> - **Help desk** — **a single place to call**; it logs and tracks every problem so nothing is lost.
> - **Information center / power users** — internal experts who help people use the system **better**, not just
>   fix problems.
> - **Vendor support (Fewa Tech)** — bugs, code changes and server problems — **the last tier.**
>
> The point of tiers: simple questions are solved cheaply near the user; only real problems climb to expensive
> experts.

> 🖼️ Visual: `s39_support_tiers.png` — the support tiers from self-help at the base to the vendor at the top, with
> the kind of question each tier handles.

- 🇳🇵 **Local example (walk through it):** In exam-form week, **300 students call the office** asking "why was my
  form rejected?". The answer is almost always "you still have dues". The IT coordinator adds an **FAQ entry** and
  makes the rejection message say *"Rejected: NPR 2,500 dues — pay at the counter or by eSewa"*. **Calls drop to
  20**, which the help desk handles.

> ❌ **Common misconception:** *"Support means the developer fixes bugs."*
> ✅ **Correction:** "Most support calls are **not bugs** — they are 'how do I…?' or 'why did it…?'. Those belong
> with **self-help and the help desk;** only real defects should go to the vendor."

> 🎯 **Exam-ready answer:** "User support is the ongoing assistance given after training. It includes automated
> support (online help, FAQs, knowledge bases, videos), a help desk that is the single point of contact for
> logging and resolving problems, an information center or power users who help others use systems effectively,
> and vendor support for defects and changes. A tiered approach resolves simple questions cheaply and escalates
> only real problems."

> 🎙️ Speaker note: ~6 min. Key terms: user support · help desk · information center · knowledge base · automated
> support · escalation.

**📊 Depth table — Support options — what each does in the SIS**

| Support option | What it is | SIS example | Best for |
|---|---|---|---|
| Online help / tooltips | Help inside the screen | '?' icon on the fee-receipt screen | Simple 'how do I' questions |
| FAQ / knowledge base | Searchable answers to common questions | 'Why is my exam form rejected?' → dues | Repeated questions |
| Video tutorials | Short task videos | 'Pay by Khalti in 3 steps' | Students & parents |
| Help desk | Person + ticket log for problems | Campus IT officer, ext. 105 | Problems that need a person |
| Information center / power users | Experts who help others use it well | Resident expert in accounts office | Better, faster use |
| Vendor support | Developer fixes & changes | Fewa Tech support contract, 4-h response | Defects, server issues |

*ℹ️ The "Best for" column is the escalation rule: start at the top row and move down only when the question needs a person, an expert, or a code change.*

#### Concept 3 — Why Implementation Fails: Organisational Issues `[THEORY]` `[~7 min]`

[SLIDE] **Working software + unwilling people = failed system.**

> **Deliver:** **Implementation is an organisational change, not only a technical one.** Start from the
> conventional wisdom (Valacich & George): success needs **management support** and **user involvement.** Then add
> the research twist: **involvement alone does not guarantee success** — users must also be **committed to the
> project and to the change** it brings. Four points:
> - **Management support:** leaders visibly back the system and provide resources.
> - **User commitment:** users want the system to succeed and accept new ways of working.
> - **User involvement helps** when users have a **real say and a real stake** — not token meetings.
> - **Resistance is normal:** people fear losing **skills, status, control or jobs.** Treat it as a predictable
>   problem to manage, not as bad behaviour.

- 🇳🇵 **Local example (walk through it):** Six months in, the SIS is used for admission but **not for fees.** The
  cause isn't code: the accountant was **never asked about the receipt design** and Excel was **never officially
  retired.** The principal announces *"From Magh 1, only SIS receipts are valid"*, the accountant redesigns the
  receipt with Fewa Tech, and Excel use stops within a month.

> ❌ **Common misconception:** *"If the system is good, people will use it."*
> ✅ **Correction:** "Many technically excellent systems fail because of **management, commitment and resistance.**
> Use is decided by people's **attitudes and incentives**, not only by software quality."

> 🎯 **Exam-ready answer:** "Implementation can fail even when the software works, because it is an organisational
> change. Key organisational issues are management support, user commitment to the project and to the change, and
> meaningful user involvement. Users may resist because they fear losing skills, status, control or jobs;
> resistance is reduced by involvement, clear management direction, training and early benefits."

> 🎙️ Speaker note: ~7 min. Then failure cases and the resistance table. Key terms: organisational change ·
> management support · user commitment · user involvement · resistance to change.

**📊 Depth table — Why implementations fail — cases and lessons**

| Case | Organisational cause | Consequence | What would have helped |
|---|---|---|---|
| SIS: accountant keeps Excel 'just in case' | No commitment to the change; Excel never retired | Two records, mismatched dues | Principal sets SIS as the only official record |
| SIS: teachers email marks | Not involved; marks screen 'slower' | Exam section retypes marks | Involve teachers in design; show time saved |
| Biometric attendance installed in an office | Staff saw it as surveillance | Devices 'broken', bypassed | Explain purpose; involve staff reps |
| Hospital billing system | No training for night staff | Paper bills at night; revenue lost | Role-based training for every shift |
| Cooperative's new savings software | Board didn't back it; manager resisted | Project abandoned after 4 months | Visible management support |
| Municipality e-ward system | Unrealistic promise: 'no more queues' | Citizens disappointed, distrust | Realistic expectations from day 1 |
| College library system | Librarian lost control of 'her' register | Quiet resistance, slow adoption | Give her ownership & a role |

*ℹ️ Not one row in the "Organisational cause" column is a coding error. Every fix in the last column is a people decision — ownership, training, a clear instruction from the top.*

**📊 Depth table — Resistance to the SIS — who, why, and the response**

| Stakeholder | Why they may resist | Response that works |
|---|---|---|
| Accountant | Fears errors in money; Excel is 'hers' | Short parallel run; she signs off fee tests |
| Admission clerk | Fears being replaced | Show the job shifts to student service; train first |
| Teachers | Marks entry feels like extra work | Show it removes re-checking; 3-min video |
| Exam section chief | Loses control of result preparation | Gets approval rights in the SIS workflow |
| Parents | Not comfortable online | SMS link, FAQ, phone help desk |
| Senior staff | 'The old way worked for 20 years' | Principal states the change clearly; early wins shown |

*ℹ️ Each response gives the resisting person something — control, a role, time saved, a safety net. Resistance falls when the change stops looking like a loss.*

#### Concept 4 — Factors in Implementation Success `[THEORY]` `[~6 min]`

[SLIDE] **Success = people USE it + people LIKE it.**

> **Deliver:** How do we know an implementation succeeded? Valacich & George measure it with **two things: system
> use** (do people actually use it?) and **user satisfaction** (are they happy with it?). Then the drivers of
> both:
> - **Management support** — leaders back it visibly.
> - **Commitment** — to the **project** (want it to work) and to **change** (accept new ways, retire the old
>   ones).
> - **Planning & realistic expectations** — clear scope and schedule; users know what the system will and won't
>   do.
> - **Personal stake** — the system helps *my* job.
> - **User characteristics & attitudes** — skills, age, experience, attitude to technology.
> - **System characteristics** — easy, reliable, relevant to the user's job.
>
> Contrast with project success: on time and on budget is **project** success; **implementation** success is use +
> satisfaction.

> 🖼️ Visual: `s39_success_factors.png` — "SUCCESS = system USE + user SATISFACTION" in the centre, surrounded by
> the factors that feed it.

- 🇳🇵 **Local example (walk through it):** The college measures SIS success after one term: **100% of admissions
  and 95% of fee receipts** go through the SIS (use), and a staff survey scores **4.1 / 5** (satisfaction). The
  two weak spots — teachers' marks entry and parent logins — are traced to **user characteristics** (senior
  teachers, parents with low digital skills) and get targeted training and SMS help.

> ❌ **Common misconception:** *"Success = delivered on time and within budget."*
> ✅ **Correction:** "That is **project** success. **Implementation** success means the system is actually **used**
> and users are **satisfied** — a system delivered on time that nobody uses has failed."

> 🎯 **Exam-ready answer:** "Implementation success is measured by system use and user satisfaction. Factors that
> influence it include management support, user commitment to the project and to change, the extent of project
> definition and planning, realistic user expectations, the user's personal stake, system characteristics (ease of
> use, reliability, relevance), user characteristics and attitudes, and organisational support such as training
> and help."

> 🎙️ Speaker note: ~6 min. Key terms: implementation success · system use · user satisfaction · commitment ·
> realistic expectations · personal stake.

**📊 Depth table — Success factors — evidence in the SIS**

| Factor | What it means | SIS evidence | If missing |
|---|---|---|---|
| Management support | Leaders back it visibly | Principal attends sprint reviews | Staff treat it as optional |
| Commitment to project | Users want it to work | Accountant signs off fee tests | Passive or hostile users |
| Commitment to change | Old ways are retired | Excel officially stopped from Magh 1 | Two parallel record systems |
| Definition & planning | Clear scope, schedule, roles | Phased plan; go-live before admission | Scope creep, late go-live |
| Realistic expectations | Users know limits | 'SMS may be late during load-shedding' | Disappointment, distrust |
| Personal stake | System helps MY job | Clerk saves 2 h/day typing | 'Not my system' |
| User characteristics | Skills, age, attitude | Extra session for senior teachers | Some users silently opt out |
| System characteristics | Easy, reliable, relevant | Receipt in 4 clicks; 99% uptime | Users return to Excel |

*ℹ️ Use the "If missing" column as a diagnostic: when you see the symptom on the right in a real office, look for the missing factor on the left.*

#### 🛠 ACTIVITY — "Rescue the parent portal" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Only 12% of parents have ever logged in. Diagnose and fix.**

> **Run it:** Situation: 3 months after launch **only 12% of parents** have ever logged in to the SIS parent
> portal. In pairs: (1) list **THREE likely causes**, using the success factors (stake, characteristics,
> expectations, support…); (2) for each cause, propose **ONE action** (training, support, or organisational); (3)
> say how you'd **MEASURE** whether it worked.
>
> **Expected answer:** Causes — **no personal stake** (they never needed to log in), **low digital skills**, **no
> one told them it exists**, **login by email** when many parents only use phones. Actions — send dues/result
> alerts **by SMS with a login link**, a **2-min Nepali video**, a **phone help desk**, **OTP login.** Measure — %
> of parents logged in per month, help-desk calls.

> 🎙️ Speaker note: Reward pairs that measure. "We made a video" is an action; "logins rose from 12% to 40%" is
> evidence of success.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** A trained colleague in each office who helps others is a:
a) help desk  b) ✅ **resident expert**  c) system librarian  d) vendor
*(Why: the resident expert is a trained user, inside the office, helping colleagues on the job.)*

**MCQ 2.** The single point of contact that logs and tracks user problems is the:
a) ✅ **help desk**  b) information center  c) change board  d) FAQ
*(Why: the help desk is the one number to call; it logs every problem as a ticket.)*

**MCQ 3.** Implementation success is measured mainly by:
a) lines of code  b) on-time delivery only  c) ✅ **system use and user satisfaction**  d) number of features
*(Why: a delivered system nobody uses has failed, however good the code.)*

**Discussion prompt:** *Is user involvement ALWAYS good? When can it fail to help?*

> 🎙️ Speaker note: Involvement fails to help when it is token (meetings with no real say), when the wrong users
> are involved, or when users are involved but not committed to the change.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** as a BIM graduate you'll often be **the person between the software firm and
the office staff.** Getting people to actually use a system is a skill employers pay for. The software
firm can deliver working code; only someone who understands training, support and resistance can
deliver a working **system.**

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Train by role, hands-on, close to go-live:** resident expert, class, e-learning, blended, help, vendor.
2. **Support in tiers:** self-help → help desk → information center/power users → vendor.
3. **Implementations fail for organisational reasons;** success = use + satisfaction, driven by commitment, expectations, stake.

**Next session (S40):** after go-live — maintaining the SIS: types, costs, MTBF, and controlling change.

---
---

# S40 — Maintaining Information Systems (+ Unit Capstone)
**Lecture hour 5 of 5 (Unit 7) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Was go-live the finish line — or the starting line?"**

> **Deliver (≈2 min):** "The SIS cost **NPR 28 lakh** to build. It will cost **NPR 4 lakh every year** to run and
> change — and colleges keep systems **10–15 years.** Within one month of go-live there are already **8 change
> requests** on the IT coordinator's desk: a bug, a new government rule, a feature wish, and a full disk."
>
> **Run a quick reaction (≈3 min):** "Was go-live the finish line — or the starting line?" Do the sum on the
> board: over just 5 years, 28 L to build + 5 × 4 L = 20 L after go-live, so 48 L in total and about 42% of it
> after go-live. Then: "and that's only 5 years." Land the agenda: **the maintenance process → four types → cost &
> maintainability → managing it (people, MTBF) → controlling change → tools & website maintenance → capstone.**

> 🎙️ Speaker note: The 5-year sum is the case's own numbers (computed: 20 ÷ 48 ≈ 41.7%). Keep it on the board for
> Concept 3.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — The Maintenance Process `[THEORY]` `[~6 min]`

[SLIDE] **Maintenance = a mini-SDLC, run again and again for years.**

> **Deliver:** **Maintenance is the changes made to a system after it is installed, to fix it, adapt it or improve
> it.** In Valacich & George it has **four steps**, and each mirrors an SDLC phase:
> - **Obtain maintenance requests** ≈ **planning**: users submit change requests.
> - **Transform requests into changes** ≈ **analysis**: what exactly must change?
> - **Design changes** ≈ **design.**
> - **Implement changes** ≈ **implementation**: code, test, release.
>
> The deliverable is **a new version of the system plus updated documentation.** So maintenance is a small SDLC
> repeated many times over the system's life — everything in Units 4–7 comes back, small and fast.

- 🇳🇵 **Local example (walk through it):** In month 1 the SIS receives **CR-03** from the accountant. The IT
  coordinator logs it; Fewa Tech analyses it (only the receipt template and one settings field); designs the new
  receipt; codes it; re-runs all fee tests; releases **v1.1**; and updates the accountant's quick-reference card.
  **Same SDLC phases — just small and fast.**

> ❌ **Common misconception:** *"Maintenance = fixing bugs."*
> ✅ **Correction:** "Bug-fixing (**corrective** maintenance) is only **one of four types** — and usually not the
> biggest. Most maintenance effort goes into **adapting** the system to change and adding **improvements** users
> ask for."

> 🎯 **Exam-ready answer:** "Maintenance is making changes to a system after installation to correct, adapt or
> improve it. The maintenance process mirrors the SDLC: obtaining maintenance requests (planning), transforming
> requests into changes (analysis), designing changes (design) and implementing changes (implementation). Its
> deliverables are a new version of the software and updated documentation."

> 🎙️ Speaker note: ~6 min. Key terms: maintenance · maintenance request · change request · new version ·
> mini-SDLC.

**📊 Depth table — Maintenance steps mirror the SDLC**

| Maintenance step | Matching SDLC phase | SIS example |
|---|---|---|
| Obtain maintenance requests | Planning | Accountant files CR-03: 'receipts need college PAN number' |
| Transform requests into changes | Analysis | Which tables, screens and reports does CR-03 touch? |
| Design changes | Design | Receipt layout + new field in college settings |
| Implement changes | Implementation | Code, regression test, release v1.1, update user guide |

*ℹ️ Read the middle column: it is the Unit 1 SDLC again. Students who know the SDLC already know the maintenance process — only the size changes.*

#### Concept 2 — Four Types of Maintenance `[THEORY]` `[~7 min]`

[SLIDE] **Corrective = fix · Adaptive = fit · Perfective = improve · Preventive = protect.**

> **Deliver:** Define the four types with one trigger word each:
> - **Corrective** — something is **WRONG**: repair a defect. Often urgent.
> - **Adaptive** — the **WORLD changed**: a new rule, law, operating system, browser or platform.
> - **Perfective** — users want it **BETTER**: new features, faster performance, easier screens.
> - **Preventive** — nothing is wrong **YET**: change the system to reduce future failure or cost.
>
> Then the effort picture. The classic **Lientz & Swanson** survey is **commonly quoted** as perfective ≈ 50%,
> adaptive ≈ 25%, corrective ≈ 21%, preventive ≈ 4%. **Figures differ by study** — a new or badly built system is
> corrective-heavy at first, and a stable, liked system becomes perfective-heavy because users keep asking for
> more. The lesson that survives every study: **bug-fixing is not most of maintenance.**

> 🖼️ Visual: `s40_maintenance_types.png` — "Where maintenance effort goes (classic Lientz & Swanson survey)":
> perfective ≈ 50%, adaptive ≈ 25%, corrective ≈ 21%, preventive ≈ 4%, with the on-image note that figures differ
> by study.

- 🇳🇵 **Local example (walk through it):** In month 1: the **cap bug** (corrective) is fixed within a day; the
  **new government scholarship rule** (adaptive) is scheduled before next semester's invoices; **"SMS when results
  are published"** (perfective) goes to the backlog; and Fewa Tech adds **automatic disk-space alerts**
  (preventive) after the server reached 90% full.

> ❌ **Common misconception:** *"Adaptive and perfective are the same — both add something."*
> ✅ **Correction:** "**Adaptive** is forced by a change **OUTSIDE** the system (law, TU rule, new browser);
> **perfective** is **chosen** to make the system better. Ask: did the world change, or did users just want more?"

> 🎯 **Exam-ready answer:** "Corrective maintenance repairs design, coding or implementation defects. Adaptive
> maintenance modifies the system to cope with changes in its environment, business rules or technology.
> Perfective maintenance adds new features or improves performance and usability. Preventive maintenance changes
> the system to reduce the chance of future failures. Surveys typically find perfective and adaptive work dominate
> total effort."

> 🎙️ Speaker note: ~7 min. Then comparison and the classification problem. Key terms: corrective · adaptive ·
> perfective · preventive maintenance · change request.

**📊 Depth table — Corrective vs adaptive vs perfective vs preventive**

| Type | Trigger | Goal | SIS example | Usual urgency |
|---|---|---|---|---|
| Corrective | A defect / failure | Repair the flaw | Late fee shows 1,050 instead of 1,000 | High — often immediate |
| Adaptive | Environment or rule changed | Keep it fitting | TU changes the exam-form format | Medium — before a deadline |
| Perfective | Users want more / faster | Add or improve features | Parents want result alerts by SMS | Low–medium — prioritised |
| Preventive | Risk of a future problem | Avoid future failure/cost | Add disk monitoring before it fills | Low — but cheap insurance |

*ℹ️ The "Usual urgency" column is the priority order a change board starts from — but preventive work is "cheap insurance": a full disk stops every module at once.*

#### ✏️ SOLVED PROBLEM 1 — Classify 8 SIS change requests `[EXAMPLE]` `[~6 min]`

[SLIDE] **Classify 8 SIS change requests**

**Problem.** Month 1 after go-live, the SIS has 8 change requests (CR-01 to CR-08, listed in the table
below). Classify each as **corrective, adaptive, perfective or preventive**, and say which should be
done first.

**Steps.**
1. **Ask the four questions in order:** Is something WRONG now? → corrective.
2. Did something **OUTSIDE** change (law, TU, government, technology)? → adaptive.
3. Do users want it **BETTER or MORE**? → perfective.
4. Is nothing wrong yet, but a **FUTURE** problem is likely? → preventive.
5. **Priority:** corrective defects affecting money/exams first; then adaptive with deadlines; then preventive with real risk; then perfective by value.

**Worked answer.** **Corrective:** CR-01, CR-05. **Adaptive:** CR-02, CR-07. **Perfective:** CR-03,
CR-06. **Preventive:** CR-04, CR-08. **Do first:** CR-01 (wrong fees charged now) and CR-05 (duplicate
payments) — they harm students and money today; next CR-02 (deadline-bound).

> 🎙️ Speaker note: ~6 min. Let pairs classify before revealing. CR-03 always starts an argument — use the table's
> note to settle it: classification depends on the spec.

**📊 Depth table — The 8 SIS change requests — classified**

| CR | Request | Type | Reason |
|---|---|---|---|
| CR-01 | Late fee charged NPR 1,050 for 21+ days | Corrective | Defect: cap not applied |
| CR-02 | Government adds a new district fee waiver | Adaptive | Outside rule changed |
| CR-03 | Accountant: receipts should show college PAN | Perfective | Improvement users want (not a spec error) |
| CR-04 | Server disk 90% full; add auto-cleanup of old logs | Preventive | No failure yet; avoid one |
| CR-05 | eSewa payment recorded twice on callback retry | Corrective | Defect: duplicate records |
| CR-06 | Parents want SMS when results are published | Perfective | New feature |
| CR-07 | PHP version on host reaches end of support | Adaptive | Technical environment changed |
| CR-08 | Refactor fee code + add tests before next rules | Preventive | Reduce future defects & cost |

*ℹ️ CR-03 could be argued corrective IF the original requirement had asked for the PAN — classification depends on the spec. Say which assumption you made.*

#### Concept 3 — The Cost of Maintenance & Maintainability `[THEORY]` `[~6 min]`

[SLIDE] **Every shortcut in build is paid back, with interest, in maintenance.**

> **Deliver:** **Maintenance usually costs more than development over a system's life — commonly quoted as 60–80%
> of total IS cost** (figures differ by study, but every source puts it above half). Point at the board sum from
> the hook: even the SIS's own case numbers give ≈ 42% after go-live in only 5 years, and real systems live 10–15.
> Then define the antidote: **maintainability is the ease with which software can be understood, corrected,
> adapted and enhanced** — the more maintainable the system, the lower that cost. Valacich & George's main cost
> factors:
> - **Latent defects** — unknown errors left after go-live raise corrective cost.
> - **Number of customers/users** — more users → more requests to handle.
> - **Quality of documentation** — poor system docs make every change slow.
> - **Maintenance personnel** — their skill, and whether the original builders are still there.
>
> Secondary factors: tools, software structure, and the quality of the environment.

> 🖼️ Visual: `s40_lifetime_cost.png` — **"The SIS lifetime cost — case numbers."** *Build NPR 28 L once; operate
> and change NPR 4 L every year. The longer the system lives, the larger the post-go-live share.* (On the chart:
> over 5 years, 20 L of 48 L ≈ 42% is after go-live.)

- 🇳🇵 **Local example (walk through it):** **Year 2:** the government changes scholarship rules. In **version A**
  of the SIS, fee logic is in **one well-commented service with tests** — the change takes **2 days.** In
  **version B**, the same logic is **copied into four screens with no tests or docs** — **2 weeks, plus a new
  bug.** Same change, 5× the cost: that difference is **maintainability.**

> ❌ **Common misconception:** *"Maintenance cost is about how many bugs we have."*
> ✅ **Correction:** "Bugs are only one factor. **Users, documentation, staff turnover and code structure** decide
> how expensive **EVERY** change is — including all the adaptive and perfective work."

> 🎯 **Exam-ready answer:** "Maintenance typically accounts for the majority of an information system's lifetime
> cost, often quoted as 60–80%. The main cost factors are latent defects, the number of customers for the system,
> the quality of system documentation and the maintenance personnel; secondary factors include tools, software
> structure and quality of the environment. Maintainability is the ease with which software can be understood,
> corrected, adapted and enhanced."

> 🎙️ Speaker note: ~6 min. Show the cost picture with the case numbers. Say "commonly quoted" every time you say
> 60–80%. Key terms: maintenance cost · latent defect · maintainability · documentation quality · personnel.

**📊 Depth table — Factors that drive SIS maintenance cost**

| Factor | Effect on cost | SIS example | How to keep cost down |
|---|---|---|---|
| Latent defects | More corrective work | Cap bug found after go-live | Inspections + boundary tests |
| Number of customers | More requests & support | 1,800 students + parents + staff | Self-help, FAQ, prioritising |
| Documentation quality | Slow, risky changes | No data dictionary → 2 weeks per change | Keep E-R, specs, comments current |
| Maintenance personnel | Learning time; mistakes | Lead developer leaves Fewa Tech | Docs, pair work, handover |
| Tools | Manual work is slow | No automated tests → re-test by hand | Automated tests, version control |
| Software structure | Tangled code is hard to change | Fee logic copied in 4 places | Modular design, refactoring |

*ℹ️ Valacich & George name the first four as the main factors; tools and structure are the secondary ones.*

#### Concept 4 — Managing Maintenance: People & Measuring Effectiveness `[THEORY]` `[~6 min]`

[SLIDE] **Count failures, time between them, and their types — then improve.**

> **Deliver:** Managing maintenance means deciding **who does it** and checking **whether it is working.**
>
> **Who:** maintenance staff can be organised three ways —
> - **Separate:** a dedicated team maintains systems others built.
> - **Combined:** the same people build and maintain.
> - **Functional:** IT staff sit inside the user department.
>
> **Is it working?** Effectiveness is measured by the **number of failures**, the **time between failures**, and
> the **type of failures.** The key formula: **MTBF (mean time between failures) = total operating time ÷ number
> of failures.** A **rising MTBF** means the system is becoming more reliable — maintenance is working. Two
> companion measures: **MTTR** (mean time to repair = downtime ÷ failures) and **availability** (operating time ÷
> total time).

- 🇳🇵 **Local example (walk through it):** Fewa Tech maintains the SIS under contract (**combined**) for the first
  year. The IT coordinator asks for a monthly report: how many failures, MTBF, and what kind. In month 1, 3 of 4
  failures were server/infrastructure problems — so the college's money goes to **preventive** server work, not to
  new features.

> ❌ **Common misconception:** *"Counting bugs fixed shows maintenance is going well."*
> ✅ **Correction:** "Bugs fixed measures **activity**, not **results.** The result is fewer failures and **longer
> time between them** — a rising MTBF — plus knowing **which type** of failure to attack next."

> 🎯 **Exam-ready answer:** "Maintenance personnel may be organised as a separate maintenance group, as part of the
> development group (combined), or within functional user departments, each with trade-offs between know-how,
> documentation discipline and closeness to users. Maintenance effectiveness is measured by the number of
> failures, the time between failures — mean time between failures (MTBF) = total operating time ÷ number of
> failures — and the type of failures; a rising MTBF shows improving reliability."

> 🎙️ Speaker note: ~6 min. Then the MTBF solved problem. Key terms: separate / combined / functional organisation
> · MTBF · MTTR · availability · failure type.

**📊 Depth table — Organising maintenance staff**

| Organisation | How | Advantage | Disadvantage | SIS version |
|---|---|---|---|---|
| Separate | Dedicated maintenance group | Formal docs & handover enforced | Maintainers lack builders' know-how | Campus IT team maintains after Fewa Tech |
| Combined | Developers also maintain | Know the system deeply | Docs get neglected | Fewa Tech maintains under contract |
| Functional | IT staff inside user dept | Strong stake; close to users | Limited skills & job mobility | An IT person in the accounts office |

*ℹ️ The SIS will likely move down this table over time: combined (Fewa Tech under contract) at first, then separate (campus IT team) once documentation and handover are good enough.*

**📊 Depth table — Measures of maintenance effectiveness**

| Measure | What it tells you | SIS reading | Action it triggers |
|---|---|---|---|
| Number of failures | How often the system breaks | 4 failures in month 1 | Find common causes |
| Time between failures (MTBF) | Reliability trend | 178 h in month 1 → 359 h in month 2 | Rising = fixes working |
| Type of failure | Where effort should go | 3 of 4 were server/infra problems | Preventive work on the server |
| Mean time to repair (MTTR) | How fast you recover | 2 h average downtime | Better monitoring, on-call vendor |
| Availability | % of time usable | 98.9% → 99.7% | Agree a target in the contract |

*ℹ️ The SIS readings in the third column are computed in the solved problem that follows: 712 ÷ 4 = 178 h, then 718 ÷ 2 = 359 h.*

#### ✏️ SOLVED PROBLEM 2 — Compute MTBF from the SIS failure log `[EXAMPLE]` `[~6 min]`

[SLIDE] **Compute MTBF from the SIS failure log**

**Problem.** SIS failure log, **month 1** (30 days = 720 h): F1 eSewa callback timeout — down 2 h; F2
database disk full — 1 h; F3 server crash during result upload — 3 h; F4 session bug logs all users
out — 2 h. **Month 2** (720 h): two failures, 1 h each. Compute **MTBF** (and **MTTR**,
**availability**) for each month and comment.

**Steps.**
1. Month 1 total downtime = 2 + 1 + 3 + 2 = **8 h.** Operating time = 720 − 8 = **712 h.**
2. MTBF = operating time ÷ number of failures = 712 ÷ 4 = **178 h** (≈ 7.4 days between failures).
3. MTTR = downtime ÷ failures = 8 ÷ 4 = **2 h.** Availability = 712 ÷ 720 = **98.9%.**
4. Month 2: downtime = 2 h; operating time = 718 h; MTBF = 718 ÷ 2 = **359 h** (≈ 15 days); MTTR = 2 ÷ 2 = **1 h**; availability = 718 ÷ 720 = **99.7%.**
5. Compare: MTBF roughly **doubled** (178 → 359 h) after the disk alerts and session fix — maintenance is working.

**Worked answer.** **Month 1:** MTBF = 178 h, MTTR = 2 h, availability 98.9%. **Month 2:** MTBF = 359
h, MTTR = 1 h, availability 99.7%. MTBF doubled → **reliability improved**; 3 of month 1's 4 failures
were infrastructure (callback, disk, server), so preventive work there gave the biggest gain. (Values
verified in Python.)

> 🎙️ Speaker note: ~6 min. The common student error is dividing 720 (total time) instead of 712 (operating time).
> Both appear in exams — say which one the question gives. If a question says "720 h operating", then MTBF = 720 ÷
> 4 = 180 h.

#### Concept 5 — Controlling Requests & Configuration Management `[THEORY]` `[~7 min]`

[SLIDE] **No change without a request, an approval, a baseline and a test.**

> **Deliver:** Two disciplines keep maintenance under control.
>
> **Controlling requests:** every change request is **logged and classified**; serious defects jump the queue; the
> rest are **prioritised by business value, cost and deadline — or rejected** — usually by a **change control
> board.**
>
> **Configuration management** ensures **only authorised changes are made.** The approved, tested versions of
> modules are kept as **baseline modules.** A **system librarian** controls them: a developer **checks out** a
> baseline module to change it and **checks it back in** after testing. **Build routines** assemble each release
> from the baseline. Today Git plus a CI tool plays most of this role, with a person approving merges into the
> main branch.

> 🖼️ Visual: `s40_change_flow.png` — **"From a change request to a new SIS version."** Request → log & classify →
> evaluate & prioritise (change board) → design → check out baseline → code & test (regression) → check in → build
> & release. *Today the 'system librarian' role is often played by a version-control system (Git) plus a person
> who approves merges into the main branch.*

- 🇳🇵 **Local example (walk through it):** A teacher asks a Fewa Tech developer, **over the phone**, to "quickly"
  let marks be edited after submission. **Without control**, he changes the live server — and the exam chief loses
  her lock on final marks. **Under configuration management**, the request goes to the board, is **rejected** (it
  breaks the exam rule), and no unapproved code reaches the baseline.

> ❌ **Common misconception:** *"Version control is just backup."*
> ✅ **Correction:** "Backup stores copies; configuration management controls **WHICH changes are allowed** into
> the official baseline, **who** made them, and **how a release is built** — so every SIS version can be traced
> and rebuilt."

> 🎯 **Exam-ready answer:** "Controlling maintenance requests means logging, classifying and prioritising every
> request, typically by a change control board, with serious defects handled first. Configuration management is
> the process of ensuring that only authorised changes are made to a system: approved, tested versions are kept as
> baseline modules, a system librarian controls their check-out and check-in, and build routines assemble each
> release from the baseline."

> 🎙️ Speaker note: ~7 min. Then the full flow picture. Key terms: change request · change control board ·
> configuration management · baseline module · system librarian · build routine.

**📊 Depth table — Configuration-management terms**

| Term | Meaning | SIS example |
|---|---|---|
| Change request (CR) | Formal written request for a change | CR-06: SMS when results are published |
| Change control board | Group that approves & prioritises CRs | Principal, IT coordinator, Fewa Tech lead |
| Configuration management | Ensuring only authorised changes are made | No code reaches the server without an approved CR |
| Baseline module | Approved, tested version of a module | Fees module v1.1 tagged in Git |
| System librarian | Controls check-out/check-in of baseline modules | Fewa Tech lead approves merges to main |
| Build routine | Steps that assemble a release from the baseline | Build v1.2 → test server → production |

*ℹ️ Each term maps to one step on the change-flow diagram: the CR enters, the board approves, the librarian controls the baseline, the build routine produces the release.*

#### Concept 6 — Automated Tools & Website Maintenance `[THEORY]` `[~5 min]`

[SLIDE] **Tools make change cheaper; websites never close, so plan every change.**

> **Deliver:** **Automated tools reduce maintenance effort:**
> - **CASE and modelling tools** keep designs current as the system changes.
> - **Reverse-engineering tools** recover a design (e.g. an E-R diagram) from existing code or a database.
> - **Re-engineering tools** restructure old code **without changing what it does.**
> - **Version-control and test tools** make change safe and reversible.
>
> **Web-based systems add their own duties** because they run **24/7 in public**: availability, broken links, HTML
> validation and mobile views, search registration, consistent future editions. And one practical rule: **plan
> changes in quiet hours** and show a "temporarily unavailable" page, not an error.

- 🇳🇵 **Local example (walk through it):** When the SIS PHP version must be upgraded (**adaptive**), Fewa Tech uses
  **Git** to branch, runs the **automated test suite** after every change, deploys at **11 pm on a Saturday**
  behind a *"maintenance until 6 am"* page, and checks the portal on mobile data. **Nobody notices** — which is
  what good website maintenance looks like.

> ❌ **Common misconception:** *"A website is 'done' once it's online."*
> ✅ **Correction:** "A public web system needs **continuous maintenance**: availability, broken links,
> browser/phone compatibility, security updates and planned changes outside busy hours."

> 🎯 **Exam-ready answer:** "Automated tools support maintenance: CASE tools keep design documents current,
> reverse-engineering tools create design models from existing code, re-engineering tools restructure code without
> changing its function, and version-control and test tools make change safe. Website maintenance additionally
> requires 24/7 availability, checking for broken links, HTML validation, search re-registration, consistent
> future editions and planned maintenance pages."

> 🎙️ Speaker note: ~5 min. Key terms: CASE · reverse engineering · re-engineering · version control · regression
> test · website maintenance.

**📊 Depth table — Automated maintenance tools — with the SIS**

| Tool type | What it does | SIS use | Benefit |
|---|---|---|---|
| CASE / modelling tool | Keeps diagrams & specs in sync | Update E-R when FEE_INVOICE changes | Docs stay current |
| Reverse engineering | Builds design models from code/database | Generate E-R from the live MySQL schema | Lost design recovered |
| Re-engineering / refactoring | Restructures code, same behaviour | Merge 4 copies of fee logic into 1 | Cheaper future changes |
| Version control (Git) | Tracks every change; baselines | Tag v1.1; roll back a bad release | Traceable, reversible |
| Automated tests / CI | Re-runs tests on every change | 8 late-fee tests run nightly | Regressions caught early |
| Monitoring | Alerts before failure | Disk & uptime alerts to IT officer | Higher MTBF |

*ℹ️ The "Benefit" column links back to earlier measures: monitoring raises MTBF, automated tests catch regressions, refactoring lowers the cost factor "software structure".*

**📊 Depth table — Website / web-app maintenance checklist — the SIS portal**

| Duty | Why | SIS practice |
|---|---|---|
| 24/7/365 availability | Students & parents use it any time | Deploy changes 10 pm–6 am; never on result day |
| Maintenance page | Users must know it's planned | 'SIS under maintenance until 6 am' page |
| Check broken links | Moved pages break bookmarks | Monthly link check on notices & forms |
| Validate HTML / mobile view | Works on all browsers & phones | Test on Chrome, mobile data, small screens |
| Search & re-registration | People find the portal | Keep college site & Google listing current |
| Future editions / consistency | Pages look & work the same | Shared templates; release notes for each version |

*ℹ️ The first row is the hardest constraint for a college: result day is the one day the portal must never be under maintenance.*

#### ✏️ CAPSTONE SOLVED PROBLEM — From one parent's complaint to a released fix `[EXAMPLE]` `[~5 min]`

[SLIDE] **From one parent's complaint to a released fix — the whole unit**

**Problem.** A parent complains: *"My daughter was charged NPR 1,050 late fee."* Trace what Model
College and Fewa Tech should do, **naming the Unit 7 concept at each step**, from the complaint to the
moment the fix is live and users know.

**Steps.**
1. **SUPPORT (S39):** help desk logs the call as a ticket; confirms with the receipt → defect, escalated to Fewa Tech.
2. **CONTROL (S40):** logged as CR-01, classified **CORRECTIVE**, high priority (money) — board approves at once.
3. **CONFIG. MGMT (S40):** developer checks out the baseline Fees module; adds the min(…, 1,000) cap.
4. **TESTING (S36–S37):** unit tests at 0, 1, 19, 20, 21, 30 days + 'abc'; regression suite; inspection of the change.
5. **INSTALLATION (S38):** direct install of v1.1 at night (small, tested change) behind a maintenance page; rollback ready.
6. **DOCUMENTATION & TRAINING (S38–S39):** release note; accountant briefed; refunds issued; MTBF/failure type recorded.

**Worked answer.** Help desk ticket → CR-01 (corrective, urgent) → check-out of baseline → fix →
boundary + regression tests → night-time direct install with rollback → release note, refunds,
accountant briefed → logged in failure statistics. **Every Unit 7 idea appears once:** support, change
control, configuration management, testing, installation, documentation, measurement.

> 🎙️ Speaker note: ~5 min. Cold-call one step per student. Point out that **direct** installation is right here —
> a small, tested change with a rollback — even though it was wrong for the whole SIS in S38. Strategy depends on
> the size and risk of the change.

#### 🛠 ACTIVITY — "Run the change board" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Your budget allows only THREE change requests this month**

> **Run it:** Groups of 4: **principal, IT coordinator, accountant, Fewa Tech lead.** Your budget allows only
> **THREE** of CR-01 … CR-08 this month (see the classified table). Choose the three, **in order**, and give one
> reason each (type, risk, deadline, value). Each group reads its list; compare choices.
>
> **Strong answer:** **CR-01 and CR-05** (corrective — money is wrong now), then **CR-02** (adaptive with a
> government deadline) or **CR-04** (preventive — a full disk would stop everything). Perfective wishes (CR-03,
> CR-06) wait. Draw out that the board weighs **harm, deadline and cost — not who shouts loudest.**

> 🎙️ Speaker note: The accountant role usually fights for CR-03 (PAN on receipts). Let the board argue — it is
> exactly the negotiation a real change board has.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** Updating the SIS because TU changed the exam-form format is:
a) corrective  b) ✅ **adaptive**  c) perfective  d) preventive
*(Why: the environment (a TU rule) changed — nothing was wrong with the system before.)*

**MCQ 2.** 700 operating hours, 5 failures. MTBF = ?
a) 3.5 h  b) ✅ **140 h**  c) 700 h  d) 5 h
*(Why: MTBF = operating time ÷ failures = 700 ÷ 5 = 140 h.)*

**MCQ 3.** The person/role that controls check-out and check-in of baseline modules is the:
a) help desk  b) Product Owner  c) ✅ **system librarian**  d) resident expert
*(Why: the system librarian guards the baseline under configuration management.)*

**Discussion prompt:** *Why does poor documentation raise the cost of ALL four maintenance types?*

> 🎙️ Speaker note: Because every type — fix, fit, improve, protect — starts with understanding the existing
> system. Without system documentation, that understanding must be rebuilt from the code every time.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** most BIM graduates who join software firms in Nepal **start on maintenance
of existing systems, not new builds.** Knowing how change is controlled — requests, boards, baselines,
regression tests, releases — is day-one job knowledge. The SIS will spend most of its life being
maintained; so will most of the systems you work on.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Maintenance = a mini-SDLC:** request → change → design → implement; four types: corrective, adaptive, perfective, preventive.
2. **It is most of lifetime cost** (commonly quoted 60–80%); driven by latent defects, number of users, documentation, personnel → build for maintainability.
3. **Manage it:** measure failures & MTBF; control requests; configuration management with baselines & a system librarian.

**Next unit (Unit 8):** **Object-Oriented Development** — UML and its functional, structural and
behavioural models.

---
---

# 📄 UNIT 7 — CHEAT SHEET
*One-page revision reference — what to read the night before the exam.*

| Topic | The compressed essentials |
|---|---|
| **Implementation & testing kinds (S36)** | 6 activities: coding, testing, installation, documentation, training, support. Static (not run) vs dynamic (run); manual vs automated → inspections (M-S), walkthroughs & desk checking (M-D), syntax checking (A-S), unit/integration/system tests (A-D). Levels: unit → integration (stubs) → system → acceptance. |
| **Test plans, cases, acceptance (S37)** | Test plan: scope, levels, items, approach, roles, schedule, environment, entry/exit. Test case: ID, requirement, pre-condition, input, EXPECTED, actual, pass/fail. Partitions + boundaries + invalid input (late fee: −5,0,1,19,20,21,30,'abc'). Alpha = simulated data (recovery, security, stress, performance); beta = real data, real place. Verification = built right; validation = right thing. |
| **Installation & documentation (S38)** | Direct (cheap, risky) · parallel (safe, costly) · single-location/pilot (one site first) · phased (one module at a time). Plan: data conversion & checks, timing, fallback, readiness. System docs (internal: comments; external: DFD, E-R, specs) vs user docs (reference, quick-ref, user's guide, release description, admin guide, sign-off, online help). |
| **Training, support, organisational issues (S39)** | Training methods: resident expert, instructor-led, e-learning, blended, software help, vendor. Support: self-help → help desk → information center → vendor. Success = USE + SATISFACTION; factors: management support, commitment to project & change, planning, realistic expectations, personal stake, user & system characteristics. |
| **Maintenance (S40)** | Process: request → transform → design → implement. Corrective (fix) · adaptive (fit change) · perfective (improve) · preventive (protect). Cost 60–80% of lifetime (commonly quoted; figures differ by study); factors: latent defects, # customers, documentation, personnel. MTBF = operating time ÷ failures. Change board, configuration management, baseline modules, system librarian, build routines. |

---

# 📖 UNIT 7 — GLOSSARY
*Key terms — quick reference.*

| Term | Definition |
|---|---|
| **Implementation** | SDLC phase: coding, testing, installation, documentation, training, support. |
| **Static testing** | Examining code without executing it. |
| **Dynamic testing** | Testing by executing the code. |
| **Inspection** | Formal team review of code against an error checklist. |
| **Walkthrough** | Peer review in which the author leads others through the code. |
| **Desk checking** | Manually tracing code with test data. |
| **Syntax checking** | Automatic detection of language errors by a compiler. |
| **Unit testing** | Testing one module alone. |
| **Integration testing** | Testing modules of a program together. |
| **System testing** | Testing all programs of the system together. |
| **Stub** | Dummy code standing in for a module not yet written. |
| **Test plan** | Document of scope, levels, roles, schedule, data, exit criteria. |
| **Test case** | Input + pre-condition + expected result for one check. |
| **Boundary value** | A value at or beside the edge of an input partition. |
| **Acceptance testing** | Users test the completed system to accept it. |
| **Alpha testing** | User testing with simulated data (recovery, security, stress, performance). |
| **Beta testing** | User testing with real data in the real environment. |
| **Verification / validation** | Built the product right / built the right product. |
| **Direct installation** | Switch everyone from old to new at once. |
| **Parallel installation** | Run old and new together until confident. |
| **Single-location (pilot)** | Install at one site first, then the rest. |
| **Phased installation** | Change over one module/function at a time. |
| **System documentation** | Design & code documents for maintainers (internal/external). |
| **User documentation** | Documents that show users how to use the system. |
| **Resident expert** | Trained colleague who helps others on the job. |
| **Help desk** | Single point of contact for user problems. |
| **Corrective maintenance** | Fixing defects. |
| **Adaptive maintenance** | Changing the system for a changed environment or rule. |
| **Perfective maintenance** | Adding features or improving performance. |
| **Preventive maintenance** | Changes that prevent future problems. |
| **Maintainability** | Ease of understanding, correcting, adapting and enhancing software. |
| **MTBF** | Mean time between failures = operating time ÷ failures. |
| **Configuration management** | Ensuring only authorised changes are made. |
| **Baseline module** | Approved, tested version kept under control. |
| **System librarian** | Controls check-out/check-in of baseline modules. |

---

# 📋 UNIT 7 — END-OF-UNIT QUIZ
*Use as a 15–20 min in-class quiz or a take-home review. Answer key at the end.*
*(Note: no IT 242 past paper was available — these are built from the syllabus and textbooks.)*

### Section A — Multiple Choice (1 mark each)
1. The six implementation activities include all of the following EXCEPT:
   a) installation  b) training  c) feasibility analysis  d) documentation
2. A team reading code against a checklist of common errors is:
   a) an inspection (manual, static)  b) desk checking (manual, dynamic)  c) syntax checking (automated, static)  d) a system test (automated, dynamic)
3. Testing the modules of one program together is:
   a) unit testing  b) integration testing  c) system testing  d) acceptance testing
4. Dummy code that replaces an unwritten lower-level module is a:
   a) driver  b) baseline  c) patch  d) stub
5. For the rule "NPR 50/day, maximum NPR 1,000", the key boundary pair is:
   a) 3 and 10 days  b) 20 and 21 days  c) 30 and 40 days  d) 1 and 1,000 days
6. Users testing the completed system with simulated data in a controlled setting is:
   a) alpha testing  b) beta testing  c) unit testing  d) desk checking
7. "Are we building the right product?" is the question of:
   a) verification  b) inspection  c) validation  d) configuration management
8. Running the old and the new system together and comparing outputs is:
   a) direct installation  b) single-location installation  c) phased installation  d) parallel installation
9. Switching over one module at a time (Admission, then Fees, then Exams) is:
   a) direct installation  b) phased installation  c) parallel installation  d) single-location installation
10. DFDs and E-R diagrams kept for future maintainers are:
    a) user documentation  b) a quick-reference guide  c) a release description  d) external system documentation
11. Updating the SIS because the government introduced a new fee rule is:
    a) perfective maintenance  b) preventive maintenance  c) adaptive maintenance  d) corrective maintenance
12. A system has 720 h of operating time and 4 failures. Its MTBF is:
    a) 180 h  b) 2,880 h  c) 178 h  d) 4 h

### Section B — Short Answer (2 marks each)
13. List the **six implementation activities** with **one deliverable each.**
14. Distinguish **static vs dynamic** and **manual vs automated** testing.
15. What is a **stub**, and why is it used?
16. Distinguish **alpha and beta** testing; name the **four alpha tests.**
17. Differentiate **system** and **user** documentation.
18. Define the **four maintenance types.**

### Section C — Applied (3 marks each)
19. Design test cases with **boundary values** for: "library fine NPR 10/day after 14 days, max NPR 300".
20. Choose and justify an **installation strategy** for a bank rolling out new software to 60 branches.
21. A system ran **1,440 h** with **6 failures** (total downtime **12 h**). Compute **MTBF, MTTR and availability.**

### Section D — Discussion (open-ended)
22. "**A system that passes all its tests will succeed.**" Argue using validation, training and organisational factors.

---

### ✅ Answer Key (Section A)
1-c · 2-a · 3-b · 4-d · 5-b · 6-a · 7-c · 8-d · 9-b · 10-d · 11-c · 12-a

*(Q12 note: the question gives operating time directly, so MTBF = 720 ÷ 4 = 180 h. Option (c) 178 h is the S40 solved-problem trap — that problem gave 720 h of total time, so operating time was 720 − 8 = 712 h.)*

> **Sections B–D: grade on key terms.** **Q13** — coding → code; testing → test plan, cases and results;
> installation → working system on the server; documentation → system & user documents; training →
> training plan & trained users; support → help desk / support plan. **Q14** — static = code examined
> without running (inspection, syntax check); dynamic = code executed (unit, integration, system tests);
> manual = by people, automated = by tools; credit the 2 × 2 grid. **Q15** — a few lines of dummy code
> standing in for a subordinate module not yet written, so higher modules can be tested early (e.g. a
> `getBalance()` that returns 0). **Q16** — alpha = users, simulated data, controlled setting; beta =
> users, real data, real environment; alpha tests = recovery, security, stress, performance.
> **Q17** — system docs: how it works, for developers/maintainers, internal (comments) or external (DFD,
> E-R, specs); user docs: how to use it, for end users (reference guide, quick-reference, user's guide,
> release description, admin guide, sign-off). **Q18** — corrective = fix defects; adaptive = fit a
> changed environment/rule; perfective = add features or improve; preventive = prevent future problems.
> **Q19** — partitions by days kept: ≤ 14 → 0; 15–44 → 10 × (days − 14); ≥ 45 → 300 (cap reached at 44
> days, since 10 × 30 = 300). Expected values (computed in Python): 10 → 0, 14 → 0, 15 → 10, 16 → 20,
> 43 → 290, 44 → 300, 45 → 300, 60 → 300, 'x' → error. Marks for the boundaries 14|15 and 44|45, the
> invalid input, and expected results written in advance. **Q20** — pilot at one branch, then phased
> branch by branch (as in the S38 bank row); a short parallel run for money-critical functions is a
> good addition; marks for cost/risk reasons, not the name. **Q21** — reading 1,440 h as the total
> period: operating time = 1,440 − 12 = 1,428 h; MTBF = 1,428 ÷ 6 = **238 h**; MTTR = 12 ÷ 6 = **2 h**;
> availability = 1,428 ÷ 1,440 = **99.17%**. (If a student reads 1,440 h as operating time and gets
> MTBF = 240 h, give full marks when the assumption is stated.) **Q22** — reward an argument that tests
> prove **verification**, not **validation** (the receipt/auditor story); that untrained,
> uncommitted or unsupported users bypass a working system (the Excel story); and that success is
> measured by **use + satisfaction.**

---

## ✅ Unit 7 complete (full lecturer-ready depth)
The deck is built: **IT242_Unit7.pptx** — self-contained and PDF-safe, carrying all **36 §7A depth
tables** (the running-case table plus comparison, concrete-example, scaffolding, worked-result and
scoring tables) across 5 sessions and 22 concepts, **6 solved problems** (S37 late-fee test cases, S38
installation choice, S39 training plan, S40 change-request classification, S40 MTBF, S40 capstone),
and **12 diagrams** (implementation process, test grid, testing levels V-model, late-fee boundaries,
acceptance flow, installation timelines, documentation tree, support tiers, success factors,
maintenance types, lifetime cost, change flow). This Markdown source carries those **same 36 depth
tables inline**, in deck order, so the source of truth and the deck stay in sync. Regenerate with
`/usr/bin/python3 build_unit7_pptx.py` → `IT242_Unit7.pptx` (imports `deckkit.py`); diagrams via
`/usr/bin/python3 build_unit7_images.py`. Built to **COURSE_MATERIAL_STANDARD.md**, Nepal-localised
throughout; the Model College SIS is fictional. **Next: Unit 8 — Object-Oriented Development.**
