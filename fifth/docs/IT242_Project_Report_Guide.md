# IT 242 — Group Project Report Guide (Analysis and Design of a Real Organisation)

**Course:** IT 242 Software Design and Development · BIM 5th Semester
**Who this is for:** every student pair, from Lab 1 to the final viva.
**Read with:** `IT242_Sample_Project_Report.md` (the model report on the fictional Model College SIS)
and `LAB_PLAN.md` (16 labs on 7 lab days).

---

## 1. What you must produce

The syllabus says: *"Students should also prepare a report that includes at least analysis and
design phases of software development considering any appropriate organization."*

In plain words, your pair will:

0. choose **one option** from `IT242_LAB_GUIDE.md` (the two pairs must choose different options);

1. choose a **real organisation** near you that has a real information problem;
2. study how it works today (with its permission);
3. **plan** a new information system for it (selection, feasibility, schedule);
4. **analyse** its requirements (interviews, questionnaire, DFDs, decision tables, E-R diagram);
5. **design** the system (normalized database, forms, reports, dialogues);
6. model it in **UML**;
7. submit a printed **A4 report**, give a **10-minute presentation**, and answer **viva** questions.

You do **not** have to write program code. You must produce a design that a developer could build
from.

Every lab day first shows a step on the Model College SIS, and then your group repeats that step
for **your own organisation**. If you do each lab's "own organisation" part before the next lab day, the
report is 80% written by Lab Day 6.

---

## 2. Choosing an appropriate organisation

### 2.1 What makes an organisation "appropriate"

| Test | Good sign | Warning sign |
|---|---|---|
| Real information problem | Data typed twice, paper registers, Excel files that disagree, long queues | "Everything works fine; we just want an app" |
| Several processes and data | At least 3–4 processes and 6–12 kinds of data (entities) | One simple list (e.g. only a phone book) |
| People you can talk to | 3–6 staff who will give 30–45 minutes each | Only one person, or no one has time |
| Documents you can see | Blank forms, receipts, registers, notices, reports | "Our records are secret" |
| Right size | Small to medium: a ward office, a clinic, a co-op | A whole bank or ministry — too big for one semester |
| Easy to reach | You can visit 3–4 times in the semester | Far away; only by phone |
| Not already fully computerised | Mostly paper/Excel, or a weak old system | A modern ERP already in use (nothing left to design) |

### 2.2 Suitable Nepali organisation types (with a typical system to design)

> **This batch chooses from the 8 options in `IT242_LAB_GUIDE.md`.** The table below lists more types,
> for a pair that proposes its own idea (teacher approval needed).

| Organisation type | System you could analyse and design | Typical entities |
|---|---|---|
| Savings and credit cooperative | Member, deposit and loan management | Member, Account, Deposit, Loan, Instalment, Collector |
| Private clinic or polyclinic | Patient registration, appointments and billing | Patient, Doctor, Appointment, Visit, Bill, Payment |
| Pharmacy | Stock, purchase and sales with expiry tracking | Medicine, Batch, Supplier, Purchase, Sale |
| Boys'/girls' hostel | Room allocation, monthly fees, mess attendance | Resident, Room, Bed, Fee, Payment, Guardian |
| Private school (+2 or basic) | Admission, fees, attendance, results | Student, Class, Subject, Fee, Exam, Marks |
| Local shop / kirana / hardware store | Inventory, credit customers (udharo), sales | Item, Supplier, Customer, Sale, Credit, Payment |
| Travel and tours agency | Bookings, tour packages, customer payments | Customer, Package, Booking, Guide, Payment |
| Hotel or homestay | Reservations, check-in/out, billing | Guest, Room, Reservation, Stay, Bill |
| Community or college library | Members, catalogue, issue/return, fines | Member, Book, Copy, Loan, Fine |
| Municipality ward office | Recommendation letters, vital registration, service tracking | Citizen, Service, Application, Document, Fee |
| Driving / computer / language institute | Enrolment, batches, fees, certificates | Trainee, Course, Batch, Fee, Certificate |
| Gym or futsal ground | Memberships or bookings and payments | Member, Plan, Booking, Slot, Payment |
| Small NGO | Beneficiaries, programmes, donations | Beneficiary, Programme, Donor, Donation, Activity |
| Restaurant or café | Orders, tables, menu, billing | Table, Order, Item, Bill, Staff |
| Vehicle repair workshop | Job cards, parts, billing | Customer, Vehicle, Job, Part, Mechanic, Bill |

The two pairs may **not** choose the same option, so their organisations are of different types and their
diagrams cannot be shared.

### 2.3 Getting access and consent

1. **Meet the person in charge** (owner, manager, ward chairperson, principal). Explain in two
   minutes: who you are, that this is a class project, what you need (interviews, a look at forms,
   1–2 hours of observation) and what they get (a free analysis and design they can use).
2. **Get a signed consent letter** before you collect any data. Ask your lab instructor for the
   department letterhead. A simple wording:

   > *We, BIM 5th-semester students of [college], request permission to study the [process] of
   > [organisation] for our IT 242 course project. We will interview staff, observe work and look
   > at blank forms. We will not copy any personal data. The report will be used only for academic
   > purposes and a copy will be given to you.*
   >
   > Permission granted by: __________ Designation: __________ Signature and stamp: __________ Date: ______

3. **Protect privacy.** Never photograph or copy real customer, patient or member data. Use blank
   forms, or cover names and numbers. In the report, invented sample rows are fine; label them
   "sample data".
4. **Respect people's time.** Book interviews in advance, keep to 30–45 minutes, send your notes
   back within 48 hours for checking, and thank them.
5. **Name or not?** You may use the real name if the organisation agrees. If not, call it, for
   example, "a savings cooperative in Butwal" and keep the consent letter for the examiner.
6. **Give back.** Present your final design to the organisation and give them a copy. This is good
   practice and often leads to a good recommendation letter.

**Deadline:** the organisation must be chosen and the consent letter signed before **Lab Day 1
(Lab L1 pre-work)**. A one-page **organisation profile** is due the same week.

---

## 3. Pairs and roles

- **Work in pairs (2 students).** The class has 4 students, so there are 2 pairs, each with a different organisation.
- Each student **leads** half of the work, but **both** must be able to explain **every** chapter in
  the viva. Each student draws at least one DFD, one ER/UML diagram and one form themselves.
- Review each other's work before each lab day's sign-off.

| Student | Leads on | Report chapters |
|---|---|---|
| A — planner and analyst | Organisation profile; Gantt, critical path, feasibility; interviews, questionnaire, DFDs, decision tables | Ch1, Ch2, Ch3.1–3.6 |
| B — data and interface designer | E-R diagram; normalization, MySQL tables, data dictionary; forms, reports, dialogues, prototype; UML | Ch3.7, Ch4, Ch5 |
| Both | Visits to the organisation; contact person; Ch6; presentation; final formatting | Ch6, front matter |

Keep a short **meeting log** (date, who attended, what was decided, who does what by when). Put it
in the appendices. It shows who did what if there is a dispute.

---

## 4. Which lab produces which section

Each lab's "own organisation" output is a ready-made section of your report. Get it signed in the
lab, then paste it into the report straight away.

| Lab | Lab day | Lab activity | Report section it produces |
|---|---|---|---|
| L1 | Pre-work | Set up tools; form groups; choose organisation | 1.2 Organisation profile; consent letter (appendix) |
| L2 | 1 | ProjectLibre I — tasks, durations, WBS, Gantt | 2.4 WBS and Gantt chart |
| L3 | 1 | ProjectLibre II — dependencies, network, critical path | 2.4 Network diagram, CPM table, critical path |
| L4 | 1 | ProjectLibre III — resources, costs, baseline, tracking | 2.4 Costed plan and baseline; cost figures for 2.3.1 |
| L5 | 2 | Spreadsheet feasibility — NPV, ROI, break-even, weighted scoring | 2.1 Project selection; 2.3.1 Economic feasibility |
| L6 | 3 | Requirements gathering — interview guide, questionnaire, documents | 3.1 Methods and findings; 3.2 Requirements; Appendix A–B |
| L7 | 3 | draw.io I — DFD symbols and context diagram | 3.3 Context diagram |
| L8 | 3 | draw.io II — level-0 and level-1 DFDs, balancing | 3.4 Level-0 DFD; 3.5 Level-1 DFD and balancing check |
| L9 | 4 | Decision tables in a spreadsheet | 3.6 Decision tables (full and reduced) |
| L10 | 4 | draw.io III — E-R diagram (crow's foot) | 3.7 E-R diagram and business rules |
| L11 | 5 | Normalization → relations → MySQL tables | 4.1 Normalization; 4.2 Schema and data dictionary; 4.3 Physical design |
| L12 | 5 | Form and report design — wireframes | 4.4 Form and report designs |
| L13 | 5 | Interface and dialogue design — dialogue diagram, prototype | 4.5 Interface and dialogue design |
| L14 | 6 | UML I — use case, use-case description, activity | 5.1–5.3 |
| L15 | 6 | UML II — class, sequence, state machine | 5.4–5.6 |
| Bonus | Unit 7 | Build and test one module in PHP + MySQL (optional) | Ch6 Implementation and testing (bonus) |
| L16 | 7 | Finalise report; presentation; viva | Ch1 (final), Ch6, front matter; presentation |

Technical, operational, schedule, legal and political feasibility (2.3.2–2.3.6) are written from
your interviews and lecture notes (Unit 4) between Lab Days 2 and 3.

---

## 5. Chapter-by-chapter template

Target length: **40–60 printed A4 pages** plus appendices. Page counts below are guides, not
limits — a clear diagram is worth more than an extra page of text.

### Front matter (6–8 pages, Roman numbers i, ii, iii …)

| Item | What it must contain |
|---|---|
| Cover page | Report title ("Analysis and Design of a … System for …"), course name and code, BIM 5th semester, pair number, both students with roll numbers, submitted to, college, date |
| Certificate | Supervisor's certificate with signature lines for supervisor, internal and external examiners |
| Lab sign-off sheet | L1–L16 with the instructor's initials |
| Acknowledgement | ½ page — the organisation, the people who helped, the instructor |
| Abstract | 150–250 words: organisation, problem, what you did in each phase, key results (selected project, NPV/critical path, number of relations), conclusion; 4–6 keywords |
| Table of contents | Chapter and section numbers with page numbers |
| List of figures / list of tables | Number, title, page |

### Chapter 1 — Introduction (4–6 pages)

- **1.1 Background** — why this kind of system matters (½ page).
- **1.2 Organisation profile** — name (or description), location, size, services, structure
  (simple chart), people involved, current tools, main processes.
- **1.3 Problem statement** — a problems/causes/effects table, **with evidence** (numbers from your
  observation or questionnaire).
- **1.4 Objectives** — one general and 4–6 specific, measurable objectives.
- **1.5 Scope and limitations** — an IN/OUT table; honest limits of your study.
- **1.6 Methodology** — SDLC phases you followed, tools used, chosen development approach
  (e.g. Scrum) and why.

### Chapter 2 — System Planning (8–12 pages)

- **2.1 Project identification and selection** — at least 3 candidate projects, criteria and
  weights agreed **before** scoring, a weighted-scoring table with the multiplication shown, and a
  one-sentence reason for the winner.
- **2.2 Scope / baseline** — modules, start date, duration, budget, sponsor.
- **2.3 Feasibility** — all six types:
  - **Economic:** cost table (one-time vs recurring), benefit table (tangible vs intangible),
    discount factors, PV table, **NPV, ROI and break-even with working**, and one sensitivity check.
    Get real cost quotes (hardware prices, a software firm's estimate, salaries) — not invented
    round numbers.
  - **Technical:** the four risk factors rated 1–3, total, mitigation for each.
  - **Operational, schedule, legal and contractual, political:** a table with evidence and a verdict
    for each. Name the actual Nepali laws or contracts that apply.
  - A final overall verdict.
- **2.4 Schedule** — WBS, activity table with PERT o/m/p and te, Gantt chart, network diagram, CPM
  table (ES, EF, LS, LF, slack), the **critical path stated in words with its length**, one what-if.

### Chapter 3 — System Analysis (15–20 pages)

- **3.1 Requirements gathering** — a plan table (method, with whom, when, output); at least
  **interviews + questionnaire + observation + document analysis**; a findings table where every
  finding names its evidence. Interview transcript and questionnaire go in the appendices.
- **3.2 Requirements** — numbered functional requirements (FR1…) and non-functional requirements
  (NFR1…), each specific and testable, each traced to a finding.
- **3.3 Context diagram** — one process 0, all external entities, labelled flows, no data stores;
  plus a table of boundary flows.
- **3.4 Level-0 DFD** — 3–7 processes, data stores, external entities; a table of processes with
  inputs/outputs; a **balancing statement** against the context diagram.
- **3.5 Level-1 DFD** — decompose at least **one** important level-0 process; balancing table.
- **3.6 Decision tables** — at least one complete table (2ⁿ rules, filled correctly), its reduced
  version with a coverage check, and one extended-entry table if you have a numeric rule.
- **3.7 E-R diagram and business rules** — entities and identifiers table, relationships table with
  cardinalities read in both directions, crow's-foot diagram, associative entities for every M:N
  with attributes, and a list of declarative business rules.

### Chapter 4 — System Design (12–18 pages)

- **4.1 Normalization** — at least **one real document** (a receipt, register page, bill) taken
  from UNF → 1NF → 2NF → 3NF with the functional dependencies listed at each step; view
  integration (synonyms, homonyms, derived fields).
- **4.2 Relational schema and data dictionary** — every relation with PK and FKs; one
  data-dictionary table per relation (column, type, constraints, description/example).
- **4.3 Physical design** — DBMS, data volumes, type choices, integrity controls, index decisions
  with reasons, backup plan, one DDL excerpt, and a phpMyAdmin designer-view screenshot.
- **4.4 Forms and reports** — at least **two forms** and **two reports**; one before/after redesign
  with the guidelines named; one design specification (narrative, sample design, usability result).
- **4.5 Interfaces and dialogues** — interaction method chosen and why; a dialogue diagram with
  every box's three sections; GUI controls table; screenshots of your clickable prototype.

### Chapter 5 — Object-Oriented Models (8–10 pages)

- **5.1** Use-case diagram (system boundary, actors, «include»/«extend» used correctly).
- **5.2** One full use-case description (trigger, pre/postconditions, normal, alternate and
  exceptional flows).
- **5.3** Activity diagram with swimlanes for one main process.
- **5.4** Class diagram with attributes, operations, multiplicities (matching your E-R model).
- **5.5** Sequence diagram for the use case described in 5.2.
- **5.6** State machine diagram for one important object with a lifecycle (an order, a loan, a
  booking…).
- **5.7** A short table showing how the UML models agree with the DFD/E-R models.

### Chapter 6 (bonus only) — Implementation and Testing (4–6 pages)

Only for pairs who do the **Bonus Lab** (Unit 7). It covers:
- which module you built and why you chose it;
- the tools used (PHP, MySQL, MAMP/XAMPP);
- screenshots of the list, the form showing an error, the saved form and the output;
- one short code extract (the INSERT with `?`), explained;
- the test-case table (8–10 tests, all run);
- what failed and how you fixed it.

When you include it, **Conclusion becomes Chapter 7**.

### Chapter 6 — Conclusion and Future Work (1–2 pages)

What you found, what you designed, key numbers, lessons learned, and what should happen next
(implementation, testing, installation, extensions).

### References (1 page)

At least the course textbooks (Valacich & George 9e; Dennis, Wixom & Tegarden 5e; Sommerville 10e;
Dennis, Wixom & Roth 7e), plus any Acts, websites or documents you used. Use one consistent style.

### Appendices

A. Interview transcript excerpts (at least two interviews) · B. Questionnaire and results summary ·
C. Consent letter · D. Sample documents (blank forms, anonymised) · E. Meeting log · F. Lab
sign-off sheet (if not in front matter).

---

## 6. Formatting rules (printed A4)

| Item | Rule |
|---|---|
| Paper | A4, portrait (a landscape page is allowed for a wide diagram); print on one side |
| Margins | 1 inch (2.54 cm) on all sides; 1.5 inch on the left if spiral/hard bound |
| Body font | Times New Roman 12 pt or Calibri/Arial 11 pt; line spacing 1.5 |
| Headings | Chapter 16 pt bold; section 14 pt bold; sub-section 12 pt bold; numbered 1, 1.1, 1.1.1 |
| Alignment | Justified body text; new chapter on a new page |
| Page numbers | Footer, centred; Roman (i, ii …) for front matter, Arabic (1, 2 …) from Chapter 1 |
| Figures | Numbered by chapter (Figure 3.2), caption **below**, referred to in the text; exported as PNG from draw.io/ProjectLibre — never photographed off a screen |
| Tables | Numbered by chapter (Table 3.2), caption **above**; no table split across pages if avoidable |
| Diagram text | Readable when printed (at least 9 pt); one diagram per page if large |
| Code / SQL | Monospace (Consolas or Courier New) 10 pt in a bordered box; only melevant statements |
| Money and dates | NPR with Nepali grouping (28,00,000); state BS or AD clearly |
| Screenshots | Cropped to the relevant part; labelled like figures |
| Binding | Spiral or soft binding as the department requires; one copy per group plus a PDF |
| Language | Plain, formal English; "we" is fine; no SMS spelling |

---

## 7. Presentation (10 minutes) and viva

### 7.1 Presentation — 10 minutes, every member speaks

| Time | Content | Suggested speaker |
|---|---|---|
| 1 min | Organisation and problem (with one piece of evidence) | Project manager |
| 2 min | Selection, feasibility (NPV/ROI/break-even), critical path | Project manager |
| 3 min | Requirements, context and level-0 DFD, one decision table | Requirements analyst |
| 2 min | E-R diagram → relations; one form and the dialogue diagram | Data modeller / designer |
| 1 min | UML: use case + one other diagram | UML designer |
| 1 min | Conclusion and what the organisation should do next | Any |

- 8–12 slides; one diagram per slide, large enough to read from the back of the lab.
- Rehearse with a timer. At 10 minutes you will be stopped.
- Bring the printed report and have the draw.io, ProjectLibre and MySQL files open on a laptop.

### 7.2 Viva — 10–15 minutes per group, questions to individuals

The examiner checks that **each member understands the work**. Expect to be asked to explain
something you did not draw yourself. Typical questions:

- Why did you choose this organisation? Who gave permission?
- Show one finding from observation that the interviews missed.
- How did you calculate the NPV? What does a negative NPV mean? Why discount?
- Which activities are on your critical path? What happens if a non-critical activity slips by
  more than its slack?
- Point to a data flow on your level-0 DFD and show where it appears on the context diagram.
- Why does your decision table have this many rules? Which conditions became "–" and why?
- Read this relationship aloud in both directions. Why is this an associative entity?
- Show a partial dependency you removed. Which relation would have an update anomaly before 3NF?
- Why is this attribute a foreign key here and not on the other side?
- Why did you use DECIMAL for money? Which columns did you index and why?
- What is the difference between «include» and «extend» in your use-case diagram?
- How does your class diagram match your E-R diagram?
- What would you do differently if you started again?

---

## 8. Marking rubric

Overall lab marks use the IT 220 scheme, exactly as in [IT242_Lab_Work_and_Viva.md](IT242_Lab_Work_and_Viva.md):
**printed lab report 50%** (Q1–Q15 on Model College + **this group project report as Q16**) · **viva 40%**
(the 10-minute presentation and its defence are marked inside the viva) · **regularity / sign-offs 10%**.
The table below is how the project report (marked out of 20, as Q16) and the presentation (out of 10, inside
the viva) are judged. Adjust to your college's internal-assessment rules.

| Component | Marks | Excellent (full marks) | Satisfactory (about half) | Poor (little or none) |
|---|---|---|---|---|
| Organisation, problem and objectives (Ch1) | 2 | Real organisation, consent, problem proved with evidence | Problem stated but little evidence | Vague or invented problem; no consent |
| Planning and feasibility (Ch2) | 4 | Weighted scoring, all six feasibility types, correct NPV/ROI/break-even with working, correct CPM | Some types missing or arithmetic errors | Numbers without working; no critical path |
| Requirements and process/logic models (Ch3.1–3.6) | 5 | Four+ methods with findings table; testable FR/NFR; balanced DFDs; correct decision tables | DFD errors or unbalanced; requirements vague | Diagrams copied from the sample or wrong notation |
| Data model (Ch3.7, Ch4.1–4.3) | 4 | Correct crow's-foot ERD; 3NF with FDs shown; full data dictionary; working MySQL tables | Minor cardinality or normalization errors | Not normalized; no keys |
| Forms, reports, dialogues (Ch4.4–4.5) | 2 | Guidelines applied and named; dialogue diagram complete; prototype | Layouts without reasons | Screenshots only |
| UML models (Ch5) | 2 | All five diagrams correct and consistent with Ch3–4 | Some diagrams wrong or inconsistent | Missing diagrams |
| Report quality and formatting | 1 | Follows §6; clear writing; all figures captioned and referenced | Some formatting lapses | Disorganised; unreadable diagrams |
| **Project report (Q16)** | **20** | | | |
| Presentation (10 min + 5 min questions) | 10 | On time; every member speaks; clear diagrams | Over time or one member dominates | Reads slides; unprepared |

**Individual marks may differ inside a group**, mainly through the viva and the meeting log.

---

## 9. Common mistakes (and how to avoid them)

| # | Mistake | Fix |
|---|---|---|
| 1 | Choosing an organisation you never visit; inventing the "findings" | Visit at least 3 times; every finding must name its evidence |
| 2 | Copying the Model College diagrams and changing the labels | Draw from your own organisation's processes; examiners compare |
| 3 | No consent letter, or real personal data in the report | Get the letter before Lab Day 1; anonymise everything |
| 4 | NPV/ROI with no working, or adding rupees from different years | Show the discount factors and the PV table; compute in Calc |
| 5 | Critical path = "the most important activities" | Critical = zero slack = the longest path; show ES/EF/LS/LF |
| 6 | Data stores or flows on the context diagram that don't belong | Context: one process, entities, flows; no stores |
| 7 | Unbalanced DFDs; black holes and miracles | Tick every boundary flow on both levels; every process needs input and output |
| 8 | Entity-to-entity or store-to-store flows on a DFD | Data must pass through a process |
| 9 | Decision table with the wrong number of rules, or merging rules with different actions | Rules = product of the number of values; merge only identical actions |
| 10 | Foreign keys drawn inside entities on the E-R diagram; M:N left unresolved | FKs appear only in relations (Ch4); resolve M:N with an associative entity |
| 11 | Storing calculated values (totals, balance, age) | Calculate them; say so in the data dictionary |
| 12 | FLOAT for money, INT for phone numbers | DECIMAL(10,2) for money; CHAR for phones and codes |
| 13 | Forms shown as screenshots with no design reasons | Name the guideline behind each design choice |
| 14 | DFD and dialogue diagram confused | DFD = movement of data; dialogue diagram = movement of the user between screens |
| 15 | UML models that contradict the E-R model or the business rules | Use one name for each thing everywhere; add a consistency table (§5.7) |
| 16 | Diagrams too small to read when printed | Export PNG at good resolution; one large diagram per page |
| 17 | Missing figure/table numbers and captions | Number by chapter; caption every figure and table |
| 18 | One member writes everything | Rotate leads; keep the meeting log; the viva will expose it |
| 19 | Leaving the report to the last week | Paste each lab's output into the report the same week |

---

## 10. Honesty and originality

- **The sample report is a model, not a template to copy.** It shows the *standard* and the
  *structure* expected. Model College is fictional and its numbers, interviews and diagrams belong
  to the course. A report that reuses its text, tables or diagrams with names changed will receive
  **zero** for the affected chapters, and the case may be reported under the college's
  academic-integrity rules.
- **Your evidence must be real.** Interview notes, questionnaire results and observation counts must
  come from your organisation. Inventing data is fabrication. If an organisation would not share a
  number (e.g. its exact costs), say so and explain how you estimated it.
- **Credit your sources.** Cite textbooks, Acts and websites in the references. Quote with
  quotation marks.
- **AI tools and online material** may help you understand a concept, but every diagram, table and
  paragraph in the report must be your group's own work that you can explain in the viva. If you
  used a tool, say how in the methodology.
- **Every member signs** a short declaration on the certificate page that the report is the group's
  own work.

---

## 11. Final checklist before printing

- [ ] Consent letter signed; personal data anonymised.
- [ ] Every lab output L1–L15 for **our** organisation is in the report and signed.
- [ ] Abstract states the problem, method and key results in under 250 words.
- [ ] Weighted scoring, six feasibility types, NPV/ROI/break-even with working, sensitivity check.
- [ ] Gantt chart, network diagram, CPM table, critical path stated with its length.
- [ ] Findings table with evidence; FR and NFR numbered and testable.
- [ ] Context, level-0 and level-1 DFDs balanced; decision tables full and reduced.
- [ ] Crow's-foot E-R with all cardinalities; business rules listed.
- [ ] Normalization from a real document; schema; data dictionary for every relation; MySQL tables built.
- [ ] Two forms, two reports, a dialogue diagram, a prototype.
- [ ] Use case, use-case description, activity, class, sequence and state diagrams, consistent with Ch3–4.
- [ ] All figures and tables numbered, captioned and referred to; diagrams readable in print.
- [ ] References and appendices complete; page numbers correct in the table of contents.
- [ ] Each member can explain every chapter; presentation rehearsed to 10 minutes.
