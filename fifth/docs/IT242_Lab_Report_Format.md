# IT 242 — Lab Report Format (printed A4)
### Software Design and Development · How to prepare and print your lab report

> 📘 Step-by-step instructions for every lab: **[IT242_Lab_Manual.md](IT242_Lab_Manual.md)** · weekly plan: [LAB_PLAN.md](LAB_PLAN.md) · group project: [IT242_Project_Report_Guide.md](IT242_Project_Report_Guide.md) · model report: [IT242_Sample_Project_Report.md](IT242_Sample_Project_Report.md)

Your lab report is the document you submit and are examined on. It must, on its own, prove that you
planned, analysed and designed the **Model College SIS** yourself — in ProjectLibre, a spreadsheet,
draw.io, phpMyAdmin, Penpot and a UML tool. Follow this exact structure so every report is consistent
and easy for the examiner to mark.

Answer the 16 questions in **[IT242_Lab_Questions.md](IT242_Lab_Questions.md)**. Each answer =
**diagram/file + screenshot + explanation**.

> **Two documents, not one.** This **lab report is individual** (your own Model College work). Your
> group's work on **your own organisation** goes into a **separate, group project report** — the
> analysis-and-design report the syllabus asks for. Its format is in
> **[IT242_Project_Report_Guide.md](IT242_Project_Report_Guide.md)**; do not merge the two. Each
> answer in this lab report only *points to* the matching page of the project report.

---

## Order of pages

1. **Cover page**
2. **Certificate / sign-off page**
3. **Index (table of contents)**
4. **Introduction** (½ page)
5. **Answers to Q1–Q16** (the main body)
6. **Conclusion** (½ page)

---

### 1. Cover page
Centered, one page:
- College / campus name and logo
- **IT 242: Software Design and Development — Lab Report**
- The case you modelled: *"Model College — Student Information System (SIS)"*
- Your group's organisation (one line, e.g. *"Group project: [organisation name], [place]"*)
- Student name, roll number, section/group
- Submitted to: (instructor name), Department of …
- Date

### 2. Certificate / sign-off page
A short certificate plus a sign-off table (the examiner looks for the instructor's signatures):

> *This is to certify that **[name]**, roll no. **[…]**, has completed the laboratory work of the
> course **IT 242: Software Design and Development** during the academic year …, as recorded in this
> report.*
>
> Internal Examiner: ______________  External Examiner: ______________  Date: __________

| # | Lab work | Date completed | Instructor signature |
|---|----------|----------------|----------------------|
| 1 | Set up the tools; organisation profile | | |
| 2 | ProjectLibre I — WBS & Gantt chart | | |
| 3 | ProjectLibre II — network & critical path | | |
| 4 | ProjectLibre III — resources, costs, baseline, tracking | | |
| 5 | Spreadsheet feasibility — NPV, ROI, break-even, scoring | | |
| 6 | Requirements gathering | | |
| 7 | DFD symbols & context diagram | | |
| 8 | Level-0 / level-1 DFDs & balancing | | |
| 9 | Decision tables | | |
| 10 | E-R diagram (crow's foot) | | |
| 11 | Normalization → relations → MySQL tables | | |
| 12 | Form & report design | | |
| 13 | Dialogue diagram & prototype | | |
| 14 | UML I — use case, description, activity | | |
| 15 | UML II — class, sequence, state machine | | |
| 16 | Project report & presentation | | |

### 3. Index
A table: **Question no. · Title · Page no.** — so the examiner can jump to any answer.

### 4. Introduction (½ page)
- What you modelled (the Model College SIS — admission, fees, exam forms, marks/results, notices — and
  why the college needs it).
- The tools: ProjectLibre, LibreOffice Calc, Google Forms, draw.io, XAMPP/MAMP (MySQL + phpMyAdmin),
  Penpot/Figma, draw.io UML.
- One line on how the labs progressed: plan → feasibility → requirements → process models → data
  models → interface → object models.

### 5. Answers (main body)
Repeat this block for **each** question, Q1 → Q16:

> **Q[n]. [paste the question text]**
>
> **Diagram / File:** the exported diagram (PNG) or the table you built, with its file name
> (e.g. `23_L8_level1.drawio`). For tables of numbers (CPM, NPV, decision table) paste the table itself.
>
> **Output:** *(a labelled screenshot of it open in the tool — Fig n)*
>
> **Explanation:** 1–2 lines in your own words on what the diagram shows / what the numbers mean.
>
> **Own organisation:** *"Our group's version: Project Report, page __."* (one line)

### 6. Conclusion (½ page)
What you learned by modelling one system from plan to UML; one mistake you made (e.g. an unbalanced
DFD, a wrong crow's foot, a baseline saved too late) and how you found and fixed it.

---

## Formatting rules (keep it consistent)
- **Paper:** A4, portrait. Margins ~1 inch. Page numbers in the footer.
- **Body text:** a clean serif/sans font, size 11–12. Headings 14, bold.
- **Tables (CPM, NPV, decision tables, relations):** gridlines on, numbers right-aligned, NPR in
  Nepali comma style (28,00,000). Keep a table on one page where possible.
- **Diagrams:** **export** from the tool (draw.io: *File › Export as › PNG*, zoom 200%, border 10,
  white background) — never photograph the screen. One diagram per half page; a large ERD or level-0
  DFD may take a full page, or a landscape page.
- **Screenshots:** cropped to the tool window, clear and legible, with your **file name visible in the
  title bar**, labelled *Fig 1, Fig 2, …*. A blurry or full-desktop screenshot loses marks.
- **One notation throughout:** the same DFD notation in Q7–Q8, crow's foot in Q10, UML 2 in Q14–Q15.
- **Your own work:** every diagram must be one you can explain and change in the viva. A diagram pasted
  from the lecture slides scores zero.

## What makes a screenshot count as proof
- **ProjectLibre** shots must show your real plan: Q2 the 10 activities with durations; Q3 the network
  view and red critical tasks (38 weeks); Q4 the resource sheet and the **tracking Gantt** with grey
  baseline bars.
- **Spreadsheet** shots for Q5 and Q9 must appear **twice** — values, and **formulas shown**
  (Calc: *View › Show Formula*; Excel: *Ctrl + `*). Hard-typed answers lose marks.
- **draw.io / UML** shots (Q7, Q8, Q10, Q12–Q15) must show the diagram open in the tool, not just the
  exported image.
- **Requirements** (Q6): the Google Form editor **and** its response summary chart.
- **phpMyAdmin** (Q11): the 12-table list, the **Designer** view with relationship lines, and the red
  **foreign-key error** message — error messages count as evidence.
- **Prototype** (Q13): one screenshot per screen on the dues path and the no-dues path.
- For **Q16**, the presentation handouts (6 slides per page) are the evidence.

## Before you print
1. Answer all 16 questions; check each has a diagram/file **and** a screenshot **and** an explanation
   **and** the one-line own-organisation pointer.
2. Check every number against the Model College answer you were shown in class (38 weeks, NPR 28 lakh,
   NPV +2,32,560, 16 → 5 rules, 12 relations).
3. Get the sign-off table signed by your instructor.
4. Print single-sided, arrange in page order, and bind (spiral or staple) as your college requires.
   The **group project report is bound separately** (one copy per group, plus what the department
   asks for) — see [IT242_Project_Report_Guide.md](IT242_Project_Report_Guide.md).

---

> **Companion documents:** [IT242_Lab_Questions.md](IT242_Lab_Questions.md) (what to answer),
> [IT242_Project_Report_Guide.md](IT242_Project_Report_Guide.md) (the separate group report),
> [LAB_PLAN.md](LAB_PLAN.md) (week-by-week plan), and
> [IT242_Lab_Work_and_Viva.md](IT242_Lab_Work_and_Viva.md) (instructor/viva copy).
