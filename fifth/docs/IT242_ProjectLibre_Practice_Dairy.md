# IT 242 — ProjectLibre Practice Project: Seti Dairy Cooperative
### Milk Collection & Farmer Payment System · from the problem to a tracked plan

This is one complete project, worked from start to finish with all the data filled in. It practises the
same skills as Labs 2–4, on an organisation that is **not** one of the 8 lab options. Seti Dairy and all
its figures are invented sample data.

**The order matters.** Plan on paper first, and open ProjectLibre only in Part B:

problem → requirements → tasks (WBS) → dependencies → predecessors → PERT durations → Gantt chart →
resources and cost → baseline → tracking

> Menu names are from **ProjectLibre 1.9.8**. Other versions may differ slightly.
> Costs show as **$** because ProjectLibre uses the computer's own currency symbol. **Read $ as NPR.**

---

## Key words

| Word | Plain meaning | Example in this project |
|---|---|---|
| **WBS** (Work Breakdown Structure) | The work split into deliverables, then tasks | `3 Design` splits into C and D |
| **PERT** | A duration worked out from three guesses | F: (3 + 4×4 + 11) ÷ 6 = 5 weeks |
| **Predecessor** | The task another task depends on | B is the predecessor of C |
| **Successor** | The task that depends on it | C is a successor of B |
| **Calendar** | Which days and hours count as work | Monday–Friday, 8 hours a day |
| **Slack** | How late a task can be without delaying the project | D can be 1 week late |
| **Critical path** | The longest chain of linked tasks; it sets the project length | A-B-C-E-H-J, 19 weeks |
| **Baseline** | A frozen copy of the approved plan | Go-live on 14 May 2027 |

---

## Part A — Plan on paper

### Step 1. Analyse the problem
About 400 farmers bring milk twice a day to 3 collection centres. Staff write the litres and fat % in
paper registers. Every 15 days the secretary works out each farmer's payment by hand from a rate chart
based on fat and SNF (solids-not-fat). **Result:** wrong amounts and late payments.

### Step 2. Get the requirements
Ask the secretary, the centre staff and some farmers. The system must:

- register farmers;
- record litres, fat and SNF at each collection;
- calculate the price from the rate chart;
- produce the 15-day payment list and reports.

### Step 3. Write down the tasks (WBS)
Ask: "What work will deliver these requirements?" Group the answers under deliverables.

| Deliverable | Tasks |
|---|---|
| 1 Project management | A Initiate & plan project |
| 2 Requirements | B Requirements study |
| 3 Design | C Database & system design · D UI design & prototype |
| 4 Development | E Milk collection & rate module · F Farmer payment & reports |
| 5 Data entry | G Digitise farmer ledgers |
| 6 Testing | H Integration & testing |
| 7 Training & go-live | I Train centre staff · J Install & go-live |

### Step 4. Decide the dependencies
There are four types. In each row, A is the predecessor and B is the successor.

| Type | Meaning | Dairy example |
|---|---|---|
| **FS** Finish-Start | B starts after A finishes | Design finishes, then coding starts |
| **SS** Start-Start | B can start once A starts | Once coding starts, the user manual can start |
| **FF** Finish-Finish | B can finish only after A finishes | The manual finishes only after coding finishes |
| **SF** Start-Finish (rare) | B can finish only after A starts | The paper register stops only after the new system starts |

This plan uses only **FS**, the most common type.

### Step 5. Write the predecessors

| Task | Predecessors | Why |
|---|---|---|
| A | — | It is the first task |
| B | A | Needs an approved plan |
| C | B | Needs the requirements |
| D | B | Needs the requirements |
| E | C, D | Needs the tables and the screens |
| F | C | Needs the tables |
| G | B | Needs to know which data to keep |
| H | E, F | Needs both modules |
| I | E | Staff are trained on the milk module |
| J | G, H, I | Needs the data, a tested system and trained staff |

### Step 6. Estimate durations with PERT
**te = (o + 4m + p) ÷ 6**, where o = optimistic, m = most likely, p = pessimistic, all in weeks.

| Task | o | m | p | Working | te (weeks) |
|---|---|---|---|---|---|
| A | 1 | 2 | 3 | 12 ÷ 6 | **2** |
| B | 3 | 4 | 5 | 24 ÷ 6 | **4** |
| C | 2 | 3 | 4 | 18 ÷ 6 | **3** |
| D | 1 | 2 | 3 | 12 ÷ 6 | **2** |
| E | 4 | 6 | 8 | 36 ÷ 6 | **6** |
| F | 3 | 4 | 11 | 30 ÷ 6 | **5** |
| G | 2 | 3 | 4 | 18 ÷ 6 | **3** |
| H | 2 | 3 | 4 | 18 ÷ 6 | **3** |
| I | 1 | 2 | 3 | 12 ÷ 6 | **2** |
| J | 1 | 1 | 1 | 6 ÷ 6 | **1** |

All the work adds up to **31 weeks**.

### Step 7. Find the critical path by hand

1. **Forward pass (A to J):** ES = the **largest** EF among the predecessors (0 for A). EF = ES + duration.
2. **Backward pass (J to A):** LF = the **smallest** LS among the successors (for J, its own EF).
   LS = LF − duration.
3. **Slack** = LS − ES. Tasks with 0 slack are critical.

| Task | Duration | ES | EF | LS | LF | Slack |
|---|---|---|---|---|---|---|
| A | 2 | 0 | 2 | 0 | 2 | **0** |
| B | 4 | 2 | 6 | 2 | 6 | **0** |
| C | 3 | 6 | 9 | 6 | 9 | **0** |
| D | 2 | 6 | 8 | 7 | 9 | 1 |
| E | 6 | 9 | 15 | 9 | 15 | **0** |
| F | 5 | 9 | 14 | 10 | 15 | 1 |
| G | 3 | 6 | 9 | 15 | 18 | 9 |
| H | 3 | 15 | 18 | 15 | 18 | **0** |
| I | 2 | 15 | 17 | 16 | 18 | 1 |
| J | 1 | 18 | 19 | 18 | 19 | **0** |

**Critical path: A → B → C → E → H → J = 2 + 4 + 3 + 6 + 3 + 1 = 19 weeks.** This is less than 31 weeks
because some tasks run at the same time.

---

## Part B — Set up ProjectLibre

### Step 8. Create the project
**File → New**

| Field | Value |
|---|---|
| Project Name | `Seti Dairy MCS` |
| Manager | your name |
| Start Date | **4 January 2027** (a Monday; use the date picker) |
| Forward scheduled | ticked |

### Step 9. Make a new calendar
1. **File → Calendar → New...**
2. Name: `Dairy Office`.
3. Choose **Make a copy of the calendar** → **Standard** → **OK**.
4. Check that **For:** now shows `Dairy Office`, so you do not edit Standard by mistake.

### Step 10. Set the working time
Select a day first, then choose one of three options:

| Option | Meaning | Example |
|---|---|---|
| **Use default** | Follow the normal rule; also undoes a change | Put 14 April back to a working day |
| **Non-working time** | Nobody works; tasks skip the day | 14 April 2027, Nepali New Year |
| **Non-default working time** | People work, at hours you type | Monday, 9:00–13:00 and 14:00–18:00 |

A **weekday heading** changes every such day. A **single date** changes only that day.

1. Click the **Monday** heading → **Non-default working time**.
2. First row: `9:00` to `13:00`. Second row: `14:00` to `18:00`. Clear any other rows.
3. Repeat for Tuesday to Friday. Leave Saturday and Sunday non-working.
4. Click **Options...** and check **8** hours per day and **40** hours per week, so `1w` = 5 working days.
5. Click **OK**.

### Step 11. Apply the calendar
**File → Information** → **Base Calendar** → `Dairy Office`. Creating a calendar does not apply it; this
step does.

---

## Part C — Build the schedule

### Step 12. Type the rows
Type names and durations in exactly this order. Leave summary durations blank. Add the predecessors in
Step 14.

| Row | Name | Duration | Predecessors |
|---|---|---|---|
| 1 | **1 Project management** | | |
| 2 | A Initiate & plan project | 2w | |
| 3 | **2 Requirements** | | |
| 4 | B Requirements study | 4w | 2 |
| 5 | **3 Design** | | |
| 6 | C Database & system design | 3w | 4 |
| 7 | D UI design & prototype | 2w | 4 |
| 8 | **4 Development** | | |
| 9 | E Milk collection & rate module | 6w | 6;7 |
| 10 | F Farmer payment & reports | 5w | 6 |
| 11 | **5 Data entry** | | |
| 12 | G Digitise farmer ledgers | 3w | 4 |
| 13 | **6 Testing** | | |
| 14 | H Integration & testing | 3w | 9;10 |
| 15 | **7 Training & go-live** | | |
| 16 | I Train centre staff | 2w | 9 |
| 17 | J Install & go-live | 1w | 12;14;16 |
| 18 | Go-live | 0 | 17 |

### Step 13. Indent the tasks
Select each row that is not bold in the table and click **Task → Indent**. The 7 summary rows turn bold.
Check the tree in **Task → WBS**, then return to **Task → Gantt**.

**Check:** before linking, every task starts on 4 Jan 2027 and E finishes on 12 Feb 2027. This is not yet
a real schedule, because ProjectLibre does not know the order.

### Step 14. Type the predecessors
Use **row numbers**, not task letters, and never link summary rows. If `6;7` is rejected, use `6,7`. For
another link type, add its code after the number, such as `9SS`.

### Step 15. Check the critical path
Right-click a column heading → **Insert Column** → **Total Slack**. See the links in **Task → Network**.

| Check | Expected |
|---|---|
| Go-live | **14 May 2027** (end of week 19) |
| Critical tasks (slack 0) | A, B, C, E, H, J |
| Slack of D, F, I | 5 days each (1 week) |
| Slack of G | 45 days (9 weeks) |
| A finishes | 15 Jan 2027 |
| C finishes | 5 Mar 2027 |
| E finishes | 16 Apr 2027 |
| H finishes | 7 May 2027 |

### Step 16. Try three what-ifs
Undo each one before trying the next.

| Change | Result | Why |
|---|---|---|
| F = 7w | Go-live moves to **21 May 2027** | F is 2 weeks longer but has 1 week of slack: 2 − 1 = 1 week late |
| G = 12w | Go-live does not move | G is 9 weeks longer and has 9 weeks of slack |
| 14 Apr 2027 = Non-working time | Go-live moves to **17 May 2027** | The critical task E loses one working day |

---

## Part D — Resources and cost

### Step 17. Fill in the resource sheet
**Resource → Resources**. Type only the number for costs, such as `40000`.

| Name | Type | Max. Units | Standard Rate | Cost Per Use |
|---|---|---|---|---|
| Project manager | Work | 50% | $0 | $0 |
| Analyst | Work | 100% | $0 | $0 |
| Developer 1 | Work | 100% | $0 | $0 |
| Developer 2 | Work | 100% | $0 | $0 |
| Developer 3 | Work | 100% | $0 | $0 |
| Tester | Work | 100% | $0 | $0 |
| Data entry operator | Work | 100% | $0 | $0 |
| Coop secretary | Work | 25% | $0 | $0 |
| Planning & visits | Material | | $0 | $40,000 |
| Contract instalment | Material | | $0 | $150,000 |
| Ledger data entry | Material | | $0 | $40,000 |
| Training cost | Material | | $0 | $30,000 |
| Hardware | Material | | $0 | $160,000 |
| Installation | Material | | $0 | $30,000 |

Staff rates are 0 to keep the practice simple: their pay is treated as already covered by the contract,
the other cost items or the cooperative's own salaries.

### Step 18. Assign the resources
1. In the Gantt table, insert an **Effort Driven** column and untick it for A–J. This stops durations
   changing when you add or remove people.
2. Select a task → **Task → Assign Resources**. Use 1 unit for material items.

| Task | Resources | Task cost |
|---|---|---|
| A | Project manager 50%, Coop secretary 25%, Planning & visits | $40,000 |
| B | Analyst, Coop secretary 25%, Contract instalment | $150,000 |
| C | Developer 1, Contract instalment | $150,000 |
| D | Analyst | $0 |
| E | Developer 1, Developer 2, Contract instalment | $150,000 |
| F | Developer 3, Developer 2 (deliberate mistake, fixed in Step 20) | $0 |
| G | Data entry operator, Ledger data entry | $40,000 |
| H | Tester, Developer 1, Contract instalment | $150,000 |
| I | Analyst, Training cost | $30,000 |
| J | Developer 1, Hardware, Installation | $190,000 |
| **Total** | | **$900,000** |

### Step 19. Check the cost
Insert a **Cost** column and compare it with the table. If any duration changed, retype it.

### Step 20. Fix the over-allocation
E and F run at the same time, so Developer 2 is booked at 200%. See it in **Resource → Resource Usage**.
Remove Developer 2 from F. Check that F is still 5w and go-live is still 14 May 2027.

---

## Part E — Baseline and tracking

### Step 21. Save the baseline
1. **File → Save Baseline** → **Entire project** → **OK**.
2. **Save as** `DAIRY_baseline.pod`.
3. **Save as** `DAIRY_week12.pod`, and do the tracking in this second file.

### Step 22. Enter progress at the end of week 12 (26 March 2027)
Insert a **Percent Complete** column.

| Task | Duration | Percent Complete | What happened |
|---|---|---|---|
| A, B, D | no change | 100 | Finished on time |
| C | **4w** | 100 | The rate rules took an extra week |
| G | **4w** | 100 | A week late, covered by its slack |
| E | **7w** | 29 | Harder than expected; 2 of 7 weeks done |
| F | no change | 40 | 2 of 5 weeks done |

Do **not** save the baseline again. It changes only when the cooperative's board approves a new plan.

### Step 23. Compare the plan with the forecast
Insert a **Baseline Finish** column beside **Finish**.

| | Baseline | Forecast | Variance |
|---|---|---|---|
| Go-live | 14 May 2027 (week 19) | **28 May 2027 (week 21)** | **2 weeks late** |

One week comes from C and one from E. Both are on the critical path.

**The project manager's decision:** move Developer 3 from F to help E for a short time without using more
than F's slack, test the finished parts of E early, and tell the board now.

---

## If it goes wrong

| Problem | Likely cause | Fix |
|---|---|---|
| Finish dates do not match | Wrong start date or calendar | Check 4 Jan 2027 and Base Calendar = `Dairy Office` |
| `1w` is not 5 days | Hours in Options do not match the calendar | Set 8 per day and 40 per week |
| Go-live is not 14 May | A missing link | Check rows 9 (`6;7`), 14 (`9;10`) and 17 (`12;14;16`) |
| A duration changed after assigning | Effort Driven is ticked | Untick it and retype the duration |
| Total is not $900,000 | A cost item is missing or added twice | Compare each task with the Step 18 table |
| Baseline Finish is empty | The baseline was not saved | Open the plan from before tracking and repeat Step 21 |

## Quick answer key

| Item | Answer |
|---|---|
| Total work / project length | 31 weeks / **19 weeks** |
| Critical path | **A-B-C-E-H-J** |
| Slack | D, F, I = 1 week; G = 9 weeks |
| Total cost | **$900,000** (read as NPR 9,00,000) |
| Baseline go-live | **14 May 2027** |
| Week-12 forecast | **28 May 2027**, 2 weeks late |
