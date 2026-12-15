# IT 242 — Software Design and Development · Lab Manual (Student Workbook)
### BIM 5th Semester · 16 labs on 7 lab days (between units) · **for complete beginners**

> **Read this first.** This manual assumes you have **never** used project-management software,
> never drawn a data flow diagram on a computer, and never built a database table. Every step tells
> you what to click, what to type, and what you should see. If a step doesn't work, read the
> **"If it goes wrong"** box under it before asking for help. Do the labs **in order** — each one
> uses the files from the one before.
>
> **One running example.** All 16 labs analyse and design **one** system: the **Student Information
> System (SIS)** of **Model College** — a fictional TU-affiliated college on Lakeside Road, Pokhara,
> with about 1,800 BIM, BBA and BBS students. It is the same case, with the same numbers, as your
> lecture slides. Every lab first does the work on Model College (a worked example you can check),
> then you **do it again for your own organisation** — and that second version becomes a chapter of
> your group's **project report**.

> **How the labs run.** There is no separate lab period. The 16 labs are done on **7 lab days**, each one
> normal class placed between units (see `LAB_PLAN.md`). On a lab day the teacher demos the Model College
> steps and you follow on your laptop. Your group then does the **"Now do it for your organisation"** part
> at home, and it is checked at the start of the next lab day. Labs marked "homework" in `LAB_PLAN.md`
> are only shown briefly: follow this manual's steps on your own.

---

## What this lab is (and is not)

**This lab is hands-on modelling with free tools.** The syllabus asks you to use "project management
software to represent and schedule project plans", a "drawing tool to create different models used
in software development", and to "prepare a report that includes at least analysis and design
phases … considering any appropriate organization". The labs do exactly that:

| Labs | What you do at the computer | Part |
|------|------------------------------|------|
| 1–5 | Plan, schedule, cost and track a project; test feasibility in a spreadsheet | Project management |
| 6–10 | Gather requirements; draw DFDs, decision tables and an E-R diagram | Analysis |
| 11–13 | Build the database; design forms, reports and screen flows | Design |
| 14–15 | Draw UML diagrams | OO / UML |
| 16 | Finish, present and defend the project report | Report |

**What is *not* in this lab:** the theory itself — why NPV discounts money, what 3NF means, how a
use case differs from a DFD process. That is taught in **lecture classes** (each lab names its unit
and sessions). The lab assumes you have met the idea in class and now **do it with a tool**. You do
not program the SIS; the only code you type is a database script in Lab 11.

---

## The tools you will use (all free; install in Lab 1)

| Tool | What it is | Labs | If it won't install |
|------|-----------|------|---------------------|
| **ProjectLibre** | Desktop project-management program (like Microsoft Project) | 2–4 | GanttProject (free) — same ideas, different menus |
| **draw.io desktop** (diagrams.net) | Diagram editor: boxes, arrows, symbol libraries | 7, 8, 10, 13–15 | Same program in a browser: `app.diagrams.net` |
| **LibreOffice Calc** (Excel optional, if your college licenses it) | Spreadsheet | 5, 9 | Google Sheets (free, browser) |
| **Google Forms** | Online questionnaire builder (needs a Google account) | 6 | Microsoft Forms |
| **Penpot** (or Figma free plan) | Screen design and clickable prototypes, in the browser | 12, 13 | PowerPoint / Impress, or paper |
| **XAMPP** on Windows · **MAMP** (free version) on Mac | Database server (MySQL) + phpMyAdmin web page to manage it (as in IT 220) | 11 | Mac: XAMPP is unreliable on Apple-silicon (M1–M4) Macs — use MAMP |
| **draw.io** with its **UML** shape library | UML modelling (same program as Labs 7–10) | 14, 15 | `app.diagrams.net` in a browser |

> **Menu names change between versions.** The click paths here are the most common ones. Where you see
> *"(menu names may differ slightly by version — look for …)"*, look for the word given.

---

## How to use this manual with your lab report

After **every** lab, save into that lab's folder: (1) the **file** you made (`.pod`, `.drawio`,
`.ods`/`.xlsx`, `.sql`, Penpot link); (2) a **screenshot or exported PNG** of the Model College result
**and** of your own organisation's result; (3) a **two-line note** in your own words. Take screenshots
as you go — never try to recreate them at the end of the semester.

**Screenshot:** Windows **Windows + Shift + S** (drag a box, then Ctrl + V into your notes); macOS
**Cmd + Shift + 4** (the picture lands on the Desktop).

**Pair project.** Work in a **pair** with **one real organisation** chosen in Lab 1 from `IT242_LAB_GUIDE.md`. The
section **"Now do it for your organisation"** in each lab says what to produce; by Lab 16 those pieces
*are* your analysis-and-design report. Model answer: `IT242_Sample_Project_Report.md` (Model College
SIS). Write-up instructions: `IT242_Project_Report_Guide.md`.

**Assessment** (same split as IT 220): printed lab report **50%** · viva voce **40%** (you must explain
your *own* diagrams and numbers) · regularity and lab-day sign-offs **10%**.

All Model College numbers are collected in **Appendix B** — keep it open while you work.

---
---

# PART 1 — Project management (Labs 1–5)
*Lecture link: Unit 1, Unit 2 (S7–S10), Unit 4 (S11, S14).*

---

## Lab 1 (Pre-work) — Set up the tools; form groups; choose your organisation

**Goal:** Install every tool, check each one opens, form your group, and choose the real
organisation your report will be about. **Lecture link:** Unit 1.

### Before you start
- A laptop where you can install software (you may need its admin password), a Google account, about
  60 minutes, a good connection (~1 GB of downloads) and at least 3 GB free disk space.

### Steps

**1. Make your lab folder.** Create `IT242_Lab` on your Desktop with 16 folders inside: `L01` … `L16`.

**2. Install ProjectLibre.** Go to **`https://www.projectlibre.com`** → **Download** (it forwards you to
SourceForge). **Windows:** run the `.msi`/`.exe` and click **Next** through the defaults. **macOS:** open
the `.dmg` and drag ProjectLibre into **Applications**. Open it once; close any "tip" box.

**3. Install draw.io desktop.** Go to **`https://www.drawio.com`** → **Download** (leads to
`github.com/jgraph/drawio-desktop/releases`). **Windows:** the file ending `-windows-installer.exe`.
**macOS:** the `.dmg` ("universal" if offered). Install, open, choose **Create New Diagram → Blank
Diagram** to check it works, close without saving.

**4. Spreadsheet.** Install **LibreOffice** (free, Windows and Mac): **`https://www.libreoffice.org`** →
**Download** → install → open **LibreOffice Calc** once. *(Excel works too if your college provides it; the
steps give both menus. No laptop install possible? Use Google Sheets in a browser.)*

**5. Google Forms and Penpot.** Open **`https://forms.google.com`** and sign in — you should see a
**Blank** form tile. Then go to **`https://penpot.app`** → **Sign up** (Google sign-in works). Penpot runs
in Chrome or Firefox. *(Groups preferring Figma: make a free account at `figma.com`.)*

**6. Database server** (skip if still installed from IT 220).
**Windows — XAMPP:** **`https://www.apachefriends.org`** → download → install with defaults → in the
**XAMPP Control Panel** click **Start** for **Apache** and **MySQL**.
**Mac — MAMP (free version):** **`https://www.mamp.info`** → **Download** → install (ignore/skip the paid
"MAMP PRO" — the free **MAMP** app is all you need) → open **MAMP** → **Start** (or **Start Servers**).
XAMPP's Mac version is unreliable on Apple-silicon (M1–M4) Macs, so Mac users use MAMP.
Then open **phpMyAdmin**: Windows **`http://localhost/phpmyadmin`**; MAMP — click **WebStart** → **Tools →
phpMyAdmin** (or try **`http://localhost:8888/phpMyAdmin`**) *(menu names may differ slightly by version)*.
Check the page loads, then **Stop** the servers until Lab 11. phpMyAdmin is identical in both.

**7. UML — nothing extra to install.** Labs 14–15 use **draw.io** again, with its built-in **UML** shape
library (switched on in Part 4). Every tool in this lab is therefore free on both Windows and Mac.

**8. Screenshot.** Open ProjectLibre, draw.io and your spreadsheet together; one screenshot →
`L01/tools_installed.png`.

**9. Form your pair and choose your organisation.** Pick **one option** from `IT242_LAB_GUIDE.md` (the two pairs take different options), then find a **real** organisation of that type that (a) runs a
**manual or half-manual** process (registers, Excel, paper forms), (b) you can **visit or phone at least
twice** (Labs 6 and 16), (c) has **one contact person**, and (d) is **small** (one office or department).
Good: a saving & credit cooperative, a clinic pharmacy, a school library, a hostel, a hardware shop
with credit customers, a driving centre. Avoid: a bank's core system, Daraz, a ministry — too big, no
access — and imaginary companies, which give you nothing real to analyse.

**10. Write the 1-page organisation profile** (`L01/org_profile.docx`):

| Heading | Model College (example) | Your organisation |
|---------|-------------------------|-------------------|
| Name, location, type | Model College, Lakeside Road, Pokhara · TU-affiliated | |
| Size | ~1,800 students (BIM, BBA, BBS) | |
| People / roles | Principal (sponsor), IT coordinator, admission clerk, accountant, exam chief, teachers, students, guardians | |
| As-is process | Paper admission register; fees in Excel; marks in separate Excel files; notices on a board + Facebook | |
| Main problems | Same student typed 3×; dues found only at exam-form time; result-day chaos | |
| Proposed system | SIS: Admission · Fees (cash + eSewa/Khalti) · Exam forms · Marks & Results · Notices/SMS · Parent portal | |
| Who builds it | "Fewa Tech", Pokhara (fictional), Scrum team: PM, senior dev/Scrum Master, 4 developers, 1 tester | |
| Contact · permission | IT coordinator · principal agreed in writing | |

### What you should see
Every tool opens without errors; phpMyAdmin loaded once; a one-page profile with every row filled.

### If it goes wrong
- **ProjectLibre won't start or mentions "Java":** install the free Java runtime from
  **`https://adoptium.net`** (latest LTS "Temurin"), restart, try again.
- **macOS: "cannot be opened because the developer cannot be verified":** right-click the app →
  **Open** → **Open**. **Windows SmartScreen:** **More info → Run anyway** (official downloads only).
- **XAMPP MySQL won't turn green:** another program uses its port — restart the PC and start MySQL
  first (see IT 220 Lab 1). On a Mac, use **MAMP** (step 6) rather than XAMPP.
- **No laptop:** share with your partner; use `app.diagrams.net` on lab computers.

### Now do it for your organisation
Fill the right-hand column. Phone or visit your contact person this week for permission, and collect
**one sample form or register page** (a photo is fine) — you need it in Lab 6.

### What you learned
A system starts from an **organisation with a problem**, not from technology. You now have the
toolkit and a real organisation whose as-is process you will analyse and whose to-be system you will
design.

---

## Lab 2 (Lab Day 1) — ProjectLibre I — tasks, durations, WBS, Gantt chart

**Goal:** Enter the SIS project's 10 activities (A–J) with PERT durations, group them into a work
breakdown structure (WBS), and read the Gantt chart. **Lecture link:** Unit 2, S7–S9.

> **Vocabulary:** **WBS** = the work split into a tree (project → deliverables → tasks). **Summary
> task** = a heading row in ProjectLibre that groups tasks (a WBS deliverable). **Gantt chart** = one bar
> per task, time running left to right. **PERT expected time** te = (o + 4m + p) ÷ 6 from optimistic,
> most-likely and pessimistic estimates.

### Before you start
- ProjectLibre installed; your Unit 2 notes.

### Steps

**1. Calculate the PERT durations first** (paper or spreadsheet), then check:

| ID | Activity | o / m / p (weeks) | te = (o + 4m + p) ÷ 6 |
|----|----------|-------------------|-----------------------|
| A | Initiate & plan project | 2 / 3 / 4 | (2 + 12 + 4) ÷ 6 = **3** |
| B | Requirements determination | 5 / 6 / 13 | (5 + 24 + 13) ÷ 6 = **7** |
| C | Database & system design | 4 / 5 / 6 | (4 + 20 + 6) ÷ 6 = **5** |
| D | UI design & prototype | 2 / 4 / 6 | (2 + 16 + 6) ÷ 6 = **4** |
| E | Admission, Fees & Notices dev | 11 / 14 / 23 | (11 + 56 + 23) ÷ 6 = **15** |
| F | Exam, Results & Portal dev | 9 / 12 / 15 | (9 + 48 + 15) ÷ 6 = **12** |
| G | Data migration | 3 / 5 / 13 | (3 + 20 + 13) ÷ 6 = **6** |
| H | Integration & system testing | 4 / 5 / 12 | (4 + 20 + 12) ÷ 6 = **6** |
| I | User training | 2 / 3 / 4 | (2 + 12 + 4) ÷ 6 = **3** |
| J | Install & go-live | 1 / 2 / 3 | (1 + 8 + 3) ÷ 6 = **2** |

Total work = 63 weeks — but the project will *not* take 63 weeks (Lab 3).

**2. Create the project.** Open ProjectLibre → **Create Project** (or **File → New**). Type **Name**
`Model College SIS`, **Manager** `Fewa Tech PM`, **Start date** `17/07/2026` (= 1 Shrawan 2083; use your
computer's date format or the calendar picker). Leave **Forward scheduled** ticked → **OK**. You see a
**table** on the left (Name, Duration, Start, Finish, Predecessors, Resource Names…) and the **Gantt
chart** on the right.

**3. Type the rows in exactly this order** (row numbers matter in Lab 3). Type the name, press Enter.

| Row | Name | Duration (step 5) |
|-----|------|-------------------|
| 1 | `1 Project management` | *(summary — leave blank)* |
| 2 | `A Initiate & plan project` | `3w` |
| 3 | `2 Requirements` | *(summary)* |
| 4 | `B Requirements determination` | `7w` |
| 5 | `3 Design` | *(summary)* |
| 6 | `C Database & system design` | `5w` |
| 7 | `D UI design & prototype` | `4w` |
| 8 | `4 Development` | *(summary)* |
| 9 | `E Admission, Fees & Notices dev` | `15w` |
| 10 | `F Exam, Results & Portal dev` | `12w` |
| 11 | `5 Data migration` | *(summary)* |
| 12 | `G Data migration` | `6w` |
| 13 | `6 Testing` | *(summary)* |
| 14 | `H Integration & system testing` | `6w` |
| 15 | `7 Training & go-live` | *(summary)* |
| 16 | `I User training` | `3w` |
| 17 | `J Install & go-live` | `2w` |
| 18 | `Go-live` | `0` (milestone) |

These are the **7 level-1 deliverables** of the SIS WBS from the lecture, with A–J under them.

**4. Indent the tasks.** Click row **2** → on the **Task** tab click **Indent** (right-pointing arrow).
Row 1 turns **bold** — a summary task. Do the same for rows 4, 6, 7, 9, 10, 12, 14, 16, 17, 18 (hold
**Ctrl** to select several, then Indent once). *(menu names may differ slightly by version — look for
"Indent" or a right arrow.)*

**5. Type the durations** from the table into the **Duration** column — task rows only; ProjectLibre
calculates summary rows. `3w` may display as "3 weeks" or "15 days" (1 week = 5 working days). The
`Go-live` row with `0` becomes a **milestone** diamond ◆.

**6. Read the Gantt chart.** Zoom with the magnifier **+ / −** buttons (usually on the **View** tab) until
weeks are visible. Summary rows show black bracket bars over their tasks.

**7. WBS view.** Click **WBS** (on the **Task** or **View** tab — *menu names may differ slightly by
version — look for "WBS"*). The outline appears as a tree: project → 7 deliverables → tasks.
Screenshot → `L02/sis_wbs.png`, then go back with **Gantt**.

**8. Save.** **File → Save As** → `L02/SIS_plan.pod`. Screenshot the Gantt → `L02/sis_gantt_unlinked.png`.

### What you should see
18 rows (7 bold summaries, 10 indented tasks, 1 diamond). **Every bar starts on 17 Jul 2026**, and the
project "ends" when the longest task (E) ends, about **29 Oct 2026**. *Wrong on purpose:* ProjectLibre
knows how long each task is, but not **what must happen first** — that is Lab 3.

### If it goes wrong
- **A row won't indent:** the first row of a project can't be indented; check your row order matches
  step 3. **Outdent** (left arrow) undoes an indent.
- **`3w` gives an error:** type working days instead — `15d` (E = `75d`).
- **Durations show "1 day?":** the "?" means "not entered yet" — you skipped that row.
- **Wrong row:** select its number and press **Delete**; **Insert** (Task tab) adds a row above.

### Now do it for your organisation
List **8–12 activities** for building your organisation's system, estimate o/m/p in weeks, compute te,
and group them under 4–7 deliverables. Enter them in `L02/OWN_plan.pod` as above; screenshot the WBS
and Gantt views.

### What you learned
**Summary tasks** are the WBS deliverables; **PERT** turns three guesses into one expected duration; a
**Gantt chart** shows when tasks happen — but without dependencies it is not yet a schedule.

---

## Lab 3 (Lab Day 1) — ProjectLibre II — dependencies, network diagram, critical path

**Goal:** Link the tasks, let ProjectLibre calculate the schedule, and check its critical path against
your hand CPM. **Lecture link:** Unit 2, S9.

> **Vocabulary:** **Predecessor** = a task that must finish before this one starts. **Critical path** =
> the longest chain of dependent tasks; it sets the project length. **Slack** = how long a task can slip
> without delaying the project (critical tasks: 0). **Network diagram** = boxes for tasks, arrows for
> dependencies.

### Before you start
- Copy `L02/SIS_plan.pod` into `L03` and open the copy.

### Steps

**1. Do the CPM by hand first (10 minutes)**, then compare:

| Task | Dur | Predecessors | ES | EF | LS | LF | Slack |
|------|-----|--------------|----|----|----|----|-------|
| A | 3 | — | 0 | 3 | 0 | 3 | **0** |
| B | 7 | A | 3 | 10 | 3 | 10 | **0** |
| C | 5 | B | 10 | 15 | 10 | 15 | **0** |
| D | 4 | B | 10 | 14 | 11 | 15 | 1 |
| E | 15 | C, D | 15 | 30 | 15 | 30 | **0** |
| F | 12 | C | 15 | 27 | 18 | 30 | 3 |
| G | 6 | C | 15 | 21 | 30 | 36 | 15 |
| H | 6 | E, F | 30 | 36 | 30 | 36 | **0** |
| I | 3 | E | 30 | 33 | 33 | 36 | 3 |
| J | 2 | G, H, I | 36 | 38 | 36 | 38 | **0** |

**Critical path A → B → C → E → H → J = 3 + 7 + 5 + 15 + 6 + 2 = 38 weeks.**

**2. Type the predecessors** in the **Predecessors** column. ProjectLibre uses **row numbers**, not
letters:

| Row (task) | Type | Row (task) | Type |
|------------|------|------------|------|
| 2 (A) | *(empty)* | 12 (G) | `6` |
| 4 (B) | `2` | 14 (H) | `9;10` |
| 6 (C) | `4` | 16 (I) | `9` |
| 7 (D) | `4` | 17 (J) | `12;14;16` |
| 9 (E) | `6;7` | 18 (Go-live) | `17` |
| 10 (F) | `6` | | |

Press Enter after each; arrows appear and bars jump to their dates. **Never link summary rows.** Several
predecessors are separated by `;` *(on some regional settings `,` — if `6;7` is rejected, try `6,7`)*.
Alternative: Ctrl-click two tasks (predecessor first) → **Link** on the Task tab.

**3. Read the finish.** The **Finish** column (or the Go-live diamond) shows **8 Apr 2027** — 38 weeks ×
5 = 190 working days after 17 Jul 2026, before the end of Chaitra 2083. Spot checks: A ends 6 Aug 2026,
C ends 29 Oct 2026, E ends 11 Feb 2027, H ends 25 Mar 2027.

**4. See the critical path.** ProjectLibre draws **critical tasks in red** on the Gantt chart: **A, B, C, E,
H, J** red; **D, F, G, I** blue. *(If your version doesn't colour them, step 6 proves it.)*

**5. Network view.** Click **Network** (on the **Task** or **View** tab — *menu names may differ slightly by
version — look for "Network"*). Each box shows a task's name, duration and dates; critical boxes have
red borders. Screenshot → `L03/sis_network.png`; return to **Gantt**.

**6. Slack columns.** Right-click a column heading → **Insert Column** → **Total Slack** (then again for
**Free Slack**) *(menu names may differ slightly by version — look for "Insert Column", "Total
Slack"/"Total Float")*. Expect 0 for A, B, C, E, H, J; **D 5 days** (1 week), **F 15 days** (3), **I 15
days** (3), **G 75 days** (15) — your hand values in working days.

**7. What if?** Change **D** to `7w` (a 3-week slip): finish moves to **22 Apr 2027 (week 40)** and the
critical path becomes **A-B-D-E-H-J** — *delay = slip − slack = 3 − 1 = 2 weeks*. Screenshot →
`L03/whatif_D.png`. Then try **G** = `9w`: the finish does **not** move (slack 15). Undo both
(**Ctrl + Z**, or retype 4w and 6w).

**8. Save** and screenshot the Gantt with the red path → `L03/sis_gantt_critical.png`.

### What you should see
A staircase Gantt with arrows; E, F and G side by side from week 15; finish **8 Apr 2027 = 38 weeks**;
red A, B, C, E, H, J; slack D 1, F 3, I 3, G 15 weeks — exactly your hand CPM.

### If it goes wrong
- **Finish isn't 8 Apr 2027:** a link is wrong — most often E missing D (`6;7`) or J missing G or I
  (`12;14;16`). If you inserted/deleted rows, numbers shifted: compare names, not numbers.
- **A task won't move with its predecessor:** you typed a Start date, which fixes it. Double-click the
  task → **Task Information** → **Advanced** → **Constraint type: As Soon As Possible** *(menu names may
  differ slightly by version — look for "Constraint")*.
- **"Circular relationship":** you made a loop (B after C and C after B) — remove the last link.

### Now do it for your organisation
Write predecessors for your activities, do the forward/backward pass **by hand**, enter the links in
`OWN_plan.pod`, and check the software agrees. Record project length, critical path, slack of each
non-critical task and one what-if. Screenshot the Gantt (critical path visible) and network view.

### What you learned
Dependencies turn a task list into a **schedule**. The project length is the **critical path** (38
weeks), not the sum of all work (63 weeks), because parallel tasks overlap. Software does CPM
instantly — but only on the logic **you** typed, so you must be able to check it by hand.

---

## Lab 4 (Lab Day 1) — ProjectLibre III — resources, costs, baseline, tracking

**Goal:** Add people and the NPR 28 lakh budget, fix an over-allocated person, save a **baseline**, then
track progress at week 20 to forecast the real go-live. **Lecture link:** Unit 2, S10.

> **Vocabulary:** **Work resource** = a person; **Material resource** = a thing or money item. **Max
> units** = availability (100% full-time, 50% half-time). **Over-allocation** = more work than max units
> in the same period. **Baseline** = frozen copy of the approved plan. **Variance** = forecast −
> baseline (positive = late).

### Before you start
- Copy `L03/SIS_plan.pod` (finish 8 Apr 2027) into `L04` and open it.

### Steps — Part A: resources and costs

**1. Open the resource sheet.** Click **Resources** on the **Resource** tab *(menu names may differ
slightly by version — look for "Resources" or "Resource Sheet")*. Columns include **Name, Type, Max
Units, Standard Rate, Cost Per Use**.

**2. Type the resources.** People are **Work** resources with **Standard Rate 0** (their pay is inside
the Fewa Tech contract or college salary). The NPR 28 lakh enters as **Material** resources with
Standard Rate 0 and the amount in **Cost Per Use** (charged once per assignment).

| People (Work) | Type | Max Units | Cost items (Material) | Type | Cost Per Use (NPR) |
|------|------|--------------------------|------|------|--------------------|
| Project manager | Work | 50% | Planning study | Material | 50000 |
| Systems analyst | Work | 100% | Contract instalment | Material | 500000 |
| Senior developer | Work | 100% | Data conversion | Material | 150000 |
| Developer 1 … Developer 4 (4 rows) | Work | 100% each | Training cost | Material | 150000 |
| Tester | Work | 100% | Server hardware | Material | 350000 |
| IT coordinator | Work | 30% | Site preparation | Material | 100000 |

> **Lab simplification:** the NPR 20,00,000 Fewa Tech contract is paid in 4 equal instalments, attached
> here to B, C, E and H. Total = 50,000 + 20,00,000 + 1,50,000 + 1,50,000 + 3,50,000 + 1,00,000 =
> **28,00,000**. If ProjectLibre shows **$**, ignore it and read NPR.

**3. Assign them.** In **Gantt**, select a task → **Assign Resources** (Task or Resource tab) → tick each
resource, set **Units** (e.g. 50%; `1` for material items) → **Assign** → **Close** *(menu names may
differ slightly by version — look for "Assign Resources"; you can also type in the **Resource Names**
column)*.

| Task | Assign | Task | Assign |
|------|--------|------|--------|
| A | Project manager 50%, IT coordinator 30%, Planning study | F | Developer 3, **Developer 4** ← deliberate mistake (step 5) |
| B | Systems analyst, IT coordinator 30%, Contract instalment | G | Developer 4, Data conversion |
| C | Senior developer, Contract instalment | H | Tester, Senior developer, IT coordinator 30%, Contract instalment |
| D | Systems analyst | I | Systems analyst, Training cost |
| E | Senior developer, Developer 1, Developer 2, Contract instalment | J | Senior developer, Server hardware, Site preparation |

> **Keep the durations!** Assign all of a task's resources at once, then check Duration still reads 3w,
> 7w, 5w, 4w, 15w, 12w, 6w, 6w, 3w, 2w. If the software shortened one (it "shares" the work), retype it;
> to prevent this, double-click the task → **Task Information → Advanced** → untick **Effort driven**.

**4. Check the cost.** Right-click a heading → **Insert Column → Cost**. The 7 summary rows read
50,000 · 5,00,000 · 5,00,000 · 5,00,000 · 1,50,000 · 5,00,000 · 6,00,000 = **28,00,000** — the same
one-time cost you use for NPV in Lab 5.

**5. Fix the over-allocation.** In **Resources**, **Developer 4** is **red** (or flagged): weeks 15–21 he is
on F *and* G = 200% *(the **Resource Usage** or **Histogram** view on the View tab shows it week by
week)*. Level **by re-assigning**: select **F** → **Assign Resources** → remove Developer 4 (F keeps
Developer 3) → check F is still **12w**. The red disappears; finish still **8 Apr 2027**.

> Most ProjectLibre versions have no dependable automatic levelling, so you level by hand: re-assign,
> or delay a **non-critical** task within its slack. Never delay a critical task to level.

**6. Save the baseline.** **File → Save**, then **Save Baseline** *(menu names may differ slightly by
version — look for "Save Baseline" on the Task or File ribbon tab; older versions: Tools → Tracking →
Save Baseline)* → **Baseline** (the first), **Entire project** → OK. **File → Save As**
`SIS_plan_baseline.pod`; screenshot → `L04/sis_baseline.png`.

### Steps — Part B: tracking at the end of week 20 (Mangsir)

**7. Status report from the team:** A, B, D finished on time. **C took 6 weeks** (weeks 10–16), so E, F,
G started at week 16. **E** (15 weeks of work) is **20% done** → 12 weeks remain. **F** is **33%** → 8
remain. **G** is **50%** → 3 remain. **Save As** `SIS_plan_week20.pod` (never touch the baseline file).

**8. Enter the actuals** (insert a **% Complete** column, or Task Information → General → Percent
complete):

| Task | Duration | % Complete | Result |
|------|----------|------------|--------|
| A, B, D | keep | 100 | finished |
| C | **6w** | 100 | E, F, G move to start at week 16 automatically |
| E | **16w** | 20 | weeks 16 → **32** (12 weeks left after week 20) — baseline 15 → 30 |
| F | keep 12w | 33 | weeks 16 → 28 (has slack) |
| G | **7w** | 50 | weeks 16 → 23 (slack covers it) |

Do **not** save the baseline again — it changes only when the principal approves a new plan.

**9. Read the forecast.** H runs 32 → 38, I 32 → 35, J 38 → **40**. Forecast go-live **22 Apr 2027 (week
40)** vs baseline **8 Apr 2027 (week 38)**: variance **+2 weeks** (+10 working days) — 1 week from C's
overrun, 1 from E's slow progress.

**10. Tracking Gantt.** Click **Tracking Gantt** (View tab — *menu names may differ slightly by version*).
Each task shows the current bar plus a **grey baseline bar**; the gap is the variance, the shading the %
complete. Add **Baseline Finish** and **Finish Variance** columns if offered. Screenshot →
`L04/sis_tracking_week20.png`, and write the PM's decision: *"Go-live forecast week 40 (+2). Cause:
critical C and E. Action: move a developer from F (slack 3) to E, start testing finished parts of E
early, tell the principal now; no re-baselining without her approval."*

### What you should see
9 people and 6 cost items; total **NPR 28,00,000**; no red resource after step 5; a week-20 Tracking Gantt
with grey baseline bars and go-live forecast **22 Apr 2027 (week 40), +2 weeks**.

### If it goes wrong
- **Total isn't 28,00,000:** a cost item is missing or doubled (insert **Resource Names** to compare), or a
  material resource has a Standard Rate — set it to 0.
- **No grey bars in the Tracking Gantt:** the baseline wasn't saved before you changed C. Reopen the
  baseline file, confirm a **Baseline Finish** column has dates, then redo steps 7–9.
- **Go-live is week 39 or 41:** check C = 6w, E = 16w, G = 7w and that no start dates were typed.

### Now do it for your organisation
In `OWN_plan.pod`: add 3–5 people and your cost items (estimate in NPR), assign them, remove any
over-allocation, **save a baseline**. In a copy, invent a realistic mid-project status (one critical
and one non-critical task late). Report total cost, baseline and forecast finish, variance and your
recovery action; screenshot the resource sheet and Tracking Gantt.

### What you learned
**Resources** turn a schedule into a costed plan and expose **over-allocation**, which you fix by
re-assigning or using **slack**. The **baseline** freezes the approved plan; **tracking** shows the +2
week slip in Mangsir — early enough to act — instead of in Chaitra.

---

## Lab 5 (Lab Day 2) — Spreadsheet feasibility — NPV, ROI, break-even, weighted scoring

**Goal:** Prove (or disprove) the SIS is worth NPR 28 lakh: discount five years of costs and benefits,
compute **NPV**, **ROI** and **break-even**, run a sensitivity test, and rank projects by **weighted
scoring**. **Lecture link:** Unit 4, S11 and S14.

> **Vocabulary:** **Discount factor** for year n = 1 ÷ (1 + i)ⁿ (at 10%: 0.9091, 0.8264, 0.7513, 0.6830,
> 0.6209). **PV** = amount × factor. **NPV** = Σ PV benefits − Σ PV costs (> 0 → feasible). **ROI** = NPV
> ÷ Σ PV costs. **Break-even** = when cumulative net PV first becomes ≥ 0.

### Before you start
- A new, empty spreadsheet in Calc or Excel.

### Steps — Part A: the NPV sheet

**1.** Rename `Sheet1` (right-click the tab → **Rename**) to `NPV`. Type the inputs — keeping them in
their own cells means one change updates every result:

| Cell | Type | Cell | Type |
|------|------|------|------|
| A3 | `One-time development cost` | B3 | `2800000` |
| A4 | `Annual operating cost` | B4 | `400000` |
| A5 | `Annual tangible benefit` | B5 | `1200000` |
| A6 | `Discount rate` | B6 | `10%` |

**2.** Row 8 headings: A8 `Year` · B8 `Benefit` · C8 `Cost` · D8 `Discount factor` · E8 `PV benefit` ·
F8 `PV cost` · G8 `Net PV` · H8 `Cumulative net PV` · I8 `Net cash flow`. Years: A9 `0` … A14 `5`.

**3. Formulas** (the `$` locks a cell so it doesn't shift when copied):

| Cell | Formula | Meaning |
|------|---------|---------|
| B9 / B10 | `0` / `=$B$5` | no benefit in year 0; benefit from input |
| C9 / C10 | `=$B$3` / `=$B$4` | one-time cost in year 0; operating cost |
| D9 | `=ROUND(1/(1+$B$6)^A9,4)` | factor rounded to 4 decimals, as in the lecture |
| E9 / F9 | `=ROUND(B9*D9,0)` / `=ROUND(C9*D9,0)` | PV of benefit / cost |
| G9 | `=E9-F9` | net PV of the year |
| H9 / H10 | `=G9` / `=H9+G10` | cumulative net PV |
| I9 | `=B9-C9` | undiscounted net cash flow |

**4. Copy down:** B10:C10 → B11:C14; D9:G9 → D10:G14; H10 → H11:H14; I9 → I10:I14 (select, **Ctrl + C**,
select target, **Ctrl + V**).

**5. Results:**

| Cell | Type | Expect |
|------|------|--------|
| E15 / F15 | `=SUM(E9:E14)` / `=SUM(F9:F14)` | 45,48,840 / 43,16,280 |
| B17 (NPV) | `=E15-F15` | **2,32,560** |
| B18 (ROI) | `=B17/F15` → format as Percent | **5.39%** |
| B19 (break-even, years) | `=4+(G14-H14)/G14` | **4.53** |
| B20 (built-in NPV) | `=NPV(B6,I10:I14)+I9` | 2,32,629.42 |
| B21 (naive payback) | `=B3/(B5-B4)` | 3.5 |

> **Break-even:** cumulative is −2,64,160 at the end of year 4 and +2,32,560 at the end of year 5, so it
> happens during year 5: 4 + (4,96,720 − 2,32,560) ÷ 4,96,720 = **4.53 years** (≈ 4 yr 6 months) — a
> full year later than the naive 3.5.
>
> **Why 2,32,629 from `=NPV()`?** It uses exact factors; the lecture rounds to 4 decimals. The NPR 69 gap is
> rounding. **Trap:** `=NPV()` treats its first value as year 1, so year 0 is added outside (`+I9`).
> `=NPV(B6,I9:I14)` is wrong (≈ 2,11,481).

**6. Check against the answer key** (format numbers with a thousands separator: **Format → Cells** in
Calc, right-click **Format Cells** in Excel; the spreadsheet will show 2,800,000 — write 28,00,000 in
your report):

| Year | PV benefit | PV cost | Net PV | Cumulative |
|------|-----------|---------|--------|------------|
| 0 | 0 | 28,00,000 | −28,00,000 | −28,00,000 |
| 1 | 10,90,920 | 3,63,640 | 7,27,280 | −20,72,720 |
| 2 | 9,91,680 | 3,30,560 | 6,61,120 | −14,11,600 |
| 3 | 9,01,560 | 3,00,520 | 6,01,040 | −8,10,560 |
| 4 | 8,19,600 | 2,73,200 | 5,46,400 | −2,64,160 |
| 5 | 7,45,080 | 2,48,360 | 4,96,720 | **+2,32,560** |

**7. Break-even chart.** J8 `Cum PV benefits`, K8 `Cum PV costs`; J9 `=E9`, K9 `=F9`; J10 `=J9+E10`,
K10 `=K9+F10`, copied down to row 14. Select A8:A14, then Ctrl-select J8:K14 → **Insert → Chart → Line**.
The lines cross between years 4 and 5. Screenshot → `L05/breakeven_chart.png`.

**8. Sensitivity.** Set B5 to `1000000`: NPV becomes **−5,25,580** — not feasible. A 17% drop in
benefits flips the decision, so the fee-leakage estimate must be verified. Restore `1200000`.

### Steps — Part B: weighted scoring

**9.** Add a sheet `Scoring` (the **+** beside the tabs):

| | A | B | C | D | E |
|---|---|---|---|---|---|
| 1 | Criterion | Weight | A SIS | B Library system | C E-learning portal |
| 2 | Strategic alignment | 30 | 5 | 3 | 4 |
| 3 | Potential benefits | 25 | 5 | 3 | 3 |
| 4 | Resource availability | 15 | 3 | 4 | 3 |
| 5 | Project size / duration | 10 | 2 | 4 | 3 |
| 6 | Technical risk (5 = lowest risk) | 20 | 3 | 4 | 2 |
| 7 | Weight check | `=SUM(B2:B6)` | | | |
| 8 | Weighted total | | `=SUMPRODUCT($B$2:$B$6,C2:C6)/100` | copy C8 → | copy C8 → |

**10.** Row 8 gives **A 4.00, B 3.45, C 3.10** → select the SIS (B7 must be 100). Now try weights **10,
25, 35, 10, 20**: **A 3.60, B 3.65, C 2.90** — the library wins. Weights must be agreed *before*
scoring. Restore them and save `L05/SIS_feasibility.ods` (or `.xlsx`); screenshot both sheets.

### What you should see
NPV **2,32,560**, ROI **5.39%**, break-even **4.53 years**, naive 3.5; a chart crossing between years 4
and 5; scores 4.00 / 3.45 / 3.10.

### If it goes wrong
- **`#NAME?` or `Err:508`:** a typo, or your LibreOffice wants `;` between arguments — e.g.
  `=ROUND(B9*D9;0)`.
- **Copied cells all show the same value:** a missing or misplaced `$` (`A9` must *not* have one).
- **ROI shows 0.05:** format it as Percent. **Year drawn as a third chart line:** tick **First column as
  label** (Calc wizard) or set column A as axis labels via **Select Data** (Excel).

### Now do it for your organisation
Change only B3–B5 to your organisation's estimates (B3 must equal your Lab 4 total; benefits such as
staff hours saved × hourly pay, errors avoided, paper saved). Report NPV, ROI, break-even, one
sensitivity test and 2–3 intangible benefits; score your system against two other projects.

### What you learned
**NPV** says how much value (2,32,560), **ROI** how efficient (5.39%), **break-even** how soon (4.53
years). A **sensitivity test** shows how fragile the decision is, and **weighted scoring** makes
selection consistent — provided weights are agreed first.

---
---

# PART 2 — Analysis (Labs 6–10)
*Lecture link: Unit 5 (S16–S21) and Unit 5b (S22–S27).*

> **The Part 2 models must agree.** Every data store on a DFD (Lab 8) should match an entity on the E-R
> diagram (Lab 10); every decision-table rule (Lab 9) should be a rule you heard in Lab 6.

---

## Lab 6 (Lab Day 3) — Requirements gathering — interview guide, questionnaire, document analysis

**Goal:** Plan and practise an **interview guide** (one key user), a **Google Forms questionnaire**
(many users) and **document analysis** (real forms and receipts), and turn the results into
traceable requirements. **Lecture link:** Unit 5, S16–S18.

> **Vocabulary:** **Open-ended question** — no fixed answers; use to *explore*. **Closed-ended** — yes/no,
> a number or a choice; use to *confirm*. **Leading question** — hints at the answer ("You charge 50 a
> day, right?"); a fault, never use. **Functional requirement** — what the system must *do*.
> **Non-functional** — how *well* (speed, security, usability).

### Before you start
- A Google account; the sample form/register photo from your organisation (Lab 1).

### Steps — Part A: interview guide

**1. Study the Model College guide** — the analyst's 45-minute interview with the **accountant**:

| Part | Question (type) | Why |
|------|-----------------|-----|
| Opening | "I'm here to understand fees and dues so the SIS fits your work. May I take notes?" | Purpose, permission |
| Q1 (open) | "Walk me through a cash fee payment, from the student arriving to the receipt." | Real steps → DFD |
| Q2 (open) | "How do you check whether a student's dues are cleared at exam-form time?" | The dues rule |
| Q3 (open) | "How are scholarships and back-paper fees handled today?" | Special cases |
| Q4 (open) | "What problems take most of your time on deadline day?" | Pain points, peak load |
| Q5 (closed) | "How many receipts do you issue on a peak day?" | System size |
| Q6 (closed) | "Is the late fee NPR 50 per day?" | Exact rule → decision table |
| Q7 (closed) | "Is there a maximum late fee — how much?" | Cap = NPR 1,000 |
| Q8 (closed) | "Are eSewa/Khalti payments in the same sheet as cash?" | Data stores |
| Close | Summarise; ask for sample receipts and the fee notice; promise notes within 48 hours | Documents, accuracy |

Open questions first (explore), closed later (pin down numbers), no leading questions.

**2. Role-play it (10 min):** one member is the accountant, one asks, one takes notes in a table
*question → answer → requirement it suggests*. Swap roles.

### Steps — Part B: questionnaire in Google Forms

**3.** **`https://forms.google.com`** → **Blank**. Title: `Model College — Student fee & notice survey`;
description: `10 questions, 3 minutes, anonymous — helps design the new Student Information System.`

**4. Add 10 questions.** Click **+ (Add question)** on the floating toolbar, type the question, and pick
its type from the drop-down at the top right of the card:

| # | Question | Type | Options |
|---|----------|------|---------|
| 1 | Your programme | Dropdown | BIM · BBA · BBS |
| 2 | Your semester | Dropdown | 1–8 |
| 3 | Which payment method do you use most? | Multiple choice | Cash · eSewa · Khalti · Bank |
| 4 | Your usual wait at the fee counter | Multiple choice | < 5 min · 5–15 min · > 15 min |
| 5 | Did you pay any fee late last semester? | Multiple choice | Yes · No |
| 6 | Have you missed a deadline because you didn't know your dues? | Multiple choice | Yes · No |
| 7 | Rate the late-fee rule (NPR 50/day, max 1,000) | Linear scale | 1 (unfair) – 5 (fair) |
| 8 | Where do you see college notices? (tick all) | Checkboxes | Notice board · Facebook · Friends · SMS |
| 9 | Would you check dues and results on a phone portal? | Multiple choice | Yes · No · Not sure |
| 10 | One thing the new system must do for you | Paragraph | (optional) |

Switch **Required** on (bottom right of each card) for 1–9. These are the lecture's "fixed" items — no
vague, double-barrelled or leading questions.

**5. Pilot it.** **Preview** (eye icon) → then **Send** → link icon 🔗 → **Shorten URL** → **Copy**. Send it
to 10 classmates and ask which question confused them.

**6. Read responses.** The **Responses** tab shows automatic charts per question; the green **Link to
Sheets** icon copies replies into a Google Sheet. Screenshot → `L06/form_responses.png`.

> **Model College's result:** 412 of 1,800 students replied; **63%** pay by eSewa or Khalti; **41%**
> missed a deadline because they didn't know their dues → requirements "show live dues on the portal"
> and "send a dues SMS before the deadline".

### Steps — Part C: document analysis

**7. Read the documents.** The fee notice says: *"A late fee of NPR 50 per day applies, up to NPR 1,000.
Students with dues cannot submit exam forms."* Three receipts, each **10 days late**, show late fees of
**NPR 500**, **NPR 300** and **NPR 0**. The rule gives 10 × 50 = 500, so two receipts reveal **informal
waivers** nobody recorded. Finding: *compute the late fee automatically, or add a recorded "waiver
approved by principal" step.* Documents show what **really** happens; interviews show what people
**say** happens.

**8. Build the findings table** (`L06/requirements_findings.docx`):

| Method | Source | Finding | Requirement | Type |
|--------|--------|---------|-------------|------|
| Interview | Accountant Q6–Q7 | Late fee 50/day, max 1,000 | Calculate the late fee automatically, capped at NPR 1,000 | Functional |
| Interview | Accountant Q8 | eSewa payments retyped into Excel at day-end | Record online payments automatically from the gateway | Functional |
| Questionnaire | Q6 (41% yes) | Students don't know their dues | Show live dues on the student portal | Functional |
| Questionnaire | Q3 (63% online) | Most pay on phones | Fee pages load within 3 seconds on 4G phones | Non-functional |
| Documents | 3 receipts | Late fee applied inconsistently | Record every waiver with the principal's approval | Functional |
| Documents | Fee notice | Dues block exam forms | Reject an exam form when dues > 0 | Functional |

### What you should see
A guide with opening, 4 open + 4 closed questions and a close; a live 10-question form with charts from
your pilot; a findings table where every requirement names its method and source.

### If it goes wrong
- **No question-type menu:** click inside the card first; the drop-down is at its top right.
- **Respondents see "You need permission":** in **Settings**, switch off any sign-in / "restrict to
  organisation" option *(menu names may differ slightly by version — look under "Responses")*.
- **No responses:** you shared the editing URL from the browser bar; use the **Send** link.

### Now do it for your organisation
Write a guide (4 open + 4 closed) and **interview your contact person** (send notes back within 48 h);
build a Google Form for the people your system serves and get **≥ 15 responses**; analyse **2–3 real
documents**; produce a findings table of 8–12 requirements marked functional / non-functional.

### What you learned
**Interviews** give depth, **questionnaires** reach, **documents** the truth of daily practice. Every
requirement must be **traceable** to a source and specific enough to test.

---

## Lab 7 (Lab Day 3) — draw.io I — DFD symbols & context diagram

**Goal:** Learn draw.io, build a reusable **Gane & Sarson** symbol kit, and draw the SIS **context
diagram**. **Lecture link:** Unit 5, S19.

> **Vocabulary (Gane & Sarson):** **Process** — rounded rectangle with an ID band ("1.0") and a verb
> phrase. **Data store** — open-ended rectangle with an ID ("D2 Invoices & Payments"). **External
> entity** — a square: a person or system outside ("STUDENT"). **Data flow** — arrow labelled with a
> **noun**. **Context diagram** — the whole system as **one** process numbered 0, entities around it,
> **no data stores**.

### Before you start
- draw.io desktop (or `app.diagrams.net`).

### Steps

**1.** draw.io → **Create New Diagram → Blank Diagram** → name `SIS_DFD.drawio` → folder `L07` → **Create**.

**2. Learn the screen.** Left: shape libraries with a **search box**. Middle: the canvas. Right: the
**Format panel** for whatever is selected (if hidden: **View → Format** or **Ctrl/Cmd + Shift + P**).
Click a shape to add it; **double-click** to type in it. To connect, hover a shape until blue arrows
appear and **drag from a blue arrow onto the other shape** — the arrow stays glued.

**3. Build the symbol kit** on page 1 (rename it `Symbols` by double-clicking the tab):
- **Process:** General → **Rounded Rectangle**; type `1.0`, Enter, `Record Payment`; draw a short
  **Line** under "1.0" as the ID band; select both → right-click → **Group**.
- **Data store:** search `partial rectangle` → click it → in the Format panel untick the **Right**
  side → type `D2   Fee Invoices`. *(menu names may differ slightly by version — if there's no partial
  rectangle, group two horizontal lines with a small ID box on the left.)*
- **External entity:** General → **Rectangle**, dragged square; type `STUDENT`; optional light fill.
- **Data flow:** a connector; **double-click the arrow** to type `fee receipt`.

**4. Save the kit.** Drag each symbol into the **Scratchpad** at the top of the left panel (or select it
and click the Scratchpad's **+**). They are now one click away in every diagram.

**5. Draw the context diagram.** Add a page (**+** beside the page tab), name it `Context`:
- Centre: process `0` / `Student Information System (SIS)`, drawn large.
- Around it, 6 entities: `STUDENT`, `TEACHER`, `EXAM SECTION`, `PRINCIPAL`, `GUARDIAN`,
  `PAYMENT GATEWAY (eSewa/Khalti)`.
- These **11 flows**:

| From → To | Flow | From → To | Flow |
|-----------|------|-----------|------|
| STUDENT → SIS | admission details | TEACHER → SIS | internal & final marks |
| STUDENT → SIS | cash fee payment | SIS → EXAM SECTION | approved exam-form list |
| STUDENT → SIS | exam form application | SIS → PRINCIPAL | management reports |
| SIS → STUDENT | fee receipt | SIS → GUARDIAN | dues & result SMS |
| SIS → STUDENT | exam-form status | PAYMENT GATEWAY → SIS | online payment confirmation |
| SIS → STUDENT | result / marksheet | | |

> Six arrows between STUDENT and SIS get crowded: you may draw one arrow each way with the three labels
> on separate lines (Enter between them), as the lecture diagram does.

**6. Tidy and check.** **Ctrl + A** → **Arrange** tab → **Align**; set **Waypoints → Orthogonal** for bent
arrows. Check: exactly one process, numbered 0; **no data stores**; every arrow has a noun label; no
entity-to-entity arrows; every entity has a flow.

**7. Export.** **File → Export as → PNG** (Zoom 100%, Border 10, *Selection only* off) →
`L07/sis_context.png`; **Ctrl + S** to save the `.drawio`.

### What you should see
One SIS process in the middle, six labelled entities, eleven labelled flows, no data stores — the
context diagram of your Unit 5 slides.

### If it goes wrong
- **Arrows don't follow the shapes:** the arrow end was dropped on empty canvas; drag it onto the shape
  until its outline turns blue.
- **Exported PNG blank or tiny:** select the right page tab, untick *Selection only*, zoom ≥ 100%.
- **Desktop app won't install:** use `app.diagrams.net` and choose **Device** when asked where to save.

### Now do it for your organisation
Draw your **context diagram**: one process `0 <Your System>`, 4–7 external entities (customers or
members, staff roles, external systems such as a bank or SMS gateway, management) and **≥ 8 named
flows** found in your Lab 6 requirements. Export `L07/own_context.png`.

### What you learned
The **context diagram** fixes the system's **boundary** — what is inside, who is outside, what data
crosses. It hides the inside on purpose; Lab 8 opens it up. The **Scratchpad** keeps your symbols
reusable.

---

## Lab 8 (Lab Day 3) — draw.io II — level-0 / level-1 DFDs & balancing

**Goal:** Open the **fee & exam-form subsystem** into a **level-0 DFD**, decompose process **4.0** into a
**level-1 DFD**, and prove the diagrams are **balanced**. **Lecture link:** Unit 5, S20.

> **Vocabulary:** **Level-0** = the main processes (1.0, 2.0 …), data stores and entities. **Level-1** =
> one process opened into sub-processes (4.1, 4.2 …). **Balancing** = a child diagram has **exactly the
> same inputs and outputs** as its parent.

### Before you start
- Copy `L07/SIS_DFD.drawio` (with the Scratchpad kit) into `L08` and open it.

### Steps

**1. Subsystem context** (page `Fee-Exam context`): process `0 Fee & Exam-Form Subsystem` with **7
boundary flows** — in: *exam form application* and *cash payment* (STUDENT), *online payment
confirmation* (PAYMENT GATEWAY); out: *exam-form status* and *fee receipt* (STUDENT), *approved exam-form
list* (EXAM SECTION), *dues reminder SMS* (GUARDIAN). All 7 must reappear on level-0.

**2. Level-0 DFD** (page `Level-0`). Processes `1.0 Generate Fee Invoices`, `2.0 Record Payment`,
`3.0 Send Dues Reminders`, `4.0 Process Exam Form`; stores `D1 Students`, `D2 Invoices & Payments`,
`D3 Exam Forms`; the 4 entities; **15 flows**:

| # | From → To | Flow | # | From → To | Flow |
|---|-----------|------|---|-----------|------|
| 1 | STUDENT → 4.0 | exam form application | 9 | 4.0 → D3 | accepted exam form |
| 2 | 4.0 → STUDENT | exam-form status | 10 | 4.0 → EXAM SECTION | approved exam-form list |
| 3 | STUDENT → 2.0 | cash payment | 11 | D1 → 1.0 | programme & scholarship |
| 4 | 2.0 → STUDENT | fee receipt | 12 | 1.0 → D2 | new invoices |
| 5 | PAYMENT GATEWAY → 2.0 | online payment confirmation | 13 | D1 → 3.0 | guardian phone |
| 6 | D2 → 2.0 | invoice details | 14 | D2 → 3.0 | outstanding dues |
| 7 | 2.0 → D2 | payment record | 15 | 3.0 → GUARDIAN | dues reminder SMS |
| 8 | D2 → 4.0 | dues balance | | | |

> **Layout tip:** 4.0 top-left, 2.0 bottom-left, 1.0 top-right, 3.0 bottom-right, stores in the middle
> column — most arrows stay short and uncrossed.

**3. Balance level-0 against the context.** Tick the 7 boundary flows on your level-0 — same names, same
entities. Flows 6–9 and 11–14 touch only stores; they are internal, so they never appear on the context.

**4. Level-1 of 4.0** (page `Level-1 of 4.0`). Sub-processes `4.1 Check Dues`, `4.2 Compute Exam Fee`,
`4.3 Record Exam Form`, `4.4 Notify Outcome`; entities STUDENT, EXAM SECTION; stores D2, D3:

| From → To | Flow | From → To | Flow |
|-----------|------|-----------|------|
| STUDENT → 4.1 | exam form application | 4.3 → D3 | accepted exam form |
| D2 → 4.1 | dues balance | 4.3 → 4.4 | acceptance |
| 4.1 → 4.2 | cleared application | 4.4 → STUDENT | exam-form status |
| 4.1 → 4.4 | rejection (dues not zero) | 4.4 → EXAM SECTION | approved exam-form list |
| 4.2 → 4.3 | form + exam fee | | |

**5. Balance level-1 against 4.0.** Process 4.0 on level-0 has 2 inputs (*exam form application*, *dues
balance*) and 3 outputs (*exam-form status*, *approved exam-form list*, *accepted exam form*). Check
each appears on level-1 with the same name — then it is **balanced**. Flows between 4.1–4.4 are new
internal flows, which is allowed. Write this as a 3-column table (flow · on level-0 · on level-1).

**6. Make an unbalanced copy.** Right-click the page tab → **Duplicate** → rename `Level-1 UNBALANCED`.
Add an input `college ID-card copy` from STUDENT to 4.2 and delete `approved exam-form list`. Write two
lines: a new input 4.0 never had; an output of 4.0 that vanished.

**7. Check for classic DFD errors:** **black hole** (inputs, no output) · **miracle** (outputs, no input) ·
**grey hole** (inputs can't produce the output — a name alone can't give an SMS with the dues amount) ·
flows directly entity → entity, store → store or entity ↔ store (always route through a process) ·
unlabelled flows.

**8. Export** each page: `L08/fee_exam_context.png`, `level0.png`, `level1_4.0.png`,
`level1_unbalanced.png`.

### What you should see
Level-0: 4 processes, 3 stores, 4 entities, 15 flows, the 7 boundary flows matching the context.
Level-1: 4.1–4.4 with the same 5 inputs/outputs as 4.0. An unbalanced copy with its two faults
explained.

### If it goes wrong
- **Tangle of crossing lines:** stores in the middle, entities at the edges, **Orthogonal** waypoints; you
  may draw an entity twice (mark the copy with a small diagonal line in its corner).
- **Balancing fails on a flow that "is there":** names must match exactly — "dues balance" ≠ "dues
  amount".

### Now do it for your organisation
For your most important subsystem draw a **level-0** (3–6 processes, 2–4 stores) balanced with your
context diagram, and a **level-1** of its most complex process (3–5 sub-processes), each with a
balancing table and a note of which DFD errors you checked.

### What you learned
DFDs go **top-down** — context → level-0 → level-1 — adding detail *inside* a process while keeping the
**same boundary flows** (balancing). Data stores appear from level-0 down, and every flow passes
through a process.

---

## Lab 9 (Lab Day 4) — Decision tables in a spreadsheet

**Goal:** Turn process **4.2**'s exam-form rules into a complete **16-rule decision table**, reduce it to
**5 rules**, and build a working **extended-entry** late-fee table. **Lecture link:** Unit 5, S21.

> **Vocabulary:** **Condition stubs** — the questions. **Action stubs** — what the system does. **Rule** —
> one column: a combination of condition values and its actions. **Limited entry** — Y/N only; 4
> conditions → 2⁴ = **16 rules**. **"–"** — the condition doesn't matter (used when reducing).

### Before you start
- A new spreadsheet; the rules: an exam form is accepted only if dues are zero; late submission adds a
  late fee (NPR 50/day, max 1,000); back-paper students pay a back-paper fee; scholarships reduce the
  invoice *before* the dues check.

### Steps — Part A: the full 16-rule table

**1.** Sheet `Full`. A1 `Conditions / Actions`; B1:Q1 the numbers `1`–`16`. A2 `C1 Dues zero?` ·
A3 `C2 Submitted late?` · A4 `C3 Back-paper student?` · A5 `C4 Scholarship holder?` · A6 `A1 Accept
exam form` · A7 `A2 Reject + send dues SMS` · A8 `A3 Add late fee` · A9 `A4 Add back-paper fee`.
Widen column A.

**2. Condition entries.** Fill pattern (every combination exactly once): **C1** 8 Y then 8 N · **C2** 4 Y,
4 N, repeated · **C3** 2 Y, 2 N, repeated · **C4** Y, N alternating.

> *Formula shortcut:* in B2 type `=IF(MOD(INT((B$1-1)/2^(5-ROW())),2)=0,"Y","N")` and copy it to
> B2:Q5 — row 2 changes every 8 rules, row 3 every 4, row 4 every 2, row 5 every 1.

**3. Action entries (X).** Rules 1–8 (dues zero): X in A1; also X in A3 if C2 = Y and X in A4 if C3 = Y.
Rules 9–16: X in A2 only.

> *Formula shortcut:* B6 `=IF(B2="Y","X","")` · B7 `=IF(B2="N","X","")` · B8
> `=IF(AND(B2="Y",B3="Y"),"X","")` · B9 `=IF(AND(B2="Y",B4="Y"),"X","")` — copy across to column Q.

**4. Check:**

| Rule | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9–16 |
|------|---|---|---|---|---|---|---|---|------|
| C1 Dues zero? | Y | Y | Y | Y | Y | Y | Y | Y | N |
| C2 Late? | Y | Y | Y | Y | N | N | N | N | all combos |
| C3 Back-paper? | Y | Y | N | N | Y | Y | N | N | all combos |
| C4 Scholarship? | Y | N | Y | N | Y | N | Y | N | all combos |
| A1 Accept | X | X | X | X | X | X | X | X | |
| A2 Reject + SMS | | | | | | | | | X |
| A3 Late fee | X | X | X | X | | | | | |
| A4 Back-paper fee | X | X | | | X | X | | | |

Optional: colour X cells — Calc **Format → Conditional → Condition** / Excel **Home → Conditional
Formatting → Highlight Cells Rules → Equal To** `X` *(menu names may differ slightly by version)*.

### Steps — Part B: reduce to 5 rules

**5. Find what doesn't matter.** **C4** never changes an action (the scholarship already lowered the
invoice) → rules 1+2, 3+4, 5+6, 7+8 merge with C4 = "–". When **C1 = N**, the action is always "reject"
→ rules 9–16 merge into one with C2–C4 = "–".

**6. Sheet `Reduced`:**

| | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| C1 Dues zero? | Y | Y | Y | Y | N |
| C2 Late? | Y | Y | N | N | – |
| C3 Back-paper? | Y | N | Y | N | – |
| C4 Scholarship? | – | – | – | – | – |
| A1 Accept | X | X | X | X | |
| A2 Reject + SMS | | | | | X |
| A3 Late fee | X | X | | | |
| A4 Back-paper fee | X | | X | | |
| Replaces old rules | 1+2 | 3+4 | 5+6 | 7+8 | 9–16 |

**7. Completeness check:** each reduced rule covers 2^(number of "–") old rules: 2 + 2 + 2 + 2 + 8 = **16** ✔.

### Steps — Part C: extended-entry late-fee table

**8.** Cap ÷ rate = 1,000 ÷ 50 = **20 days**, so "days late" takes three values. Sheet `LateFee`:
Rule 1 **0 days → NPR 0** · Rule 2 **1–19 days → 50 × days** · Rule 3 **≥ 20 days → NPR 1,000**.

**9. Make it calculate.** A13 `Days late`, B13 `Late fee`; A14:A18 `0`, `7`, `19`, `20`, `35`; B14
`=IF(A14=0,0,IF(A14<20,50*A14,1000))` copied down (shorter: `=MIN(50*A14,1000)`). Expect **0 · 350 ·
950 · 1,000 · 1,000**. Save `L09/SIS_decision_tables.ods`; screenshot all three sheets.

### What you should see
A 16-column table with the right Y/N pattern and X's; a 5-rule table covering all 16 cases; a late-fee
formula giving 0, 350, 950, 1,000, 1,000.

### If it goes wrong
- **Two rules have identical Y/N columns:** recount C3 (pairs) and C4 (alternating).
- **19 days gives 1,000:** you wrote `A14<19`; the boundary is `A14<20`.
- **`#NAME?`/`Err:508`:** missing bracket, or use `;` instead of `,`.

### Now do it for your organisation
Pick a rule from your Lab 6 findings with 3–4 conditions (e.g. loan approval: member > 6 months?
guarantor? previous default? amount over limit?). Build the full table, reduce it (show which old rules
each new rule replaces), and — if a numeric value is involved — an extended-entry table with a working
formula and boundary tests.

### What you learned
A decision table forces an answer for **every** combination, exposing gaps in written rules.
**Reduction** removes conditions that don't matter (16 → 5); **extended entry** handles ranges, and its
boundaries (19 vs 20 days) are exactly what testers check.

---

## Lab 10 (Lab Day 4) — draw.io III — E-R diagram (crow's foot)

**Goal:** Draw the SIS **E-R diagram** in crow's-foot notation — 11 entities with attributes and
identifiers, 11 relationships (14 lines) with cardinality at both ends. **Lecture link:** Unit 5b,
S22–S27.

> **Vocabulary:** **Entity** — a thing we keep data about; its **identifier** (PK) makes each one unique.
> **Crow's-foot line end** — inner symbol = **minimum** (○ zero, | one), outer = **maximum** (| one,
> ⋔ many). **Associative entity** — resolves a many-to-many and holds its data (ENROLMENT: semester,
> year). A conceptual E-R diagram has **no foreign keys** in the boxes — the lines are the links.

### Before you start
- New draw.io file `L10/SIS_ERD.drawio`.

### Steps

**1. Turn on E-R shapes.** Bottom of the left panel → **+ More Shapes** → tick **Entity Relation** →
**Apply** *(menu names may differ slightly by version)*. You get **Table** shapes and crow's-foot
connectors.

**2. Add the 11 entities.** Drag a **Table** (or General → **List**); double-click to type the name in
CAPITALS and each attribute; mark the identifier `PK` (or underline it).

| Entity | Attributes | Entity | Attributes |
|--------|-----------|--------|-----------|
| PROGRAMME | **programme_code** PK, name, years | ENROLMENT *(associative)* | semester, year |
| TEACHER | **teacher_id** PK, name, department | EXAM_TYPE | **exam_type** PK, name, weight |
| STUDENT | **student_id** PK, name, dob, phone, address | MARKS *(associative, ternary)* | marks |
| GUARDIAN | **guardian_id** PK, name, phone, relation | FEE_INVOICE | **invoice_no** PK, semester, amount, due_date |
| COURSE | **course_code** PK, title, credit, semester | PAYMENT | **payment_id** PK, amount, method, paid_on |
| | | EXAM_FORM | **form_id** PK, semester, status |

> No `programme_code` inside STUDENT, no `student_id` inside FEE_INVOICE — FKs come in Lab 11.
> **Prerequisite** is not a box: "IT 220 is prerequisite for IT 242" relates COURSE to **itself** (a unary
> many-to-many) — draw a **loop** on COURSE and write `min_grade` beside it. In Lab 11 it becomes the
> 12th table, PREREQUISITE.

**3. Crow's-foot ends.** Select a connector → Format panel → **Line start** / **Line end** drop-downs
contain the E-R markers (*one*, *mandatory one*, *many*, *one or many*, *zero or one*, *zero or many*)
*(names may look like "ERmandOne", "ERzeroToMany" depending on version)*. **Reading rule:** the symbol
next to entity B says how many B's one A has.

**4. Draw the 14 lines** and write each verb on its line:

| Relationship | Line | End at first | End at second |
|--------------|------|--------------|---------------|
| TEACHER *coordinates* PROGRAMME (1:1) | TEACHER — PROGRAMME | exactly one | zero or one |
| TEACHER *teaches* COURSE | TEACHER — COURSE | exactly one | zero or many |
| PROGRAMME *offers* COURSE | PROGRAMME — COURSE | exactly one | one or many |
| PROGRAMME *enrols* STUDENT | PROGRAMME — STUDENT | exactly one | zero or many |
| STUDENT *has* GUARDIAN | STUDENT — GUARDIAN | exactly one | one or many |
| STUDENT–COURSE (M:N) via ENROLMENT | STUDENT — ENROLMENT and COURSE — ENROLMENT (2 lines) | exactly one | zero or many |
| COURSE *is prerequisite for* COURSE | loop on COURSE | zero or many | zero or many |
| STUDENT *is billed* FEE_INVOICE | STUDENT — FEE_INVOICE | exactly one | zero or many |
| FEE_INVOICE *is settled by* PAYMENT | FEE_INVOICE — PAYMENT | exactly one | zero or many |
| STUDENT *submits* EXAM_FORM | STUDENT — EXAM_FORM | exactly one | zero or many |
| MARKS (ternary) | STUDENT, COURSE, EXAM_TYPE — MARKS (3 lines) | exactly one | zero or many |

**5. Layout.** Academic entities (PROGRAMME, TEACHER, COURSE, ENROLMENT, GUARDIAN) top/left; finance and
exams (FEE_INVOICE, PAYMENT, EXAM_FORM, EXAM_TYPE, MARKS) bottom/right; STUDENT in the middle.

**6. Review checklist:** ☐ 11 entities, 14 lines · ☐ every line has min **and** max at **both** ends and a
verb · ☐ no FKs in boxes · ☐ semester/year in ENROLMENT, not STUDENT · ☐ MARKS joined to all three
parents · ☐ the fee *receipt* is not an entity (it's a report of PAYMENT).

**7. Export** `L10/sis_erd.png` and save.

### What you should see
11 boxes and 14 labelled lines matching the Unit 5b capstone: STUDENT central, ENROLMENT between
STUDENT and COURSE, a loop on COURSE, MARKS joined to three entities, FEE_INVOICE → PAYMENT.

### If it goes wrong
- **Plain arrow heads:** set **Line start/Line end** to E-R markers.
- **Symbol at the wrong end:** choose it under the other drop-down (Line start ↔ Line end).
- **No Entity Relation library:** plain rectangles plus E-R line-end markers are fully acceptable.

### Now do it for your organisation
Draw your E-R diagram: **6–12 entities** with identifiers and attributes, min/max at both ends of every
relationship, **at least one M:N resolved by an associative entity**. Add a two-column table "Lab 8
data store ↔ entity" to prove the models agree.

### What you learned
The E-R diagram is the **conceptual data model**: entities, identifiers, and relationships with
cardinality at both ends. Many-to-many relationships become **associative entities**; foreign keys
appear only when you turn the model into tables.

---
---

# PART 3 — Design (Labs 11–13)
*Lecture link: Unit 6 (S28–S35).*

---

## Lab 11 (Lab Day 5) — Normalization → relations → build tables in MySQL (XAMPP or MAMP / phpMyAdmin)

**Goal:** Normalize an SIS document to 3NF, convert the Lab 10 E-R diagram into the **12 SIS relations**
with PKs and FKs, **build them** in MySQL through phpMyAdmin, and prove the keys protect the data.
**Lecture link:** Unit 6, S28–S31.

> **Vocabulary:** **PK** — unique, never-empty identifier of a row. **FK** — a column whose value must
> exist as a PK in another table. **Functional dependency** A → B — knowing A gives exactly one B. **1NF**
> no repeating groups · **2NF** no attribute depends on only *part* of a composite key · **3NF** no
> attribute depends on another non-key attribute (no transitive dependency).

### Before you start
- XAMPP (Windows) or MAMP (Mac) from Lab 1 — the same phpMyAdmin as in IT 220 — and your Lab 10 E-R diagram.

### Steps — Part A: normalize the marksheet (paper or document)

**1.** The exam section's marksheet shows student_id, name, programme_code, programme_name, and for
**each course** course_code, title, credit, marks; plus total credits and percentage. Normalize it, then
check:

| Step | Result |
|------|--------|
| Unnormalized | MARKSHEET(student_id, name, programme_code, programme_name, {course_code, title, credit, marks}) — totals dropped: they are **calculated** |
| 1NF | MARKS_1NF(**student_id, course_code**, name, programme_code, programme_name, title, credit, marks) |
| FDs | student_id → name, programme_code · programme_code → programme_name · course_code → title, credit · (student_id, course_code) → marks |
| 2NF | STUDENT_2NF(**student_id**, name, programme_code, programme_name) · COURSE(**course_code**, title, credit) · MARKS(**student_id, course_code**, marks) |
| 3NF | STUDENT(**student_id**, name, programme_code→PROGRAMME) · PROGRAMME(**programme_code**, programme_name) · COURSE · MARKS |

(In the full SIS, MARKS also has exam_type in its key, as on the E-R diagram.)

### Steps — Part B: the 12 relations

**2. Map the E-R diagram:** entity → table, identifier → PK; 1:M → copy the "one" side's PK into the
"many" side as an FK; associative or M:N → a table whose PK includes the FKs; optional 1:1 → FK that
allows NULL and is UNIQUE.

| # | Relation | PK | FKs |
|---|----------|----|-----|
| 1 | TEACHER(teacher_id, name, department) | teacher_id | — |
| 2 | PROGRAMME(programme_code, name, years, coordinator_id) | programme_code | coordinator_id → TEACHER (NULL allowed, UNIQUE) |
| 3 | STUDENT(student_id, name, dob, phone, address, programme_code) | student_id | → PROGRAMME |
| 4 | GUARDIAN(guardian_id, name, phone, relation, student_id) | guardian_id | → STUDENT |
| 5 | COURSE(course_code, title, credit, semester, programme_code, teacher_id) | course_code | → PROGRAMME, → TEACHER |
| 6 | PREREQUISITE(course_code, prereq_code, min_grade) — from the loop on COURSE | course_code + prereq_code | both → COURSE |
| 7 | ENROLMENT(student_id, course_code, year, semester) | student_id + course_code + year | → STUDENT, → COURSE |
| 8 | EXAM_TYPE(exam_type, name, weight) | exam_type | — |
| 9 | MARKS(student_id, course_code, exam_type, marks) | all three ids | → STUDENT, COURSE, EXAM_TYPE |
| 10 | FEE_INVOICE(invoice_no, student_id, semester, amount, due_date) | invoice_no | → STUDENT |
| 11 | PAYMENT(payment_id, invoice_no, amount, method, paid_on) | payment_id | → FEE_INVOICE |
| 12 | EXAM_FORM(form_id, student_id, semester, status) | form_id | → STUDENT |

This is also the **build order**: a table can only point at a table that already exists, so parents
come before children.

### Steps — Part C: build it in phpMyAdmin

**3.** Start the database server — **Windows:** XAMPP Control Panel → **Start** Apache and MySQL → open
**`http://localhost/phpmyadmin`**. **Mac:** open MAMP → **Start** → **WebStart → Tools → phpMyAdmin**.

**4. Run the CREATE script.** Click the **SQL** tab at the top, paste the whole block, click **Go**:

```sql
-- Model College SIS: 12 relations in 3NF (IT 242 Lab 11)
DROP DATABASE IF EXISTS model_college_sis;
CREATE DATABASE model_college_sis CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE model_college_sis;

CREATE TABLE teacher (                              -- 1 (no FKs: created first)
  teacher_id   VARCHAR(10) NOT NULL,
  name         VARCHAR(60) NOT NULL,
  department   VARCHAR(40),
  PRIMARY KEY (teacher_id)
) ENGINE=InnoDB;

CREATE TABLE programme (                            -- 2 (optional 1:1 -> NULL + UNIQUE)
  programme_code  VARCHAR(5)  NOT NULL,
  name            VARCHAR(80) NOT NULL,
  years           TINYINT     NOT NULL,
  coordinator_id  VARCHAR(10) NULL,
  PRIMARY KEY (programme_code),
  UNIQUE KEY uq_programme_coordinator (coordinator_id),
  CONSTRAINT fk_programme_teacher FOREIGN KEY (coordinator_id) REFERENCES teacher (teacher_id)
) ENGINE=InnoDB;

CREATE TABLE student (                              -- 3
  student_id      VARCHAR(10)  NOT NULL,
  name            VARCHAR(60)  NOT NULL,
  dob             DATE,
  phone           VARCHAR(15),
  address         VARCHAR(100),
  programme_code  VARCHAR(5)   NOT NULL,
  PRIMARY KEY (student_id),
  CONSTRAINT fk_student_programme FOREIGN KEY (programme_code) REFERENCES programme (programme_code)
) ENGINE=InnoDB;

CREATE TABLE guardian (                             -- 4 (a student has 1..* guardians)
  guardian_id  INT          NOT NULL AUTO_INCREMENT,
  name         VARCHAR(60)  NOT NULL,
  phone        VARCHAR(15)  NOT NULL,
  relation     VARCHAR(20),
  student_id   VARCHAR(10)  NOT NULL,
  PRIMARY KEY (guardian_id),
  CONSTRAINT fk_guardian_student FOREIGN KEY (student_id) REFERENCES student (student_id)
) ENGINE=InnoDB;

CREATE TABLE course (                               -- 5
  course_code     VARCHAR(10) NOT NULL,
  title           VARCHAR(80) NOT NULL,
  credit          TINYINT     NOT NULL,
  semester        TINYINT     NOT NULL,
  programme_code  VARCHAR(5)  NOT NULL,
  teacher_id      VARCHAR(10) NOT NULL,
  PRIMARY KEY (course_code),
  CONSTRAINT fk_course_programme FOREIGN KEY (programme_code) REFERENCES programme (programme_code),
  CONSTRAINT fk_course_teacher   FOREIGN KEY (teacher_id) REFERENCES teacher (teacher_id)
) ENGINE=InnoDB;

CREATE TABLE prerequisite (                         -- 6 (unary M:N: both FKs -> course)
  course_code  VARCHAR(10) NOT NULL,
  prereq_code  VARCHAR(10) NOT NULL,
  min_grade    CHAR(2),
  PRIMARY KEY (course_code, prereq_code),
  CONSTRAINT fk_prereq_course   FOREIGN KEY (course_code) REFERENCES course (course_code),
  CONSTRAINT fk_prereq_required FOREIGN KEY (prereq_code) REFERENCES course (course_code)
) ENGINE=InnoDB;

CREATE TABLE enrolment (                            -- 7 (year = BS year, e.g. 2083)
  student_id   VARCHAR(10) NOT NULL,
  course_code  VARCHAR(10) NOT NULL,
  year         SMALLINT    NOT NULL,
  semester     TINYINT     NOT NULL,
  PRIMARY KEY (student_id, course_code, year),
  CONSTRAINT fk_enrol_student FOREIGN KEY (student_id)  REFERENCES student (student_id),
  CONSTRAINT fk_enrol_course  FOREIGN KEY (course_code) REFERENCES course (course_code)
) ENGINE=InnoDB;

CREATE TABLE exam_type (                            -- 8
  exam_type  VARCHAR(10)  NOT NULL,
  name       VARCHAR(30)  NOT NULL,
  weight     DECIMAL(4,2) NOT NULL,
  PRIMARY KEY (exam_type)
) ENGINE=InnoDB;

CREATE TABLE marks (                                -- 9 (ternary)
  student_id   VARCHAR(10)  NOT NULL,
  course_code  VARCHAR(10)  NOT NULL,
  exam_type    VARCHAR(10)  NOT NULL,
  marks        DECIMAL(5,2) NOT NULL CHECK (marks BETWEEN 0 AND 100),
  PRIMARY KEY (student_id, course_code, exam_type),
  CONSTRAINT fk_marks_student  FOREIGN KEY (student_id)  REFERENCES student (student_id),
  CONSTRAINT fk_marks_course   FOREIGN KEY (course_code) REFERENCES course (course_code),
  CONSTRAINT fk_marks_examtype FOREIGN KEY (exam_type)   REFERENCES exam_type (exam_type)
) ENGINE=InnoDB;

CREATE TABLE fee_invoice (                          -- 10
  invoice_no  VARCHAR(12)   NOT NULL,
  student_id  VARCHAR(10)   NOT NULL,
  semester    TINYINT       NOT NULL,
  amount      DECIMAL(10,2) NOT NULL CHECK (amount >= 0),
  due_date    DATE          NOT NULL,
  PRIMARY KEY (invoice_no),
  CONSTRAINT fk_invoice_student FOREIGN KEY (student_id) REFERENCES student (student_id)
) ENGINE=InnoDB;

CREATE TABLE payment (                              -- 11
  payment_id  INT           NOT NULL AUTO_INCREMENT,
  invoice_no  VARCHAR(12)   NOT NULL,
  amount      DECIMAL(10,2) NOT NULL CHECK (amount > 0),
  method      ENUM('cash','eSewa','Khalti','bank') NOT NULL,
  paid_on     DATE          NOT NULL,
  PRIMARY KEY (payment_id),
  CONSTRAINT fk_payment_invoice FOREIGN KEY (invoice_no) REFERENCES fee_invoice (invoice_no)
) ENGINE=InnoDB;

CREATE TABLE exam_form (                            -- 12 (status = Lab 15 states)
  form_id     INT         NOT NULL AUTO_INCREMENT,
  student_id  VARCHAR(10) NOT NULL,
  semester    TINYINT     NOT NULL,
  status      ENUM('draft','submitted','accepted','rejected') NOT NULL DEFAULT 'draft',
  PRIMARY KEY (form_id),
  CONSTRAINT fk_examform_student FOREIGN KEY (student_id) REFERENCES student (student_id)
) ENGINE=InnoDB;
```

Green messages appear and **model_college_sis** shows **12 tables** on the left. Table names are lower
case (`student` = relation STUDENT). Dates are stored in AD (`YYYY-MM-DD`); the SIS converts to BS when
printing receipts.

**5. Add sample data** — click **model_college_sis** → **SQL** → paste → **Go** (parents first):

```sql
INSERT INTO teacher VALUES ('T01','Hari Sharma','IT'), ('T02','Gita Poudel','Management'),
  ('T03','Ramesh Adhikari','Accounting');
INSERT INTO programme VALUES ('BIM','Bachelor of Information Management',4,'T01'),
  ('BBA','Bachelor of Business Administration',4,'T02'), ('BBS','Bachelor of Business Studies',4,'T03');
INSERT INTO student VALUES
  ('MC1001','Sita Gurung','2004-02-11','9846012345','Lakeside, Pokhara','BIM'),
  ('MC1142','Ram Gurung','2004-07-27','9856023456','Bagar, Pokhara','BIM'),
  ('MC1203','Anita Thapa','2003-11-02','9806634567','Syangja','BBA');
INSERT INTO guardian VALUES (1,'Krishna Gurung','9846099999','father','MC1001'),
  (2,'Maya Gurung','9856088888','mother','MC1001'), (3,'Bal Bahadur Gurung','9846077777','father','MC1142'),
  (4,'Sarita Thapa','9806655555','mother','MC1203');
INSERT INTO course VALUES ('IT220','Database Management System',3,4,'BIM','T01'),
  ('IT242','Software Design and Development',3,5,'BIM','T01'),
  ('MGT211','Business Communication',3,2,'BBA','T02');
INSERT INTO prerequisite VALUES ('IT242','IT220','C');
INSERT INTO enrolment VALUES ('MC1001','IT242',2083,5), ('MC1142','IT242',2083,5), ('MC1203','MGT211',2083,2);
INSERT INTO exam_type VALUES ('INT','Internal',0.40), ('FIN','Final',0.60);
INSERT INTO marks VALUES ('MC1001','IT242','INT',34), ('MC1142','IT242','INT',29);
INSERT INTO fee_invoice VALUES ('INV-622','MC1001',5,30000,'2026-11-13'),
  ('INV-5521','MC1142',5,45000,'2026-08-31'), ('INV-640','MC1203',2,28000,'2026-11-13');
INSERT INTO payment VALUES (901,'INV-5521',45000,'eSewa','2026-08-28'), (902,'INV-640',20000,'cash','2026-11-10');
INSERT INTO exam_form VALUES (1,'MC1001',5,'draft'), (2,'MC1142',5,'submitted');
```

**6. Ask the key business question — who has dues?**

```sql
SELECT s.student_id, s.name,
       COALESCE((SELECT SUM(f.amount) FROM fee_invoice f WHERE f.student_id = s.student_id), 0)
     - COALESCE((SELECT SUM(p.amount) FROM payment p
                 JOIN fee_invoice f ON f.invoice_no = p.invoice_no
                 WHERE f.student_id = s.student_id), 0) AS dues
FROM student s
ORDER BY s.student_id;
```

Expect **MC1001 Sita 30000.00** (her exam form must not be accepted) · **MC1142 Ram 0.00** · **MC1203
Anita 8000.00**. Dues are **calculated, not stored** — the lecture's design decision.

**7. Prove the keys work.** Run each statement **on its own** and read the red error:

| Statement | Expected error (wording varies) | Protects |
|-----------|--------------------------------|----------|
| `INSERT INTO payment VALUES (903,'INV-999',500,'cash','2026-11-20');` | `#1452 … a foreign key constraint fails` | no payment without an invoice |
| `INSERT INTO marks VALUES ('MC1001','IT242','FIN',120);` | `CONSTRAINT … failed` (CHECK) | marks stay 0–100 |
| `UPDATE programme SET coordinator_id='T01' WHERE programme_code='BBA';` | `#1062 Duplicate entry 'T01' for key 'uq_programme_coordinator'` | a teacher coordinates ≤ 1 programme |
| `INSERT INTO enrolment VALUES ('MC1001','IT242',2083,5);` | `#1062 Duplicate entry … for key 'PRIMARY'` | no duplicate enrolment |

Screenshot the errors → `L11/key_tests.png`.

**8. Designer view.** Click **model_college_sis** → **More ▾ → Designer** *(menu names may differ slightly
by version — on wide screens Designer is its own tab)*. The 12 tables appear with a line per FK (15
lines; the COURSE loop becomes two lines from `prerequisite`). Drag STUDENT to the middle, as on your
E-R diagram; screenshot → `L11/designer_view.png`.

**9. Export the script.** **model_college_sis → Export → Quick → SQL → Export (Go)**; save the `.sql`
into `L11` for your report appendix.

### What you should see
12 tables, each with a PK; 15 FK lines in Designer; dues 30000 / 0 / 8000; four red errors in step 7 —
the database *refusing bad data*, which is exactly what you designed it to do.

### If it goes wrong
- **`#1005 … errno: 150 "Foreign key constraint is incorrectly formed"`:** FK and PK types differ, or the
  parent table doesn't exist yet. Re-run the whole script from `DROP DATABASE`.
- **`#1452` or `#1062` while inserting sample data:** rows inserted out of order or twice. Re-run step 4
  (it rebuilds everything), then step 5 once.
- **The CHECK test gives no error:** your MySQL is older than 8.0.16 and ignores CHECK — note it; the
  application must then validate marks.
- **"No database selected":** click `model_college_sis` on the left before the SQL tab.
- **No Designer:** screenshot each table's **Structure** tab (it lists the keys) instead.

### Now do it for your organisation
Normalize **one real document** from Lab 6 to 3NF with its FDs; map your E-R diagram to relations (PK/FK
table); write and run your own `CREATE TABLE` script (parents first) with 3–5 rows per table; run one
query that answers a real question for the organisation; show one FK error; screenshot Designer.

### What you learned
**Normalization** turns documents into redundancy-free relations; **mapping** turns relationships into
**foreign keys**. The database then **enforces** your design — PK stops duplicates, FK stops orphans,
UNIQUE enforces the 1:1, CHECK enforces ranges.

---

## Lab 12 (Lab Day 5) — Form & report design — wireframes

**Goal:** Wireframe the SIS **fee-entry form** before and after redesign, and lay out the **semester
result report**, using the Unit 6 guidelines. **Lecture link:** Unit 6, S32–S33.

> **Vocabulary:** **Form** — a screen to enter or change **one record**. **Report** — read-only output,
> often of **many records**. **Wireframe** — a plain layout drawing: boxes, labels, sample data, no code.
> **Zones** — header · sequence/time · instructions · body · totals · authorisation.

### Before you start
- Penpot (or Figma, draw.io, or ruler and paper — photograph it); your Lab 11 tables.

### Steps

**1. Penpot basics.** **`https://penpot.app`** → **+ New project** `IT242 SIS` → **+ New file** `Lab12
Forms & Reports`. Tools on the left: **Board** (B) = one screen or page; **Rectangle** (R); **Text** (T).
The right panel sets size, colour and font of the selection. Press **B** and pick a preset size or drag
a board; rename it in the **Layers** list *(menu names may differ slightly by version — the shortcut
letters are the most reliable)*.

**2. BEFORE board** (`Fee form – BEFORE`, ~1280 × 800). Reproduce the accountant's old form and number
its **8 problems** with small red circles:

| # | Problem | Guideline broken |
|---|---------|------------------|
| 1 | Cryptic ALL-CAPS labels `STDNT`, `AMT`, `MTHD` | Meaningful labels, mixed case |
| 2 | Amount without NPR; fee due not shown | Meaningful information |
| 3 | Date typed free-text `11/20/26` (AD); receipts need BS | Structured entry, defaults |
| 4 | Payment codes `C/E/K/B` to memorise | Use a list |
| 5 | Late fee (`LATE?`) computed by the clerk | Never make users calculate |
| 6 | `ENTER ALL FIELDS CORRECTLY!!!` | Specific, polite feedback |
| 7 | `CLEAR` right next to `OK` | Safe actions |
| 8 | Title `Form1`, garish green, student name never shown | Meaningful title, calm colour, accuracy |

**3. AFTER board** (`Fee form – AFTER`) — three groups top-to-bottom in the accountant's task order:

| Zone | Contents (sample data) | Fixes |
|------|------------------------|-------|
| Title bar | `SIS · Fees › Record a Payment` | 8 |
| Student | Student ID `MC1001` + **Find** · name read-only (grey) `Sita Gurung · BIM · Sem 5` | 1, 8 |
| Dues (read-only, right-aligned) | Invoice `INV-622 (due 2083-07-27 BS)` · Fee due NPR `30,000.00` · Late fee NPR `350.00`, hint `7 days × 50 (max 1,000)` | 2, 5 |
| Payment | Method drop-down `eSewa ▾` (Cash/eSewa/Khalti/Bank) · Ref no. `7Y3KQ9` (eSewa/Khalti only) · Amount NPR `30,350.00` · Date (BS, default today) `2083-08-04` | 3, 4 |
| Feedback (light green) | `✓ Dues after this payment: NPR 0 — exam form can be accepted` | 6 |
| Buttons | **Cancel** (plain, far left) … **Save & print receipt** (main colour, far right) | 7 |

Read-only fields grey without border; editable fields white with border; one calm colour; numbers
right-aligned. Number the fixes with green circles.

**4. Result report** — an A4 portrait board (~595 × 842) `Result report – Sem 5`:

| Zone | Contents |
|------|----------|
| Header | `Model College, Lakeside Road, Pokhara` · `Affiliated to Tribhuvan University` · `Semester Result — BIM Semester 5, 2083` |
| Sequence / time | `Report no. R-2083-05-0001` · `Printed 2083-10-05 BS` · `Page 1 of 1` |
| Student | `MC1001 · Sita Gurung · BIM · Semester 5` |
| Body | Columns Course code · Title · Credit · Internal (40) · Final (60) · Total (100); 2–4 sample rows, e.g. `IT242 · Software Design and Development · 3 · 34 · 48 · 82` |
| Totals | Total credits · Percentage · Result — **calculated when printed, not stored** |
| Authorisation | `Prepared by ___ · Checked by ___ · Exam chief ___ (seal)` |

Numbers right-aligned, text left; headings show maximums; light horizontal rules only; a FAIL (if any)
in dark red **and** bold — never colour alone.

**5. Usability test (10 min).** Show BEFORE and AFTER to 3 classmates: "Record a 30,350 eSewa payment
for MC1001." Time each with a phone and count errors; tabulate seconds/errors for BEFORE vs AFTER.

**6. Export.** Select a board → **Export** (bottom of the right panel) → **+** → PNG → **Export** *(menu
names may differ slightly by version)*: `L12/fee_before.png`, `fee_after.png`, `result_report.png`.
Copy the file's **Share** link into your notes.

### What you should see
A cluttered BEFORE form with 8 red numbers; a clean three-group AFTER form with 8 green numbers; an A4
marksheet with all six zones; test results showing AFTER is faster with fewer errors.

### If it goes wrong
- **Penpot slow or blank:** use Chrome/Firefox with few tabs open, or draw in draw.io or on paper.
- **Objects not exported with the board:** they sit outside it — drag them inside the board (canvas or
  Layers list).
- **Text tiny in the PNG:** export at 2×.

### Now do it for your organisation
Wireframe your **most-used form** (current version as BEFORE with numbered problems, redesign as AFTER
with matching fixes) and **one report** with all six zones; run the 3-person timing test.

### What you learned
Users judge a system by its forms and reports. Good design follows nameable guidelines — meaningful
labels, computed values, structured entry, task-ordered groups, specific feedback, safe buttons — and
**usability testing** measures whether the redesign really helps.

---

## Lab 13 (Lab Day 5) — Interface & dialogue design — dialogue diagram + clickable prototype

**Goal:** Draw the **dialogue diagram** for submitting an exam form on the student portal, then build a
**clickable prototype** and walk both paths — dues pending and dues cleared. **Lecture link:** Unit 6,
S34–S35.

> **Vocabulary:** **Dialogue** — the sequence of displays a user moves through. **Dialogue diagram** —
> one box per display in **three sections**: top = reference number, middle = name, bottom = numbers of
> displays reachable from it. **Closure** — a clear "done" screen.

### Before you start
- draw.io and Penpot (or PowerPoint / LibreOffice Impress).

### Steps — Part A: dialogue diagram

**1. The displays:**

| Ref | Display | Can go to |
|-----|---------|-----------|
| 0 | Login | 1 (valid login) |
| 1 | Student main menu | 0 (logout), 2 (exam form), 5 (pay fees) |
| 2 | Exam form: choose courses | 1 (back), 3 (submit, dues > 0), 4 (submit, dues = 0) |
| 3 | Dues notice ("NPR 2,350 due") | 1, 5 (Pay now) |
| 4 | Review & confirm | 2 (edit), 6 (confirm) |
| 5 | Pay fees (eSewa / Khalti) | 1, 2 (paid → back to form, ticks kept) |
| 6 | Submitted: form no. + print | 1 |

**2. One box.** New file `L13/SIS_dialogue.drawio`: a **Rectangle** split by two horizontal **Lines** into
three sections (top and bottom small); type ref, name, destinations; **Group**; add to **Scratchpad**.
**Ctrl + D** duplicates it — make all seven.

**3. Arrange and connect.** Top row 0 → 1 → 2; middle row 5, 3, 4; bottom right 6. Arrows: 0 → 1 `valid
login` · 1 → 2 `Exam form` · **red** 2 → 3 `submit & dues > 0`, 3 → 5 `Pay now`, 5 → 2 `paid → back to
form` · **green** 2 → 4 `submit & dues = 0`, 4 → 6 `Confirm` · 4 → 2 `edit`. Returns to the menu (→ 1)
are listed in bottom sections, not drawn.

**4. Check:** no dead ends; both paths end in closure (6) or the menu; display 3 links to 5 (the first SIS
design forgot this, forcing students back to the menu). Export `L13/dialogue_diagram.png`.

### Steps — Part B: clickable prototype

**5. Seven boards** in a Penpot file `Lab13 Exam-form prototype` (phone size — 80% of Model College
students submit from phones), named `0 Login` … `6 Submitted`:

| Board | Shows | Clickable buttons |
|-------|-------|-------------------|
| 0 Login | Student ID, password | Log in |
| 1 Menu | "Welcome, Sita" · status `Dues: NPR 2,350` | Exam form · Pay fees · Log out |
| 2 Exam form | course check boxes · Regular/Back-paper radio buttons · declaration tick | Submit (dues > 0 demo) · Submit (dues = 0 demo) · Back |
| 3 Dues notice | "You have NPR 2,350 due. Pay now to submit your form." | Pay now · Menu |
| 4 Review | chosen courses, exam fee | Edit · Confirm |
| 5 Pay fees | eSewa/Khalti choice, amount | Pay (paid) · Menu |
| 6 Submitted | "Exam form EF-2083-0147 submitted ✓" | Print · Back to menu |

A prototype has no logic, so board 2 has **two** submit buttons — one per branch of the dues rule.

**6. Link the buttons.** Select a button → right panel **Prototype** tab → **+ Add interaction** → **On
click** → **Navigate to** → destination board, following step 1 *(menu names may differ slightly by
version — look for "Prototype" and "Navigate to")*.

**7. Play it.** Click **▶ (View mode)**, top right, and walk:
**Path A (dues pending)** 0 → 1 → 2 → 3 → 5 → 2 → 4 → 6 → 1 · **Path B (no dues)** 0 → 1 → 2 → 4 → 6 → 1.

**8. PowerPoint alternative.** One slide per display; select a button shape → **Insert → Link** → **Place
in This Document** → slide → OK; untick **On mouse click** in Transitions so only buttons navigate;
**F5** to test. *(Impress: right-click the shape → **Interaction** → **Go to page or object**.)*

**9. Evidence:** all 7 screens in one image (`L13/prototype_screens.png`), the Share link, both tested
paths and any broken link you fixed.

### What you should see
Seven three-section boxes with red and green branches leaving display 2 and no dead ends; a prototype
that clicks from Login to "Submitted" along both paths.

### If it goes wrong
- **Click does nothing in play mode:** the interaction is on the text, not the button — group rectangle
  and text, then put the interaction on the group.
- **Play starts on the wrong screen:** make `0 Login` the flow's start board (Prototype panel, "flow").
- **PowerPoint advances on any click:** untick "On mouse click" for every slide.

### Now do it for your organisation
For your main user task (e.g. "member applies for a loan"), draw a dialogue diagram (5–8 displays, at
least one branch driven by a business rule) and build its clickable prototype. Let one real user (or a
classmate playing one) try it; record one change they asked for.

### What you learned
A **dialogue diagram** designs **navigation** (how the user moves), unlike a DFD (how data moves).
Drawing it exposes dead ends; a **clickable prototype** lets users test the flow before any code
exists — the cheapest time to change it.

---
---

# PART 4 — Object-oriented modelling with UML (Labs 14–15)
*Lecture link: Unit 8 (S44–S48). You model the same SIS the object-oriented way — and it must agree
with Parts 2 and 3.*

> **Which tool?** All of it can be drawn in **draw.io**: **+ More Shapes** → tick **UML** → **Apply** (actors,
> use-case ovals, classes, lifelines, activations, initial/final nodes, states, notes). We use draw.io for
> UML because it is free on Windows and Mac and you already know it from Labs 7–10. (Paid UML tools such as
> StarUML exist; they are not needed.)

---

## Lab 14 (Lab Day 6) — UML I — use-case diagram, use-case description, activity diagram

**Goal:** Draw the SIS **use-case diagram**, write the **use-case description** of "Pay Fee Online", and
draw the exam-form **activity diagram** with swimlanes. **Lecture link:** Unit 8, S44–S45.

> **Vocabulary:** **Actor** — a role or external system, always **outside** the boundary. **Use case** — a
> goal, verb + noun. **«include»** — a step that **always** happens (arrow base → included). **«extend»** —
> a step that happens **only under a condition** (arrow extension → base). **Swimlane** — shows **who**
> does an action. **Decision** ◇ — one path by guard `[dues = 0]`; **fork/join** ▬ — paths in parallel.

### Before you start
- draw.io with the UML library; your Lab 6 requirements.

### Steps — Part A: use-case diagram

**1. Boundary.** New file `L14/SIS_UML1.drawio`; a large **Rectangle** titled `Model College SIS`.

**2. 12 use cases inside it** (UML **Use Case** oval or General **Ellipse**): Register Student · View Dues &
Results · Pay Fee · Pay Fee Online · Record Counter Payment · Apply Late Fee · Verify Payment with
Gateway · Generate Fee Invoice · Submit Exam Form · Approve Exam Form · Check Dues · Publish Results.

**3. Actors outside it** (UML **Actor**): `Student`, `Parent`, `Admission Clerk`, `Accountant`,
`Exam Section`, `eSewa / Khalti` (write `«system»` above it), plus a general actor `Portal User`.

**4. Associations** (plain lines): Admission Clerk – Register Student · Portal User – View Dues & Results,
Pay Fee Online · Student – Submit Exam Form · Accountant – Generate Fee Invoice, Record Counter Payment ·
Exam Section – Approve Exam Form, Publish Results · eSewa/Khalti – Verify Payment with Gateway.

**5. Special relationships** (connector + Format panel: **Pattern → Dashed** for include/extend, choose
the head under **Line end**, double-click to label; type `<<include>>` if you can't type « »):

| Kind | From → To |
|------|-----------|
| Actor generalization (hollow triangle) | Student → Portal User; Parent → Portal User |
| Use-case generalization (hollow triangle) | Pay Fee Online → Pay Fee; Record Counter Payment → Pay Fee |
| «include» (dashed) | Pay Fee Online → Verify Payment with Gateway; Submit Exam Form → Check Dues; Approve Exam Form → Check Dues |
| «extend» (dashed) + note `[paid after due date]` | Apply Late Fee → Pay Fee Online |

**6. Check:** 6 actors + Portal User, 12 use cases, 3 «include», 1 «extend», 1 use-case and 1 actor
generalization; every use case touches an actor or is included/extended. Export
`L14/usecase_diagram.png`.

### Steps — Part B: use-case description

**7.** In `L14/UC07_PayFeeOnline.docx`, a two-column table:

| Field | Entry |
|-------|-------|
| Name · ID · importance | Pay Fee Online · UC-07 · High |
| Primary / supporting actors | Student (or Parent) / eSewa or Khalti (external system) |
| Stakeholders & interests | Student: quick, safe payment + receipt · Accountant: ledger matches gateway · College: no fee leakage |
| Brief description | A student pays an outstanding invoice online and receives a BS-dated receipt |
| Trigger · type | Student clicks "Pay now" on an unpaid invoice · external |
| Preconditions | Logged in; at least one invoice with balance > 0 |
| Normal flow | 1 Student opens "My Dues"; system lists unpaid invoices. 2 Student selects INV-5521 and chooses eSewa. 3 System calculates the amount due. 4 System redirects to eSewa with amount and invoice no. 5 Student confirms with eSewa ID + MPIN; eSewa returns a reference id. 6 System verifies it with eSewa («include» Verify Payment with Gateway). 7 System records the payment, updates the balance, shows a BS-dated receipt and sends an SMS. |
| Alternate flows | 2a Khalti chosen → same steps with Khalti. 3a Paid after due date → «extend» Apply Late Fee (NPR 50/day, max 1,000). |
| Exceptional flows | 5a eSewa reports FAILED → error shown, invoice unchanged, may retry. 5b No callback in 15 min → status "pending", accountant alerted. |
| Postconditions | Payment recorded; balance reduced (0 if paid in full); receipt + SMS sent |
| Relationships | «include» Verify Payment with Gateway · «extend» Apply Late Fee · child of Pay Fee |

Step 6 is the diagram's «include»; alternate 3a is its «extend» — description and diagram agree.

### Steps — Part C: activity diagram with swimlanes

**8. Lanes.** New page `Activity – exam form`. Search the shapes for `pool` or `swimlane` *(menu names
may differ slightly by version — or draw 4 tall rectangles side by side)* and label them `Accounts
section` · `Student` · `SIS` · `Exam section`.

**9. Nodes, in order and lane** (UML: initial ●, action = rounded rectangle, decision/merge ◇, fork/join
▬, final ◉):
1. ● → **Log in** → **Tick subjects** → **Submit exam form** (Student)
2. ◇ **merge** → **Calculate dues** → ◇ **decision** (SIS)
3. `[dues > 0]` → **Pay dues** (Student) → **Record payment** (Accounts) → back to the merge
4. `[dues = 0]` → **Verify eligibility** → ◇ decision (Exam section)
5. `[not eligible]` → **Reject with reason** → ◉ (Exam section)
6. `[eligible]` → ▬ **fork** → **Generate admit card & SMS** (SIS) ∥ **Add to exam roll** (Exam section)
   → ▬ **join** → ◉

**10. Check:** one initial node; **10 actions**; **2 decisions + 1 merge** (the payment loop enforcing
"dues must be zero"); a fork with its join; two finals; guards on each decision don't overlap. Export
`L14/activity_examform.png`.

### What you should see
A boundary with 7 actor figures, 12 ovals and correct include/extend/generalization arrows; a one-page
description; a four-lane activity diagram with the payment loop and a fork/join.

### If it goes wrong
- **Include/extend reversed:** include points base → included; extend points extension → base.
- **Actors inside the boundary, or use cases named like screens ("Fee Page"):** move actors out; rename
  use cases as goals.
- **Actions don't move with their lane:** drop each action *into* the lane until the lane highlights.
- **Fork used for either/or:** a fork means *both* happen; either/or needs a decision diamond.

### Now do it for your organisation
Draw your use-case diagram (4–8 actors including external systems, 8–14 use cases, ≥ 1 «include», ≥ 1
«extend»); write a full description of your most important use case; draw a swimlane activity diagram
for one process with ≥ 1 decision (and a fork/join if it fits). Check each use case maps to a DFD
process from Lab 8.

### What you learned
**Use cases** capture *what* each actor wants; the **description** turns one goal into a testable story
with alternate and exceptional flows; the **activity diagram** shows *how* the process flows and *who*
acts. All of them carry the same rule as your decision table: dues must be zero.

---

## Lab 15 (Lab Day 6) — UML II — class, sequence, state-machine diagrams

**Goal:** Draw the SIS **class diagram**, the **sequence diagram** for paying a fee by eSewa, and the
**state machine** of an EXAM_FORM. **Lecture link:** Unit 8, S46–S48.

> **Vocabulary:** **Class** — name · attributes · operations (`+` public, `-` private, `#` protected).
> **Multiplicity** — `1`, `0..1`, `0..*`, `1..*` at each end. **Generalization** — hollow triangle ("is a
> kind of"). **Composition** ◆ — part can't exist without the whole; **aggregation** ◇ — it can.
> **Association class** — dashed line to an association with its own data. **Lifeline** — object box
> with a dashed line down; **activation** — thin bar while busy. **Transition** — `event [guard] / action`.

### Before you start
- Your Lab 10 E-R diagram and Lab 11 tables (the classes must match them).

### Steps — Part A: class diagram

**1. Classes** (UML **Class** shape, three compartments; new file `L15/SIS_UML2.drawio`):

| Class | Attributes | Operations |
|-------|-----------|------------|
| *Person* «abstract» (italic) | # name : String · # phone : String · # address : String | + login() |
| Student | - studentId : String {PK} · - dob : Date | + enrol(c : Course) · + getDues() : Money · + submitExamForm(sem) |
| Teacher | - teacherId : String {PK} · - department : String | + enterMarks() |
| Guardian | - guardianId {PK} · - name, phone · - relation : String | |
| Programme | - programmeCode {PK} · - name : String · - years : int | |
| Course | - courseCode {PK} · - title : String · - credit : int · - semester : int | |
| Enrolment (association class) | - semester : int · - year : int | + getGrade() |
| ExamType | - examType {PK} · - name : String · - weight : decimal | |
| Marks | - marks : decimal | + isPass() : bool |
| FeeInvoice | - invoiceNo : String {PK} · - semester : int · - amount : Money · - dueDate : Date | + getAmountDue() : Money · + applyLateFee() · + applyScholarship(pct) · + markPaid(amt) |
| Payment | - paymentId {PK} · - amount : Money · - method : {cash, eSewa, Khalti, bank} · - paidOn : Date | + process() |
| ExamForm | - formId {PK} · - semester : int · - status : FormStatus | + submit() · + accept() · + reject(reason) |

**2. Relationships** — type a multiplicity near **each end**:

| Relationship | Line | Multiplicities |
|--------------|------|----------------|
| Student, Teacher → *Person* | generalization | — |
| Programme *enrols* Student | association | 1 — 0..* |
| Teacher *coordinates* Programme | association | 1 — 0..1 |
| Programme *offers* Course | aggregation (◇ at Programme) | 1 — 1..* |
| Teacher *teaches* Course | association | 1 — 1..* |
| Course *is prerequisite for* Course | reflexive loop, `{minGrade}` | 0..* — 0..* |
| Student *has guardian* Guardian | association | 1 — 1..* |
| Student *enrols in* Course | association + Enrolment association class (dashed) | 0..* — 1..* |
| Student / Course / ExamType — Marks | three associations | 1 — 0..* each |
| Student *is billed* FeeInvoice | association | 1 — 0..* |
| FeeInvoice — Payment | composition (◆ at FeeInvoice) | 1 — 0..* |
| Student *submits* ExamForm | association | 1 — 0..* |

**3. Constraint note** (UML **Note**) dashed to ExamForm: `{ ExamForm.accept() only if
student.getDues() = 0 }  { late fee ≤ NPR 1,000 }`.

**4.** Three pages are fine (as in the lecture): people/programmes/courses · enrolment & marks · fees,
payments & exam forms — repeat Student on each. Export `L15/class_1.png` … `class_3.png`.

**5. Cross-check with Labs 10–11:** entities ↔ classes have the same names (+ abstract *Person*);
ENROLMENT ↔ association class; the PREREQUISITE loop ↔ reflexive association; MARKS ↔ Marks linked to
three classes. Classes add **operations** and **generalization**, which tables lack.

### Steps — Part B: sequence diagram "Pay Fee via eSewa"

**6. Six lifelines** across the top: `:Student` (actor) · `:FeePage` · `:FeeController` ·
`inv5521 : FeeInvoice` · `eSewa «system»` · `p901 : Payment` (drawn lower — it is **created** mid-way).

**7. Messages** (solid arrow + filled head = call; dashed + open head = return). In this scenario Ram
pays 9 days late:

| # | From → To | Message |
|---|-----------|---------|
| 1 | :Student → :FeePage | selectInvoice("INV-5521") |
| 2 | :FeePage → :FeeController | startPayment(inv) |
| 3 | :FeeController → inv5521 | getAmountDue() — *returns* NPR 45,450 (45,000 + 9 × 50) |
| 4 | :FeeController → eSewa | redirect(amt, pid) |
| 5 | eSewa → :Student | show eSewa login page |
| 6 | :Student → eSewa | confirm(ID, MPIN) |
| 7 | eSewa → :FeeController | callback(refId, status) |
| 8 | :FeeController → eSewa | verify(refId, amt) — *returns* VERIFIED / FAILED |
| 9 | :FeeController → p901 | «create» (alt **[VERIFIED]**) |
| 10 | :FeeController → inv5521 | markPaid(amt) |
| 11 | :FeeController → :FeePage | showReceipt(BS date) → receipt to the student |
| 12 | :FeeController → :FeePage | showError("not verified") (alt **[FAILED]**; invoice untouched) |

**8. The alt fragment:** a rectangle around 9–12 with `alt` in a corner tab, a dashed divider between 11
and 12, guards `[VERIFIED]` and `[FAILED]`. Add activation bars where objects are busy.

**9. Check:** every message is an operation of its receiver (getAmountDue(), markPaid() exist on
FeeInvoice — add any missing ones to the class diagram); message 9 uses the FeeInvoice ◆ Payment
composition. Export `L15/sequence_esewa.png`.

### Steps — Part C: state machine of EXAM_FORM

**10. States** (UML **State**; initial ●, final ◉): **Draft** (do / edit subjects) · **Submitted** (entry /
timestamp) · **FeeCheck** (do / compute dues) · **Accepted** (entry / issue admit card) · **Rejected**
(entry / SMS reason).

**11. Eight transitions** `event [guard] / action`: ● → Draft · Draft → Submitted `submit()` · Submitted
→ FeeCheck `[form complete]` · FeeCheck → Accepted `[dues = 0] / notify exam section` · FeeCheck →
Rejected `[dues > 0]` · Rejected → Draft `edit() [before deadline]` · Rejected → ◉ `deadline passed` ·
Accepted → ◉.

**12. Check:** FeeCheck's guards cover every case without overlapping; there is **no** edit() out of
Accepted. Compare Lab 11: `exam_form.status` is ENUM('draft','submitted','accepted','rejected') —
FeeCheck is a momentary state the program passes through, so it isn't stored. Export
`L15/state_examform.png`.

### What you should see
A class diagram (1 or 3 pages) with 12 classes, multiplicities on every association, generalization,
aggregation, composition, an association class and a constraint note; a sequence diagram with 6
lifelines, 12 messages, returns, a «create» and an alt frame; a state machine with 5 states and 8
transitions.

### If it goes wrong
- **Can't add a class row:** select a row and duplicate it (copy–paste, or Ctrl + Enter in many
  versions).
- **Diamond at the wrong end:** the diamond sits at the **whole** (FeeInvoice, Programme).
- **States named like actions ("Check dues"):** states are conditions (Draft, Accepted) — rename.

### Now do it for your organisation
Draw your class diagram (classes from your E-R diagram plus operations; a generalization or composition
where natural), a sequence diagram for your Lab 14 use case with an `alt` for its exceptional flow, and
a state machine for one object whose status changes (order, loan, appointment). Add a cross-check:
entity ↔ class, status values ↔ states.

### What you learned
The **class diagram** is the E-R model plus **behaviour**; the **sequence diagram** plays one use case as
timed messages and exposes missing operations; the **state machine** shows one object's life, guarded by
the same business rules as every earlier model.

---
---

# BONUS — Build one module (during Unit 7, optional)

---

## Bonus Lab (during Unit 7) — Build and test one module in PHP + MySQL

> **Optional, for extra credit.** The syllabus only asks for analysis and design, so you can skip this
> lab and still get full marks. Pairs who do it learn how a design turns into a working program, which is
> what Unit 7 (System Implementation) is about. They also get extra credit (see the Lab Guide §7).

**Goal:** Turn part of your design into a **working program**. You will build one small module that
saves data into the MySQL tables from Lab 11, and **test** it with written test cases.

**You need:** MAMP (Mac) or XAMPP (Windows) running, the `model_college_sis` database from Lab 11, a code
editor (VS Code, free), and the demo folder `fifth/lab_demo/sis_fee/` (the teacher shares it).

> **Words you'll meet.** **Module** = one part of a system that does one job (here: fee payment).
> **PHP** = a language that runs on the web server and talks to MySQL. **Validation** = checking input
> before saving it. **Test case** = one input + the result you expect + the result you got.

### Part A — Run the Model College fee module

**1. Copy the folder into the web server.** Copy `sis_fee` into **`/Applications/MAMP/htdocs/`** (Mac)
or **`C:\xampp\htdocs\`** (Windows).

**2. Load the database.** If you still have `model_college_sis` from Lab 11, skip this step. Otherwise open
phpMyAdmin → **SQL** → paste all of `schema.sql` → **Go**.

**3. Check the settings.** Open `config.php`. MAMP: port `8889`, password `root` (already set). XAMPP:
change the port to `3306` and the password to `''` (empty).

**4. Open it:** `http://localhost:8888/sis_fee/` (MAMP) or `http://localhost/sis_fee/` (XAMPP).
You should see the **Fee dues** list: Sita owes NPR 30,000 (overdue), Anita owes NPR 8,000, and Ram is Paid ✓.
These are the same numbers as the Lab 11 dues query.

**5. Record a payment.** Next to Sita, click **Record payment** → amount `10000`, method `eSewa` → **Save**.
The **receipt** appears with "Still due NPR 20,000". Click **Payments report** and you see the new payment
in the total.

### Part B — Read the code (each file is one design piece)

| File | What it does | Which earlier lab it comes from |
|---|---|---|
| `schema.sql` | The 12 tables + sample data | Lab 11 (database) |
| `config.php`, `db.php` | Connects to MySQL; `h()` makes text safe to print | — |
| `index.php` | **List page**: every invoice with billed, paid and due. Due is *calculated*, not stored | Lab 11 dues query; Lab 12 report layout |
| `pay.php` | **Entry form**: checks the rules, then saves with a *prepared statement* | Lab 12 fee form; Lab 9 rules; Lab 15 sequence diagram |
| `receipt.php` | **Output**: the receipt for one payment | Lab 12 report design |
| `payments.php` | **Report**: payments between two dates, with totals by method | Lab 12 report design |

Open `pay.php` and find the `if` lines under "check every rule". Each line is one business rule, and each
rule needs a test.

> **Why `?` in the SQL?** `INSERT … VALUES (?, ?, ?, ?)` sends the user's input *separately* from the SQL.
> Someone who types `x' OR '1'='1` into a box cannot change your query. This is how you stop **SQL
> injection**. Never build SQL by joining strings with user input.

### Part C — Test it (write this table in your report)

| # | Test | Input | Expected result | Actual | Pass? |
|---|---|---|---|---|---|
| T1 | Normal payment | INV-622, 10000, eSewa, today | Saved; receipt shows still due NPR 20,000 | | |
| T2 | Pays more than the due | INV-622, 50000 | "Amount is more than the due"; nothing saved | | |
| T3 | Zero amount | 0 | "Amount must be more than 0" | | |
| T4 | Not a number | abc | "Amount must be a number" | | |
| T5 | Future date | 2030-01-01 | "Payment date cannot be in the future" | | |
| T6 | Invoice that doesn't exist | `pay.php?invoice=INV-999` | "No invoice INV-999" | | |
| T7 | SQL injection | `pay.php?invoice=x' OR '1'='1` | "No invoice …"; no data shown | | |
| T8 | Fully paid invoice | INV-5521 (Ram) in the list | Shows "Paid ✓", no payment button | | |
| T9 | Report total | Payments report for this year | Total = sum of the rows | | |
| T10 | Database rule | In phpMyAdmin: `INSERT INTO payment VALUES (999,'INV-999',500,'cash','2026-11-20');` | `#1452` foreign key error | | |

Run each test, then fill in **Actual** and **Pass?**. A test that fails is not a disaster: write down what
happened and fix the code. That is what testing is for.

### Now do it for your organisation

Pick **one** module from your own design: the one with the most important form. For example:

| Option | Module to build |
|---|---|
| Cooperative | Record a deposit (or an instalment), plus the member's balance list |
| Clinic | Book an appointment, plus the day's appointment list |
| Pharmacy | Record a sale with batch and expiry check, plus the stock list |
| Hostel | Collect the monthly fee, plus the dues list |
| Shop | Credit sale or credit payment, plus the udharo (dues) list |
| Hotel | Check in a guest, plus the room status list |
| Institute | Collect a fee instalment, plus the batch fee list |
| Futsal or gym | Book a slot (no double booking), plus the day's slot chart |

1. Copy `sis_fee` to `OWN_module`. Change `config.php` to your database (from Lab 11).
2. Change the SQL in `index.php` (list), `pay.php` (form + rules) and `receipt.php` (output) to your tables
   and columns. Keep the same structure: **read → check rules → save with `?` → show the result**.
3. Put **your** business rules in the form checks. Use your decision table (Lab 9) if it applies.
4. Write **8–10 test cases** like Part C, including at least one SQL-injection test and one foreign-key
   test. Run them and fill in the results.

**Save in `BONUS/`:** the code folder (zipped), screenshots of the list, the form with an error, the form
saved, and the output page, plus the filled test table. In the report this becomes **Chapter 6 —
Implementation and testing (bonus)**.

**If it goes wrong:**
- **"Cannot connect to MySQL"**: MAMP/XAMPP is not started, or the port or password in `config.php` is wrong.
- **Blank white page**: a PHP typing mistake. MAMP: look in `/Applications/MAMP/logs/php_error.log`;
  XAMPP: look in `C:\xampp\php\logs\php_error_log`.
- **"Unknown column"**: the column name in your SQL doesn't match your table. Check it in phpMyAdmin → Structure.
- **The page shows PHP code as text**: you opened the file directly. Open it through `http://localhost…`.

---
---

# PART 5 — The project report (Lab 16)

---

## Lab 16 (Lab Day 7) — Finalise & present the analysis-and-design project report; viva

**Goal:** Assemble Labs 1–15 into your group's **analysis-and-design report**, check that the models
agree, present it in **10 minutes**, and defend **your own** work in the viva. **Lecture link:** all units.

### Before you start
- All 16 lab folders (both versions of every output); `IT242_Project_Report_Guide.md` and the exemplar
  `IT242_Sample_Project_Report.md`.

### Steps

**1. Assemble the report** — mostly from what you already have:

| Chapter | Contents | Labs |
|---------|----------|------|
| 1 Introduction | Organisation profile, as-is process, problems, objectives, scope | 1 |
| 2 Project plan | WBS, PERT, Gantt, network, critical path, resources and cost, baseline vs tracking | 2–4 |
| 3 Feasibility | NPV/ROI/break-even table and chart, sensitivity, intangibles, weighted scoring | 5 |
| 4 Requirements | Methods, interview summary, questionnaire charts, document findings, requirements list | 6 |
| 5 Process & logic | Context, level-0, level-1 DFDs with balancing tables; decision tables | 7–9 |
| 6 Data | E-R diagram, one normalization, relations with PK/FK, SQL excerpt, Designer view | 10–11 |
| 7 Interface | Form before/after, report layout, usability results, dialogue diagram, prototype + link | 12–13 |
| 8 Object-oriented models | Use cases + one description, activity, class, sequence, state machine | 14–15 |
| 9 Conclusion | What changes for the organisation; limitations; next steps | — |
| Appendices | Interview notes, questionnaire, full SQL script, `.pod`/spreadsheet files | all |

**2. Consistency check** — tick each for **your** organisation before printing:

| ☐ | Check | Model College example |
|---|-------|-----------------------|
| ☐ | Each DFD data store (L8) ↔ entity/table (L10–11) | D2 Invoices & Payments ↔ FEE_INVOICE + PAYMENT |
| ☐ | Each external entity (L7) ↔ actor (L14) | PAYMENT GATEWAY ↔ eSewa / Khalti «system» |
| ☐ | Each main use case (L14) ↔ DFD process (L8) | Submit Exam Form ↔ 4.0 Process Exam Form |
| ☐ | Each entity (L10) ↔ class (L15) | MARKS ↔ Marks |
| ☐ | Decision-table rules (L9) ↔ guards (L14, L15) | dues = 0 ↔ `[dues = 0]` |
| ☐ | States (L15) ↔ status column (L11) | Draft/Submitted/Accepted/Rejected ↔ status ENUM |
| ☐ | Lab 4 one-time cost = Lab 5 year-0 cost | NPR 28,00,000 in both |
| ☐ | Form fields (L12) ↔ table columns (L11) | student ID, invoice, method, amount, paid on |

**3. Format.** Number and caption every figure and table ("Figure 5.2 Level-0 DFD of …") and refer to it
in the text; export diagrams at 2× so they print sharply; names and roll numbers on the cover.

**4. Ten-minute presentation** (~8 slides, every member presents a part): organisation and problem (1
min) · plan and feasibility verdict (1) · requirements (1) · context and level-0 DFD, one decision table
(2) · E-R → tables, a live query if possible (2) · form before/after, dialogue diagram, prototype click
(1) · use cases and one sequence or state diagram (1) · what changes for the organisation (1).

**5. Viva practice** — be ready to answer about **your** work: *Why is this task critical — what if it
slips two weeks? · What is NPV at 15% (change B6)? · Show me this level-1 is balanced. · Which
dependency did 3NF remove here? · Read this crow's foot at both ends. · Why «include» here, not
«extend»? · Which operation does this message call? · Where does "[dues = 0]" appear in your models?*

**6. Submit** the printed report plus all files (`.pod`, `.drawio`, spreadsheets, `.sql`, prototype link)
as your teacher instructs.

### What you should see
A bound 9-chapter report in which every figure comes from a lab, every model agrees with the others,
and every member can explain any page.

### If it goes wrong
- **Blurry diagrams in print:** re-export from draw.io at 200% or as SVG/PDF.
- **Own-organisation models incomplete:** use the Model College version of that lab as a template — a
  smaller consistent model beats a large contradictory one.
- **A member did no work:** tell your teacher before the viva — the viva is individual.

### What you learned
The report tells **one story in many models** — plan, business case, requirements, processes, logic,
data, interfaces, objects. Each answers a different question; their **consistency** is what makes a
design ready to build.

---
---

## Appendix A — Quick troubleshooting (all labs)

| Problem | Lab | Fix |
|---------|-----|-----|
| ProjectLibre won't start | 1–4 | Install Java (Temurin LTS, adoptium.net); restart |
| macOS "developer cannot be verified" | any | Right-click the app → Open → Open |
| All Gantt bars start on day 1 | 2–3 | Enter predecessors (Lab 3 step 2) |
| Finish not 8 Apr 2027 | 3 | E = `6;7`, J = `12;14;16`; no typed start dates (constraint As Soon As Possible) |
| Durations shrink after assigning people | 4 | Retype; untick Effort driven |
| No grey bars in Tracking Gantt | 4 | Save the baseline before entering actuals |
| `#NAME?` / `Err:508` | 5, 9 | Check spelling; use `;` instead of `,` in formulas |
| NPV 2,32,629 instead of 2,32,560 | 5 | Round factors with `ROUND(…,4)`; both mean "feasible" |
| Form says "You need permission" | 6 | Settings → switch off sign-in / organisation restriction |
| Arrows don't follow shapes | 7–15 | Drop the arrow end on the shape until it highlights |
| Format panel missing | 7–15 | View → Format, or Ctrl/Cmd + Shift + P |
| Level-1 not balanced | 8 | Compare flow names with the parent, one by one |
| `#1005 … errno: 150` | 11 | FK/PK type mismatch or missing parent — rerun from `DROP DATABASE` |
| `#1452` / `#1062` on sample data | 11 | Parents first; rerun the CREATE script, then INSERTs once |
| Prototype click does nothing | 13 | Group the button; put the interaction on the group |
| «include»/«extend» reversed | 14 | include: base → included; extend: extension → base |

## Appendix B — Model College numbers in one place

| Topic | Numbers |
|-------|---------|
| Case | Model College, Lakeside Road, Pokhara (fictional) · ~1,800 students · SIS built by Fewa Tech (fictional), Scrum · start 1 Shrawan 2083 (17 Jul 2026) |
| Business rules | Dues must be zero before an exam form is accepted · late fee NPR 50/day after the due date, max 1,000 · back-paper fee separate · scholarships reduce invoices · receipts in BS dates |
| PERT durations (wk) | A 3 · B 7 · C 5 · D 4 · E 15 · F 12 · G 6 · H 6 · I 3 · J 2 (total work 63) |
| Predecessors | B←A · C←B · D←B · E←C,D · F←C · G←C · H←E,F · I←E · J←G,H,I |
| Critical path | A-B-C-E-H-J = **38 weeks** (17 Jul 2026 → 8 Apr 2027); slack D 1 · F 3 · I 3 · G 15 |
| What-if / tracking | D +3 → 40 wk (A-B-D-E-H-J) · week 20: C took 6 wk, E 20%, F 33%, G 50% → go-live **week 40** (+2) |
| One-time cost | 50,000 + 20,00,000 + 1,50,000 + 1,50,000 + 3,50,000 + 1,00,000 = **28,00,000** |
| Recurring | cost 4,00,000/yr · benefit 12,00,000/yr · 5 years · 10% · factors 1.0000, 0.9091, 0.8264, 0.7513, 0.6830, 0.6209 |
| Feasibility | PV benefits 45,48,840 · PV costs 43,16,280 · **NPV 2,32,560** · ROI **5.39%** · break-even **4.53 yr** · naive 3.5 · at 10 L benefit NPV −5,25,580 |
| Weighted scoring | SIS 4.00 · Library 3.45 · E-learning 3.10 (weights 30/25/15/10/20) |
| Survey | 412 of 1,800 replied · 63% pay online · 41% missed a deadline not knowing dues |
| DFDs | context 6 entities, 11 flows · subsystem 7 boundary flows · level-0 4 processes, 3 stores, 15 flows · level-1 of 4.0: 4.1–4.4 |
| Decision tables | 4 conditions → 16 rules → 5 · late fee 0 / 1–19 / ≥ 20 days → 0 / 50 × days / 1,000 |
| Data | E-R 11 entities, 14 lines · 12 relations in 3NF · dues: MC1001 30,000, MC1142 0, MC1203 8,000 |
| Dialogue | 0 Login · 1 Menu · 2 Exam form · 3 Dues notice · 4 Review · 5 Pay fees · 6 Submitted |
| UML | 6 actors + Portal User, 12 use cases, 3 «include», 1 «extend» · activity 4 lanes, 10 actions · 12 classes · sequence 6 lifelines, 12 messages · EXAM_FORM 5 states, 8 transitions |

## Appendix C — Deliverables and sign-off (checked at the next lab day)

| Lab | Lab day | Model College output | Own-organisation output | Signed |
|-----|-----|----------------------|-------------------------|--------|
| L1 | Pre-work | Tools screenshot | Organisation profile | |
| L2 | 1 | SIS WBS + Gantt (A–J) | WBS, PERT table, Gantt | |
| L3 | 1 | Critical path 38 wk, slack, what-if | Critical path + what-if | |
| L4 | 1 | NPR 28 L plan, baseline, week-20 tracking (week 40) | Costed, baselined, tracked plan | |
| L5 | 2 | NPV 2,32,560 · ROI 5.39% · BE 4.53 yr · scoring | NPV/ROI/break-even + sensitivity | |
| L6 | 3 | Interview guide, Google Form, document findings | Interview, ≥ 15 responses, findings | |
| L7 | 3 | SIS context diagram | Context diagram | |
| L8 | 3 | Level-0, level-1 of 4.0, balancing | Level-0, level-1, balancing | |
| L9 | 4 | 16 → 5 rule table; late-fee table | Decision table(s) | |
| L10 | 4 | SIS ERD | ERD + store ↔ entity table | |
| L11 | 5 | 12 tables, key tests, Designer view | Normalization, script, Designer view | |
| L12 | 5 | Fee form before/after; result report | Form before/after; report; usability test | |
| L13 | 5 | Dialogue diagram; prototype | Dialogue diagram; prototype | |
| L14 | 6 | Use cases; "Pay Fee Online"; activity | Use cases, description, activity | |
| L15 | 6 | Class; eSewa sequence; EXAM_FORM states | Class, sequence, state machine | |
| Bonus | Unit 7 | Fee module runs; T1–T10 filled | One own module + 8–10 test cases | |
| L16 | 7 | — | Report + presentation + viva | |

> **Next:** write up your group's report with `IT242_Project_Report_Guide.md`, compare it with
> `IT242_Sample_Project_Report.md`, and get each lab signed off at the next lab day.
