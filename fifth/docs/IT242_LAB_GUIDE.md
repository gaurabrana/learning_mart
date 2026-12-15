# IT 242 Lab Work — Everything You Need to Know

**BIM 5th Semester · Software Design and Development**

Read this whole page once. It tells you what the lab work is, what you will make, why you make it,
and how it all becomes your final project. Keep it open all semester.

---

## 1. The lab in one minute

- In this lab you take **one real organisation**, such as a cooperative, clinic or shop, and **design a
  computer system for it**, step by step. You will plan it, study how the organisation works and
  draw the models. You will also design its database and screens.
- **You do not have to write program code.** You make a *design* that a programmer could build from.
  There is one **optional bonus lab** in Unit 7 where you build one small part in PHP + MySQL, for extra credit.
- You work in **pairs** (2 students). We have 4 students, so there are **2 pairs**.
- There is no separate lab period. We do the labs on **7 lab days**, one normal class each,
  placed between the units. Each lab day comes right after the theory it needs.
- Every lab day works the same way:
  1. **In class:** the teacher shows the step on our class example, the **Model College Student
     Information System (SIS)**. You do it on your own laptop at the same time.
  2. **At home:** your pair does the **same step for your own organisation**.
  3. **Next lab day:** you show your work to the teacher, who signs it off.
- Everything you make for your organisation is a piece of your **final project report**. Do each piece
  on time, and by the end your report is almost finished.

---

## 2. Step 1 — Form a pair and choose your project

### Rules
- Make **2 pairs**. Each pair chooses **one option** from the list below.
- The two pairs must choose **different options**.
- Find a **real** organisation of that type, one you can visit and whose owner or manager will talk
  to you. A relative's, neighbour's or friend's business is the easiest.
- The organisation must agree. Ask the teacher for the consent letter and get it signed.
- **Not allowed:**
  - a school's or college's student-record system (too close to the class example, so it would just be copying);
  - imaginary companies;
  - app ideas with no real organisation behind them, such as an online shop, social media or food delivery.

  You need real people to interview and real forms to study.

### The options

| # | Organisation | The system you will design | What it handles |
|---|---|---|---|
| 1 ⭐ | **Savings and credit cooperative** | Member, deposit and loan system | Members, daily/monthly deposits, loan approval, instalments, fines, board report |
| 2 | **Private clinic** | Patient, appointment and billing system | Patient registration, appointments, doctor visits, lab tests, bills |
| 3 | **Pharmacy** | Stock and sales system with expiry tracking | Purchases (batch + expiry), sales, low-stock and near-expiry warnings |
| 4 | **Hostel** | Room, fee and mess system | Admission, room/bed allocation, monthly fees, mess attendance, leaving |
| 5 | **Hardware or kirana shop** | Inventory and credit (udharo) system | Stock, cash and credit sales, customer dues, reorder warnings |
| 6 | **Hotel or homestay** | Reservation and billing system | Bookings, advance, check-in/out, extra services, bills |
| 7 | **Driving, computer or language institute** | Enrolment, batch and certificate system | Enquiries, admission, batches, fee instalments, attendance, certificates |
| 8 | **Futsal ground or gym** | Booking or membership system | Slot booking or membership plans, payments, cancellations |

⭐ Option 1 is recommended. Cooperatives are everywhere, they still use a lot of paper, and their money
rules are clear, which makes good diagrams.

Have a different real organisation in mind, such as a ward office, NGO, restaurant or vehicle workshop?
Ask the teacher. It is allowed if it is small, uses paper or Excel today, and you can visit it.

### Who does what in a pair

Each student **leads** half the work, but **both** must understand **everything**. In the viva the
teacher can ask either of you about any diagram.

| Student | Leads on |
|---|---|
| **A — planner and analyst** | Organisation profile, project plan, feasibility, interviews and questionnaire, DFDs, decision table |
| **B — data and screen designer** | E-R diagram, database tables, forms and reports, screen flow and prototype, UML diagrams |
| **Both** | Visiting the organisation, checking each other's work, conclusion, presentation |

### Hand this to the teacher before Lab Day 1: the choice form

Fill in every row. The table below explains what each row means and why it is asked.

| Row | What to write | Why the teacher asks | Example |
|---|---|---|---|
| **Student A (name, roll no.)** | The student who will **lead the planning and analysis** half (see the pair table above) | So the teacher knows who leads which chapters, and whom to ask first in the viva | Sita Gurung, roll 12 |
| **Student B (name, roll no.)** | The student who will **lead the data and screen design** half | Same reason, for Ch3.7–Ch5 | Ram Thapa, roll 27 |
| **Option number** | The number (1–8) from the options table, or "own idea" plus one line describing it | To check the two pairs chose different options | 1 — Savings and credit cooperative |
| **Organisation name and location** | The real name and where it is (tole, ward, city) | To check it is real, small enough and close enough to visit 3–4 times | Shree Fewa Saving & Credit Co-op, Ward 6, Pokhara |
| **Contact person and phone** | The person who agreed to help you: owner, manager or office head, with their post | You will interview this person. The teacher may call to confirm and to send the consent letter | Mr. Hari Paudel, Manager, 98460xxxxx |
| **How you know them** | Relative, neighbour, family friend, someone you met, or "visited and asked" | Shows you can really get in. Organisations you know personally say yes more easily and give more time | My uncle is a member; we met the manager on 12 Dec |
| **2–3 problems they have today** | Real problems **they told you** or that you **saw**: slow work, mistakes, lost papers, long queues, data written twice | Every system you design must solve these. They become the "problem statement" in Ch1 and you check them again in the conclusion | 1. Collector writes deposits in a notebook, so they are copied into the ledger again at night. 2. Overdue instalments are found only at month end. 3. The board report takes 2 days to make in Excel |
| **Teacher's approval** | Leave this empty. The teacher signs it, or writes what to change | Only approved choices can start Lab Day 1 | — |

**Before you write the form:** visit or phone the organisation at least once and ask *"What takes the
most time? What goes wrong most often?"*. Their answers fill the "problems" row. A form with problems
you invented, such as "they have no website", is sent back.

---|---|
| Student A (name, roll no.) | |
| Student B (name, roll no.) | |
| Option number | |
| Organisation name and location | |
| Contact person and phone | |
| How you know them | |
| 2–3 problems they have today (e.g. "loan instalments are written by hand and often missed") | |
| Teacher's approval | |

---

## 3. The tools (all free, Windows and Mac)

Install them at home **before Lab Day 1** and check that each one opens.

| Tool | What it does | Used in |
|---|---|---|
| **ProjectLibre** | Plans a project: tasks, timeline (Gantt chart), critical path, costs | Lab Day 1 |
| **LibreOffice Calc** (or Excel) | Spreadsheet for money calculations and decision tables | Lab Days 2, 4 |
| **Google Forms** | Online questionnaire | Lab Day 3 |
| **draw.io** (diagrams.net) | Draws all diagrams: DFD, E-R, UML | Lab Days 3, 4, 6 |
| **XAMPP** (Windows) / **MAMP** (Mac) | Runs MySQL + phpMyAdmin, to build real database tables | Lab Day 5 |
| **Penpot** (in the browser; Figma free also fine) | Draws screens and makes a clickable prototype | Lab Day 5 |

The click-by-click steps for every lab, including installing the tools, are in **`IT242_Lab_Manual.md`**.
Find the lab number there when you need to know *which button to press*. This guide tells you *what* to
make and *why*.

---

## 4. Lab by lab: what you make, why, and where it goes in your project

Your final project report has 6 chapters:

| Chapter | Contents |
|---|---|
| **Ch1 Introduction** | Your organisation and its problem |
| **Ch2 Planning** | Should we build it, and how long and how much will it take? |
| **Ch3 Analysis** | How does the organisation work, and what does it need? |
| **Ch4 Design** | Database, forms, reports, screens |
| **Ch5 UML** | The same system drawn in object-oriented diagrams |
| **Ch6 Conclusion** | What you found, what is next |

Every lab below says which part of the report it fills.

### Before Lab Day 1 (pre-work) — Lab 1: Get ready
- **You do:** install the tools, form your pair, choose your option and organisation, and visit or phone them once.
- **You make:** a **1-page organisation profile** covering its name, location, what it does, its size and staff, how it works today (paper, Excel?), and its main problems.
- **Why:** you cannot design a system for a place you do not know. The profile shows the organisation is real and that you have spoken to them.
- **Goes into:** **Ch1 Introduction** (organisation profile). The consent letter goes into the appendix.

### Lab Day 1 (after Unit 2) — Labs 2, 3, 4: Plan the project in ProjectLibre
- **In class:** we enter the 10 SIS project activities (A–J) with their durations. We link them in order and get the Gantt chart, then find the **critical path**: A-B-C-E-H-J = **38 weeks**.
- **You make (for your organisation):**
  - a list of 8–12 project activities with durations (o, m, p estimates);
  - a **Gantt chart**;
  - the **critical path** and slack;
  - homework (Lab 4): add people and costs, save a **baseline**, and show one tracking update.
- **Why:** before building any system, a manager must know *what work* is involved, *how long* it takes, *which tasks cannot be late*, and *how much* it costs. This is what you learned in Unit 2, now done with real software.
- **Goes into:** **Ch2 Planning**, under "project schedule and cost". Your total cost is also used on Lab Day 2.

### Lab Day 2 (after Unit 4) — Lab 5: Is it worth it? (feasibility in a spreadsheet)
- **In class:** we calculate whether the SIS is worth the money. NPV = +NPR 2,32,560, ROI = 5.39%, and break-even ≈ 4.53 years. We also compare options with a **weighted scoring** table.
- **You make:** one spreadsheet for your organisation with the cost (from Lab Day 1) and the yearly benefits (time saved, fewer mistakes, less paper). It works out **NPV, ROI and break-even**, plus a weighted-scoring table.
- **Why:** an organisation only pays for a system if it gives more than it costs. Numbers make that case, not opinions.
- **Goes into:** **Ch2 Planning**, under "project selection" and "economic feasibility".

### Lab Day 3 (after Unit 5) — Labs 6, 7, 8: Find out how they work and draw it (DFDs)
- **In class:** we draw the SIS **context diagram**, then the **level-0 DFD**, then a **level-1 DFD** of one process, and check that they balance.
- **You make:**
  - homework (Lab 6), done *first*: interview 2–3 staff, make a short **Google Form** questionnaire (aim for 15+ responses from customers or members), and collect blank forms and receipts. Write down what you found.
  - a **context diagram**, a **level-0 DFD** and a **level-1 DFD** of your most important process.
- **Why:** you cannot design a system until you know exactly what data comes in, what is done with it and what goes out. Interviews give you the facts, and DFDs show them as a picture everyone can check.
- **Goes into:** **Ch3 Analysis**, under "requirements gathering and findings" plus the three DFDs. Your interview notes and form go into the appendix.

### Lab Day 4 (after Unit 5b) — Labs 9, 10: Rules and data (decision table, E-R diagram)
- **In class:** we turn the SIS exam-form rule into a **decision table** (16 rules reduced to 5). Then we draw the SIS **E-R diagram** in draw.io.
- **You make:**
  - one **decision table** for a real rule at your organisation (e.g. "approve a loan?", "can this medicine be sold?");
  - an **E-R diagram** with 6–10 entities, their attributes, and correct relationships (1:1, 1:M, M:N).
- **Why:** business rules with many "ifs" are easy to get wrong in words, and a decision table checks every case. The E-R diagram shows *what data* the system must store. It is the plan for the database.
- **Goes into:** **Ch3 Analysis**, under "decision tables" and "E-R diagram".

### Lab Day 5 (after Unit 6) — Labs 11, 12, 13: Design the database and the screens
- **In class:** we turn the SIS E-R diagram into **normalized tables (3NF)** and build them in **MySQL (phpMyAdmin)**.
- **You make:**
  - your tables in 3NF, built in MySQL with primary and foreign keys and a few sample rows, plus a screenshot of the designer view;
  - homework (Labs 12, 13): one data-entry **form** design (before and after you improve it), one **report** layout, a **screen-flow (dialogue) diagram**, and a small **clickable prototype** in Penpot.
- **Why:** this is the *design* part, how the system will actually store data and look to the user. Building the tables proves your E-R diagram works. The prototype lets the organisation "try" the system before anyone codes it.
- **Goes into:** **Ch4 Design**, under database design, forms and reports, and interface and dialogue.

### During Unit 7 — Bonus Lab (optional): build one module
- **Everyone:** put Labs 1–13 into your report draft, Ch1 to Ch4. Fix anything the teacher marked.
- **Bonus, for pairs who want extra credit:**
  - **In class or as a handout:** the teacher runs a small working **fee-payment module** for Model College, written in **PHP + MySQL** on the tables from Lab Day 5. It has a list of dues, a payment form that checks the rules, a printed receipt and a report.
  - **You make:** one similar module for your organisation (e.g. "record a deposit" for a cooperative, "book a slot" for futsal). It has one form, one list and one output page. You also write **8–10 test cases** in a table (input → expected result → actual result → pass/fail).
  - **Why:** Unit 7 is about *implementation*: coding and testing. Building one piece shows you how your E-R diagram, tables, form design and rules turn into a real program. The tests show it works.
  - **Goes into:** an extra **Ch6 Implementation and testing**. Your conclusion then becomes Ch7.
  - Step-by-step instructions are in the Lab Manual's **Bonus Lab** section.

### Lab Day 6 (after Unit 8) — Labs 14, 15: UML diagrams
- **In class:** we draw the SIS **use-case diagram**, an **activity diagram**, a **class diagram** and a **sequence diagram**. We also show the **state diagram** briefly.
- **You make:** the same five diagrams for your system, plus one written **use-case description** (steps of one use case).
- **Why:** UML is how most software teams describe a system today. It shows the same system from an *object-oriented* view: who uses it, what objects it has, and how they talk to each other.
- **Goes into:** **Ch5 UML models**.

### Lab Day 7 (end of semester) — Lab 16: Present and defend
- **You do:** finish the report (add Ch6 Conclusion and front pages), print it, and give a **10-minute pair presentation**, with both students speaking. Then answer **viva** questions.
- **Why:** this proves the work is yours. If you drew a diagram yourself, you can explain it.

---

## 5. Each lab's output at a glance

| When | Lab | What you hand in for your organisation | Report part |
|---|---|---|---|
| Pre-work | 1 | Organisation profile, signed consent letter | Ch1, Appendix |
| Day 1 | 2–4 | Gantt chart, critical path, costed baseline plan | Ch2 |
| Day 2 | 5 | NPV / ROI / break-even sheet, weighted scoring | Ch2 |
| Day 3 | 6–8 | Interview notes, questionnaire results, context + level-0 + level-1 DFDs | Ch3 |
| Day 4 | 9–10 | Decision table, E-R diagram | Ch3 |
| Day 5 | 11–13 | MySQL tables (3NF), form + report designs, screen flow, prototype | Ch4 |
| Unit 7 (bonus) | Bonus | One working module (PHP + MySQL) + 8–10 test cases | Ch6 (bonus) |
| Day 6 | 14–15 | Use case + description, activity, class, sequence, state diagrams | Ch5 |
| Day 7 | 16 | Printed report, presentation, viva | Whole report |

---

## 6. How to save your work (do this every time)

- Make one folder per lab: `L01`, `L02`, … `L16`.
- In each folder keep:
  1. the **file** you made (`.pod`, `.ods`/`.xlsx`, `.drawio`, `.sql`, Penpot link);
  2. a **screenshot** of the class example (Model College) **and** of your own organisation's version;
  3. **two lines in your own words**: what this shows and what you learned.
- Screenshot: **Windows + Shift + S** on Windows, **Cmd + Shift + 4** on Mac.
- Take screenshots **as you go**. Recreating them at the end of the semester never works.
- Bring your laptop and your folder to every lab day for the sign-off.

---

## 7. How you are marked

| Part | Marks | What it checks |
|---|---|---|
| Lab work and project report (printed) | 50% | Every lab done, correct diagrams, your organisation's report complete |
| Viva (presentation + questions) | 40% | **You can explain your own work.** You may be asked to change a diagram on the spot (e.g. "this task now takes 2 weeks longer — what happens?") |
| Regularity and sign-offs | 10% | Work shown on each lab day, not all at the end |
| **Bonus lab (optional)** | up to +5 | Working module + honest tests. Can make up marks lost elsewhere in the lab work, but never takes you above the maximum |

### Rules that cost marks
- **Copying:** a diagram pasted from the lecture slides or from the other pair gets **zero**. Draw everything yourself in the tool.
- **Model College numbers in your report:** Model College is only the class example. Your report must be about *your* organisation.
- **Real personal data:** never copy real names, phone numbers or account details from the organisation. Use blank forms and invent sample rows labelled "sample data".
- **Late work:** each lab's work is checked at the **next** lab day. If you miss one, the next one becomes twice as hard.

---

## 8. Quick questions

- **Do we need to write code?** No. The only required typing is the SQL for your tables (Lab Day 5), and the Lab Manual gives you the pattern. Coding is only in the **optional** Bonus Lab.
- **What if the organisation stops helping us?** Tell the teacher immediately. You may continue with what you already collected.
- **What if a tool will not install?** Use the browser version: `app.diagrams.net` for draw.io, Google Sheets for Calc. ProjectLibre's fallback is GanttProject. On a Mac, use MAMP, not XAMPP.
- **We missed a lab day. What now?** Do that lab from the Lab Manual at home, and show it at the next lab day.
- **Can both of us draw the same diagram?** Split the drawing as in the pair table, but sit together and check each other's work. Both of you must be able to explain every diagram.
- **Where do I see a finished example?** `IT242_Sample_Project_Report.md` is a full report for Model College. Use it to see what "done" looks like, but do not copy from it.
