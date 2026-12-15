<!--
  IT 242 Software Design and Development — MODEL (SAMPLE) PROJECT REPORT
  This is a fictional exemplar written in the voice of a student group. Model College, Fewa Tech and all
  people, numbers and documents in it are invented for teaching. Every fact matches the IT 242 lecture
  decks and fifth/CASE_BIBLE.md. Read it with IT242_Project_Report_Guide.md. Do NOT copy it.
  Images are the course diagrams in ../images/ (relative to fifth/docs/).
-->

# Analysis and Design of a Student Information System for Model College, Pokhara

**A Project Report submitted in partial fulfilment of the requirements of the course
IT 242: Software Design and Development (Laboratory Work)**

**Bachelor of Information Management (BIM), 5th Semester**

---

> ⚠️ **FICTIONAL MODEL REPORT.** This is a sample report written for teaching. "Model College",
> "Fewa Tech", the group members and every interview, number and document below are invented. It shows
> students what a complete, top-quality IT 242 project report looks like. **Do not copy it.** Your group
> must study a real organisation of its own choice (see `IT242_Project_Report_Guide.md`).

---

**Submitted by (Group 7, BIM 5th Semester, Section A):**

| Name | Roll no. | Main role in the project |
|---|---|---|
| Aarati Gurung | 05 | Project manager (schedule, feasibility, report editor) |
| Bibek Thapa | 12 | Requirements analyst (interviews, questionnaire, DFDs) |
| Sushma Poudel | 27 | Data modeller (E-R diagram, normalization, database) |
| Nischal Adhikari | 33 | Interface and UML designer (forms, dialogues, UML) |

**Submitted to:** Lab Instructor, IT 242 — Department of Information Management

**Organisation studied:** Model College, Lakeside Road, Pokhara (fictional)

**Date of submission:** Poush 2083

---

## Certificate

This is to certify that the project report entitled **"Analysis and Design of a Student Information
System for Model College, Pokhara"** has been prepared by **Aarati Gurung, Bibek Thapa, Sushma Poudel
and Nischal Adhikari** (Group 7, BIM 5th Semester) under my supervision, as part of the laboratory work
of the course **IT 242: Software Design and Development**. The work recorded here was carried out by
the group during the semester and is, to the best of my knowledge, their own.

| Role | Name | Signature | Date |
|---|---|---|---|
| Supervisor / Lab instructor | ____________________ | __________ | ________ |
| Internal examiner | ____________________ | __________ | ________ |
| External examiner | ____________________ | __________ | ________ |

*(The lab sign-off sheet, signed by the instructor at each lab day for Labs L1–L16, is attached after
this page.)*

---

## Acknowledgement

We are grateful to the Principal of Model College for allowing us to study the college's admission,
fee and examination work, and for signing the consent letter that made this project possible. We
thank the IT coordinator, who was our main contact and patiently answered our questions over many
weeks. Special thanks go to the accountant, the admission clerk and the exam section chief, who gave us
interviews during their busiest season, let us observe the fee counter on deadline day and shared
blank copies of their registers, receipts and forms. We also thank the 412 students who answered our
online questionnaire.

We thank our lab instructor for guiding each lab day, checking our diagrams and pushing us to make
every number in this report traceable to evidence. Finally, we thank our families for their support.

— Group 7

---

## Abstract

Model College is a TU-affiliated college in Pokhara with about 1,800 students in the BIM, BBA and BBS
programmes. Today its admission records are kept in a paper register, fees in Excel, and marks in
separate Excel sheets for each department; notices are posted on a board and a Facebook page. As a
result the same student is typed three times, dues are discovered only when a student submits an
exam form, and result day is chaotic.

This report presents the **planning, analysis and design** of a web-based **Student Information
System (SIS)** with six modules: Admission, Fees (cash, eSewa and Khalti), Exam forms, Marks and
Results, Notices/SMS, and a Parent portal. In **planning** we selected the SIS by weighted scoring
(4.00 out of 5), scheduled the project as 10 activities that take **38 weeks** on the critical path
**A-B-C-E-H-J**, and showed it is economically feasible: **NPV = NPR 2,32,560**, **ROI = 5.39%** and
**break-even ≈ 4.53 years** at a 10% discount rate. In **analysis** we gathered requirements by
interviews, a questionnaire, observation and document study, and modelled them with a context
diagram, level-0 and level-1 data flow diagrams, decision tables (16 rules reduced to 5) and an E-R
diagram of 11 entity types. In **design** we normalized the user views and transformed the E-R model
into **12 relations in 3NF**, specified the MySQL physical design, redesigned the fee-entry form,
and drew the exam-form dialogue. Finally we modelled the system with UML use-case, class, sequence,
activity and state diagrams. The design is ready to hand to a developer.

**Keywords:** systems analysis and design, SDLC, feasibility, DFD, decision table, E-R model,
normalization, UML, student information system.

---

## Table of Contents

| # | Section | Page |
|---|---|---|
| | Certificate · Acknowledgement · Abstract | i–iv |
| | List of Figures · List of Tables | v–vi |
| 1 | Introduction | 1 |
| 1.1 | Background | 1 |
| 1.2 | Organisation profile | 1 |
| 1.3 | Problem statement | 3 |
| 1.4 | Objectives | 4 |
| 1.5 | Scope and limitations | 4 |
| 1.6 | Methodology and report structure | 5 |
| 2 | System Planning | 7 |
| 2.1 | Project identification and selection | 7 |
| 2.2 | Project scope (baseline) | 9 |
| 2.3 | Feasibility study | 10 |
| 2.4 | Project schedule: WBS, Gantt chart and critical path | 16 |
| 3 | System Analysis | 21 |
| 3.1 | Requirements gathering: methods and findings | 21 |
| 3.2 | Functional and non-functional requirements | 25 |
| 3.3 | Context diagram | 28 |
| 3.4 | Level-0 DFD | 29 |
| 3.5 | Level-1 DFD of process 4.0 | 31 |
| 3.6 | Decision tables | 33 |
| 3.7 | E-R diagram and business rules | 36 |
| 4 | System Design | 42 |
| 4.1 | Normalization | 42 |
| 4.2 | Relational schema and data dictionary | 45 |
| 4.3 | Physical database design | 52 |
| 4.4 | Form and report design | 55 |
| 4.5 | Interface and dialogue design | 59 |
| 5 | Object-Oriented Models (UML) | 62 |
| 6 | Conclusion and Future Work | 72 |
| | References | 74 |
| | Appendix A — Interview transcript (excerpt) | 75 |
| | Appendix B — Student questionnaire | 77 |

---

## List of Figures

| Fig. | Title | Section |
|---|---|---|
| 2.1 | Weighted scores of the three candidate projects | 2.1 |
| 2.2 | The six feasibility types | 2.3 |
| 2.3 | Break-even chart (cumulative present values) | 2.3.1 |
| 2.4 | Technical risk matrix | 2.3.2 |
| 2.5 | Work breakdown structure (WBS) | 2.4 |
| 2.6 | Gantt chart of the SIS project | 2.4 |
| 2.7 | Activity-on-node network diagram | 2.4 |
| 2.8 | Solved CPM network (ES, EF, LS, LF, slack) | 2.4 |
| 2.9 | Critical-path Gantt chart | 2.4 |
| 3.1 | Requirements-gathering methods used | 3.1 |
| 3.2 | Context diagram of the SIS | 3.3 |
| 3.3 | Context diagram of the fee and exam-form subsystem | 3.4 |
| 3.4 | Level-0 DFD of the fee and exam-form subsystem | 3.4 |
| 3.5 | Level-1 DFD of process 4.0 Process Exam Form | 3.5 |
| 3.6 | Complete exam-form decision table (16 rules) | 3.6 |
| 3.7 | Reduced exam-form decision table (5 rules) | 3.6 |
| 3.8 | E-R diagram — academic side with attributes | 3.7 |
| 3.9 | Full conceptual E-R diagram (identifiers only) | 3.7 |
| 3.10 | E-R diagram — fees, exam forms and marks with attributes | 3.7 |
| 4.1 | Marksheet in 3NF | 4.1 |
| 4.2 | Relational schema (1 of 2) — people and programmes | 4.2 |
| 4.3 | Relational schema (2 of 2) — fees, exam forms and marks | 4.2 |
| 4.4 | Fee-entry form — before redesign | 4.4 |
| 4.5 | Fee-entry form — after redesign | 4.4 |
| 4.6 | Standard form zones (exam form layout) | 4.4 |
| 4.7 | Dialogue diagram for exam-form submission | 4.5 |
| 4.8 | GUI window with controls | 4.5 |
| 5.1 | Use-case diagram | 5.1 |
| 5.2 | Activity diagram — exam-form submission | 5.3 |
| 5.3 | Class diagram (1 of 3) — people, programmes, courses | 5.4 |
| 5.4 | Class diagram (2 of 3) — enrolment and marks | 5.4 |
| 5.5 | Class diagram (3 of 3) — fees, payments, exam forms | 5.4 |
| 5.6 | Sequence diagram — Pay Fee via eSewa | 5.5 |
| 5.7 | State machine — EXAM_FORM | 5.6 |
| 5.8 | State machine — FEE_INVOICE | 5.6 |

## List of Tables

| Table | Title | Section |
|---|---|---|
| 1.1 | Model College at a glance | 1.2 |
| 1.2 | Problems, causes and effects | 1.3 |
| 1.3 | Scope: in and out | 1.5 |
| 2.1 | Weighted scoring of candidate projects | 2.1 |
| 2.2–2.3 | Costs and tangible benefits | 2.3.1 |
| 2.4 | Present value, NPV and break-even calculation | 2.3.1 |
| 2.5 | Technical risk register | 2.3.2 |
| 2.6–2.7 | Other feasibility types; legal checklist | 2.3.3–2.3.6 |
| 2.8–2.9 | PERT activity list; CPM results | 2.4 |
| 3.1–3.2 | Requirements-gathering plan; key findings | 3.1 |
| 3.3–3.4 | Functional and non-functional requirements | 3.2 |
| 3.5 | Data flows crossing the context boundary | 3.3 |
| 3.6 | Level-0 processes, stores and flows | 3.4 |
| 3.7 | Balancing check for process 4.0 | 3.5 |
| 3.8–3.9 | Reduced and late-fee decision tables | 3.6 |
| 3.10 | Entity types and identifiers | 3.7 |
| 3.11 | Relationships and cardinalities | 3.7 |
| 3.12 | Business rules | 3.7 |
| 4.1 | Merging the Admission and Accounts views | 4.1 |
| 4.2 | The 12 relations | 4.2 |
| 4.3–4.14 | Data dictionary (one table per relation) | 4.2 |
| 4.15 | Index decisions | 4.3 |
| 4.16 | Fee-entry form: before vs after | 4.4 |
| 4.17 | Design specification — daily collection report | 4.4 |
| 4.18 | Dialogue diagram boxes | 4.5 |
| 4.19 | GUI controls chosen | 4.5 |
| 5.1 | Use cases and actors | 5.1 |
| 5.2 | Use-case description — Pay Fee Online | 5.2 |
| 5.3 | Classes, attributes and operations | 5.4 |
| 5.4 | How the models agree with each other | 5.7 |

---

# Chapter 1 — Introduction

## 1.1 Background

Almost every college in Nepal keeps student data in several places at once: a paper admission
register, an accounts spreadsheet, exam-section files and notice boards. Each office works well on
its own, but the same student's details are copied again and again, and no one can see the whole
picture. An **information system** joins people, procedures, data, software and hardware so that
each fact is entered once and used everywhere.

The IT 242 syllabus asks each group to "prepare a report that includes at least analysis and design
phases of software development considering any appropriate organization". We chose **Model
College** because it has a clear, everyday problem (admission, fees and exams) that touches every
student, and because its staff agreed to give us access. We followed the **SDLC**: planning,
analysis and design. Implementation is outside our scope, but our design is detailed enough for a
developer to build from.

## 1.2 Organisation profile

**Model College** is a private, TU-affiliated college on Lakeside Road, Pokhara. It runs three
undergraduate programmes — **BIM, BBA and BBS** — with about **1,800 students**.

**Table 1.1 — Model College at a glance**

| Item | Detail |
|---|---|
| Name and location | Model College, Lakeside Road, Pokhara (fictional) |
| Affiliation | Tribhuvan University (TU) |
| Programmes | BIM, BBA, BBS |
| Students | about 1,800 |
| Key people | Principal; IT coordinator; admission clerk; accountant; exam section chief; teachers; campus IT officer |
| Other stakeholders | Students; parents/guardians |
| Current tools | Paper admission register; Excel for fees; separate Excel sheets for marks per department; notice board and Facebook page |
| Payment methods today | Cash at the counter; eSewa and Khalti (typed into Excel by hand at the end of the day) |

**Structure.** The principal (sponsor) heads the college; under him are the IT coordinator (with the
campus IT officer), administration (admission clerk, accountant), the exam section (exam chief) and
the academic departments (teachers of BIM, BBA and BBS).

**Main business processes we studied.**

1. **Admission** — the admission clerk writes the student's details into the paper register.
2. **Fees** — the accountant raises a fee invoice each semester in Excel and records cash and
   online payments; a receipt with a Bikram Sambat (BS) date is issued.
3. **Exam forms** — each semester the student submits an exam form; it may be accepted only if
   the student's dues are zero. Back-paper students pay a separate fee.
4. **Marks and results** — teachers send internal and final marks to the exam section, which
   combines department sheets and publishes results.
5. **Notices** — notices are pinned to a board and posted on Facebook.

## 1.3 Problem statement

During our first visit the IT coordinator summed up the problem in one sentence: *"The same student
is typed three times, we find out about dues only when the exam form comes in, and result day is
chaos."* Our requirements study (Chapter 3) confirmed this with evidence.

**Table 1.2 — Problems, causes and effects**

| Problem | Cause | Effect (evidence) |
|---|---|---|
| Same student typed 3× | Separate register, fee Excel and marks sheets | Typing errors; names spelled differently in each office |
| Dues found only at exam-form time | No link between fee records and exam forms | 41% of surveyed students missed a deadline because they didn't know their dues |
| Slow fee counter | Manual lookup, late fee calculated by hand | Average 9 minutes per payment on deadline day (observed 40 payments) |
| Inconsistent late fees | No enforced rule; phone waivers | 3 students 10 days late were charged NPR 500, NPR 300 and nothing |
| Online payments re-typed | eSewa/Khalti not linked to Excel | Day-end re-entry; mismatches with the gateway statement |
| Result-day chaos | Marks in separate department sheets, different formats | Crowds at the notice board; late corrections |
| Parents uninformed | No SMS or portal | Guardians learn about dues only after a form is rejected |

## 1.4 Objectives

**General objective:** to analyse the current student-administration system of Model College and
design a Student Information System (SIS) that records each student fact once and supports
admission, fees, exams, results, notices and parents.

**Specific objectives:**

1. To assess whether the SIS is worth building, using weighted scoring and the six feasibility
   types, including NPV, ROI and break-even analysis.
2. To prepare a realistic project schedule with a Gantt chart, network diagram and critical path.
3. To gather and document requirements using interviews, a questionnaire, observation and
   document analysis.
4. To model the processes (DFDs), the decision logic (decision tables) and the data (E-R diagram).
5. To design a normalized relational database, forms, reports and dialogues.
6. To model the system in UML (use-case, class, sequence, activity and state diagrams).

## 1.5 Scope and limitations

**Table 1.3 — Scope: in and out**

| IN scope (designed in this report) | OUT of scope |
|---|---|
| Admission (student and guardian records) | Library management |
| Fees: invoices, cash, eSewa and Khalti payments, late fee, receipts | Payroll and HR |
| Exam forms with the dues check | Hostel management |
| Marks (internal and final) and results | A native mobile app (the web app is mobile-friendly) |
| Notices and SMS to students and guardians | Coding, testing and installation (Unit 7 work) |
| Parent portal (view dues and results) | |

**Limitations of this study.**

- Model College and all data are **fictional**; in a real project every figure would be checked
  against the organisation's records.
- We modelled the **fee and exam-form subsystem** in full detail (level-0 and level-1 DFDs,
  decision tables). Admission, results and notices are modelled at the context and E-R level only.
- Cost and benefit figures were estimated with the accountant and the IT coordinator; they are
  estimates, which is why we include a sensitivity check (Section 2.3.1).
- The system is designed, not built. The development itself would be outsourced to a Pokhara
  software firm, **Fewa Tech** (fictional), as the IT coordinator plans.

## 1.6 Methodology and report structure

We followed the **SDLC** phases taught in Unit 1 using the free lab tools: planning in LibreOffice
Calc and ProjectLibre; analysis with Google Forms, draw.io and Calc; design with XAMPP (MySQL +
phpMyAdmin), Penpot and draw.io; and UML in draw.io.

Although we present the work as phases, the SIS itself would be **developed with Scrum** by Fewa
Tech (IT coordinator = Product Owner, senior developer = Scrum Master, 4 developers and 1 tester).
Our analysis and design documents form the starting product backlog.

---

# Chapter 2 — System Planning

## 2.1 Project identification and selection

Model College's principal had about **NPR 30 lakh** for IT this year and three requests: Accounts
wanted a fee system (which grew into the SIS), the librarian wanted a library system, and the BIM
teachers wanted an e-learning portal. Only one could be funded. A steering committee (principal,
IT coordinator, accountant, exam chief) agreed the **criteria and weights first**, then scored each
project from 1 (worst) to 5 (best). For technical risk, 5 means **lowest** risk.

**Table 2.1 — Weighted scoring of candidate projects**

| Criterion (weight) | A — SIS | B — Library system | C — E-learning portal |
|---|---|---|---|
| Strategic alignment (30) | 5 | 3 | 4 |
| Potential benefits (25) | 5 | 3 | 3 |
| Resource availability (15) | 3 | 4 | 3 |
| Project size / duration (10) | 2 | 4 | 3 |
| Technical difficulty / risk (20) | 3 | 4 | 2 |
| **Weighted total (÷100)** | **4.00** | **3.45** | **3.10** |

**Working.** Weights add to 30 + 25 + 15 + 10 + 20 = 100.

- A (SIS): 5×30 + 5×25 + 3×15 + 2×10 + 3×20 = 150 + 125 + 45 + 20 + 60 = 400 → **4.00**
- B (Library): 3×30 + 3×25 + 4×15 + 4×10 + 4×20 = 90 + 75 + 60 + 40 + 80 = 345 → **3.45**
- C (E-learning): 4×30 + 3×25 + 3×15 + 3×10 + 2×20 = 120 + 75 + 45 + 30 + 40 = 310 → **3.10**

![Weighted scores of the three candidate projects](../images/s11_weighted_scores.png)

*Figure 2.1 — Weighted scores. Each coloured block is one criterion's score × weight ÷ 100, stacked
into a bar per project. The SIS bar is tallest because it wins clearly on the two heaviest criteria,
strategic alignment and potential benefits, even though it loses on size and resources.*

**Decision.** The SIS is selected (4.00 of 5.00). The library system (3.45) is the runner-up and can
be scheduled next year; the e-learning portal (3.10) should wait until the SIS provides clean
student data. This fits the college's IS plan, whose mission is that "IS makes every service
visible", with a constraint of one IT officer and about NPR 30 lakh.

## 2.2 Project scope (baseline)

The SIS includes six modules — **Admission, Fees (cash + eSewa/Khalti), Exam forms, Marks &
Results, Notices/SMS and Parent portal** — and excludes library, payroll, hostel and a native mobile
app (Table 1.3). It is a web application (Laravel/PHP) with a MySQL database, to be built by Fewa
Tech using Scrum. The baseline project plan sets:

| Baseline item | Value |
|---|---|
| Start | 1 Shrawan 2083 (mid-July 2026) = week 0 |
| Duration | 38 weeks (≈ 9 months), go-live by the end of Chaitra 2083, before the next admission season |
| One-time cost | NPR 28,00,000 |
| Recurring cost | NPR 4,00,000 per year |
| Expected tangible benefit | NPR 12,00,000 per year |
| System life / discount rate | 5 years / 10% |
| Sponsor / Product Owner | Principal / IT coordinator |

## 2.3 Feasibility study

We assessed all six feasibility types taught in Unit 4.

![The six feasibility types](../images/s13_feasibility_six.png)

*Figure 2.2 — The six feasibility questions: is it worth it (economic), can it be built (technical),
will it be used (operational), can it be ready in time (schedule), is it legal (legal and
contractual), and will key people accept it (political).*

### 2.3.1 Economic feasibility

**Costs.** We classified every cost as one-time or recurring with the accountant and Fewa Tech's
quotation.

**Table 2.2 — One-time and recurring costs (NPR)**

| Cost item | Type | Amount |
|---|---|---|
| Development contract (Fewa Tech) | One-time | 20,00,000 |
| Server and network | One-time | 3,50,000 |
| Data conversion (Excel → MySQL) | One-time | 1,50,000 |
| Training | One-time | 1,50,000 |
| Site preparation | One-time | 1,00,000 |
| Planning study | One-time | 50,000 |
| **Total one-time (year 0)** | | **28,00,000** |
| Annual maintenance contract (AMC) | Recurring / yr | 2,00,000 |
| Hosting | Recurring / yr | 60,000 |
| SMS charges | Recurring / yr | 60,000 |
| Payment-gateway charges | Recurring / yr | 30,000 |
| IT support | Recurring / yr | 50,000 |
| **Total recurring (years 1–5)** | | **4,00,000 per year** |

Intangible cost: staff stress and extra effort during changeover.

**Table 2.3 — Tangible benefits (NPR per year)**

| Benefit | Amount | Why |
|---|---|---|
| Clerk overtime saved (no 3× typing) | 4,50,000 | Directly reduces salary cost |
| Fee leakage recovered (dues tracked) | 5,50,000 | Money that was never collected |
| Printing and paper saved | 2,00,000 | Receipts, registers and notices online |
| **Total tangible benefit** | **12,00,000** | Enters the NPV table |

Intangible benefits: parent trust, calm result days, and live dashboards for the principal.

**Why discounting matters.** A naive payback is 28 ÷ (12 − 4) = 3.5 years, but rupees received in
later years are worth less today, so we discount at 10%. Discount factor = 1 ÷ (1.10)ⁿ, rounded to
4 decimal places: 1.0000, 0.9091, 0.8264, 0.7513, 0.6830, 0.6209.

**Table 2.4 — Present value, NPV and break-even (NPR)**

| Year | Benefit | Cost | Discount factor | PV benefit | PV cost | Net PV | Cumulative net PV |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 28,00,000 | 1.0000 | 0 | 28,00,000 | −28,00,000 | −28,00,000 |
| 1 | 12,00,000 | 4,00,000 | 0.9091 | 10,90,920 | 3,63,640 | 7,27,280 | −20,72,720 |
| 2 | 12,00,000 | 4,00,000 | 0.8264 | 9,91,680 | 3,30,560 | 6,61,120 | −14,11,600 |
| 3 | 12,00,000 | 4,00,000 | 0.7513 | 9,01,560 | 3,00,520 | 6,01,040 | −8,10,560 |
| 4 | 12,00,000 | 4,00,000 | 0.6830 | 8,19,600 | 2,73,200 | 5,46,400 | −2,64,160 |
| 5 | 12,00,000 | 4,00,000 | 0.6209 | 7,45,080 | 2,48,360 | 4,96,720 | **2,32,560** |
| **Total** | | | | **45,48,840** | **43,16,280** | **2,32,560** | |

**Results.**

- **NPV** = Σ PV benefits − Σ PV costs = 45,48,840 − 43,16,280 = **NPR 2,32,560** (positive →
  economically feasible). *(With unrounded factors the NPV is NPR 2,32,629; the NPR 69 gap is
  rounding.)*
- **ROI** = NPV ÷ Σ PV costs = 2,32,560 ÷ 43,16,280 = **5.39%**.
- **Break-even.** The cumulative net PV first turns positive in year 5. Fraction of year 5 needed =
  (net PV of year 5 − cumulative at end of year 5) ÷ net PV of year 5 = (4,96,720 − 2,32,560) ÷
  4,96,720 = 2,64,160 ÷ 4,96,720 = 0.53. Break-even = 4 + 0.53 ≈ **4.53 years** (about 4 years
  6 months) — inside the 5-year life, but only just, and much later than the naive 3.5 years.

![Break-even chart](../images/s14_breakeven.png)

*Figure 2.3 — Break-even chart. The cumulative PV of costs starts high at NPR 28 lakh in year 0 and
rises slowly; the cumulative PV of benefits starts at zero and rises faster. The two lines cross at
about 4.53 years; to the right of the crossing the SIS is in the profit zone.*

**Sensitivity check.** The accountant warned that fee-leakage recovery might be smaller than
estimated. If tangible benefits are only **NPR 10,00,000** a year, PV benefits = 10,00,000 × 3.7907
(the sum of the factors for years 1–5) = NPR 37,90,700, and **NPV = 37,90,700 − 43,16,280 =
NPR −5,25,580** (negative). So the decision depends on the fee-leakage estimate and on the
intangible benefits. We recommend that the college verifies the leakage figure from last year's
dues list before signing the contract.

**Verdict:** economically feasible, with a small margin (ROI 5.39%) that is sensitive to the
benefit estimate.

### 2.3.2 Technical feasibility

Technical feasibility is mainly an assessment of **project risk**. We rated the four risk factors
from 1 (low) to 3 (high).

**Table 2.5 — Technical risk register**

| Risk factor | Rating (1–3) | Evidence | Mitigation |
|---|---|---|---|
| Project size | 2 — Medium | 6 people, 9 months, 6 modules, 4 offices | Incremental releases; fees module first |
| Project structure | 2 — Medium | Admission and fee rules known; scholarship and back-paper rules unclear | Rules workshop with the exam chief before sprint 3 |
| Team familiarity with technology | 2 — Medium | Fewa Tech knows Laravel/MySQL; eSewa/Khalti APIs are new to them | Sprint-1 prototype on the payment sandbox |
| User familiarity | 3 — High | Clerks have used only Excel; parents are new to portals | Early training; keep Excel in parallel for one term |
| **Total** | **9 / 12** | **MEDIUM-HIGH** | **Feasible with mitigations** |

![Technical risk matrix](../images/s15_risk_matrix.png)

*Figure 2.4 — Risk matrix. Columns are project structure (high = clear, stable requirements; low =
unclear, changing requirements); rows are the team's familiarity with the technology; each cell gives
the risk for a large and a small project. The SIS core modules (Laravel/MySQL, known to Fewa Tech)
sit in a high-familiarity cell (low risk); the eSewa/Khalti link (API new to Fewa Tech) sits in the
low-familiarity, low-structure cell (high risk) — which is why it is prototyped first.*

**Verdict:** technically feasible, with the risk concentrated in the payment integration and in the
users.

### 2.3.3 – 2.3.6 Operational, schedule, legal and political feasibility

**Table 2.6 — The other four feasibility types**

| Type | Question | SIS evidence | Verdict and action |
|---|---|---|---|
| Operational | Will it solve the problem and be used? | Removes 3× typing; clerks fear losing overtime | Feasible if clerks are involved and given new roles (data verification, help desk) |
| Schedule | Ready before the deadline? | 38 weeks; admission season is fixed | Tight — release admission and fees first, results later |
| Legal and contractual | Any legal or contract obstacle? | Student personal data; online payments; vendor contract | Feasible — privacy consent, merchant agreement, IP and AMC clauses |
| Political | Will powerful people support it? | The exam chief controls the marks sheets today | Feasible if the exam chief becomes owner of the marks module |

**Table 2.7 — Legal and contractual checklist**

| Issue | Law / document | What the SIS must do |
|---|---|---|
| Student personal data | Individual Privacy Act, 2075 | Consent on the admission form; role-based access; use data only for its purpose |
| Electronic receipts and records | Electronic Transactions Act, 2063 | Valid e-records, audit trail, backups |
| Online fee collection | eSewa/Khalti merchant agreement | Follow settlement and refund terms |
| Exam and result rules | TU regulations | Grading, re-totalling and back-paper rules |
| Ownership of code | Vendor contract (IP clause) | The college owns the source code and data |
| Support after go-live | AMC contract (NPR 2 lakh per year) | Response times and bug-fix terms written down |

*(The college's legal adviser should confirm the current versions of these Acts; this table lists
what to check, not legal advice.)*

**Overall feasibility verdict.** The SIS is **feasible**: economically positive (NPV NPR 2,32,560),
technically feasible at medium-high risk with clear mitigations, operationally and politically
feasible if clerks and the exam chief are involved, legally feasible with the checklist above, and
schedule-feasible if admission and fees are released first. We recommend **proceeding**.

## 2.4 Project schedule: WBS, Gantt chart and critical path

### Work breakdown structure

We broke the project into **7 deliverables and 20 work packages**.

![Work breakdown structure](../images/s8_wbs.png)

*Figure 2.5 — WBS. Level 0 is the whole SIS project (38 weeks, NPR 28 lakh). Level 1 has seven
deliverables: 1 Project management, 2 Requirements, 3 Design, 4 Development, 5 Data migration,
6 Testing, 7 Training and go-live. Level 2 has the 20 work packages, e.g. 3.1 Database design,
3.2 UI and screen prototype, 4.3 eSewa/Khalti integration, 5.1 Clean Excel data.*

### Activities and PERT estimates

The work packages were grouped into **10 schedule activities, A–J**. For each, Fewa Tech gave an
optimistic (o), most likely (m) and pessimistic (p) estimate in weeks, and we computed the PERT
expected time **te = (o + 4m + p) ÷ 6** and standard deviation **σ = (p − o) ÷ 6**.

**Table 2.8 — Activity list with PERT estimates (weeks)**

| ID | Activity | WBS codes | o / m / p | te | σ | Predecessors |
|---|---|---|---|---|---|---|
| A | Initiate & plan project | 1.1 | 2 / 3 / 4 | 3 | 0.33 | — |
| B | Requirements determination | 2.1–2.3 | 5 / 6 / 13 | 7 | 1.33 | A |
| C | Database & system design | 3.1, 3.3 | 4 / 5 / 6 | 5 | 0.33 | B |
| D | UI design & prototype | 3.2 | 2 / 4 / 6 | 4 | 0.67 | B |
| E | Admission, Fees & Notices dev | 4.1, 4.3 | 11 / 14 / 23 | 15 | 2.00 | C, D |
| F | Exam, Results & Portal dev | 4.2 | 9 / 12 / 15 | 12 | 1.00 | C |
| G | Data migration | 5.1–5.3 | 3 / 5 / 13 | 6 | 1.67 | C |
| H | Integration & system testing | 6.1–6.2 | 4 / 5 / 12 | 6 | 1.33 | E, F |
| I | User training | 7.1 | 2 / 3 / 4 | 3 | 0.33 | E |
| J | Install & go-live | 7.2–7.3 | 1 / 2 / 3 | 2 | 0.33 | G, H, I |

Example: B = (5 + 4×6 + 13) ÷ 6 = 42 ÷ 6 = 7 weeks. The pessimistic value is high because the exam
chief is busy during board exams. The durations add up to **63 weeks of work**, but because some
activities run in parallel the project takes only **38 weeks**.

### Gantt chart

![Gantt chart of the SIS project](../images/s8_sis_gantt.png)

*Figure 2.6 — Gantt chart. Activities A–J are listed down the left; time runs across in weeks (0–40)
with BS months (Shrawan to Baisakh) on top. Each bar starts at the activity's earliest start. E
(15 weeks) is the longest bar; E, F and G all start at week 15 and run in parallel; go-live (J)
ends at week 38, about the end of Chaitra 2083.*

The same schedule in text form (`#` = critical activity, `=` = activity with slack, one column =
one week):

```
Week      0         1         2         3
          01234567890123456789012345678901234567
A ( 3 wk) ###...................................
B ( 7 wk) ...#######............................
C ( 5 wk) ..........#####.......................
D ( 4 wk) ..........====........................
E (15 wk) ...............###############........
F (12 wk) ...............============...........
G ( 6 wk) ...............======.................
H ( 6 wk) ..............................######..
I ( 3 wk) ..............................===.....
J ( 2 wk) ....................................##
```

### Network diagram and critical path

![Activity-on-node network diagram](../images/s8_network_aon.png)

*Figure 2.7 — Activity-on-node network. Each box is an activity and each arrow means "must finish
before". From Start, A leads to B; B splits into C and D; C feeds E, F and G; D feeds E; E feeds H
and I; F feeds H; G, H and I all feed J, which leads to Finish.*

The network has six paths: A-B-C-E-H-J (38 weeks), A-B-D-E-H-J (37), A-B-C-F-H-J (35),
A-B-C-E-I-J (35), A-B-D-E-I-J (34) and A-B-C-G-J (23). The longest is the critical path.

**CPM rules used.** Forward pass: ES = largest EF of all predecessors (0 at the start), EF = ES +
duration. Backward pass: LF = smallest LS of all successors (38 for the last activity), LS = LF −
duration. Slack = LS − ES.

**Table 2.9 — CPM results (weeks)**

| Activity | Duration | ES | EF | LS | LF | Slack | Critical? |
|---|---|---|---|---|---|---|---|
| A | 3 | 0 | 3 | 0 | 3 | 0 | Yes |
| B | 7 | 3 | 10 | 3 | 10 | 0 | Yes |
| C | 5 | 10 | 15 | 10 | 15 | 0 | Yes |
| D | 4 | 10 | 14 | 11 | 15 | 1 | No |
| E | 15 | 15 | 30 | 15 | 30 | 0 | Yes |
| F | 12 | 15 | 27 | 18 | 30 | 3 | No |
| G | 6 | 15 | 21 | 30 | 36 | 15 | No |
| H | 6 | 30 | 36 | 30 | 36 | 0 | Yes |
| I | 3 | 30 | 33 | 33 | 36 | 3 | No |
| J | 2 | 36 | 38 | 36 | 38 | 0 | Yes |

**Critical path: A-B-C-E-H-J = 3 + 7 + 5 + 15 + 6 + 2 = 38 weeks.** Any delay on these six
activities delays go-live by the same amount. D can slip 1 week, F and I 3 weeks, and G (data
migration) up to 15 weeks without moving go-live.

![Solved CPM network](../images/s9_cpm_network.png)

*Figure 2.8 — Solved CPM network. Every node shows ES and EF in its top row and LS and LF in its
bottom row, with slack in the bottom middle; the zero-slack nodes A, B, C, E, H and J form the
critical path.*

![Critical-path Gantt chart](../images/s9_gantt_critical.png)

*Figure 2.9 — The same answer as a Gantt chart with BS months (Shrawan to Chaitra) on top. Red bars
(A, B, C, E, H, J) have zero slack; blue bars (D, F, G, I) are followed by a hatched block showing
how far each may slide (1, 3, 15 and 3 weeks). A diamond marks go-live at week 38.*

**Schedule risk.** Using the σ values of the critical activities, the variance of the path is
0.11 + 1.78 + 0.11 + 4 + 1.78 + 0.11 = 7.89, so σ ≈ 2.8 weeks. Promising exactly 38 weeks is only
a 50% promise; finishing within 40 weeks is about 76% likely (z = 2 ÷ 2.8 ≈ 0.71).

**What-if analysis (from ProjectLibre).** If D slips 3 weeks, the project becomes 40 weeks and the
critical path moves to A-B-D-E-H-J. If F, G or I slip 3 weeks, go-live stays at week 38 because
each has at least 3 weeks of slack. If E slips 3 weeks, go-live moves to week 41.

**Baseline and tracking.** We saved the plan as a **baseline** in ProjectLibre with the NPR 28 lakh
costed resources. In a simulated status check at the end of week 20 (Mangsir), C had finished one
week late and E, F and G had started at week 16; E was only 20% done instead of the planned 33%,
so the software forecast go-live at **week 40** against the baseline of 38. The recommended action
is to crash E (add a fifth developer for 4 weeks, about NPR 1 lakh) and inform the principal early.

---

# Chapter 3 — System Analysis

Analysis has two parts: **requirements determination** (finding out what happens today and what is
needed) and **requirements structuring** (organising those facts into process, logic and data
models). This chapter does both.

## 3.1 Requirements gathering: methods and findings

No single method shows the whole truth, so we combined four traditional methods with two
contemporary ones.

![Requirements-gathering methods: depth versus reach](../images/s17_methods_map.png)

*Figure 3.1 — Traditional methods placed on two axes: how many people they reach (left to right)
and how deep the information is (bottom to top). Interviews are deep but reach few people; the
questionnaire reaches all 1,800 students but with fixed questions; observation shows what people
actually do; document analysis needs no people. A note reminds us to combine them: interview the
accountant (depth), survey students (reach), watch the fee counter (truth), read the receipts
(facts).*

**Table 3.1 — Requirements-gathering plan (two weeks at Model College)**

| Method | With whom / what | When | Output |
|---|---|---|---|
| Interviews (45 min each, guide sent 2 days ahead) | Principal, IT coordinator, admission clerk, accountant, exam section chief, one teacher | Week 1 | 6 interview notes, each confirmed by the interviewee within 48 hours |
| Questionnaire (10-item Google Form) | All students (link on the Facebook page and in class) | Weeks 1–2 | 412 replies, tabulated in Calc |
| Group interview (nominal group technique) | The three department clerks | Week 2 | Ranked list of needs |
| Direct observation | Fee counter, 9 am – 1 pm on exam-form deadline day | Week 2 | Timed log of 40 payments |
| Document analysis | 20 real receipts, the fee-rule notice, the admission register, the accountant's dues Excel, a marksheet | Weeks 1–2 | Rules, data items, informal practices |
| JAD (one day, observed) | Accountant, exam chief, admission clerk, IT coordinator, principal; Fewa Tech facilitator and scribe | Week 2 | Signed-off rules and a sketched fee screen |
| Prototype review | Accountant using a clickable fee screen | Week 2 | Two missed requirements found |

Our interview guide for the accountant used **four open questions** first (walk me through a fee
payment; how do you check dues; what special cases occur; what problems do you face) and then
**four closed questions** to confirm exact figures (receipts on a peak day; is the late fee NPR 50
per day; is there a maximum and how much; are eSewa/Khalti payments in the same sheet as cash). An
excerpt is in **Appendix A**, and the questionnaire is in **Appendix B**.

**Table 3.2 — Key findings and their evidence**

| # | Finding | Evidence (method) | Requirement it creates |
|---|---|---|---|
| F1 | The same student's details are typed three times (register, fee Excel, marks sheet) | Interviews with clerk, accountant, exam chief; documents | One STUDENT record, used by every module |
| F2 | 63% of students pay by eSewa or Khalti | Questionnaire (412 replies) | Online payment with automatic recording |
| F3 | 41% missed a deadline because they did not know their dues | Questionnaire | Students and guardians can see dues; SMS reminders |
| F4 | A fee payment takes 9 minutes on average on deadline day (the accountant estimated 2) | Observation (40 payments timed) | Lookup by student ID; late fee calculated automatically |
| F5 | 6 students were sent home to fetch old receipts | Observation | Payment history available on screen |
| F6 | The accountant phoned the principal twice to approve waivers | Observation | A formal "waiver approved by principal" step |
| F7 | Late fee rule: NPR 50 per day after the due date, maximum NPR 1,000 (reached at 20 days) | Fee-rule notice; accountant interview | Late-fee calculation rule (decision table 3.9) |
| F8 | Three students 10 days late were charged NPR 500, NPR 300 and nothing | 20 receipts (documents) | The SIS must calculate, not the clerk |
| F9 | eSewa payments are typed into Excel by hand at day-end | Accountant interview | Gateway callback records payment automatically |
| F10 | Scholarships are deducted before late fees | Interview confirmation (48-hour review) | Scholarship reduces the invoice amount |
| F11 | "Dues" include back-paper fees; back-paper students pay a separate fee at the exam form | JAD (principal decided); accountant interview | Dues check and back-paper fee rule |
| F12 | Clerks' top need: "one marks format" for all departments | Group interview (NGT) | Single MARKS table with exam types |
| F13 | The accountant wants the student's name shown after the ID, and BS dates | Prototype review | Name shown read-only; BS dates on screens and receipts |

## 3.2 Functional and non-functional requirements

**Functional requirements** state *what* the system must do. **Non-functional requirements** state
*how well* it must do it, or under what constraints. Every requirement below is specific and
testable and is traced to a finding.

**Table 3.3 — Functional requirements**

| ID | Module | The system shall… | Source |
|---|---|---|---|
| FR1 | Admission | Register a student once with ID, name, date of birth, phone, address and programme | F1 |
| FR2 | Admission | Record one or more guardians for each student (at least one) | F3 |
| FR3 | Fees | Generate a fee invoice per student per semester, reduced by any scholarship | F10 |
| FR4 | Fees | Record cash and bank payments at the counter in ≤ 4 clicks and print a BS-dated receipt | F4, F13 |
| FR5 | Fees | Accept eSewa and Khalti payments and record them automatically from the gateway confirmation | F2, F9 |
| FR6 | Fees | Calculate the late fee at NPR 50 per day after the due date, maximum NPR 1,000 | F7, F8 |
| FR7 | Fees | Allow a late-fee waiver only with the principal's approval, recorded with the approver's name | F6 |
| FR8 | Fees | Show each student's dues = unpaid invoice balances, including late fees | F3, F11 |
| FR9 | Exam forms | Accept an exam form only if the student's dues are zero; otherwise reject it and send a dues SMS | F11 |
| FR10 | Exam forms | Add the back-paper fee for back-paper students | F11 |
| FR11 | Exam forms | Send the approved exam-form list to the exam section | Exam chief interview |
| FR12 | Marks & results | Let teachers enter internal and final marks per course in one format | F12 |
| FR13 | Marks & results | Publish results and marksheets online | Problem statement |
| FR14 | Notices/SMS | Send dues reminders and result SMS to guardians | F3 |
| FR15 | Parent portal | Let students and parents view dues and results | F3 |
| FR16 | Reports | Produce the daily collection report, dues list and marksheet | Accountant, principal |

**Table 3.4 — Non-functional requirements**

| ID | Type | Requirement (testable) |
|---|---|---|
| NFR1 | Performance | A receipt is printed within 3 seconds with 50 users working at once |
| NFR2 | Performance / usability | The fee screen loads within 3 seconds on a 4G phone |
| NFR3 | Usability | A clerk records a cash payment in ≤ 4 clicks |
| NFR4 | Localisation | All receipts and screens show Bikram Sambat (BS) dates |
| NFR5 | Security | Only the accountant role can create or edit an invoice |
| NFR6 | Security / legal | Personal data is shown only to authorised roles; consent is taken on the admission form |
| NFR7 | Reliability | Nightly full backup, weekly off-site copy, monthly test restore; server disks in RAID 1 |
| NFR8 | Capacity | Handles about 1,800 students and about 9,000 payments a year, half of them in the two admission months |
| NFR9 | Integrity | The same eSewa/Khalti reference can never be recorded twice |

## 3.3 Context diagram

The context diagram shows the whole SIS as **one process (0)** with the external entities around
it and the data flows between them. It has no data stores.

![Context diagram of the SIS](../images/s19_context_sis.png)

*Figure 3.2 — Context diagram (Gane & Sarson notation). The rounded box in the centre is process 0,
"Student Information System (SIS)". Six external entities surround it: Student, Teacher, Exam
Section, Principal, Guardian and Payment Gateway (eSewa/Khalti). Arrows show the flows listed in
Table 3.5.*

**Table 3.5 — Data flows crossing the SIS boundary**

| External entity | Flows into the SIS | Flows out of the SIS |
|---|---|---|
| Student | admission details; cash fee payment; exam form application | fee receipt; exam-form status; result / marksheet |
| Teacher | internal and final marks | — |
| Exam Section | — | approved exam-form list |
| Principal | — | management reports |
| Guardian | — | dues and result SMS |
| Payment Gateway (eSewa/Khalti) | online payment confirmation | — |

## 3.4 Level-0 DFD

We decomposed the **fee and exam-form subsystem** in detail because it holds most of the problems
in Table 1.2. First we drew its own context diagram to fix the boundary.

![Context diagram of the fee and exam-form subsystem](../images/s20_context_fee_exam.png)

*Figure 3.3 — Context diagram of the fee and exam-form subsystem. Seven flows cross the boundary:
three in (exam form application and cash payment from Student; online payment confirmation from the
Payment Gateway) and four out (exam-form status and fee receipt to Student; approved exam-form list
to Exam Section; dues reminder SMS to Guardian). Every level-0 diagram of this subsystem must show
exactly these seven.*

![Level-0 DFD of the fee and exam-form subsystem](../images/s20_level0.png)

*Figure 3.4 — Level-0 DFD. Four processes (1.0 Generate Fee Invoices, 2.0 Record Payment, 3.0 Send
Dues Reminders, 4.0 Process Exam Form), three data stores (D1 Students, D2 Invoices & Payments,
D3 Exam Forms) and the four external entities of Figure 3.3.*

**Table 3.6 — Level-0 processes, stores and flows**

| Process | Inputs | Outputs |
|---|---|---|
| 1.0 Generate Fee Invoices | programme & scholarship (from D1 Students) | new invoices (to D2) |
| 2.0 Record Payment | cash payment (Student); online payment confirmation (Payment Gateway); invoice details (D2) | fee receipt (Student); payment record (D2) |
| 3.0 Send Dues Reminders | guardian phone (D1); outstanding dues (D2) | dues reminder SMS (Guardian) |
| 4.0 Process Exam Form | exam form application (Student); dues balance (D2) | exam-form status (Student); accepted exam form (D3); approved exam-form list (Exam Section) |

**Balancing with Figure 3.3.** The three inputs (exam form application, cash payment, online payment
confirmation) and four outputs (exam-form status, fee receipt, approved exam-form list, dues
reminder SMS) on the level-0 diagram are exactly the seven boundary flows of the subsystem's
context diagram, so the two levels are **balanced**. We also checked the DFD rules: every process
has at least one input and one output (no black holes or miracles), no data moves directly between
two external entities, between an entity and a store, or between two stores.

## 3.5 Level-1 DFD of process 4.0

Process 4.0 Process Exam Form contains the most important business rule (dues must be zero), so we
decomposed it into four sub-processes.

![Level-1 DFD of process 4.0](../images/s20_level1_exam.png)

*Figure 3.5 — Level-1 DFD of 4.0. The student's exam form application enters 4.1 Check Dues, which
reads the dues balance from D2. If dues are zero, a cleared application goes to 4.2 Compute Exam
Fee, which passes the form plus exam fee to 4.3 Record Exam Form; 4.3 writes the accepted exam
form to D3 and sends an acceptance to 4.4 Notify Outcome. If dues are not zero, 4.1 sends a
rejection straight to 4.4. Process 4.4 sends the exam-form status to the Student and the approved
exam-form list to the Exam Section.*

**Table 3.7 — Balancing check for process 4.0**

| Flow | On level 0 (4.0) | On level 1 (4.1–4.4) | Balanced? |
|---|---|---|---|
| exam form application (in, from Student) | ✓ | into 4.1 | ✓ |
| dues balance (in, from D2) | ✓ | into 4.1 | ✓ |
| exam-form status (out, to Student) | ✓ | from 4.4 | ✓ |
| accepted exam form (out, to D3) | ✓ | from 4.3 | ✓ |
| approved exam-form list (out, to Exam Section) | ✓ | from 4.4 | ✓ |

The internal flows (cleared application, rejection, form + exam fee, acceptance) appear only on
level 1, which is correct. Processes 1.0, 2.0 and 3.0 are simple enough to be left as primitives.
The exact logic inside 4.2 is modelled with a decision table in the next section.

## 3.6 Decision tables

The exam-form rules from the fee notice, the interviews and the JAD are:

- an exam form is accepted **only if dues are zero**;
- if it is submitted after the due date, a **late fee** is added (NPR 50 per day, maximum NPR 1,000);
- **back-paper** students pay a separate back-paper fee;
- **scholarships** reduce invoice amounts.

**Step 1 — conditions:** C1 Dues zero (balance = 0)? · C2 Submitted late (after due date)? ·
C3 Back-paper student? · C4 Scholarship holder? (all Y/N).
**Step 2 — actions:** A1 Accept exam form · A2 Reject + send dues SMS · A3 Add late fee (NPR 50/day,
max 1,000) · A4 Add back-paper fee.
**Step 3 — number of rules:** 4 yes/no conditions → 2⁴ = **16 rules**.
**Step 4 — fill the actions.**

**Complete decision table (16 rules)**

| Conditions / actions | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 Dues zero? | Y | Y | Y | Y | Y | Y | Y | Y | N | N | N | N | N | N | N | N |
| C2 Submitted late? | Y | Y | Y | Y | N | N | N | N | Y | Y | Y | Y | N | N | N | N |
| C3 Back-paper student? | Y | Y | N | N | Y | Y | N | N | Y | Y | N | N | Y | Y | N | N |
| C4 Scholarship holder? | Y | N | Y | N | Y | N | Y | N | Y | N | Y | N | Y | N | Y | N |
| A1 Accept exam form | X | X | X | X | X | X | X | X | | | | | | | | |
| A2 Reject + send dues SMS | | | | | | | | | X | X | X | X | X | X | X | X |
| A3 Add late fee | X | X | X | X | | | | | | | | | | | | |
| A4 Add back-paper fee | X | X | | | X | X | | | | | | | | | | |

![Complete exam-form decision table](../images/s21_dt_full.png)

*Figure 3.6 — The same 16-rule table as drawn in the lab. Rules 1–8 (dues are zero) accept the form
and add the late fee and/or back-paper fee as C2 and C3 say; rules 9–16 (dues not zero) always
reject.*

**Step 5 — reduce.** (a) Every pair of rules that differs only in C4 (1+2, 3+4, … 15+16) has
identical actions, because the scholarship has already lowered the invoice — so C4 becomes "–"
(doesn't matter): 8 rules. (b) The four "dues not zero" rules all have only A2, so C2 and C3 do not
matter either: they merge into one rule N – – –. (c) The four "dues zero" rules have different
actions and cannot be merged. Result: **4 + 1 = 5 rules**.

**Table 3.8 — Reduced decision table**

| Conditions / actions | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| C1 Dues zero? | Y | Y | Y | Y | N |
| C2 Submitted late? | Y | Y | N | N | – |
| C3 Back-paper student? | Y | N | Y | N | – |
| C4 Scholarship holder? | – | – | – | – | – |
| A1 Accept exam form | X | X | X | X | |
| A2 Reject + send dues SMS | | | | | X |
| A3 Add late fee | X | X | | | |
| A4 Add back-paper fee | X | | X | | |
| Original rules covered | 1–2 | 3–4 | 5–6 | 7–8 | 9–16 |

**Coverage check:** R1–R4 cover 2 cases each (8) and R5 covers 2 × 2 × 2 = 8; total 16 ✓.

![Reduced exam-form decision table](../images/s21_dt_reduced.png)

*Figure 3.7 — The reduced 5-rule table. The dash "–" means the condition does not affect the actions.
C4 is "–" everywhere; if dues are not zero, nothing else matters.*

**Late-fee rule (extended entry).** The cap of NPR 1,000 is reached at 1,000 ÷ 50 = 20 days, so the
condition "days late" has three values and the table has three rules (not 2ⁿ).

**Table 3.9 — Late-fee extended-entry decision table**

| Condition: days late | 0 | 1–19 | 20 or more |
|---|---|---|---|
| Action: late fee | NPR 0 | NPR 50 × days | NPR 1,000 (cap) |

Test cases: 0 days → NPR 0; 7 days → NPR 350; 19 days → NPR 950; 20 days → NPR 1,000; 35 days →
NPR 1,000. These five values were later used as boundary test cases for the design.

## 3.7 E-R diagram and business rules

We built the conceptual data model from the documents (register, receipts, marksheet) and the
interviews, asking for each "thing": what identifies it, what describes it, how it relates to
others, and how many.

**Table 3.10 — Entity types and identifiers**

| Entity | Identifier | Other attributes | Kind |
|---|---|---|---|
| PROGRAMME | programme_code | name, years | Regular |
| STUDENT | student_id | name, dob, phone, address | Regular |
| GUARDIAN | guardian_id | name, phone, relation | Regular |
| TEACHER | teacher_id | name, department | Regular |
| COURSE | course_code | title, credit, semester | Regular |
| EXAM_TYPE | exam_type | name, weight | Regular (added during modelling) |
| FEE_INVOICE | invoice_no | semester, amount, due_date | Regular |
| PAYMENT | payment_id | amount, method [cash / eSewa / Khalti / bank], paid_on | Regular |
| EXAM_FORM | form_id | semester, status | Regular |
| ENROLMENT | (student + course) | semester, year | Associative (resolves STUDENT–COURSE M:N) |
| MARKS | (student + course + exam type) | marks | Associative (ternary) |

**Why EXAM_TYPE was added.** The case's MARKS(student_id, course_code, exam_type, marks) records
internal and final marks separately, and each exam type has a weight. Treating exam type as its own
entity makes MARKS a **ternary associative entity** of STUDENT, COURSE and EXAM_TYPE.

**Table 3.11 — Relationships and cardinalities (crow's foot)**

| Relationship | Type | One side reads | Other side reads |
|---|---|---|---|
| TEACHER coordinates PROGRAMME | 1:1 (optional) | A teacher coordinates 0 or 1 programme | A programme has exactly 1 coordinator |
| TEACHER teaches COURSE | 1:M | A teacher teaches 0..many courses | A course has exactly 1 teacher |
| PROGRAMME offers COURSE | 1:M | A programme offers 1..many courses | A course belongs to exactly 1 programme |
| PROGRAMME enrols STUDENT | 1:M | A programme enrols 0..many students | A student is in exactly 1 programme |
| STUDENT has GUARDIAN | 1:M | A student has 1..many guardians | A guardian belongs to exactly 1 student |
| STUDENT – ENROLMENT – COURSE | M:N | A student has 0..many enrolments | A course has 0..many enrolments |
| COURSE is prerequisite for COURSE | M:N unary | A course requires 0..many courses | A course is required by 0..many |
| STUDENT is billed FEE_INVOICE | 1:M | A student has 0..many invoices | An invoice is for exactly 1 student |
| FEE_INVOICE is settled by PAYMENT | 1:M | An invoice has 0..many payments | A payment is for exactly 1 invoice |
| STUDENT submits EXAM_FORM | 1:M | A student submits 0..many forms | A form belongs to exactly 1 student |
| MARKS (STUDENT–COURSE–EXAM_TYPE) | ternary | Each parent has 0..many marks | Each mark has exactly 1 of each |

That is **11 entity types** (9 regular + 2 associative) and **11 relationships** (including 1 unary
and 1 ternary), drawn as 14 lines because ENROLMENT adds two lines and MARKS adds three. The
prerequisite relationship carries the attribute **min_grade**. Foreign keys are *not* drawn on a
conceptual E-R diagram; they are derived in Chapter 4.

![E-R diagram — academic side](../images/s25_sis_academic.png)

*Figure 3.8 — The academic half with attributes. TEACHER coordinates PROGRAMME (1:1) and teaches
COURSE (1:M); PROGRAMME offers COURSE and enrols STUDENT; STUDENT has GUARDIAN; ENROLMENT resolves
the STUDENT–COURSE many-to-many; a loop on COURSE shows the prerequisite relationship.*

![Full conceptual E-R diagram](../images/s27_sis_erd_overview.png)

*Figure 3.9 — The full conceptual E-R diagram with identifiers only. Blue boxes are entities; teal
rounded boxes are the associative entities ENROLMENT and MARKS. Every line has a minimum and a
maximum symbol at each end and can be read in both directions.*

![E-R diagram — fees, exam forms and marks](../images/s27_sis_erd_finance.png)

*Figure 3.10 — The finance and exam half with attributes: STUDENT is billed FEE_INVOICE, which is
settled by PAYMENT; STUDENT submits EXAM_FORM; MARKS is the ternary entity whose key contains the
keys of STUDENT, COURSE and EXAM_TYPE.*

**Supertypes and subtypes.** We considered PERSON → STUDENT/TEACHER/STAFF and PAYMENT →
CASH/ONLINE/BANK hierarchies. They are useful for teaching, but for this SIS the extra structure
gives little benefit, so the base model keeps STUDENT and TEACHER as plain entities and records the
payment type in the attribute *method*.

**Table 3.12 — Business rules (declarative, precise, atomic)**

| # | Business rule | Where it is enforced |
|---|---|---|
| BR1 | Dues = the total of unpaid invoice balances, including late fees | Calculated (query/view) |
| BR2 | An EXAM_FORM may be accepted only if the student's dues = 0 | Exam-form process 4.1; state machine guard |
| BR3 | Late fee = NPR 50 per overdue day, maximum NPR 1,000 | Calculated at payment time; decision table 3.9 |
| BR4 | An invoice is overdue the day after its due_date | Calculated |
| BR5 | A scholarship reduces the invoice amount (before any late fee) | Invoice generation (process 1.0) |
| BR6 | A back-paper student pays a separate per-course back-paper fee | Exam-form process 4.2 |
| BR7 | Marks may be recorded only for courses the student is enrolled in | Application check against ENROLMENT |
| BR8 | Payment method ∈ {cash, eSewa, Khalti, bank} | Domain (CHECK) |
| BR9 | Every student has at least one guardian | Admission form validation |
| BR10 | Receipts and screens show BS dates | Interface (dates stored in AD, displayed in BS) |
| BR11 | A late-fee waiver needs the principal's approval | Fee process; role check |

---

# Chapter 4 — System Design

Design decides **how** the SIS will meet the requirements: the tables MySQL will hold (logical and
physical database design) and the screens, reports and dialogues people will use.

## 4.1 Normalization

We normalized the main **user views** (documents the users already work with) and then merged them
with the relations from the E-R diagram.

### 4.1.1 The marksheet

The exam section's marksheet (one per student per semester) shows student_id, name,
programme_code, programme_name and, for each course, course_code, title, credit and marks, plus
total credits and percentage.

**Unnormalized (UNF).**
MARKSHEET(student_id, name, programme_code, programme_name, {course_code, title, credit, marks})
Total credits and percentage are **calculated**, so they are dropped.

**1NF — remove the repeating group** (one row per student per course):
MARKS_1NF(<u>student_id, course_code</u>, name, programme_code, programme_name, title, credit, marks)

**Functional dependencies** (confirmed with the exam chief):

- student_id → name, programme_code
- programme_code → programme_name
- course_code → title, credit
- (student_id, course_code) → marks

**2NF — remove partial dependencies** (attributes that depend on only part of the key):

- STUDENT_2NF(<u>student_id</u>, name, programme_code, programme_name)
- COURSE(<u>course_code</u>, title, credit)
- MARKS(<u>student_id, course_code</u>, marks)

**3NF — remove transitive dependencies.** In STUDENT_2NF, student_id → programme_code →
programme_name is transitive. If TU renames a programme, about 600 student rows would need editing.
Split:

- PROGRAMME(<u>programme_code</u>, programme_name)
- STUDENT(<u>student_id</u>, name, programme_code → PROGRAMME)

**Result:** STUDENT, PROGRAMME, COURSE and MARKS. Every non-key attribute depends on "the key, the
whole key and nothing but the key". Joining the four relations reprints the original marksheet, so
nothing is lost. In the full SIS, MARKS also carries **exam_type** in its key (Section 3.7).

![Marksheet in 3NF](../images/s29_marksheet_3nf.png)

*Figure 4.1 — The marksheet in 3NF: four relations (STUDENT, PROGRAMME, COURSE, MARKS), each about
one thing, linked by foreign keys.*

### 4.1.2 Merging the Admission and Accounts views (view integration)

**Table 4.1 — Merging the Admission and Accounts views**

| Issue found | Example | Resolution |
|---|---|---|
| Synonym (two names, one thing) | roll_no (Admission) and student_id (Accounts) | Standardise on student_id; merge the two relations |
| Synonym | prog_code and programme_code | Use programme_code |
| Homonym (one name, two things) | phone = student's mobile (Admission) vs guardian's number (Accounts) | Student's phone stays in STUDENT; guardian's phone moves to GUARDIAN |
| Homonym | amount in FEE_INVOICE (billed) vs PAYMENT (paid) | Keep both, in separate relations |
| Transitive dependency created by the merge | student_id → programme_code → programme_name | Split PROGRAMME |
| Derived field | fee_balance in the Accounts sheet | Do not store; calculate as Σ invoices − Σ payments |

### 4.1.3 Transforming the E-R diagram into relations

We applied the transformation rules to the E-R model of Section 3.7:

1. Each regular entity → a relation; its identifier → the primary key.
2. **1:M** → foreign key on the "many" side: STUDENT.programme_code, COURSE.programme_code,
   COURSE.teacher_id, GUARDIAN.student_id, FEE_INVOICE.student_id, PAYMENT.invoice_no,
   EXAM_FORM.student_id.
3. **1:1 optional** (TEACHER coordinates PROGRAMME) → PROGRAMME.coordinator_id → TEACHER, NULL
   allowed, UNIQUE (one programme per coordinator).
4. **M:N** STUDENT–COURSE → ENROLMENT(student_id, course_code, year, semester); **year** is in the
   key so that a back-paper student can enrol in the same course again in a later year.
5. **Unary M:N** prerequisite → PREREQUISITE(course_code, prereq_code, min_grade); both FKs →
   COURSE.
6. **Ternary** → MARKS(student_id, course_code, exam_type, marks); all three are in the key and each
   is a foreign key.

## 4.2 Relational schema and data dictionary

The result is **12 relations, all in 3NF**. Primary keys are underlined; → marks a foreign key.

**Table 4.2 — The 12 relations**

| # | Relation | Primary key | Foreign keys |
|---|---|---|---|
| 1 | PROGRAMME(<u>programme_code</u>, name, years, coordinator_id) | programme_code | coordinator_id → TEACHER (NULL, UNIQUE) |
| 2 | TEACHER(<u>teacher_id</u>, name, department) | teacher_id | — |
| 3 | STUDENT(<u>student_id</u>, name, dob, phone, address, programme_code) | student_id | programme_code → PROGRAMME |
| 4 | GUARDIAN(<u>guardian_id</u>, name, phone, relation, student_id) | guardian_id | student_id → STUDENT |
| 5 | COURSE(<u>course_code</u>, title, credit, semester, programme_code, teacher_id) | course_code | programme_code → PROGRAMME; teacher_id → TEACHER |
| 6 | PREREQUISITE(<u>course_code, prereq_code</u>, min_grade) | course_code + prereq_code | both → COURSE |
| 7 | ENROLMENT(<u>student_id, course_code, year</u>, semester) | student_id + course_code + year | → STUDENT; → COURSE |
| 8 | EXAM_TYPE(<u>exam_type</u>, name, weight) | exam_type | — |
| 9 | MARKS(<u>student_id, course_code, exam_type</u>, marks) | all three | → STUDENT; → COURSE; → EXAM_TYPE |
| 10 | FEE_INVOICE(<u>invoice_no</u>, student_id, semester, amount, due_date) | invoice_no | student_id → STUDENT |
| 11 | PAYMENT(<u>payment_id</u>, invoice_no, amount, method, paid_on) | payment_id | invoice_no → FEE_INVOICE |
| 12 | EXAM_FORM(<u>form_id</u>, student_id, semester, status) | form_id | student_id → STUDENT |

![Relational schema — people and programmes](../images/s30_sis_schema_a.png)

*Figure 4.2 — Schema, part 1. Each relation is drawn as a row of cells; teal cells are primary keys,
amber cells are foreign keys, and a teal cell marked "→ X" is both. PROGRAMME ↔ TEACHER is the
1:1 relationship; PREREQUISITE is the unary many-to-many.*

![Relational schema — fees, exam forms and marks](../images/s30_sis_schema_b.png)

*Figure 4.3 — Schema, part 2. PAYMENT → FEE_INVOICE → STUDENT is the chain the exam-form dues check
follows.*

### Data dictionary

Abbreviations: PK primary key, FK foreign key, NN NOT NULL, UQ UNIQUE. Dates are stored in AD and
displayed in BS. Money is in NPR.

**Table 4.3 — PROGRAMME**

| Column | Type | Constraints | Description / example |
|---|---|---|---|
| programme_code | CHAR(3) | PK | Programme code, e.g. 'BIM' |
| name | VARCHAR(80) | NN | 'Bachelor of Information Management' |
| years | TINYINT | NN, CHECK 1–5 | Length of programme in years, e.g. 4 |
| coordinator_id | CHAR(5) | FK → TEACHER, NULL, UQ | Coordinating teacher (optional 1:1) |

**Table 4.4 — TEACHER**

| Column | Type | Constraints | Description / example |
|---|---|---|---|
| teacher_id | CHAR(5) | PK | e.g. 'T0012' |
| name | VARCHAR(80) | NN | Full name |
| department | VARCHAR(40) | NN | e.g. 'Information Technology' |

**Table 4.5 — STUDENT**

| Column | Type | Constraints | Description / example |
|---|---|---|---|
| student_id | CHAR(6) | PK, format MC#### | e.g. 'MC1001' |
| name | VARCHAR(80) | NN | Full name |
| dob | DATE | NN, age 15–60 | Date of birth |
| phone | CHAR(10) | UQ, mask 9[78]######## | Student's own mobile |
| address | VARCHAR(120) | | Permanent address |
| programme_code | CHAR(3) | NN, FK → PROGRAMME | e.g. 'BIM' |

**Table 4.6 — GUARDIAN**

| Column | Type | Constraints | Description / example |
|---|---|---|---|
| guardian_id | INT | PK, AUTO_INCREMENT | Surrogate key |
| name | VARCHAR(80) | NN | Guardian's name |
| phone | CHAR(10) | NN, mask 9[78]######## | Number for dues and result SMS |
| relation | VARCHAR(20) | NN | 'Father', 'Mother', 'Uncle'… |
| student_id | CHAR(6) | NN, FK → STUDENT | Each student must have ≥ 1 guardian (BR9) |

**Table 4.7 — COURSE**

| Column | Type | Constraints | Description / example |
|---|---|---|---|
| course_code | CHAR(6) | PK | e.g. 'IT242' |
| title | VARCHAR(80) | NN | 'Software Design and Development' |
| credit | TINYINT | NN, CHECK 1–6 | e.g. 3 |
| semester | TINYINT | NN, CHECK 1–8 | Semester in which the course is set |
| programme_code | CHAR(3) | NN, FK → PROGRAMME | Programme that offers it |
| teacher_id | CHAR(5) | NN, FK → TEACHER | The one teacher who teaches it |

**Table 4.8 — PREREQUISITE**

| Column | Type | Constraints | Description / example |
|---|---|---|---|
| course_code | CHAR(6) | PK (part), FK → COURSE | The course that has a prerequisite |
| prereq_code | CHAR(6) | PK (part), FK → COURSE, ≠ course_code | The course that must be passed first |
| min_grade | CHAR(2) | NN | Minimum grade required in the prerequisite |

**Table 4.9 — ENROLMENT**

| Column | Type | Constraints | Description / example |
|---|---|---|---|
| student_id | CHAR(6) | PK (part), FK → STUDENT | |
| course_code | CHAR(6) | PK (part), FK → COURSE | |
| year | SMALLINT | PK (part) | Academic year (BS), e.g. 2083 |
| semester | TINYINT | NN, CHECK 1–8 | Semester in which the student takes it |

**Table 4.10 — EXAM_TYPE**

| Column | Type | Constraints | Description / example |
|---|---|---|---|
| exam_type | CHAR(3) | PK | 'INT' (internal), 'FIN' (final) |
| name | VARCHAR(30) | NN | 'Internal assessment', 'Final examination' |
| weight | DECIMAL(5,2) | NN, CHECK 0–100 | Percentage weight, e.g. 40 and 60 |

**Table 4.11 — MARKS**

| Column | Type | Constraints | Description / example |
|---|---|---|---|
| student_id | CHAR(6) | PK (part), FK → STUDENT | |
| course_code | CHAR(6) | PK (part), FK → COURSE | Must be a course the student is enrolled in (BR7) |
| exam_type | CHAR(3) | PK (part), FK → EXAM_TYPE | |
| marks | DECIMAL(5,2) | NN, CHECK 0–100 | Marks obtained |

**Table 4.12 — FEE_INVOICE**

| Column | Type | Constraints | Description / example |
|---|---|---|---|
| invoice_no | VARCHAR(10) | PK | e.g. 'INV-5521' |
| student_id | CHAR(6) | NN, FK → STUDENT | |
| semester | TINYINT | NN, CHECK 1–8 | Semester billed |
| amount | DECIMAL(10,2) | NN, CHECK ≥ 0 | Amount after scholarship (BR5) |
| due_date | DATE | NN | Late fee starts the day after (BR4) |

**Table 4.13 — PAYMENT**

| Column | Type | Constraints | Description / example |
|---|---|---|---|
| payment_id | INT | PK, AUTO_INCREMENT | Also the receipt number |
| invoice_no | VARCHAR(10) | NN, FK → FEE_INVOICE | Invoice being paid |
| amount | DECIMAL(10,2) | NN, CHECK > 0 | Amount paid (part payments allowed) |
| method | CHAR(1) | NN, CHECK IN ('C','E','K','B') | Cash, eSewa, Khalti, Bank (BR8) |
| paid_on | DATETIME | NN, DEFAULT NOW() | Date and time of payment |
| gateway_ref *(physical addition)* | VARCHAR(30) | UQ; required when method = 'E' or 'K' | eSewa/Khalti reference; stops double recording (NFR9) |

**Table 4.14 — EXAM_FORM**

| Column | Type | Constraints | Description / example |
|---|---|---|---|
| form_id | CHAR(12) | PK | e.g. 'EF-2083-0412' |
| student_id | CHAR(6) | NN, FK → STUDENT | |
| semester | TINYINT | NN, CHECK 1–8 | Term applied for |
| status | ENUM('draft','submitted','accepted','rejected') | NN, DEFAULT 'draft' | Changes as in the state machine (Fig. 5.7); 'accepted' only if dues = 0 (BR2) |

**Calculated, not stored:** dues (Σ FEE_INVOICE.amount − Σ PAYMENT.amount for the student), late
fee (LEAST(50 × days_late, 1000), recorded on the receipt at payment time), total credits and
percentage on the marksheet.

## 4.3 Physical database design

**DBMS and volumes.** MySQL (via XAMPP in the lab; the college server in production). About 1,800
students and about 9,000 payments a year, half of them in the two admission months.

**Data-type choices.** DECIMAL(10,2) for money (FLOAT would give totals that are off by paisa);
CHAR for codes and phone numbers (no arithmetic, keeps leading characters); DATE/DATETIME for
dates (allows the late-fee date arithmetic); ENUM or CHECK for fixed value sets (stops "esewa",
"E-Sewa" and "Esewa" all being stored).

**Integrity controls.** Entity integrity (every PK NOT NULL and unique); referential integrity
(every FK points to an existing row, ON DELETE RESTRICT so a student with invoices cannot be
deleted); domain integrity (CHECK ranges for marks, semester and amount; masks for phone and
student_id); defaults (paid_on = now, status = 'draft').

**Table 4.15 — Index decisions**

| Column | Index? | Reason |
|---|---|---|
| STUDENT.student_id | Yes (PK) | Every join and lookup uses it |
| STUDENT.name | Yes | Clerks search by name at the counter |
| STUDENT.programme_code | Yes (FK) | Programme lists |
| FEE_INVOICE.student_id | Yes (FK) | The dues check for every exam form joins on it |
| PAYMENT.invoice_no | Yes (FK) | Summing payments per invoice |
| PAYMENT.paid_on | Yes | Daily collection report filters by date |
| PAYMENT.gateway_ref | Yes (UNIQUE) | Stops the same eSewa/Khalti reference being recorded twice |
| PAYMENT.method | No | Only 4 values — an index barely narrows the search |
| PROGRAMME (3 rows) | No (beyond PK) | So small that a scan is instant |

Every index speeds reads but slows inserts, and PAYMENT gets many inserts on admission day, so we
index only what the reports and the dues check need.

**File organisation.** STUDENT and PAYMENT use indexed organisation (MySQL InnoDB B-tree indexes),
which suits many single-row lookups by ID or name.

**Controlled denormalization.** On result day all 1,800 students and many parents check results
within minutes. After results are approved, the SIS writes a read-only summary table
RESULT_SUMMARY(student_id, semester, gpa, result), indexed on student_id. It is a physical
performance table derived from MARKS, not part of the 12-relation logical model, and it is
refreshed after any re-totalling.

**Backup and recovery.** Server disks in RAID 1 (survives one disk failure); nightly full backup
plus logs; weekly off-site (cloud) copy; monthly test restore. RAID is not a backup: it mirrors
mistakes too.

**DDL excerpt for PAYMENT (all 12 tables were built in phpMyAdmin in Lab 11):**

```sql
CREATE TABLE PAYMENT (
  payment_id   INT AUTO_INCREMENT PRIMARY KEY,
  invoice_no   VARCHAR(10)   NOT NULL,
  amount       DECIMAL(10,2) NOT NULL CHECK (amount > 0),
  method       CHAR(1)       NOT NULL CHECK (method IN ('C','E','K','B')),
  paid_on      DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
  gateway_ref  VARCHAR(30)   UNIQUE,
  CHECK (method IN ('C','B') OR gateway_ref IS NOT NULL),
  FOREIGN KEY (invoice_no) REFERENCES FEE_INVOICE(invoice_no) ON DELETE RESTRICT,
  INDEX idx_pay_invoice (invoice_no),
  INDEX idx_pay_date (paid_on)
);
```

## 4.4 Form and report design

A **form** brings data *in* (the user enters or changes data, usually one record at a time); a
**report** sends data *out* (read-only, often many records and totals). For each design we asked
who uses it, what for, when, where and how often, then prototyped it and had users try it.

### 4.4.1 Fee-entry form (redesign)

The accountant's current Excel-based entry screen was our "before" case. We listed its problems and
redesigned it against the formatting guidelines.

![Fee-entry form before redesign](../images/s33_fee_form_before.png)

*Figure 4.4 — Before. A window titled "Form1" with cryptic ALL-CAPS labels (STDNT, MTHD), an amount
with no unit, a free-text AD date, method codes C/E/K/B to memorise, a late fee the clerk types in,
a shouting error message, a CLEAR button beside OK, garish colours, and no student name shown. Eight
problems are numbered in red.*

![Fee-entry form after redesign](../images/s33_fee_form_after.png)

*Figure 4.5 — After. Title "SIS · Fees › Record a Payment"; three groups top to bottom (Student ·
Dues · Payment); after the student ID is found, name, programme and semester appear read-only;
invoice, fee due and late fee are computed and shown in grey; method is a drop-down; Ref no. is
required for eSewa/Khalti; amount labelled NPR and right-aligned; BS date defaults to today; a live
line shows "Dues after this payment: NPR 0 — exam form can be accepted"; "Save & print receipt" is
the main button with Cancel placed apart. Green numbers match the problems in Figure 4.4.*

**Table 4.16 — Fee-entry form: before vs after**

| # | Problem (before) | Guideline broken | Fix (after) |
|---|---|---|---|
| 1 | STDNT, MTHD, ALL CAPS | Text: mixed case, no cryptic abbreviations | 'Student ID', 'Method' |
| 2 | Amount with no unit, no fee due shown | Meaningful information | 'Amount (NPR)' + fee due shown |
| 3 | AD date typed mm/dd/yy | Structure data entry; consistency | BS date picker, default today |
| 4 | Codes C/E/K/B to recall | Recognise, don't recall | Drop-down list |
| 5 | Late fee typed by clerk | Accuracy; computed values | Calculated, read-only |
| 6 | 'ENTER ALL FIELDS CORRECTLY!!!' | Feedback and help | Specific inline messages |
| 7 | CLEAR beside OK | Error prevention; safe navigation | Cancel apart from 'Save & print' |
| 8 | 'Form1'; no student name shown | Meaningful title; accuracy | Menu-path title; name shown to confirm |

**Usability result.** In our paper-prototype test the accountant recorded five sample payments
without a single wrong-student or late-fee error, and the redesign meets NFR3 (≤ 4 clicks).

### 4.4.2 Exam form layout

![Standard form zones](../images/s34_form_zones.png)

*Figure 4.6 — The six standard zones of a form, top to bottom: header, sequence/time information,
instructions, body, totals, and authorisation/comments.*

Our exam form follows these zones in the same order as the paper form, so staff recognise it:

| Zone | Exam form content |
|---|---|
| Header | Model College logo · "Exam Form — Semester 5" |
| Sequence / time | Form no. EF-2083-0412 · date in BS |
| Instructions | One line: "Tick the courses you will sit. Back-paper courses must be from earlier semesters." |
| Body | Student details (read-only); course check boxes; Regular / Back-paper radio buttons |
| Totals | Exam fee (and back-paper fee) computed |
| Authorisation | Declaration tick-box; "Accounts: dues cleared ✓" |

**Validation on the exam form:** at least one course ticked (missing data); back-paper courses must
be from earlier semesters (combination check); specific messages such as "NPR 2,350 due — Pay
now". The Submit button stays disabled until the form is valid.

### 4.4.3 Reports

**Table 4.17 — Design specification: daily fee collection report**

| Part | Content |
|---|---|
| 1. Narrative — users | Accountant (daily); principal (weekly) |
| 1. Narrative — task | Reconcile the cash box with the SIS; spot gaps |
| 1. Narrative — environment | A4 print at 5 pm; also a PDF to the principal |
| 2. Sample design | Receipt list (e.g. R-8838 … R-8842) with date (BS), student, method and amount; subtotals per method (e.g. cash 34,350; eSewa 30,000 …); grand total |
| 3. Testing and usability | The accountant reconciled three days' cash in under 5 minutes, with no errors |

**Marksheet (result report)** — one page per student per semester:

```
+--------------------------------------------------------------------+
|  MODEL COLLEGE, Lakeside Road, Pokhara        (TU affiliated)      |
|  MARKSHEET — BIM Semester 5            Issued: 2083-12-xx (BS)     |
|  Student: MC1001  Ram ...            Programme: BIM                |
+------------+--------------------------------+--------+------+------+
| Course     | Title                          | Credit |  INT |  FIN |
+------------+--------------------------------+--------+------+------+
| IT242      | Software Design and Development|   3    |  ..  |  ..  |
| ...        | ...                            |  ...   |  ..  |  ..  |
+------------+--------------------------------+--------+------+------+
| Total credits (calculated)   Percentage (calculated)   Result      |
|  Verified by: Exam Section Chief  ___________                      |
+--------------------------------------------------------------------+
```

Numbers are right-aligned, labels are in mixed case, totals are calculated when printed, and the
same header appears on every SIS report. The **dues list** (an exception report) shows only
students with dues > 0, sorted by amount, with the guardian's phone, and marks overdue rows with
both colour *and* the word "Overdue" (colour is never the only signal).

## 4.5 Interface and dialogue design

**Interaction methods.** Staff screens use **form-based** interaction with **menus** for
navigation; the student and parent portal uses menus and forms that work on a phone (touch). We
avoided command-language interaction because the users are not technical.

**Dialogue diagram.** A dialogue diagram shows how the **user** moves between displays (a DFD shows
how *data* moves). Each box has three parts: top = reference number, middle = display name,
bottom = the displays that can be reached from it.

![Dialogue diagram for exam-form submission](../images/s35_dialogue_diagram.png)

*Figure 4.7 — Exam-form dialogue. Display 0 Login leads to 1 Main menu, from which the student opens
2 Exam form or 5 Pay fees. Submitting display 2 branches on the dues rule: dues > 0 → 3 Dues notice
(red path 3 → 5 → 2); dues = 0 → 4 Review & confirm → 6 Submitted (green path). Every display can
return to the menu.*

**Table 4.18 — Dialogue diagram boxes**

| Ref | Display | Can go to |
|---|---|---|
| 0 | Login | 1 |
| 1 | Student main menu | 0, 2, 5 |
| 2 | Exam form (choose courses) | 1, 3, 4 |
| 3 | Dues notice | 1, 5 |
| 4 | Review & confirm | 2, 6 |
| 5 | Pay fees (eSewa/Khalti) | 1, 2 |
| 6 | Submitted (form no. + print) | 1 |

**What the diagram caught.** Our first draft had no route from 3 (Dues notice) to 5 (Pay fees), so
students would have had to go back to the menu to find payments. Adding "5" to box 3, and a route
from 5 back to 2 with the draft saved (ticks kept), fixed the journey before any code was written.

**Dialogue guidelines applied.** Consistency (same menu and button positions everywhere); closure
(display 6 shows the form number and a print option); reversal (Edit from 4 back to 2); error
prevention (Submit disabled until valid); feedback (status bar "Dues: NPR 0 ✓ · Deadline
2083-08-15 BS").

![GUI window with controls](../images/s35_gui_window.png)

*Figure 4.8 — A GUI window of the SIS with consistent window furniture (title, menu, toolbar, status
bar) and the right control for each input.*

**Table 4.19 — GUI controls chosen**

| Control | Used for | Why |
|---|---|---|
| Text box | Student name, remarks | Free, unpredictable input |
| Radio buttons | Regular / Back-paper | Exactly one of two options (a text box gave 'regular', 'Regular ', 'reg', 'back') |
| Check boxes | Courses to sit | Any number may be chosen |
| Drop-down list | Semester 1–8; payment method | One of a fixed list |
| Date picker | Payment date (BS) | Prevents date-format errors |
| Command button | 'Save & print receipt' | Triggers the main action |
| Tabs | Courses · Fees · Declaration | Splits a long form into pages |

**Prototype.** We built a clickable prototype of displays 0–6 in Penpot and walked the accountant
and two students through it; both students completed an exam form in under two minutes.

---

# Chapter 5 — Object-Oriented Models (UML)

The same requirements were modelled in UML so that an object-oriented development team can use
them. We drew functional (use case, activity), structural (class) and behavioural (sequence,
state) models.

## 5.1 Use-case diagram

![Use-case diagram](../images/s45_usecase_sis.png)

*Figure 5.1 — Use-case diagram. The system boundary "Model College SIS" contains 12 use cases.
Six actors stand outside: Student, Parent, Admission Clerk, Accountant, Exam Section and
eSewa/Khalti (a «system» actor). Student and Parent are generalised into "Portal User". "Pay Fee"
is a general use case with two children. Dashed arrows show three «include» and one «extend»
relationships.*

**Table 5.1 — Use cases and actors**

| Use case | Actor(s) | Relationship |
|---|---|---|
| Register Student | Admission Clerk | — |
| View Dues & Results | Portal User (Student, Parent) | — |
| Pay Fee | — | General use case (parent) |
| Pay Fee Online | Portal User | Child of Pay Fee; «include» Verify Payment with Gateway |
| Record Counter Payment | Accountant | Child of Pay Fee |
| Verify Payment with Gateway | eSewa/Khalti | Included by Pay Fee Online |
| Apply Late Fee | — | «extend» Pay Fee Online [paid after due date] |
| Generate Fee Invoice | Accountant | — |
| Submit Exam Form | Student | «include» Check Dues |
| Approve Exam Form | Exam Section | «include» Check Dues |
| Check Dues | — | Included use case |
| Publish Results | Exam Section | — |

Totals: 6 actors, 12 use cases, 3 «include», 1 «extend», 1 use-case generalization and 1 actor
generalization.

## 5.2 Use-case description — Pay Fee Online

**Table 5.2 — Use-case description (UC-07)**

| Field | Entry |
|---|---|
| Use case · ID · importance | Pay Fee Online · UC-07 · High |
| Primary actor / supporting | Student (or Parent) / eSewa or Khalti (external system) |
| Stakeholders and interests | Student: quick, safe payment and receipt · Accountant: ledger matches gateway · College: no fee leakage |
| Brief description | A student pays an outstanding fee invoice online and receives a BS-dated receipt |
| Trigger · type | Student clicks 'Pay now' on an unpaid invoice · external |
| Preconditions | Student is logged in; at least one invoice has balance > 0 |
| Postconditions | Payment recorded; invoice balance reduced (0 if full); receipt and SMS sent |
| Relationships | «include» Verify Payment with Gateway · «extend» Apply Late Fee · child of Pay Fee |

**Normal flow**

1. Student opens "My Dues"; the system lists unpaid invoices with amounts and due dates.
2. Student selects invoice INV-5521 and chooses eSewa.
3. System calculates the amount due.
4. System redirects to eSewa with the amount and invoice number.
5. Student confirms on eSewa with ID and MPIN; eSewa returns a reference id.
6. System verifies the reference with eSewa («include» Verify Payment with Gateway).
7. System records the Payment, updates the invoice balance, shows a BS-dated receipt and sends an SMS.

**Alternate flows:** 2a — Student chooses Khalti: same steps with Khalti. 3a — Paid after the due
date: «extend» Apply Late Fee (NPR 50/day, max NPR 1,000).
**Exceptional flows:** 5a — eSewa reports FAILED: show an error, invoice unchanged, student may
retry. 5b — No callback within 15 minutes: mark 'pending' and alert the accountant to reconcile.

## 5.3 Activity diagram — exam-form submission

![Activity diagram — exam-form submission](../images/s44_exam_form_activity.png)

*Figure 5.2 — Activity diagram with four swimlanes: Accounts section, Student, SIS and Exam section.
The student logs in, ticks subjects and submits; the SIS calculates dues. Decision: [dues > 0] →
the student pays, Accounts records the payment, and the flow loops back through a merge to
"Calculate dues"; [dues = 0] → the Exam section verifies eligibility. Second decision:
[not eligible] → reject with reason → end; [eligible] → a fork runs "Generate admit card & SMS"
(SIS) and "Add to exam roll" (Exam section) in parallel, then a join and the final node.*

The diagram has 4 swimlanes, 10 actions, 2 decisions and 1 merge (the payment loop), 1 fork and
1 join, and two final nodes. The loop through the merge enforces BR2: dues must be zero first.

## 5.4 Class diagram

We found classes by underlining the nouns in our system narrative and removing actors outside the
system (the accountant) and nouns that are really attributes (semester, amount, due date).
Operations came from the verbs.

**Table 5.3 — Classes, attributes and operations (main ones)**

| Class | Key attributes | Operations |
|---|---|---|
| Person (abstract) | name, phone, address | login() |
| Student | studentId, name, dob, phone | enrol(), getDues(), submitExamForm() |
| Teacher | teacherId, department | enterMarks() |
| Programme | programmeCode, name, years | — |
| Course | courseCode, title, credit, semester | — |
| Enrolment (association class) | semester, year | — |
| Guardian | guardianId, name, phone, relation | — |
| ExamType | examType, name, weight | — |
| Marks | marks | — |
| FeeInvoice | invoiceNo, semester, amount, dueDate | getAmountDue(), applyLateFee(), markPaid() |
| Payment | paymentId, amount, method, paidOn | process() |
| ExamForm | formId, semester, status | accept(), reject() |

That is 11 classes matching the E-R entities, plus the abstract superclass Person.

![Class diagram — people, programmes, courses](../images/s46_sis_class_people.png)

*Figure 5.3 — Class diagram part 1. Abstract Person (italic) is generalised by Student and Teacher
(hollow triangles). Programme 1 — 0..* Student ("enrols"); Programme ◇— 1..* Course (aggregation,
"offers"); Teacher 1 — 0..1 Programme ("coordinates"); Teacher 1 — 1..* Course ("teaches"); a
reflexive association on Course "is prerequisite for" with {minGrade}; Student 1 — 1..* Guardian.*

![Class diagram — enrolment and marks](../images/s46_sis_class_enrolment.png)

*Figure 5.4 — Class diagram part 2. Enrolment is an association class (dashed line) on the Student
0..* — 1..* Course association, holding semester and year. Marks links Student, Course and
ExamType (1 each, 0..* marks) — the ternary MARKS entity of the E-R model.*

![Class diagram — fees, payments, exam forms](../images/s46_sis_class_fees.png)

*Figure 5.5 — Class diagram part 3. Student 1 — 0..* FeeInvoice and Student 1 — 0..* ExamForm;
FeeInvoice ◆— 0..* Payment (composition: a payment cannot exist without its invoice). A constraint
note on ExamForm reads {accept() only if getDues() = 0}.*

We checked the multiplicities with an object diagram: student Ram, invoice INV-5521 and payment
p901 — every link fits.

## 5.5 Sequence diagram — Pay Fee via eSewa

![Sequence diagram — Pay Fee via eSewa](../images/s47_sequence_esewa.png)

*Figure 5.6 — Sequence diagram for the normal flow of UC-07. Lifelines: :Student (actor), :FeePage,
:FeeController, inv5521 : FeeInvoice, and eSewa «system» (plus the Payment object created during
the flow). Messages: 1 selectInvoice → 2 startPayment → 3 getAmountDue (returns NPR 45,450
including late fee) → 4 redirect(amt, pid) to eSewa → 5 eSewa shows its login page → 6 student
confirms with ID + MPIN → 7 eSewa callback(refId, status) → 8 verify(refId, amt) returns VERIFIED or
FAILED. An alt fragment: [VERIFIED] 9 «create» p901 : Payment → 10 markPaid(amt) → 11
showReceipt(BS date); [FAILED] 12 showError('not verified'), invoice untouched.*

The diagram has 6 lifelines, 12 numbered messages, 3 returns, one «create» and one alt fragment.
Messages 3 and 10 confirm that FeeInvoice needs getAmountDue() and markPaid(); message 9 confirms
the FeeInvoice ◆ Payment composition.

## 5.6 State machine diagrams

![State machine — EXAM_FORM](../images/s48_state_examform.png)

*Figure 5.7 — EXAM_FORM state machine. Initial → Draft (do / edit subjects). submit() → Submitted
(entry / timestamp). Submitted → FeeCheck when [form complete] (do / compute dues). FeeCheck →
Accepted on [dues = 0] / notify exam section (entry / issue admit card); FeeCheck → Rejected on
[dues > 0] (entry / SMS reason). Rejected → Draft on edit() [before deadline]; Rejected → final on
"deadline passed"; Accepted → final. There is no edit transition out of Accepted.*

Five states and eight transitions. The guard [dues = 0] is BR2 — the same rule as the decision
table (Table 3.8), the activity diagram's decision and the class diagram's constraint. The stored
status values in EXAM_FORM ('draft', 'submitted', 'accepted', 'rejected') are the lasting states;
FeeCheck is a short processing state that is not stored.

![State machine — FEE_INVOICE](../images/s48_state_invoice.png)

*Figure 5.8 — FEE_INVOICE state machine. States Issued (entry / SMS due date; self-transition
applyScholarship(pct) / reduce amount), PartiallyPaid, Overdue and Paid. Issued → PartiallyPaid on
pay(part); Issued → Paid on pay(full) [balance = 0]; Issued and PartiallyPaid → Overdue when the due
date passes; Overdue has a self-transition dayPassed [lateFee < 1,000] / lateFee += 50;
PartiallyPaid → Paid on pay(rest) [balance = 0]; Overdue → Paid on pay(all incl. late fee); Paid:
entry / issue BS receipt → final.*

Four states and nine transitions, including two self-transitions. The late-fee rule (NPR 50/day,
maximum NPR 1,000) lives in one guarded self-transition.

## 5.7 Consistency between the models

**Table 5.4 — How the models agree with each other**

| Fact | Structured model | UML model |
|---|---|---|
| Dues must be zero before acceptance | Level-1 DFD 4.1; decision table R5; BR2 | Activity decision; ExamForm constraint; state guard [dues = 0] |
| Late fee NPR 50/day, max 1,000 | Decision table 3.9; BR3 | «extend» Apply Late Fee; FeeInvoice self-transition |
| 11 entity types | E-R diagram (Fig. 3.9) | 11 classes (+ abstract Person) |
| Student–Course with semester, year | ENROLMENT associative entity / relation | Enrolment association class |
| Marks per exam type | Ternary MARKS; 12 relations | Marks class linked to Student, Course, ExamType |
| Payment belongs to one invoice | PAYMENT.invoice_no FK | FeeInvoice ◆ Payment composition |
| Online payment | Gateway → 2.0 Record Payment | Sequence diagram; «include» Verify Payment |

---

# Chapter 6 — Conclusion and Future Work

## 6.1 Conclusion

We studied Model College's admission, fee, exam and result work and found one root problem: the
same student data lives in a paper register and several Excel files that do not talk to each other.
The evidence was clear — students typed three times, a 9-minute fee counter on deadline day, 41% of
students missing deadlines because they did not know their dues, and late fees charged
inconsistently.

In **planning**, the SIS won the weighted scoring (4.00 of 5) and passed all six feasibility tests:
NPV NPR 2,32,560, ROI 5.39% and break-even ≈ 4.53 years, with medium-high but manageable technical
risk (9/12). The 38-week schedule has the critical path A-B-C-E-H-J, so requirements, database
design, the Admission/Fees/Notices development, testing and go-live must be watched most closely.
In **analysis**, the DFDs, the decision tables and the E-R diagram turned interviews and documents
into precise models; the exam-form logic shrank from 16 rules to 5. In **design**, we produced 12
relations in 3NF with a full data dictionary, a MySQL physical design, a redesigned fee form, an
exam-form layout, reports and a dialogue diagram that caught a missing navigation path. The UML
models express the same rules in object-oriented form and agree with the structured models.

The design is complete enough for Fewa Tech to start sprint 1 (the eSewa/Khalti sandbox prototype
and the fees module).

## 6.2 Lessons learned

- Observation and documents found problems that interviews missed (2 minutes claimed vs 9
  observed; three different late fees for the same delay).
- Writing business rules declaratively ("an exam form may be accepted only if dues = 0") ended
  arguments that vague statements had started.
- Keeping one running data model across E-R, relations and classes saved us from contradictions.
- The economic case is thin: we learned to show a sensitivity check rather than hide it.

## 6.3 Future work

1. Implementation, testing and installation by Fewa Tech (Unit 7 activities): unit, integration,
   system and acceptance testing, using our late-fee boundary values (0, 1, 19, 20, 21 days).
2. Phased installation — admission and fees first, then exams and results — with Excel kept in
   parallel for one term.
3. A library system linked to STUDENT (the runner-up project), planned for 2084.
4. Online exam-form approval by the exam section and a result-analysis dashboard for the principal.
5. A native mobile app, if portal use proves high.

---

# References

1. Valacich, J. S., & George, J. F. *Modern Systems Analysis and Design* (9th ed.). Pearson.
2. Dennis, A., Wixom, B. H., & Tegarden, D. *Systems Analysis and Design: An Object-Oriented
   Approach with UML* (5th ed.). Wiley.
3. Sommerville, I. *Software Engineering* (10th ed.). Pearson.
4. Dennis, A., Wixom, B. H., & Roth, R. M. *Systems Analysis and Design* (7th ed.). Wiley.
5. IT 242 lecture notes and lab handouts, BIM 5th semester (Units 1–8; Labs L1–L16).

---

# Appendix A — Interview transcript (excerpt)

**Interviewee:** Accountant, Model College · **Interviewers:** Bibek Thapa (questions), Aarati
Gurung (notes) · **Date:** week 1, 45 minutes, Accounts office · **Consent:** given for notes, not
audio. Notes were sent back for checking within 48 hours.

> **Bibek:** Thank you for your time. We are studying how fees and dues work so that we can design a
> better system. Could you walk us through what happens when a student pays a fee?
>
> **Accountant:** The student comes to the counter and tells me the roll number. I open the fee
> Excel, find the name, check the semester amount and what was paid before. If they are late I add
> the late fee, write the receipt by hand with the BS date, and enter the payment in Excel.
>
> **Bibek:** How long does one payment usually take?
>
> **Accountant:** About two minutes.
>
> **Bibek:** How do you know whether a student has dues when they bring an exam form?
>
> **Accountant:** I check the Excel when the exam form comes in. That is usually the first time the
> student hears about dues — then they run to pay and the line gets long.
>
> **Bibek:** What special cases do you deal with?
>
> **Accountant:** Back-paper students pay a separate fee at the exam form. Scholarship students get
> a reduction. And eSewa and Khalti payments — I type those into Excel at the end of the day from
> the merchant statement.
>
> **Bibek:** Is the late fee NPR 50 per day?
>
> **Accountant:** Yes, after the due date.
>
> **Bibek:** Is there a maximum late fee? How much?
>
> **Accountant:** NPR 1,000. Sometimes the principal waives it — the student's family calls him.
>
> **Bibek:** Are eSewa and Khalti payments in the same sheet as cash?
>
> **Accountant:** Yes, but typed later, so for a few hours the sheet is wrong.
>
> **Bibek:** Can we have a blank receipt, the fee-rule notice and a copy of the dues sheet layout,
> with the names removed?
>
> **Accountant:** Yes, I'll give you those.

**Analyst's notes and follow-up.**

- "Two minutes" was later checked by observation: the average on deadline day was **9 minutes**
  (40 payments timed).
- In the 48-hour review the accountant corrected one point: **scholarships are deducted before late
  fees**.
- Waivers by phone have no record → requirement FR7 (principal approval recorded in the SIS).
- Day-end typing of eSewa/Khalti payments → requirement FR5 (automatic recording).

---

# Appendix B — Student questionnaire

**Title:** Fee payment and exam form survey — Model College (Google Form, 10 items, anonymous).
**Introduction shown to respondents:** "We are BIM 5th-semester students designing a better fee and
exam-form system for our college as a class project. The survey takes 3 minutes. Your answers are
anonymous and will be used only for this project."

| # | Question | Type / options |
|---|---|---|
| 1 | Your programme | BIM / BBA / BBS |
| 2 | Your semester | 1–8 (drop-down) |
| 3 | How did you pay your last semester fee? | Cash at counter / eSewa / Khalti / Bank |
| 4 | How long did you wait at the fee counter last time? | < 5 min / 5–15 min / 15–30 min / > 30 min / Did not use the counter |
| 5 | Did you know your exact dues before submitting your last exam form? | Yes / No |
| 6 | Have you ever missed a fee or exam-form deadline because you did not know your dues? | Yes / No |
| 7 | How satisfied are you with the current fee-payment process? | 1 (very dissatisfied) – 5 (very satisfied) |
| 8 | Would you check your dues and results on a website or phone if available? | Yes / No / Not sure |
| 9 | Should your parent or guardian receive an SMS about dues and results? | Yes / No |
| 10 | What one change would most improve fees and exam forms? | Open text |

**Pilot test.** Five classmates answered a draft first; we reworded item 6 (originally the leading
question "Don't you agree the dues system is unfair?") and added "Did not use the counter" to
item 4.

**Summary of results (412 replies of about 1,800 students):**

| Item | Key result |
|---|---|
| Q3 Payment method | 63% paid by eSewa or Khalti |
| Q6 Missed a deadline due to unknown dues | 41% Yes |
| Q10 Most common suggestion | "Show my dues online" / "SMS before the deadline" |

These results support requirements FR5, FR8, FR14 and FR15 (Table 3.3).

