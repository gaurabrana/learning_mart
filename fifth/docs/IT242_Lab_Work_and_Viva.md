# IT 242 — Laboratory Work Record & Viva Question Set (Instructor Copy)
### Software Design and Development · BIM 5th Semester · ProjectLibre · draw.io · Spreadsheet · XAMPP/MAMP · Penpot · draw.io UML

> 📘 Step-by-step instructions for every lab: **[IT242_Lab_Manual.md](IT242_Lab_Manual.md)** · lab-day plan: [LAB_PLAN.md](LAB_PLAN.md) · group project: [IT242_Project_Report_Guide.md](IT242_Project_Report_Guide.md) · model report: [IT242_Sample_Project_Report.md](IT242_Sample_Project_Report.md)

This is the **instructor/examiner** companion to the student docs. It lists every lab work, what the
students do, the **expected output (model answer) for the Model College part**, common mistakes, a
marking checklist, and the **viva questions with model answers**. It maps 1:1 to the 16 labs
(on 7 lab days) in [LAB_PLAN.md](LAB_PLAN.md) and to the student-facing [Lab Questions](IT242_Lab_Questions.md).

- **Running case:** the **Model College SIS** (fictional; facts in `../CASE_BIBLE.md`). Every number in
  the model answers below is the number in the lecture decks (Units 2, 4, 5, 5b, 6, 8).
- **Two passes per lab:** students first do the step on Model College (individual, in the lab report),
  then their group repeats it for **its own organisation** (goes into the group project report —
  [IT242_Project_Report_Guide.md](IT242_Project_Report_Guide.md)).
- **Tools (all free, all on Windows and Mac):** ProjectLibre · draw.io (diagrams.net desktop — also for
  UML) · LibreOffice Calc (Excel optional) · Google Forms · Penpot (or Figma free) · XAMPP on Windows /
  MAMP (free) on Mac (MySQL + phpMyAdmin).
- **Audience:** treat every student as a **complete beginner** — no one has used a PM tool or a
  diagramming tool before; assess understanding, not neatness or speed.

> **Scope decision.** The syllabus lab clause asks for (1) PM software to represent and schedule
> project plans, (2) a drawing tool for the models used in software development, and (3) a report with
> at least the analysis and design phases for a real organisation. Labs 2–4 cover (1), Labs 7–15 cover
> (2), and the group project report covers (3). Lab 5 (spreadsheet feasibility) and Lab 11 (MySQL) are
> included because the report's planning and design chapters need them; neither is a programming lab.

---

## How the lab record is kept and assessed

**Each lab-work entry in the student's report must contain:**
1. **Lab number & title**, date, student name/roll.
2. **Objective** (1–2 lines, student's own words).
3. **The diagram / file** for that lab (exported PNG or the table/plan).
4. **A screenshot of it open in the tool** on their machine, file name (with roll no.) visible.
5. **Answers to that lab's viva questions**, and one line pointing to the group's own-organisation
   version in the project report.

**Assessment (printed lab report + viva — adjust to your college's scheme):**
| Part | Weight | What it checks |
|---|---|---|
| Printed lab report (all 16 questions: diagram/file + screenshot + explanation) | 50% | Every lab documented with correct models and working screenshots |
| Viva voce (external + internal) on the report | 40% | Student can **explain their own diagrams** — the anti-copying check |
| Regularity / attendance / sign-offs | 10% | Work done across the semester, not the night before |

The **group project report and its presentation** are assessed *inside* this split, not on top of it:
the report is the subject of **Q16** (part of the 50%), and the presentation and its defence are part of
the **viva** (40%). See [Assessing the group project report and presentation](#assessing-the-group-project-report-and-presentation).

> **The viva is the real test.** A diagram can be copied; a student who actually drew it can explain
> every flow and every crow's foot, and a copied report cannot. Point at one symbol in their report and
> ask them to read it aloud in plain English — then ask them to **change** it ("activity F now takes 16
> weeks — what happens?", "add a library-fine flow and rebalance").

> **Zero-tolerance rule (state it up front):** a Model College diagram that is a **pasted image from the
> lecture slides** (not redrawn by the student in the tool) scores zero for that question — the
> screenshot of the student's own tool window with their roll-numbered file is the evidence. **One
> exception:** Q12's "before" fee-entry form may be the lecture's image, because the task is to redesign
> it; only the "after" form must be the student's own.

---

## List of Lab Works (16) → 7 lab days

| Lab | Title | Lab day | Lecture link |
|-----|-------|------|--------------|
| 1 | Set up the tools; form groups; choose your organisation | Pre-work | U1 |
| 2 | ProjectLibre I — tasks, durations, WBS, Gantt chart | Lab Day 1 | U2 S7–S8 |
| 3 | ProjectLibre II — dependencies, network diagram, critical path | Lab Day 1 | U2 S9 |
| 4 | ProjectLibre III — resources, costs, baseline, tracking | Lab Day 1 | U2 S10 |
| 5 | Spreadsheet feasibility — NPV, ROI, break-even, weighted scoring | Lab Day 2 | U4 S11, S14 |
| 6 | Requirements gathering — interview guide, questionnaire, document analysis | Lab Day 3 | U5 S16–S18 |
| 7 | draw.io I — DFD symbols & context diagram | Lab Day 3 | U5 S19 |
| 8 | draw.io II — level-0 / level-1 DFDs & balancing | Lab Day 3 | U5 S20 |
| 9 | Decision tables in a spreadsheet | Lab Day 4 | U5 S21 |
| 10 | draw.io III — E-R diagram (crow's foot) | Lab Day 4 | U5b S22–S27 |
| 11 | Normalization → relations → build tables in MySQL (XAMPP or MAMP / phpMyAdmin) | Lab Day 5 | U6 S28–S31 |
| 12 | Form & report design — wireframes | Lab Day 5 | U6 S32–S33 |
| 13 | Interface & dialogue design — dialogue diagram + clickable prototype | Lab Day 5 | U6 S34–S35 |
| 14 | UML I — use case, use-case description, activity diagram | Lab Day 6 | U8 S44–S45 |
| 15 | UML II — class, sequence, state-machine diagrams | Lab Day 6 | U8 S46–S48 |
| 16 | Finalise & present the project report; viva | Lab Day 7 | all |

> **Note on sequencing.** There is no separate lab period: the labs run as **7 lab days**, one class each,
> placed right after the unit they need (Day 1 after Unit 2, Day 2 after Unit 4, Day 3 after Unit 5, Day 4
> after Unit 5b, Day 5 after Unit 6, Day 6 after Unit 8, Day 7 presentations + viva). In class, demo the
> Model College steps; each group does the own-organisation part as homework, signed off at the next lab
> day. See `LAB_PLAN.md`.

---

# Part 1 — Setup and project planning

## Lab Work 1 — Set up the tools; form groups; choose your organisation
**Objective:** Get every tool working and pick the real organisation the group project will model.
**Students do:** Install ProjectLibre, draw.io desktop, LibreOffice Calc (Excel optional), XAMPP (Windows) / MAMP (Mac); create a
Google account for Forms and a Penpot account; form **pairs** (4 students → 2 pairs); each pair picks a different option from
[IT242_LAB_GUIDE.md](IT242_LAB_GUIDE.md) and finds a real organisation of that type they can
actually visit (a cooperative, clinic, school, hotel, hardware shop, municipality ward office); write a
1-page profile.
**Expected output (Model College):** each tool opens; XAMPP/MAMP shows MySQL running. Model profile to show the
class: *Model College, Lakeside Road, Pokhara; TU-affiliated; ~1,800 students in BIM/BBA/BBS; users:
admission clerk, accountant, exam section, teachers, students, parents; problem: admission on paper,
fees in Excel, marks in separate sheets per department — the same student is typed 3 times and dues are
found only at exam-form time.*
**Common mistakes:** choosing a huge organisation (a bank, Daraz) they cannot visit; choosing one with no
records problem; downloading XAMPP/MAMP/LibreOffice during class (bring installers on a USB/LAN share).
**Marking checklist:** ☐ 4 tool screenshots ☐ MySQL running (XAMPP/MAMP) ☐ profile names users + current problem
☐ organisation is reachable for interviews.
**Viva (model answers):**
- *Why do we model Model College first and your organisation second?* → Model College has a known correct
  answer from the lectures, so we learn the steps safely; then we apply the same steps to a real case.
- *What does an SIS do for Model College?* → Keeps one record per student for admission, fees, exam
  forms, marks/results and notices, instead of three disconnected registers and spreadsheets.
- *Name the SDLC phase this whole lab course covers.* → Mainly **analysis and design** (with planning in
  Labs 2–5) — the syllabus asks the report to include at least those phases.
- *Why did your group choose this organisation?* → (Accept any reason with a real records problem and
  access to people for interviews.)

**Practical note:** ProjectLibre runs on Java and some lab machines need it installed separately — test
one Windows and one macOS machine beforehand. draw.io desktop works fully offline, which matters in a lab with weak
internet.

## Lab Work 2 — ProjectLibre I: tasks, durations, WBS, Gantt chart
**Objective:** Enter a project plan and let the software draw the Gantt chart.
**Students do:** set the project start (1 Shrawan 2083; week 0); create 7 summary tasks from the WBS
(1 Project management, 2 Requirements, 3 Design, 4 Development, 5 Data migration, 6 Testing,
7 Training & go-live); indent the 10 activities A–J under them; type durations as `3w` etc.
**Expected output (Model College):**

| Act. | Name | Duration (wk) | PERT (o, m, p) |
|---|---|---|---|
| A | Initiate & plan project | 3 | 2, 3, 4 |
| B | Requirements determination | 7 | 5, 6, 13 |
| C | Database & system design | 5 | 4, 5, 6 |
| D | UI design & prototype | 4 | 2, 4, 6 |
| E | Admission, Fees & Notices dev | 15 | 11, 14, 23 |
| F | Exam, Results & Portal dev | 12 | 9, 12, 15 |
| G | Data migration | 6 | 3, 5, 13 |
| H | Integration & system testing | 6 | 4, 5, 12 |
| I | User training | 3 | 2, 3, 4 |
| J | Install & go-live | 2 | 1, 2, 3 |

Without links (this lab) all bars start at week 0 — that is expected and sets up Lab 3.
**Common mistakes:** typing `3` (ProjectLibre reads days) instead of `3w`; activities not indented so
summary bars don't roll up; using the most-likely value (14) for E instead of the PERT expected time
(11 + 4×14 + 23) ÷ 6 = 15.
**Marking checklist:** ☐ 10 activities with correct durations ☐ summary tasks/WBS visible ☐ Gantt
screenshot ☐ explanation of WBS.
**Viva:**
- *What is a WBS?* → A hierarchical breakdown of all project work into deliverables and, at the bottom,
  work packages small enough to estimate, assign to one owner and track.
- *How did you get 15 weeks for E?* → PERT expected time = (o + 4m + p) ÷ 6 = (11 + 56 + 23) ÷ 6 = 15.
- *Why do all bars start at week 0 right now?* → No dependencies are entered yet; the software only
  knows durations.
- *What does a Gantt chart show well and badly?* → Shows timing, overlap and progress well; shows
  dependencies poorly (that is the network diagram's job).
- *What is a milestone on a Gantt chart?* → A zero-length event drawn as a diamond — e.g. go-live.

## Lab Work 3 — ProjectLibre II: dependencies, network diagram, critical path
**Objective:** Link the tasks, let the software find the critical path, and check it by hand.
**Students do:** enter predecessors (B:A, C:B, D:B, E:C;D, F:C, G:C, H:E;F, I:E, J:G;H;I); view the
network diagram; turn on critical-path highlighting; do the forward/backward pass by hand.
**Expected output (Model College) — hand CPM must match the software:**

| Act. | Dur | ES | EF | LS | LF | Slack |
|---|---|---|---|---|---|---|
| A | 3 | 0 | 3 | 0 | 3 | 0 |
| B | 7 | 3 | 10 | 3 | 10 | 0 |
| C | 5 | 10 | 15 | 10 | 15 | 0 |
| D | 4 | 10 | 14 | 11 | 15 | 1 |
| E | 15 | 15 | 30 | 15 | 30 | 0 |
| F | 12 | 15 | 27 | 18 | 30 | 3 |
| G | 6 | 15 | 21 | 30 | 36 | 15 |
| H | 6 | 30 | 36 | 30 | 36 | 0 |
| I | 3 | 30 | 33 | 33 | 36 | 3 |
| J | 2 | 36 | 38 | 36 | 38 | 0 |

**Project = 38 weeks; critical path A-B-C-E-H-J** (3 + 7 + 5 + 15 + 6 + 2 = 38). Sum of all durations =
63 weeks — the 25-week difference is parallel work.
**Common mistakes:** E linked only to C (forgetting D) — the answer still says 38 but D's slack becomes
wrong; backward pass taking the *max* instead of the *min* of successors' LS; a holiday calendar
(Dashain) added, which moves the calendar finish date — accept it if the student explains that the
duration in working weeks is still 38.
**Marking checklist:** ☐ predecessors column ☐ network view ☐ red critical tasks A, B, C, E, H, J
☐ hand CPM table ☐ slack D1 F3 I3 G15 ☐ software = hand.
**Viva:**
- *What is the critical path?* → The longest chain of dependent activities; it sets the project length,
  and every activity on it has zero slack.
- *What is slack?* → How long an activity can be delayed without delaying the project (LS − ES).
- *Why is the project 38 weeks and not 63?* → Activities run in parallel (E, F, G from week 15); only
  the longest dependent chain counts.
- *F slips 4 weeks — what happens?* → F has 3 weeks' slack, so the project slips by 1 week, to **39**.
  **(Key live question.)**
- *G slips 10 weeks — what happens?* → Nothing to go-live; G has 15 weeks' slack.
- *Why does E start at week 15, not 14?* → It needs both C (ends 15) and D (ends 14); it starts at the
  **later** finish.

## Lab Work 4 — ProjectLibre III: resources, costs, baseline, tracking
**Objective:** Cost the plan, freeze it as a baseline, and track reality against it.
**Students do:** build the resource sheet; assign resources; enter costs so the plan totals NPR 28 lakh;
fix one over-allocation by levelling; save a baseline; enter week-20 actuals and read the forecast.
**Expected output (Model College):**
- Resource sheet: PM (50%), systems analyst, senior developer/Scrum Master, developers 1–4, tester, IT
  coordinator (30%), server & receipt printer (material/cost).
- Cost roll-up: planning study 50,000 (A) · Fewa Tech contract 20,00,000 (B–F, H) · data conversion
  1,50,000 (G) · training 1,50,000 (I) · server 3,50,000 (J) · site preparation 1,00,000 (J) =
  **NPR 28,00,000**.
- Levelling: Developer 4 on F and G from week 15 shows 200%; move G to weeks 22–27 (inside its 15 weeks'
  slack) — go-live stays at 38.
- Tracking at **week 20**: C finished 1 week late; E, F, G started a week late; E 20% done (plan 33%).
  Tracking Gantt shows E ending at week 32 against a baseline of 30; **forecast go-live week 40 vs
  baseline 38 (variance +2 weeks).**

**Common mistakes:** saving the baseline *after* entering actuals (variance then shows zero);
re-saving the baseline to "fix" the slip; fixing over-allocation by hiring rather than levelling a
non-critical task; adding the NPR 4 lakh/yr operating cost into the project budget (it is a Unit 4
figure, not a project cost).
**Marking checklist:** ☐ resource sheet ☐ total = 28,00,000 ☐ baseline saved before tracking
☐ tracking Gantt with grey baseline bars ☐ forecast 40 vs 38 explained.
**Viva:**
- *Baseline vs actual vs forecast?* → Baseline = the approved plan (the promise); actual = what has
  happened; forecast = where we will finish if trends continue.
- *Why not re-save the baseline every week?* → Variance would always be zero and the project could never
  be "late"; it is re-baselined only with the sponsor's approval.
- *Why is go-live forecast at 40?* → E is on the critical path and is running 2 weeks late (ends 32, not
  30); H and J follow it, so go-live moves 2 weeks.
- *How did you fix Developer 4's over-allocation?* → Delayed G (non-critical, 15 weeks' slack) to weeks
  22–27 — no effect on go-live.
- *Does the NPR 28 lakh include annual running costs?* → No; it is the one-time development cost. NPR 4
  lakh/yr running cost is used in Lab 5.

---

# Part 2 — Feasibility and requirements

## Lab Work 5 — Spreadsheet feasibility: NPV, ROI, break-even, weighted scoring
**Objective:** Test whether the SIS is worth building, with every figure computed by formula.
**Students do:** build the 5-year table with discount factor `=1/(1+$rate)^n` rounded to 4 dp; PV
columns; net and cumulative PV; NPV, ROI, break-even; then the weighted-scoring table.
**Expected output (Model College, 10%, factors 1.0000, 0.9091, 0.8264, 0.7513, 0.6830, 0.6209):**

| Year | PV benefit | PV cost | Net PV | Cumulative |
|---|---|---|---|---|
| 0 | 0 | 28,00,000 | −28,00,000 | −28,00,000 |
| 1 | 10,90,920 | 3,63,640 | 7,27,280 | −20,72,720 |
| 2 | 9,91,680 | 3,30,560 | 6,61,120 | −14,11,600 |
| 3 | 9,01,560 | 3,00,520 | 6,01,040 | −8,10,560 |
| 4 | 8,19,600 | 2,73,200 | 5,46,400 | −2,64,160 |
| 5 | 7,45,080 | 2,48,360 | 4,96,720 | +2,32,560 |
| **Total** | **45,48,840** | **43,16,280** | **NPV +2,32,560** | |

ROI = 2,32,560 ÷ 43,16,280 = **5.39%**. Break-even = 4 + 2,64,160 ÷ 4,96,720 = **4.53 years** (≈ 4 years
6 months). Weighted scoring (weights 30/25/15/10/20): **SIS 4.00**, library 3.45, e-learning 3.10.
**Common mistakes:** using Excel's `=NPV(10%, B0:B5)` over year 0 too — Excel's NPV discounts the first
value by a year, so the answer is wrong; add year 0 outside: `=B0 + NPV(10%, B1:B5)`. Unrounded factors
give NPV 2,32,629 — **accept it** if the student says the NPR 69 gap is rounding. Hard-typing numbers
instead of formulas (check the formula screenshot).
**Marking checklist:** ☐ values view ☐ formulas view ☐ NPV/ROI/break-even correct ☐ weighted table
☐ one-sentence go/no-go recommendation.
**Viva:**
- *What does NPV +2,32,560 mean?* → In today's money the benefits exceed the costs by NPR 2.33 lakh over
  5 years, so the SIS is economically feasible — but only just.
- *Why is break-even 4.53 years and not 28 ÷ 8 = 3.5?* → Discounting: future benefits are worth less
  today, so it takes about a year longer to pay back.
- *Why discount at all?* → A rupee today is worth more than a rupee next year (time value of money);
  only discounted amounts from different years can be added fairly.
- *Benefits fall to NPR 10 lakh/yr — what happens?* → NPV becomes negative (about −5.26 lakh); the
  decision then rests on intangible benefits. (Accept "negative" with the formula changed live.)
- *Why does the SIS win the weighted scoring?* → It scores 5 on the two heaviest criteria, strategic
  alignment (30) and benefits (25).

## Lab Work 6 — Requirements gathering: interview guide, questionnaire, document analysis
**Objective:** Collect facts before drawing any model.
**Students do:** write an interview guide for the Model College accountant; role-play it in pairs; build
a ~10-item Google Form for students; collect a real document (a fee receipt or notice) and list what it
reveals; write 3–5 findings. Groups then plan real interviews at their organisation.
**Expected output (Model College):**
- Guide: opening (purpose, 45 minutes, notes confirmed within 48 hours); open questions such as "Walk me
  through a fee payment", "How do you check whether a student's dues are cleared at exam-form time?";
  closed questions such as "How many receipts on a peak day?", "Is the late fee NPR 50 per day? (Y/N)",
  "Is there a maximum late fee — how much?", "Are eSewa/Khalti payments in the same sheet as cash?";
  close ("What have I not asked?").
- Findings to compare with the lecture's: 412 replies; 63% pay by eSewa/Khalti; 41% missed a deadline
  because they did not know their dues; eSewa payments typed into Excel by hand at day-end; scholarships
  are deducted before late fees; late fee NPR 50/day, max NPR 1,000.
- Document analysis of a receipt: receipt no., student, amount, method, BS date, no running dues balance
  → requirement "receipt shows dues remaining".

**Common mistakes:** leading questions ("You charge 50, right?"); a questionnaire full of open questions
(cannot be tabulated); double-barrelled items ("Is paying easy and quick?"); findings that are opinions
with no source.
**Marking checklist:** ☐ guide with 4 open + 4 closed ☐ Google Form screenshot + summary chart
☐ document note ☐ findings traceable to a source.
**Viva:**
- *Open vs closed question?* → Open has no preset answers (explore); closed offers fixed answers
  (confirm, count).
- *What is a leading question, and fix one.* → It suggests the answer; "You charge 50, right?" →
  "How is the late fee calculated?"
- *Why not just send a questionnaire to everyone?* → It only measures agreement with questions you
  already thought of and cannot follow up; interviews find what to ask.
- *What did document analysis show that people did not say?* → (e.g. the receipt has no dues balance;
  the notice caps late fee at 1,000.)
- *Functional vs non-functional — one each from your findings.* → "Reject exam form if dues ≠ 0"
  (functional); "fee page loads within 3 seconds on 4G" (non-functional).

---

# Part 3 — Process modelling

## Lab Work 7 — draw.io I: DFD symbols & context diagram
**Objective:** Draw the system's boundary — who gives it data and who gets data from it.
**Students do:** load the DFD shapes in draw.io (Gane & Sarson or DeMarco & Yourdon — one notation
throughout); draw the SIS context diagram; then their own organisation's.
**Expected output (Model College):** one process **0 Student Information System**; six external entities
**Student, Teacher, Exam Section, Principal, Guardian, Payment Gateway**; 11 flows — IN: admission details,
cash fee payment, exam form application (Student), marks (Teacher), online payment confirmation
(Gateway); OUT: fee receipt, exam-form status, results (Student), approved exam-form list (Exam
Section), reports (Principal), SMS (Guardian). **No data stores.**
**Common mistakes:** the accountant or the database drawn as an external entity; data stores on the
context diagram; unlabelled arrows or verb labels ("pays"); Teacher missing (marks then have no source).
**Marking checklist:** ☐ one process ☐ 6 entities ☐ every flow a labelled noun ☐ no stores ☐ one
notation ☐ own-file screenshot.
**Viva:**
- *Why is the accountant not an external entity?* → She does the system's work, so her work is inside
  the process; external entities are outside the system boundary.
- *Why are there no data stores?* → Stores are inside the system; the context diagram hides everything
  inside the single process.
- *Can two external entities exchange a flow on a DFD?* → No; it is outside the system and not modelled.
- *Gane & Sarson vs DeMarco & Yourdon?* → Same meaning, different shapes: rounded rectangle vs circle for
  a process; open-ended rectangle vs two parallel lines for a store.
- *Add "Library" as an entity live — what flow would it have?* → (e.g. "library clearance" in;
  accept a sensible noun flow.)

## Lab Work 8 — draw.io II: level-0 / level-1 DFDs & balancing
**Objective:** Decompose a process and prove nothing was lost or added at the edges.
**Students do:** draw the fee & exam-form subsystem's level-0, then decompose 4.0 into level-1; fill
the balancing table; check for black holes, miracles and gray holes.
**Expected output (Model College):**
- Level-0: **1.0 Generate Fee Invoices, 2.0 Record Payment, 3.0 Send Dues Reminders, 4.0 Process Exam
  Form**; stores **D1 Students, D2 Invoices & Payments, D3 Exam Forms**; entities Student, Payment
  Gateway, Exam Section, Guardian; the **7 boundary flows** — exam form application, cash payment,
  online payment confirmation IN; exam-form status, fee receipt, approved list, dues reminder SMS OUT.
  1.0 reads D1, writes D2; 2.0 reads/writes D2; 3.0 reads D1 & D2; 4.0 reads D2, writes D3.
- Level-1 of 4.0: **4.1 Check Dues, 4.2 Compute Exam Fee, 4.3 Record Exam Form, 4.4 Notify Outcome**.
  Boundary flows: application and dues balance into 4.1; accepted exam form 4.3 → D3; status and
  approved list from 4.4. Internal flows: cleared application, form + exam fee, rejection, acceptance.
- Balancing table: all 5 boundary flows of 4.0 ticked on the child → **balanced**.

**Common mistakes:** a new external flow appearing only on level-1 (unbalanced); a process with only
inputs (black hole) or only outputs (miracle); store-to-store or entity-to-store flows; numbering 4.1
under a process that is not 4.0.
**Marking checklist:** ☐ level-0 with 4 processes, 3 stores ☐ level-1 numbered 4.1–4.4 ☐ balancing
table ☐ no black hole/miracle ☐ same notation as Lab 7.
**Viva:**
- *What does "balanced" mean?* → The flows into and out of a process on the parent are exactly the flows
  crossing the edge of its child diagram.
- *Why is "cleared application" allowed on level-1 when it is not on level-0?* → It is internal —
  between sub-processes — so it is new detail, not new data at the edge.
- *Black hole vs miracle vs gray hole?* → Inputs but no output; outputs but no input; outputs that
  cannot be produced from the inputs.
- *Why decompose 4.0 but not 1.0?* → 4.0 is still complex (dues check, fees, recording, notifying);
  decompose only where needed.
- *Where does the dues balance come from?* → Read from D2 Invoices & Payments.

## Lab Work 9 — Decision tables in a spreadsheet
**Objective:** Model the exam-form rule logic exactly, then simplify it.
**Students do:** list conditions and actions; fill 16 rule columns with the Y/N pattern; mark actions;
reduce with "–"; build the extended-entry late-fee table with a formula `=MIN(50*days, 1000)`.
**Expected output (Model College):**
- Conditions C1 Dues zero? C2 Submitted late? C3 Back-paper student? C4 Scholarship holder?
  Actions A1 Accept; A2 Reject + send dues SMS; A3 Add late fee; A4 Add back-paper fee. 2⁴ = **16 rules**.
- Reduced to **5 rules**: R1 Y Y Y – → accept + late fee + back-paper fee; R2 Y Y N – → accept + late fee;
  R3 Y N Y – → accept + back-paper fee; R4 Y N N – → accept; R5 N – – – → reject + dues SMS. Coverage:
  4 × 2 + 8 = 16.
- Late-fee table: 0 days → 0; 1–19 → 50 × days; ≥ 20 → 1,000. Fees: 0 → NPR 0; 7 → 350; 19 → 950;
  20 → 1,000; 35 → 1,000.

**Common mistakes:** 8 rules instead of 16 (counting conditions, not 2ⁿ); merging rules whose actions
differ; keeping C4 because "scholarship matters" (it already reduced the invoice, so it is inside
"dues"); cap starting at day 21.
**Marking checklist:** ☐ full 16 ☐ reduced 5 with "–" ☐ coverage check = 16 ☐ late-fee table with
formula ☐ five worked fees correct.
**Viva:**
- *Why 16 rules?* → Four yes/no conditions: 2 × 2 × 2 × 2.
- *When can two rules be merged?* → Same actions and they differ in exactly one condition; that
  condition becomes "–".
- *Why does C4 disappear?* → It never changes an action — the scholarship is already in the dues.
- *Why do C2 and C3 not matter in R5?* → The form is rejected, so no fees are added.
- *Fee for 25 days late?* → NPR 1,000 (cap reached at 20 days).

---

# Part 4 — Data modelling and database

## Lab Work 10 — draw.io III: E-R diagram (crow's foot)
**Objective:** Model what the college must remember, independent of any DBMS.
**Students do:** draw entities with identifiers and key attributes; draw relationships with min/max
cardinality; resolve M:N with associative entities; read every line both ways.
**Expected output (Model College — the locked model):** 11 entity types — PROGRAMME, TEACHER, STUDENT,
GUARDIAN, COURSE, ENROLMENT, EXAM_TYPE, MARKS, FEE_INVOICE, PAYMENT, EXAM_FORM — plus the COURSE
prerequisite loop (PREREQUISITE with min_grade). Relationships: TEACHER coordinates PROGRAMME (1:1,
optional); TEACHER teaches COURSE (1:M); PROGRAMME offers COURSE (1:M); PROGRAMME enrols STUDENT (1:M);
STUDENT has GUARDIAN (1:M, at least 1); STUDENT–COURSE M:N resolved by ENROLMENT(semester, year); MARKS
associates STUDENT, COURSE, EXAM_TYPE (ternary, attribute marks); STUDENT 1:M FEE_INVOICE 1:M PAYMENT;
STUDENT 1:M EXAM_FORM. (Supertypes PERSON/PAYMENT subtypes are not required.)
**Common mistakes:** M:N left unresolved with semester/year put in STUDENT; MARKS drawn as three binaries;
GUARDIAN as an attribute of STUDENT (a student may have several); crow's foot at the wrong end; minimums
missing.
**Marking checklist:** ☐ 11 entities + prerequisite ☐ identifiers underlined ☐ every line has min and
max ☐ ENROLMENT and MARKS correct ☐ reads aloud correctly.
**Viva:**
- *Why does ENROLMENT exist?* → STUDENT–COURSE is many-to-many and semester/year belong to the pairing,
  not to either entity.
- *Why is MARKS ternary?* → A mark needs student, course AND exam type at once; three binaries would lose
  which course and exam a mark belongs to.
- *Read STUDENT–GUARDIAN both ways.* → A student has one or more guardians; a guardian record is for
  exactly one student.
- *Minimum vs maximum cardinality?* → Minimum says whether the link is optional (0) or mandatory (1);
  maximum says one or many.
- *What does o< mean at the COURSE end of PROGRAMME offers COURSE?* → (Accept the correct reading of
  whichever symbol the student points to — the test is reading their own line.)

## Lab Work 11 — Normalization → relations → build tables in MySQL (XAMPP or MAMP / phpMyAdmin)
**Objective:** Turn the ERD and a user view into 3NF relations, and build them.
**Students do:** normalize the marksheet view on paper/spreadsheet; map the ERD to relations; create
the `model_college_sis` database in phpMyAdmin (InnoDB); create 12 tables parents-first; open Designer;
insert one child row with a missing parent to see the FK error.
**Expected output (Model College):**
- Marksheet: UNF (repeating course lines) → 1NF MARKS_1NF(student_id, course_code, name,
  programme_code, programme_name, title, credit, marks) → 2NF splits off STUDENT and COURSE (partial
  dependencies on part of the key) → 3NF splits PROGRAMME from STUDENT (programme_code →
  programme_name, transitive).
- **12 relations:** PROGRAMME(programme_code, name, years, coordinator_id→TEACHER) · TEACHER(teacher_id,
  name, department) · STUDENT(student_id, name, dob, phone, address, programme_code→PROGRAMME) ·
  GUARDIAN(guardian_id, name, phone, relation, student_id→STUDENT) · COURSE(course_code, title, credit,
  semester, programme_code→PROGRAMME, teacher_id→TEACHER) · PREREQUISITE(course_code, prereq_code,
  min_grade) · ENROLMENT(student_id, course_code, year, semester) · EXAM_TYPE(exam_type, name, weight) ·
  MARKS(student_id, course_code, exam_type, marks) · FEE_INVOICE(invoice_no, student_id, semester,
  amount, due_date) · PAYMENT(payment_id, invoice_no, amount, method, paid_on) · EXAM_FORM(form_id,
  student_id, semester, status).
- Composite PKs: PREREQUISITE (course_code + prereq_code), ENROLMENT (student_id + course_code + year),
  MARKS (all three ids). Designer shows relationship lines between all FK pairs.

**Common mistakes:** MyISAM engine (no FK lines in Designer); creating MARKS before EXAM_TYPE (FK
error); a `dues` column stored in STUDENT (it is calculated from invoices − payments); ENROLMENT keyed on
student_id alone.
**Marking checklist:** ☐ UNF→3NF steps shown ☐ 12 relations with PK/FK ☐ phpMyAdmin table list
☐ Designer view with lines ☐ FK error screenshot.
**Viva:**
- *What is a partial dependency? Show one.* → A non-key attribute depending on part of a composite key —
  `title` depends only on `course_code` in MARKS_1NF.
- *What is a transitive dependency?* → Key → non-key → non-key: student_id → programme_code →
  programme_name.
- *Why is ENROLMENT's key three columns?* → A student may repeat a course in another year; student +
  course alone would not be unique.
- *Why did your insert fail?* → The FK points to a parent row that does not exist — the database refuses
  an orphan.
- *Why is dues not a column?* → It is derived (invoices − payments); storing it would let it drift out of
  date.

---

# Part 5 — Interface design

## Lab Work 12 — Form & report design: wireframes
**Objective:** Design a data-entry form and an output report users can work with.
**Students do:** mark the 8 problems on the old fee-entry form; wireframe the redesigned form; lay out a
result report; note the guideline behind each change.
**Expected output (Model College):** BEFORE problems: title "Form1", cryptic ALL-CAPS labels, AD dates
typed free-text, codes C/E/K/B to memorise, late fee typed by hand, shouting error message, CLEAR next to
OK, garish colours, student's name never shown. AFTER: title "SIS · Fees › Record a Payment"; lookup by
student_id showing name/programme/semester read-only; invoice, fee due and late fee computed and
read-only; method drop-down (Cash/eSewa/Khalti/Bank) with Ref no. required for eSewa/Khalti; NPR amounts
right-aligned; BS date defaulted to today; Student · Dues · Payment groups in task order; live line "Dues
after this payment: NPR 0 — exam form can be accepted"; "Save & print receipt" with Cancel apart.
Result report: college name + report title, date prepared, programme/semester, column headings, grouped by
programme, totals/pass count, page numbers.
**Common mistakes:** redesign that only changes colours; late fee still typed; no feedback line;
report with no date or no headings.
**Marking checklist:** ☐ before with numbered problems ☐ after with matching numbers ☐ guideline per
change ☐ report layout with title/date/headings/totals.
**Viva:**
- *Form vs report?* → A form collects or changes data (input); a report presents data (output) and does
  not change it.
- *Why is the late fee read-only?* → The system computes it (NPR 50/day, max 1,000), so the clerk cannot
  mistype it.
- *Why show the student's name after the ID?* → So the accountant confirms the right student before
  saving — accuracy.
- *Why move Cancel away from Save?* → Prevents a costly mis-click; safe actions.
- *Name three things every report needs.* → Meaningful title, date prepared, clear column headings (also
  totals, page numbers).

## Lab Work 13 — Interface & dialogue design: dialogue diagram + clickable prototype
**Objective:** Design the sequence of screens and test it as a clickable prototype.
**Students do:** list displays; draw the dialogue diagram (box: ref · name · destinations); build the
screens in Penpot (or PowerPoint with hyperlinks) and link them to match the diagram.
**Expected output (Model College):** 0 Login → 1 | 1 Main menu → 0, 2, 5 | 2 Exam form → 1, 3, 4 |
3 Dues notice → 1, 5 | 4 Review & confirm → 2, 6 | 5 Pay fees → 1, 2 | 6 Submitted → 1. Dues path
2 → 3 → 5 → 2 (draft ticks kept); no-dues path 2 → 4 → 6. Prototype clicks follow the same links.
**Common mistakes:** dead-end screens (no way back to menu); prototype links that do not match the
diagram; the dues branch missing at display 2.
**Marking checklist:** ☐ 7 displays with destinations ☐ both paths ☐ prototype screenshots of both paths
☐ prototype matches diagram.
**Viva:**
- *What is a dialogue diagram for?* → It shows the sequence of displays and the moves between them before
  any screen is built.
- *What is closure?* → A task has a clear end the user can see — display 6 shows the form number.
- *What is feedback?* → Every action gets a visible response — e.g. the dues notice explains why submit
  did not go through.
- *Why save a draft before going to Pay fees?* → So the student returns to display 2 with ticks kept —
  no re-entry.
- *Show me a dead end in your diagram — or prove there is none.* → (Student traces each box back to 1.)

---

# Part 6 — Object-oriented models and the project

## Lab Work 14 — UML I: use case, use-case description, activity diagram
**Objective:** Describe what users want from the system and how one process flows.
**Students do:** draw the use-case diagram in draw.io (UML library); write the "Pay Fee Online"
description; draw the exam-form activity diagram with swimlanes.
**Expected output (Model College):**
- Use-case diagram: boundary "Model College SIS"; **6 actors** (Student, Parent, Admission Clerk,
  Accountant, Exam Section, eSewa/Khalti «system»); general actor Portal User; **12 use cases**;
  **3 «include»** (Pay Fee Online → Verify Payment; Submit / Approve Exam Form → Check Dues); **1 «extend»**
  (Apply Late Fee → Pay Fee Online); Pay Fee generalised into Pay Fee Online / Record Counter Payment.
- Description: trigger "Pay now" on an unpaid invoice; preconditions logged in, invoice unpaid; normal
  flow ending in the receipt; 3a paid late → Apply Late Fee; 2a Khalti instead of eSewa; 5a gateway
  FAILED; 5b no callback in 15 minutes → pending, accountant alerted; postconditions payment saved,
  balance updated, BS-dated receipt and SMS sent.
- Activity: 4 swimlanes (Accounts, Student, SIS, Exam section); 10 actions; 2 decisions + 1 merge (the
  payment loop); 1 fork + 1 join (admit card & SMS ∥ add to exam roll); two final nodes.

**Common mistakes:** «include»/«extend» arrows reversed; actors inside the boundary; use cases named as
screens ("Fee page"); a fork without a join; decisions without guards.
**Marking checklist:** ☐ 6 actors, boundary ☐ include/extend direction ☐ full description sections
☐ swimlanes, loop, fork/join ☐ own-file screenshot.
**Viva:**
- *«include» vs «extend»?* → Include = always part of the base (base → included); extend = only under a
  condition (extension → base).
- *Why is eSewa an actor?* → It is outside the SIS and exchanges data with it — a «system» actor.
- *What is a precondition?* → What must be true before the use case can start (logged in, invoice unpaid).
- *What does the fork in your activity diagram mean?* → Generating the admit card and adding to the exam
  roll happen in parallel; the join waits for both.
- *Where is "dues must be zero" in the activity diagram?* → The decision after "Calculate dues", with the
  loop back through the merge.

## Lab Work 15 — UML II: class, sequence, state-machine diagrams
**Objective:** Model the system's structure and behaviour as objects.
**Students do:** draw the class diagram; the sequence diagram for "Pay Fee via eSewa"; the EXAM_FORM
state machine.
**Expected output (Model College):**
- Class diagram: **11 classes** — Student, Programme, Course, Enrolment, Guardian, Teacher, FeeInvoice,
  Payment, ExamForm, Marks, ExamType — plus abstract **Person** (generalisation of Student, Teacher);
  Enrolment as an **association class**; Programme ◇ Course (aggregation); **FeeInvoice ◆ Payment**
  (composition, 1 — 0..*); reflexive Course prerequisite {minGrade}; constraint {accept() only if
  getDues() = 0}.
- Sequence: **6 lifelines** (:Student, :FeePage, :FeeController, inv5521 : FeeInvoice, eSewa, p901 :
  Payment created); **12 messages**, 3 returns, one «create»; getAmountDue returns NPR 45,450 incl. late
  fee; **alt** [VERIFIED] create Payment → markPaid → showReceipt(BS date) / [FAILED] showError, invoice
  untouched.
- State machine: **5 states** (Draft, Submitted, FeeCheck, Accepted, Rejected), **8 transitions**;
  FeeCheck → Accepted [dues = 0] / notify exam section; → Rejected [dues > 0], entry / SMS; Rejected →
  Draft on edit() [before deadline]; Rejected → final when the deadline passes.

**Common mistakes:** class diagram that is just the ERD with no operations; aggregation/composition
diamonds at the wrong end; sequence messages that are not operations of the receiving class; state
machine with states named as actions ("Checking fee" as a verb) or overlapping guards.
**Marking checklist:** ☐ 11 classes + Person ☐ association class + composition ☐ sequence with alt
☐ 5 states, guarded exits ☐ consistency with Labs 10–11.
**Viva:**
- *Aggregation vs composition?* → Both are whole–part; in composition the part cannot exist without the
  whole (a Payment dies with its FeeInvoice).
- *Why is Enrolment an association class?* → The Student–Course link has its own data (semester, year).
- *What does the alt fragment show?* → Two mutually exclusive paths chosen by a guard — verified or
  failed payment.
- *Where does "dues must be zero" appear in your three diagrams?* → The constraint note on ExamForm, the
  guard [dues = 0] on FeeCheck, and (in Lab 14) the activity decision. **(Key question of the lab.)**
- *Class diagram vs ERD?* → Same things, but classes also carry operations (behaviour).

## Bonus Lab — Build and test one module (during Unit 7, optional)
**Objective:** See a design become a working program (Unit 7: coding, testing). Extra credit only. The
syllabus requires analysis and design, so no student loses marks for skipping it.
**Demo code:** `fifth/lab_demo/sis_fee/`. It is plain PHP + PDO on the Lab 11 `model_college_sis` database:
dues list → record payment (validation + prepared statement) → receipt → payments report. It was tested
on MySQL 8 and PHP 8.4.
**In class (or as a self-study handout if there is no free period):**
1. Run it from MAMP/XAMPP `htdocs`.
2. Pay NPR 10,000 against INV-622.
3. Walk through `pay.php`, showing that each `if` is one fee rule.
4. Show the `x' OR '1'='1` test failing safely.
**Expected output (Model College):** dues list with Sita 30,000 overdue, Anita 8,000, Ram Paid ✓. After T1,
receipt R-903 shows still due NPR 20,000, and the payments report total for 2026 is NPR 75,000. T2–T7 show
the error messages in the Lab Manual. T10 gives `#1452`.
**Own organisation:** one module (form + list + output) on their own Lab 11 tables, plus 8–10 test cases
that include an injection test and a foreign-key test.
**Common mistakes:**
- SQL built by joining strings with input (`"... WHERE id='$id'"`). Make them redo it with `?`.
- The due amount stored in a column instead of calculated.
- No server-side checks (only HTML `required`).
- The test table filled in without actually running the tests. Ask them to run T2 live.
**Marking (extra credit, up to 5 marks, which can only make up marks lost elsewhere in the lab report, never
above the maximum):** runs (1) · rules checked on the server (1) · prepared statements (1) · test table
run honestly (1) · can explain the code in the viva (1).
**Viva questions:**
- *Why the `?` in your INSERT?* → (So input is sent separately from the SQL and cannot change the query.
  This prevents SQL injection.)
- *Where is the "amount more than due" rule checked, and why also not only in the browser?* → (In
  `pay.php` before the INSERT. Browser checks can be bypassed, so the server must check.)
- *Why is "due" not a column?* → (It is derived: billed − sum of payments. Storing it would let it go out
  of step. This is the same decision as Lab 11.)
- *Which test failed first, and what did you change?* → (Any honest answer that shows they ran the tests.)

---

## Lab Work 16 — Finalise & present the project report; viva
**Objective:** Present the group's analysis-and-design report and defend it individually.
**Students do:** finalise the group report (own organisation, Labs 2–15 versions); give a 10-minute
group presentation; answer individual viva questions.
**Expected output:** a bound group report following the Project Report Guide; every member presents one
part; every member can explain any model.
**Record:** Q16 one-page summary + handouts in each individual lab report.
**Viva:**
- *Walk me through your context diagram.* → (Student explains their own group's model — the key check.)
- *Add this new requirement and show what changes.* → (Live change: e.g. "SMS when a payment fails" →
  new flow on level-0, new alt branch, possibly a new use case.)
- *Trace one entity from your ERD to a table and to a class.*
- *Which of your models came from which interview finding?*

---

## Assessing the group project report and presentation

The syllabus requires a report covering **at least the analysis and design phases** for an appropriate
organisation. It is a **group** document written to
[IT242_Project_Report_Guide.md](IT242_Project_Report_Guide.md) (model exemplar:
`IT242_Sample_Project_Report.md`, Model College). It does **not** add a new weight: the report is marked
as **Q16 inside the lab report (50%)** and the presentation + defence inside the **viva (40%)**.

**Report rubric (score out of 20, then scale to Q16's share):**
| Criterion | Marks | What earns full marks |
|---|---|---|
| Organisation & problem | 2 | Real, reachable organisation; current problem stated with evidence |
| Planning (plan, CPM, cost, feasibility) | 3 | Gantt + critical path; costed plan; NPV/ROI/break-even with formulas |
| Requirements | 3 | Real interviews/questionnaire with dated findings; functional + non-functional list |
| Process models (context, level-0/1, decision table) | 4 | Balanced DFDs; one notation; decision table reduced |
| Data & database design (ERD → 3NF relations) | 3 | Correct cardinalities; relations in 3NF with PK/FK |
| Interface design (form/report, dialogue) | 2 | Wireframes + dialogue diagram that agree |
| UML models | 2 | Use case + activity + class + one behaviour diagram |
| **Consistency across models** | 1 | Same entities/processes named the same way in every chapter |

**Presentation rubric (10 minutes + 5 minutes questions; score out of 10, part of the viva):**
| Criterion | Marks |
|---|---|
| Clear story: problem → models → proposed system | 3 |
| Each member presents one part and explains it in their own words | 3 |
| Answers to questions — including a live change to one diagram | 3 |
| Time kept; slides readable | 1 |

**Individual marks in a pair:** the report must carry a contribution table (who did which chapter). The
presentation and viva marks are **individual** — a student who cannot explain a model their pair
submitted loses those marks even if the report is strong. Red flags: models from a different
organisation than the profile, identical diagrams across pairs, a report with Model College numbers
left in it.

---

## External Viva & Practical Exam — guidance

**How the external viva typically runs (adapt to your college):**
1. **Report check** — the examiner reads the printed A4 lab report and confirms all 16 questions have
   diagram/file + screenshot + explanation, signed off by the internal instructor; the group project
   report is on the table beside it.
2. **Viva Q&A** — the examiner points at diagrams and asks the student to **explain their own models**
   and answer the per-lab questions above, plus the cross-cutting ones below.

**Evidence checklist the report should contain:**
- ☐ Tools installed + organisation profile (Q1)
- ☐ ProjectLibre Gantt, network, critical path = 38 weeks with hand CPM (Q2–Q3)
- ☐ Resources, NPR 28 lakh cost, baseline, week-20 tracking with forecast 40 (Q4)
- ☐ NPV/ROI/break-even spreadsheet (values + formulas) + weighted scoring (Q5)
- ☐ Interview guide, Google Form, document note, findings (Q6)
- ☐ Context, level-0, level-1 DFDs + balancing table (Q7–Q8)
- ☐ Decision table 16 → 5 + late-fee table (Q9)
- ☐ Crow's-foot ERD; 3NF relations; phpMyAdmin tables + Designer + FK error (Q10–Q11)
- ☐ Form before/after, report layout, dialogue diagram, prototype (Q12–Q13)
- ☐ Use case + description + activity; class + sequence + state machine (Q14–Q15)
- ☐ Project summary + presentation handouts (Q16)

**Cross-cutting viva questions (whole course):**
- *Trace one fact from interview finding → DFD flow → entity → table → class.*
- *Which activity, if delayed one week, delays go-live? Which would not?* (U2 link)
- *Is your organisation's system economically feasible? Defend it with your NPV.* (U4 link)
- *Explain one crow's-foot line in your ERD in plain English, both ways.* (U5b link)
- *Show me a diagram, then change it live.* (The single best anti-copying check.)
- *Why does the same rule ("dues must be zero") appear in the decision table, the activity diagram and the
  state machine?* (U5/U8 link)

**Suggested viva marking (out of the viva weight):** explanation of their **own** diagrams and files
(45%), planning & feasibility — CPM, tracking, NPV (15%), analysis models — requirements, DFDs, decision
tables (20%), design models — ERD/relations, interface, UML (20%).

---

> **Companion documents:** the student-facing [Lab Questions](IT242_Lab_Questions.md), the
> [Lab Report Format](IT242_Lab_Report_Format.md), the group
> [Project Report Guide](IT242_Project_Report_Guide.md), and the week-by-week [Lab Plan](LAB_PLAN.md).
