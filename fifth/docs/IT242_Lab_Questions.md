# IT 242 — Lab Questions (answer from your own diagrams and files)
### Software Design and Development · BIM 5th Semester · ProjectLibre · draw.io · Spreadsheet · XAMPP/MAMP · Penpot · draw.io UML

> 📘 Step-by-step instructions for every lab: **[IT242_Lab_Manual.md](IT242_Lab_Manual.md)** · weekly plan: [LAB_PLAN.md](LAB_PLAN.md) · group project: [IT242_Project_Report_Guide.md](IT242_Project_Report_Guide.md) · model report: [IT242_Sample_Project_Report.md](IT242_Sample_Project_Report.md)

These are the definitive lab questions for IT 242. You answer them by **documenting the Model College
SIS work you did yourself across the 16 labs, in a printed lab report (A4)**. For every question,
write:

1. **The question** (as given here),
2. **The diagram / file** you made (exported PNG of the diagram, or the table / plan you built),
3. **A screenshot** of it open in the tool on *your* screen, with your file name visible: this is
   your proof that you made it, and
4. **A 1–2 line explanation** in your own words.

Wherever a question says "show", "draw" or "demonstrate", it means **include a screenshot** in your
report. You submit the printed report; the external examiner reads it and asks you to explain your own
work in the viva. Lay out your report using the **[Lab Report Format](IT242_Lab_Report_Format.md)**.

> **Two versions of every lab.** Each lab is done first on the **Model College SIS** (the worked
> example from the lectures), then by your group for **your own chosen organisation**. This lab report
> answers each question for **Model College**, plus **one line** naming the page of your group's
> **project report** where your organisation's version is. The group versions are assembled into the
> separate analysis-and-design project report: see **[IT242_Project_Report_Guide.md](IT242_Project_Report_Guide.md)**.

> **Name your files** `RollNo_L<n>_<topic>` (for example `23_L7_context.drawio`). The examiner looks for
> your roll number in the title bar of each screenshot.

---

## Part A — Setup and project planning (Labs 1–4)

**Q1. Tools and your organisation.** Show a screenshot of each tool installed and opening on your
machine: ProjectLibre, draw.io (diagrams.net desktop), LibreOffice Calc or Excel, and the XAMPP Control
Panel with MySQL running (green). Include your group's **1-page organisation profile** (name, what it
does, size, the people who would use the new system, and the problem today). Explain in one line why
Model College needs an SIS and in one line why your organisation needs its system.

**Q2. Tasks, durations, WBS and Gantt chart.** Show the Model College SIS plan in ProjectLibre: the 10
activities **A–J** with durations in weeks (3, 7, 5, 4, 15, 12, 6, 6, 3, 2), grouped under summary tasks
from the WBS, and the resulting **Gantt chart**. Explain what a WBS is, and why a Gantt chart shows
timing well but dependencies poorly.

**Q3. Dependencies, network diagram, critical path.** Show the Predecessors column (E needs C;D, H
needs E;F, J needs G;H;I …), the **network diagram** view, and the Gantt with the **critical tasks in
red**. Put your **hand CPM table** (ES, EF, LS, LF, slack for A–J) beside it. Show that ProjectLibre
and your hand calculation agree: **38 weeks**, critical path **A-B-C-E-H-J**, slack D = 1, F = 3,
I = 3, G = 15. Explain what slack is and why the sum of all durations (63 weeks) is not the project
length.

**Q4. Resources, costs, baseline and tracking.** Show the **resource sheet**, the cost roll-up totalling
**NPR 28,00,000**, the "Save baseline" step, and the **tracking Gantt at week 20** (C finished a week
late; E only 20% done), with the forecast go-live at **week 40** against the baseline of **week 38**.
Explain the difference between baseline, actual and forecast, and why a baseline is not re-saved every
week.

---

## Part B — Feasibility and requirements (Labs 5–6)

**Q5. Economic feasibility in a spreadsheet.** Show your spreadsheet with the 5-year cost/benefit table
(one-time cost NPR 28,00,000; operating cost NPR 4,00,000/yr; benefit NPR 12,00,000/yr; 10% discount
rate): discount factors, PV of benefits and costs, net PV and cumulative net PV, ending with
**NPV = +2,32,560**, **ROI = 5.39%** and **break-even ≈ 4.53 years**. Show it **twice**: once with values
and once with **formulas visible**. Add the **weighted-scoring table** (SIS 4.00, library 3.45,
e-learning 3.10). Explain what NPV means and why break-even (4.53 years) is later than 28 ÷ 8 = 3.5.

**Q6. Requirements gathering.** Include your **interview guide** for the Model College accountant
(opening, 4 open and 4 closed questions, close), a screenshot of your **Google Form** questionnaire
(about 10 items) and its response summary, and a short **document-analysis note** on one real document
(a fee receipt or the fee-rule notice). Write 3–5 findings. Explain the difference between an open and a
closed question and why a questionnaire cannot replace interviews.

---

## Part C — Process modelling (Labs 7–9)

**Q7. DFD symbols and context diagram.** Show the **context diagram** of the Model College SIS drawn in
draw.io: one process (0 Student Information System), six external entities (Student, Teacher, Exam
Section, Principal, Guardian, Payment Gateway) and labelled data flows, **no data stores**. Name the
notation you used (Gane & Sarson or DeMarco & Yourdon). Explain why the accountant is **not** an
external entity.

**Q8. Level-0 and level-1 DFDs and balancing.** Show the **level-0 DFD** of the fee & exam-form subsystem
(1.0 Generate Fee Invoices, 2.0 Record Payment, 3.0 Send Dues Reminders, 4.0 Process Exam Form; stores
D1 Students, D2 Invoices & Payments, D3 Exam Forms) and the **level-1 DFD of 4.0** (4.1 Check Dues,
4.2 Compute Exam Fee, 4.3 Record Exam Form, 4.4 Notify Outcome). Include your **balancing table**
(every boundary flow of 4.0 ticked on the child). Explain what "balanced" means and name one DFD error
(black hole, miracle or gray hole).

**Q9. Decision tables.** Show, in the spreadsheet, the **full 16-rule** exam-form decision table
(C1 dues zero?, C2 late?, C3 back-paper?, C4 scholarship?; actions accept / reject + SMS / late fee /
back-paper fee) and the **reduced 5-rule** table with "–" entries. Then show the **late-fee
extended-entry table** (0 / 1–19 / ≥ 20 days) with the fee for 0, 7, 19, 20 and 35 days. Explain why
there are 2⁴ = 16 rules and why C4 disappears.

---

## Part D — Data modelling and database (Labs 10–11)

**Q10. E-R diagram (crow's foot).** Show the Model College **E-R diagram** in draw.io using crow's-foot
notation, with identifiers and min/max cardinality on every line: PROGRAMME, TEACHER, STUDENT,
GUARDIAN, COURSE, ENROLMENT, EXAM_TYPE, MARKS, FEE_INVOICE, PAYMENT, EXAM_FORM and the COURSE
prerequisite. Explain why **ENROLMENT** exists, and why **MARKS** is a ternary associative entity.

**Q11. Normalization, relations and MySQL tables.** Show the normalization of the **marksheet** user view
(UNF → 1NF → 2NF → 3NF) and the final list of **12 relations** with PK and FK marked. Then show the
tables built in **phpMyAdmin** (XAMPP) and the **Designer** view with the relationship lines. Show one
**foreign-key error** you get when inserting a child row whose parent does not exist. Explain a partial
dependency and a transitive dependency using your own tables.

---

## Part E — Interface design (Labs 12–13)

**Q12. Form and report design.** Show the **fee-entry form before** (the accountant's old form) and your
**redesigned form after** as wireframes (Penpot, Figma free, or draw.io), with numbered labels showing
which guideline fixed which problem. Add a **result-report layout** (marksheet / result list) with
title, date, column headings, grouping and totals. Explain the difference between a form and a report.

**Q13. Dialogue diagram and prototype.** Show the **dialogue diagram** for exam-form submission (displays
0 Login → 1 Main menu → 2 Exam form → 3 Dues notice / 4 Review & confirm → 5 Pay fees → 6 Submitted,
with each box's destinations), and screenshots of your **clickable prototype** (Penpot or PowerPoint
hyperlinks) following the dues path and the no-dues path. Explain what "closure" and "feedback" mean in
dialogue design.

---

## Part F — Object-oriented models and the project (Labs 14–16)

**Q14. Use case and activity diagrams.** Show the SIS **use-case diagram** (6 actors, «include» and
«extend» used correctly), the **use-case description of "Pay Fee Online"** (trigger, preconditions,
normal flow, alternate and exception flows, postconditions), and the **activity diagram** for exam-form
submission with four swimlanes, the dues loop and a fork/join. Explain the difference between
«include» and «extend».

**Q15. Class, sequence and state-machine diagrams.** Show the SIS **class diagram** (11 classes plus
abstract Person; Enrolment as an association class; FeeInvoice ◆ Payment composition), the **sequence
diagram "Pay Fee via eSewa"** with the alt fragment for VERIFIED / FAILED, and the **state machine of
EXAM_FORM** (Draft, Submitted, FeeCheck, Accepted, Rejected). Explain how one rule, "dues must be zero",
appears in all three diagrams.

**Q16. Project report and presentation.** Summarise your group's **analysis-and-design project report**
for your own organisation in one page: the organisation, the system, and a list of the models it
contains (plan, feasibility, requirements, DFDs, decision table, ERD, relations, forms, dialogue, UML)
with page numbers. Attach your **presentation slides as handouts (6 per page)** and state **which part
you presented**. Be ready to change any of your diagrams live in the viva.

---

### How this is used
- **Printed lab report (individual, submitted):** answer all 16 questions — each with the
  diagram/file, a screenshot, and a short explanation. Follow the **Lab Report Format** guide, and get it
  signed off by your instructor before printing.
- **Group project report (separate document):** your organisation's versions of Labs 2–15, written up
  as one analysis-and-design report, as set out in
  **[IT242_Project_Report_Guide.md](IT242_Project_Report_Guide.md)**.
- **Viva (external + internal):** the examiner reads your report and asks you to **explain your own
  diagrams**: e.g. "why is this flow on the level-1 but not the level-0?" or "what happens to go-live if
  F slips 4 weeks?" They may ask you to change a diagram on the spot. If you drew it yourself, you can
  explain it; a copied report falls apart here.

*(Instructor's version with model answers and marking: [IT242_Lab_Work_and_Viva.md](IT242_Lab_Work_and_Viva.md).
Week-by-week plan: [LAB_PLAN.md](LAB_PLAN.md).)*
