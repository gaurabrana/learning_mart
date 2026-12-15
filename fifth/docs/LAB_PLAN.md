# IT 242 — Lab plan: 16 labs on 7 lab days (all lab docs follow this)

Syllabus: "The laboratory work includes using project management software to represent and schedule project
plans and using drawing tool to create different models used in software development. Students should also
prepare a report that includes at least analysis and design phases of software development considering any
appropriate organization."

**Format (changed 2026-12-10):** there is **no separate lab period**. The labs run as **7 lab days**, each one
normal class, placed **between units**, right after the lectures they need. This means students start early
(Lab Day 1 straight after Unit 2). The class time comes from sessions freed by merging (S7+S8, S9+S10, S11+S12, …).

How a lab day works:
- **In class (one period):** the teacher demos the tool step on the **Model College SIS**, using the same
  numbers as the decks and `../CASE_BIBLE.md`. Students follow along on their own laptops.
- **Homework (by the next lab day):** the group repeats the step for **its own chosen organisation**.
  These outputs become the group's analysis-and-design project report.
- **Sign-off:** at the start of the next lab day, the teacher checks each group's homework (2 min per group).

Students are complete beginners. They use free tools only, all of which run on both Windows and Mac:

| Tool | Used for |
|---|---|
| ProjectLibre | project planning |
| draw.io (diagrams.net desktop) | all diagrams, including UML |
| LibreOffice Calc (Excel optional) | spreadsheets |
| Google Forms | questionnaires |
| Penpot (or Figma free) | screen designs and prototypes |
| XAMPP on Windows / MAMP (free) on Mac | MySQL + phpMyAdmin |

No paid tools; StarUML was dropped on 2026-11-19 because it needs a paid licence.

## Which document to use when

| Document | Who | Use it for |
|---|---|---|
| `LAB_PLAN.md` (this file) | Teacher | When each lab day happens and what is homework |
| **`IT242_LAB_GUIDE.md`** | **Students — the one doc to give them** | Everything in plain words: pairs, project options + choice form, tools, each lab's output / why / report chapter, saving work, marks |
| `IT242_Lab_Manual.md` | Students + teacher (demo from it) | Click-by-click steps for every lab, Model College first, then "Now do it for your organisation" |
| `IT242_Lab_Work_and_Viva.md` | Teacher only | Expected answers, common mistakes, marking checklist, viva questions |
| `IT242_Lab_Questions.md` | Students | The formal list of 16 lab questions for the lab report |
| `IT242_Lab_Report_Format.md` | Students | How to lay out the printed lab report |
| `IT242_Project_Report_Guide.md` + `IT242_Sample_Project_Report.md` | Students | Writing the pair's project report; the model report to compare with |

**To start now:** give students `IT242_LAB_GUIDE.md` (pre-work = §2 choice form + §3 install tools). On
Lab Day 1, demo *Labs 2–3* from the Lab Manual on the projector; keep the Lab Work & Viva doc's Lab 2–4 answers open.

## The 7 lab days

| Lab day | When (course order U1 → U2 → U4 → U5 → U5b → U6 → U7 → U8) | Labs | In class (SIS demo) | Homework (own organisation) |
|---|---|---|---|---|
| **Pre-work** | Post right after Unit 2 | L1 | — | Install the tools, form 2 pairs, each picks a different option from `IT242_LAB_GUIDE.md` and a real organisation, write a 1-page profile |
| **Day 1** | **After Unit 2 (S10), before or early in Unit 4** | L2, L3, L4 | ProjectLibre: SIS tasks A–J → Gantt → dependencies → critical path A-B-C-E-H-J = 38 wk; resources + baseline shown briefly | Own project plan: Gantt + critical path; add resources, cost and a baseline (L4) |
| **Day 2** | After Unit 4 (S15) | L5 | Calc: NPV +2,32,560, ROI 5.39%, break-even ≈ 4.53 yr, weighted scoring | Feasibility sheet for own project |
| **Day 3** | After Unit 5 (S21) | L6, L7, L8 | draw.io: SIS context diagram → level-0 → level-1 of 4.0; balancing check | Interview + Google Form (≥ 15 responses) (L6); own context, level-0 and level-1 DFDs |
| **Day 4** | After Unit 5b (S27) | L9, L10 | Exam-form decision table (16 → 5 rules), quick; SIS ERD in draw.io | Own decision table + own ERD |
| **Day 5** | After Unit 6 (S35) | L11, L12, L13 | SIS tables in MySQL (phpMyAdmin) | Own tables; form/report wireframes + dialogue diagram + clickable prototype (L12–L13) |
| **Bonus** (optional) | During Unit 7 | Bonus Lab | Demo the Model College fee module (`../lab_demo/sis_fee/`, PHP + MySQL) if a period is free; otherwise give it as a handout | Optional: build one own module + 8–10 test cases (extra credit). Everyone: write the report chapters so far |
| **Day 6** | After Unit 8 (S48) | L14, L15 | draw.io UML: use case, activity, class, sequence (state machine shown briefly) | Own UML diagrams |
| **Day 7** | End of semester | L16 | Pair presentations (10 min) + viva | Final printed report |

If the class is short of time, combine Days 2 and 3, or Days 4 and 5, but keep Day 1 early.
If students miss Day 1, run it in the next available period; Day 2 is not needed until after S15.

## The 16 labs (sections of `IT242_Lab_Manual.md`)

| Lab | Lab day | Title | Deliverable (Model College → own org) | Lecture link |
|---|---|---|---|---|
| L1 | Pre-work | Set up the tools; form groups; choose your organisation | tools installed; 1-page organisation profile | U1 |
| L2 | 1 | ProjectLibre I — tasks, durations, WBS, Gantt chart | SIS plan (10 activities A–J) as a Gantt chart | U2 S7–S8 |
| L3 | 1 | ProjectLibre II — dependencies, network diagram, critical path | critical path A-B-C-E-H-J = 38 weeks, matches hand CPM | U2 S9 |
| L4 | 1 (homework) | ProjectLibre III — resources, costs, baseline, tracking | NPR 28 lakh costed plan; baseline; week-20 tracking (forecast week 40) | U2 S10 |
| L5 | 2 | Spreadsheet feasibility — NPV, ROI, break-even, weighted scoring | NPV +2,32,560; ROI 5.39%; break-even ≈ 4.53 yr | U4 S11, S14 |
| L6 | 3 (homework) | Requirements gathering — interview guide, questionnaire, document analysis | interview guide + Google Form + findings | U5 S16–S18 |
| L7 | 3 | draw.io I — DFD symbols & context diagram | SIS context diagram; own-org context diagram | U5 S19 |
| L8 | 3 | draw.io II — level-0 / level-1 DFDs & balancing | fee/exam-form level-0 + level-1 of 4.0; balancing check | U5 S20 |
| L9 | 4 | Decision tables in a spreadsheet | exam-form table 16 → 5 rules; late-fee table | U5 S21 |
| L10 | 4 | draw.io III — E-R diagram (crow's foot) | SIS ERD (locked model); own-org ERD | U5b S22–S27 |
| L11 | 5 | Normalization → relations → build tables in MySQL (XAMPP or MAMP / phpMyAdmin) | 12 SIS relations in 3NF with PK/FK; designer view | U6 S28–S31 |
| L12 | 5 (homework) | Form & report design — wireframes | fee-entry form before/after; result-report layout | U6 S32–S33 |
| L13 | 5 (homework) | Interface & dialogue design — dialogue diagram + clickable prototype | exam-form dialogue diagram; Penpot/PowerPoint prototype | U6 S34–S35 |
| L14 | 6 | UML I — use-case diagram, use-case description, activity diagram | SIS use cases; "Pay Fee Online" description; exam-form activity | U8 S44–S45 |
| L15 | 6 | UML II — class, sequence, state-machine diagrams | SIS class diagram; eSewa sequence; EXAM_FORM states | U8 S46–S48 |
| L16 | 7 | Finalise & present the analysis-and-design project report; viva | final report + 10-minute presentation | all |

"(homework)" means the lab is only shown briefly in class. Students follow the manual's steps at home, and the
next lab day checks the result.

The project report (one per pair, own organisation; options in `IT242_LAB_GUIDE.md`) is the syllabus requirement and covers at least the analysis and
design phases. The model exemplar is `IT242_Sample_Project_Report.md` (Model College SIS), and the student guide
is `IT242_Project_Report_Guide.md`.
Assessment uses the same split as `fourth/docs/IT220_Lab_Work_and_Viva.md` / `IT220_Lab_Report_Format.md`, with
"weekly sign-offs" read as "lab-day sign-offs".
