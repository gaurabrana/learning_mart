#!/usr/bin/env python3
"""IT242 (fifth) Unit 2 deck — Project Management (S7–S10), built to COURSE_MATERIAL_STANDARD.md
INCLUDING the §7A depth rule (comparison / concrete-example / scaffolding / payoff tables on the slide face).
Procedural unit → solved problems with every step shown (WBS, Gantt, PERT, CPM forward/backward pass,
critical path, what-if delay, PM-software lab, tracking, capstone). Self-contained & PDF-safe.
Imports fifth/deckkit.py (projector edition). Diagrams: build_unit2_images.py → images/s7_* … s10_*.
Running case: Model College SIS (FICTIONAL — CASE_BIBLE.md). Time unit for the SIS plan = weeks
(week 0 = 1 Shrawan 2083). The schedule numbers below are RE-COMPUTED and asserted here.
Run: /usr/bin/python3 build_unit2_pptx.py -> IT242_Unit2.pptx
"""
import math
from deckkit import *

# ------------------------------------------------------------ the one schedule model (must match images)
ACTS={"A":("Initiate & plan project",(2,3,4),[]),
      "B":("Requirements determination",(5,6,13),["A"]),
      "C":("Database & system design",(4,5,6),["B"]),
      "D":("UI design & prototype",(2,4,6),["B"]),
      "E":("Admission, Fees & Notices dev",(11,14,23),["C","D"]),
      "F":("Exam, Results & Portal dev",(9,12,15),["C"]),
      "G":("Data migration",(3,5,13),["C"]),
      "H":("Integration & system testing",(4,5,12),["E","F"]),
      "I":("User training",(2,3,4),["E"]),
      "J":("Install & go-live",(1,2,3),["G","H","I"])}
def te(o,r,p): return (o+4*r+p)/6
def cpm(d,preds):
    ES,EF={},{}
    for a in d: ES[a]=max([EF[x] for x in preds[a]],default=0); EF[a]=ES[a]+d[a]
    T=max(EF.values()); LS,LF={},{}
    succ={a:[b for b in d if a in preds[b]] for a in d}
    for a in reversed(list(d)):
        LF[a]=min([LS[s] for s in succ[a]],default=T); LS[a]=LF[a]-d[a]
    FS={a:min([ES[s] for s in succ[a]],default=T)-EF[a] for a in d}
    return ES,EF,LS,LF,{a:LS[a]-ES[a] for a in d},FS,T
PRED={a:v[2] for a,v in ACTS.items()}
DUR={a:int(te(*v[1])) for a,v in ACTS.items()}
assert all(te(*v[1])==DUR[a] for a,v in ACTS.items())
ES,EF,LS,LF,SL,FSL,T=cpm(DUR,PRED)
assert T==38 and [a for a in DUR if SL[a]==0]==list("ABCEHJ") and (SL["D"],SL["F"],SL["G"],SL["I"])==(1,3,15,3)
def _slip(a,k=3):
    d=dict(DUR); d[a]+=k; r=cpm(d,PRED); return r[-1],"-".join(x for x in d if r[4][x]==0)
assert _slip("D")==(40,"A-B-D-E-H-J") and _slip("F")[0]==38 and _slip("G")[0]==38 and _slip("I")[0]==38 and _slip("E")[0]==41
VAR=sum(((ACTS[a][1][2]-ACTS[a][1][0])/6)**2 for a in "ABCEHJ"); SD=math.sqrt(VAR)
assert abs(SD-2.81)<0.01
# capstone (biometric attendance add-on) + S9 mini network (days)
CAP={"P":((1,2,3),[]),"Q":((2,3,4),["P"]),"R":((2,3,10),["P"]),"S":((4,6,8),["Q"]),"T":((2,3,4),["Q","R"]),"U":((1,2,3),["S","T"])}
c=cpm({k:int(te(*v[0])) for k,v in CAP.items()},{k:v[1] for k,v in CAP.items()})
assert c[-1]==13 and [k for k in CAP if c[4][k]==0]==list("PQSU") and c[4]["R"]==2 and c[5]["R"]==0 and c[4]["T"]==2
m=cpm({"P1":4,"P2":3,"P3":3,"P4":1,"P5":1,"P6":1},{"P1":[],"P2":["P1"],"P3":["P2"],"P4":["P2"],"P5":["P4"],"P6":["P3","P5"]})
assert m[-1]==11 and m[4]["P4"]==1 and m[5]["P4"]==0 and m[5]["P5"]==1

# ------------------------------------------------------------ content-limit guards (projector edition)
_LONG=[]
def _lim(where,what,text,n):
    if len(text)>n: _LONG.append(f"{where} · {what}: {len(text)} > {n}")
def cu(kicker,heading,definition,mech,image,hook,timing=""):
    _lim(heading,"definition",definition,330); _lim(heading,"hook",hook,100); _lim(heading,"notes",timing,400)
    assert 3<=len(mech)<=4,heading
    for x in mech: _lim(heading,"mechanism",x,110)
    return concept_understand(kicker,heading,definition,mech,image,hook,timing)
def ca(kicker,heading,example,trap,exam,keys):
    _lim(heading,"example",example,420); _lim(heading,"trap",trap,340); _lim(heading,"exam",exam,560)
    return concept_apply(kicker,heading,example,trap,exam,keys)
def div(kicker,title,hook,timing):
    _lim(title,"divider hook",hook,420); _lim(title,"notes",timing,400); return add_divider(kicker,title,hook,timing)

CASE="Model College SIS (fictional running case)"

# ============================================================ FRONT
add_title("Unit 2 — Project Management",
          "IT 242: Software Design and Development  ·  BIM 5th Semester  ·  Sessions S7–S10 (4 lecture hours)  ·  + Lab practical 1",
          "Self-contained slides with depth: every concept grounded in comparison & concrete-example TABLES and solved problems. "
          "Running case: Model College Student Information System (fictional) — one 38-week plan used from WBS to CPM to software.")

add_outcomes("Unit 2 — Learning Outcomes","project management  ·  s7–s10",
    "By the end of this unit, you will be able to:",
    ["Define a project and project management, explain the triple constraint, and describe the project manager's role (S7)",
     "Describe the four PM phases — initiating, planning, executing, closing down — and the activities in each (S7)",
     "Build a work breakdown structure and draw a Gantt chart and a network diagram for a project (S8)",
     "Estimate durations with PERT, run a CPM forward/backward pass, find slack and the critical path, and analyse a delay (S9)",
     "Enter, schedule, resource, baseline and track a project plan in PM software such as ProjectLibre (S10 + Lab 1)"],
    "Unit 1 chose HOW to develop (waterfall, spiral, agile). Unit 2 manages the work: who does what, when, for how much. "
    "Unit 4 (Planning) then uses this to build the baseline project plan and test feasibility.")

add_roadmap("Unit 2 — Roadmap","Where each session fits (S7–S10)",
    ["S7  Project management, the project manager & the 4 PM phases",
     "S8  Work breakdown structure, Gantt charts & network diagrams",
     "S9  Scheduling: PERT estimates, CPM, slack & the critical path",
     "S10  Using PM software (ProjectLibre / MS Project) — Lab 1",
     "Capstone + cheat sheet + glossary + unit quiz"],
    ["Unit 1  Systems development environment (done)",
     "Unit 4  Planning (project selection, feasibility, baseline plan)",
     "Unit 5  Analysis (requirements, DFDs, E-R)",
     "Unit 6  Design (database, forms, interfaces)",
     "Unit 7  Implementation & maintenance",
     "Unit 8  Object-oriented development (UML)",
     "(The official syllabus has no Unit 3.)"],
    label="THIS UNIT  ·  S7–S10")

add_table_slide("Unit 2 · Running case","The project we will manage — Model College SIS (fictional)",
    ["Item","Detail"],
    [["Organisation","Model College, Lakeside Road, Pokhara — ~1,800 BIM/BBA/BBS students"],
     ["Product","Student Information System: Admission · Fees · Exam forms · Results · Notices/SMS · Parent portal"],
     ["Who builds it","Fewa Tech, Pokhara: project manager + Scrum team (Scrum Master, 4 developers, 1 tester)"],
     ["Customer side","Principal = sponsor; IT coordinator = Product Owner; clerk, accountant, exam chief = key users"],
     ["Budget","NPR 28 lakh one-time: Fewa Tech contract 20 L + server, data conversion, training, site prep, study"],
     ["Schedule","Start 1 Shrawan 2083 (mid-July 2026) · ~9 months · live before the next admission season"],
     ["Plan unit","WEEKS — week 0 = 1 Shrawan 2083; 10 activities A–J used all through this unit"]],
    widths=[1.4,5.0],
    note="One plan, many views: the same 10 activities become the WBS (S8), Gantt and network (S8), CPM (S9) and the ProjectLibre file (S10).")

# ============================================================ S7
div("Session 7 · Lecture hour 1 (of 4)","Project Management & the Project Manager",
    "1 Shrawan 2083. The principal of Model College approves a NPR 28-lakh SIS budget — NPR 20 lakh of it a contract with Fewa Tech: six modules, seven people, live before admissions. "
    "There are dozens of tasks, two organisations and one deadline. Who decides what happens in which week — and who notices in Mangsir that it is slipping?",
    "OPENING HOOK [~5 min]. Ask: 'Who has organised a college event that went late or over budget? Why?' Agenda: project & triple constraint → PM role → 4 phases → activities.")

cu("S7 · Concept 1 · [THEORY]","Project & Project Management",
    "A project is a planned, temporary set of related activities with a clear start, end and goal, done to produce a unique result. Project management is the controlled process of initiating, planning, executing and closing down a project so it delivers its scope on time and within budget.",
    ["Temporary & unique: the SIS is built once; running fees every month afterwards is OPERATIONS, not a project.",
     "Triple constraint: scope, time and cost are linked — change one and at least one other must move.",
     "Quality sits in the middle: squeeze all three corners and quality is what silently gives way.",
     "A project needs a sponsor, a manager, a team, a budget and an agreed definition of 'done'."],
    "s7_triple_constraint.png","Project = temporary + unique + goal. Scope, time, cost: pull one, the others move.",
    "~9 min. Use the triangle with SIS numbers. Ask students for one project and one operation from college life.")
add_examples_table("S7 · Concept 1 · examples","Project or ongoing operation? — and why it matters",
    ["Work","Project or operation?","Why","If you treat it wrongly…"],
    [["Building the SIS (Shrawan–Chaitra 2083)","Project","One-off, unique result, end date","No plan → never 'finished'"],
     ["Collecting fees every semester","Operation","Repeats forever, same steps","Run as a project → reinvented each time"],
     ["Migrating 1,800 records from Excel","Project","Happens once, then ends","Done ad hoc → duplicate/missing students"],
     ["Daily backup of the SIS database","Operation","Routine, never 'complete'","Seen as one-off → backups stop"],
     ["Adding a biometric attendance module","Project","New scope, budget, deadline","No scope control → creeps on forever"],
     ["eSewa launching a new 'Pay college fee' feature","Project","Unique feature, launch date","Missed launch, angry merchants"],
     ["NEA reading electricity meters monthly","Operation","Same cycle every month","—"]],
    widths=[2.6,1.5,2.0,2.4],
    note="Rule of thumb: if it has a finish line and produces something new, it is a project and needs a project manager.")
add_comparison_table("S7 · Concept 1 · trade-offs","The triple constraint in action — SIS decisions",
    ["Change requested","Scope","Time","Cost / quality effect"],
    [["Principal adds parent portal mid-project","↑ one module","+4–5 weeks","or +NPR ~3 lakh for extra developer"],
     ["Go-live 2 months earlier (Magh)","Same","−8 weeks","More people (cost ↑) or drop modules"],
     ["Budget cut to NPR 22 lakh","Fewer modules","Same","Notices/Portal pushed to phase 2"],
     ["Keep scope, time AND cost; skip testing","Same","Same","Quality ↓ — fee bugs after go-live"],
     ["One developer leaves in Poush","Same","+3 weeks","Or hire replacement (cost ↑)"],
     ["eSewa/Khalti integration dropped","↓ cash only","−2 weeks","Cheaper, but parents still queue"]],
    widths=[2.8,1.3,1.3,2.6],
    note="Every change request is a triangle question: which corner pays for it? The project manager makes that visible to the sponsor.")
ca("S7 · Concept 1 · [THEORY]","Project & Project Management",
    "Model College's SIS is a project: it starts on 1 Shrawan 2083, must finish by end of Chaitra (38 weeks), has a NPR 28-lakh budget and a fixed scope of six modules. Once live, issuing receipts every day is an operation run by the accountant. In Poush the principal asks for SMS alerts to parents 'at no extra cost, same date' — the PM shows that scope ↑ means time or cost ↑.",
    "\"A project is any piece of work.\" Routine, repeating work (fee collection, backups, payroll) is operations. A project is temporary and creates something unique. Treating a project like routine work means nobody plans its end; treating operations like a project wastes effort re-planning the same thing.",
    "A project is a planned, temporary undertaking of related activities with a defined start, end and goal, producing a unique result. Project management is the controlled process of initiating, planning, executing and closing down a project so that it delivers the agreed scope on time and within budget. Scope, time and cost form the triple constraint: changing one forces a change in at least one other, or quality suffers.",
    "project · operations · project management · triple constraint · scope · time · cost · quality · sponsor")

cu("S7 · Concept 2 · [THEORY]","The Project Manager",
    "The project manager is the person responsible for initiating, planning, executing and closing down a project. He or she plans the work, gets the resources, keeps the team moving, talks to the customer, and is accountable for delivering the scope on time and within budget.",
    ["Leadership & team management: assign work, motivate, settle conflicts between people.",
     "Customer relations: keep the sponsor and users informed; manage their expectations.",
     "Technical problem solving: understand the system well enough to judge options and risks.",
     "Risk & change management: spot what could go wrong; control every change to scope."],
    None,"The PM is the project's air-traffic controller: doesn't fly the planes, keeps them from crashing.",
    "~8 min. Stress that a PM is accountable for outcome, not for writing code.")
add_table_slide("S7 · Concept 2 · scaffolding","Project manager skills (Valacich & George) — with SIS tasks",
    ["Skill","What it means","SIS task that needs it"],
    [["Leadership","Influence people to work toward the goal","Keep 4 developers focused through Dashain–Tihar"],
     ["Management","Get and use resources well","Book the college server room for migration week"],
     ["Customer relations","Work closely with the client","Monthly demo + status note to the principal"],
     ["Technical problem solving","Design & judge technical options","Choose eSewa merchant API vs bank gateway"],
     ["Conflict management","Resolve disagreements","Accountant vs exam chief on the 'dues' rule"],
     ["Team management","Communicate, reward, coordinate","Daily scrum; recognise the tester's bug finds"],
     ["Risk & change management","Identify, assess and control risks & change","Change request: SMS alerts added in Poush"]],
    widths=[1.7,2.6,3.6])
add_comparison_table("S7 · Concept 2 · comparison","Who's who — PM vs analyst vs Scrum roles vs sponsor",
    ["Role","Main question","Accountable for","Model College SIS"],
    [["Sponsor","Is it worth the money?","Funding, final approval","Principal"],
     ["Project manager","On time, in budget, in scope?","Plan, schedule, budget, risk","Fewa Tech's project manager"],
     ["Systems analyst","What must it do & how?","Requirements & design specs","Analyst at Fewa Tech"],
     ["Product Owner (Scrum)","Which feature is most valuable next?","Ranked product backlog","College IT coordinator"],
     ["Scrum Master","Is the team working smoothly?","Scrum process, removing blockers","Fewa Tech senior developer"],
     ["Developers / tester","How do we build & test this?","Working, tested increments","4 developers + 1 tester"]],
    widths=[1.6,2.2,2.2,2.2],
    note="Scrum has no 'project manager' role inside a sprint, but a contract project still needs someone accountable for overall schedule and budget.")
ca("S7 · Concept 2 · [THEORY]","The Project Manager",
    "In Kartik, Fewa Tech's PM sees the eSewa merchant approval is 3 weeks late. She doesn't write code: she tells the principal early, moves a developer to the Exam module meanwhile, and logs the risk. In Poush, when the principal asks for SMS alerts, she writes a change request showing +2 weeks or +NPR 1.5 lakh and lets the sponsor choose.",
    "\"The project manager is just the best programmer\" or \"agile projects don't need a PM.\" PM is a management and communication job, not a coding job. In Scrum the team self-organises inside each sprint, but someone must still own the contract-level schedule, budget, risks and reporting to the sponsor.",
    "A project manager is the person responsible for initiating, planning, executing and closing down a project, and accountable for delivering its scope on time and within budget. The role needs leadership, management of resources, customer relations, technical problem-solving, conflict and team management, and risk and change management skills. The PM coordinates analysts, developers and users rather than doing all the technical work.",
    "project manager · sponsor · stakeholder · risk management · change management · Scrum Master · Product Owner")

cu("S7 · Concept 3 · [THEORY]","The Four Phases of Project Management",
    "Valacich & George divide project management into four phases: initiating (set the project up), planning (decide what, who, when, how much), executing (do the planned work and control it) and closing down (finish, hand over and learn). Each phase ends with a deliverable.",
    ["Initiating → project charter & initiation plan: team, customer link, PM workbook.",
     "Planning → baseline project plan: scope, WBS, estimates, schedule, budget, risks.",
     "Executing → the system itself, plus status reports and controlled changes.",
     "Closing down → signed acceptance, closed contract, post-project review."],
    "s7_pm_phases.png","I-P-E-C: Initiate, Plan, Execute, Close — 'I Plan Every Closing'.",
    "~9 min. Walk the 4 phases with SIS week numbers. Point out monitoring runs all through executing.")
add_comparison_table("S7 · Concept 3 · comparison","The four phases side by side",
    ["Phase","Key question","Main deliverable","SIS (weeks from 1 Shrawan)"],
    [["1 Initiating","Are we set up to start?","Charter, initiation plan, PM workbook","Wk 0–1: team named, kickoff with principal"],
     ["2 Planning","What, who, when, how much?","Baseline project plan","Wk 1–3: WBS, 38-wk schedule, NPR 28 L cost plan"],
     ["3 Executing","Is the work done to plan?","Working system + status reports","Wk 3–38: design, build, test, train, go-live"],
     ["4 Closing down","Is it finished and accepted?","Acceptance, closed contract, review","Wk 38+: go-live sign-off, lessons learned"]],
    widths=[1.5,2.0,2.4,3.0],
    note="Activity A in our schedule ('Initiate & plan project', 3 weeks) covers phases 1 and 2; activities B–J are executed in phase 3.")
add_examples_table("S7 · Concept 3 · classify","Which phase is this? — SIS tasks sorted",
    ["SIS task","Phase","Why"],
    [["Principal names Fewa Tech PM and IT coordinator as contacts","Initiating","Setting up team & customer link"],
     ["Breaking the SIS into a WBS of 20 work packages","Planning","Defining scope & tasks"],
     ["Estimating Fees module at 11/14/23 weeks (PERT)","Planning","Estimating durations"],
     ["Weekly status meeting: Exam module 2 weeks behind","Executing","Monitoring progress vs plan"],
     ["Approving the SMS-alert change request","Executing","Managing change"],
     ["Final payment released after acceptance test","Closing down","Closing the contract"],
     ["Meeting: 'what would we do differently next time?'","Closing down","Post-project review"],
     ["Writing the risk list (eSewa delay, staff leave)","Planning","Identifying & assessing risk"]],
    widths=[4.0,1.5,2.6])
ca("S7 · Concept 3 · [THEORY]","The Four Phases of Project Management",
    "SIS: initiating in week 0–1 (PM and IT coordinator named, kickoff meeting); planning by week 3 (WBS, 38-week schedule, budget, risk list → baseline project plan signed by the principal); executing weeks 3–38 (requirements, design, sprints, testing, training — with weekly status and change control); closing down after go-live (acceptance sign-off, final payment, lessons-learned review).",
    "\"The phases happen once, strictly in order, and planning stops when executing starts.\" Monitoring and re-planning continue all through executing: when the Exam module slips, the plan is updated. And closing down is often skipped — then the contract stays open and nobody records the lessons.",
    "Project management has four phases. Initiating establishes the project: team, customer relationship, initiation plan, management procedures and project workbook. Planning defines scope, divides work into tasks, estimates resources, builds the schedule, budget, risk and communication plans — producing the baseline project plan. Executing carries out that plan while monitoring progress, managing change and reporting status. Closing down ends the project: acceptance, contract closure and a post-project review.",
    "initiating · planning · executing · closing down · project charter · baseline project plan · post-project review")

cu("S7 · Concept 4 · [THEORY]","Inside the Phases — Key PM Activities",
    "Each phase is a checklist of concrete activities. Valacich & George list them: initiating sets up the team and workbook; planning has about ten activities ending in the baseline plan; executing runs and controls the plan; closing down ends the work, the contract and the team.",
    ["Planning activities: scope, WBS, estimates, schedule, communication plan, standards, risks, budget, SOW.",
     "Statement of work (SOW): short document telling the customer what will be delivered, when, for how much.",
     "Executing activities: execute plan, monitor progress, manage changes, keep workbook, report status.",
     "Closing activities: close down the project, post-project reviews, close the customer contract."],
    None,"Planning ends in a SIGNED plan; executing compares reality with it every week.",
    "~8 min. Use the two tables; ask which activity students would most likely skip and what happens.")
add_table_slide("S7 · Concept 4 · scaffolding","Planning-phase activities — what each produces for the SIS",
    ["Planning activity","Produces","SIS example"],
    [["Describe scope, alternatives, feasibility","Scope statement","6 modules; buy-vs-build considered"],
     ["Divide the project into tasks","WBS (S8)","7 deliverables → 20 work packages"],
     ["Estimate resources & durations","Estimates (PERT, S9)","E: 11 / 14 / 23 weeks → 15"],
     ["Develop the schedule","Gantt + network (S8–S9)","38 weeks; critical path A-B-C-E-H-J"],
     ["Develop a communication plan","Who hears what, when","Fortnightly demo; monthly note to principal"],
     ["Set standards & procedures","Templates, tools, rules","Git, coding standard, ProjectLibre file"],
     ["Identify & assess risk","Risk list","eSewa approval delay; Dashain staff leave"],
     ["Create a preliminary budget","Cost by WBS (S10)","NPR 28 lakh one-time (contract 20 L)"],
     ["Develop a statement of work","SOW for the customer","2-page SOW signed by principal"],
     ["Set a baseline project plan","The approved plan","Frozen in ProjectLibre in week 3"]],
    widths=[2.6,2.0,3.2])
add_examples_table("S7 · Concept 4 · examples","Executing & closing activities — and what happens if you skip them",
    ["Activity (phase)","SIS example","If skipped →"],
    [["Monitor progress vs baseline (Exec.)","Weekly check: E is 20% done, plan says 33%","Slip found only in Falgun — too late"],
     ["Manage changes (Exec.)","SMS-alert request costed before 'yes'","Scope creep; go-live drifts to Jestha"],
     ["Maintain the project workbook (Exec.)","All plans, minutes, decisions in one folder","Nobody knows why a decision was made"],
     ["Communicate status (Exec.)","Monthly 1-page note to the principal","Sponsor surprised → trust lost"],
     ["Close down the project (Close)","Hand over code, docs, passwords to college","College can't maintain the system"],
     ["Post-project review (Close)","'Start eSewa approval in week 1 next time'","Same mistakes on the next project"],
     ["Close customer contract (Close)","Acceptance signed; final payment released","Disputes; Fewa Tech unpaid for months"]],
    widths=[2.6,3.0,2.6])
ca("S7 · Concept 4 · [THEORY]","Inside the Phases — Key PM Activities",
    "Planning the SIS, the PM produces a 2-page statement of work for the principal: 'Six modules, live by end of Chaitra 2083, contract NPR 20 lakh, paid in 4 instalments tied to milestones.' Executing, she keeps a project workbook (shared folder) and sends a monthly status note. Closing, she runs a review: 'Start eSewa merchant approval in week 1 next time — it took 7 weeks.'",
    "\"Planning = drawing a Gantt chart.\" The schedule is one of about ten planning activities. A plan without scope, risks, communication plan, budget and SOW is just a pretty bar chart — and nobody has agreed to it.",
    "Initiating: establish the initiation team, customer relationship, initiation plan, management procedures and project workbook. Planning: describe scope and feasibility, divide the project into tasks (WBS), estimate resources, develop the schedule, communication plan, standards, identify and assess risk, preliminary budget, statement of work, and baseline plan. Executing: execute the plan, monitor progress, manage changes, maintain the workbook, communicate status. Closing: close the project, post-project review, close the contract.",
    "statement of work (SOW) · project workbook · communication plan · risk assessment · change control · baseline")

add_activity("S7 — 'Pay for the parent portal'  ·  ~5 min",
    ["It is Poush (week 22). The principal asks Fewa Tech to add a full parent portal with marks and fee dues — 'same go-live date, same budget'.",
     "In pairs: use the triple constraint. Write THREE options the PM could offer (each one moves a different corner).",
     "For each option, name the phase and PM activity that handles it (hint: executing → manage changes).",
     "Share one option per pair (2 min)."],
    "(1) Scope: keep budget & date, move the portal to phase 2 after go-live. (2) Time: add it, go-live slips ~5 weeks (into Baisakh). (3) Cost: add a 5th developer (+~NPR 3 lakh) to keep the date. Saying 'yes to all' silently cuts quality/testing. Handled by change management in executing.",
    "ACTIVITY [~5 min].")
add_quiz("S7 — Quick Check  ·  ~5 min",
    [("Q1.  Which is a PROJECT rather than an operation?","q"),
     ("a) daily fee collection   b) ✅ migrating student records to the new SIS   c) weekly backups   d) monthly payroll","a"),
     ("     Why: migration happens once, ends, and produces a unique result.","o"),
     ("Q2.  The deliverable of the planning phase is the:","q"),
     ("a) charter   b) ✅ baseline project plan   c) post-project review   d) working system","a"),
     ("Q3.  The principal adds a module but keeps the date and budget. By the triple constraint, what is at risk?","q"),
     ("a) nothing   b) ✅ quality (or the plan fails)   c) only scope   d) the sponsor","a"),
     ("Q4.  'Close the customer contract' belongs to:","q"),
     ("a) initiating   b) planning   c) executing   d) ✅ closing down","a"),
     ("Discussion: in a Scrum project, who plays which parts of the 'project manager' role?","o")],
    "QUIZ [~5 min].")
add_summary("S7 · Summary  ·  [~2 min]",
    ["A project is temporary, unique and goal-bound; scope, time and cost form a triple constraint around quality.",
     "The project manager is accountable for delivery: leadership, customer relations, technical judgement, risk & change control.",
     "Four phases: initiating → planning (baseline plan) → executing (monitor & control) → closing down (acceptance, review)."],
    "Every Nepali software house, bank IT team and NGO runs projects with fixed budgets and donor or board deadlines. Being able to say 'that change costs 3 weeks or NPR 3 lakh — pick one' is what makes a PM trusted.",
    "S8 — break the SIS into a work breakdown structure, then draw it as a Gantt chart and a network diagram.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S8
div("Session 8 · Lecture hour 2 (of 4)","WBS, Gantt Charts & Network Diagrams",
    "\"Build the SIS\" is impossible to schedule — nobody can say when it is 40% done. \"Import 1,800 student records from the Excel sheets\" can be estimated, assigned to one person, and ticked off. "
    "How do you get from the first sentence to the second — and then draw the result so everyone sees who does what, when?",
    "OPENING HOOK [~5 min]. Agenda: WBS → activities & dependencies → Gantt → network diagram → compare.")

cu("S8 · Concept 1 · [THEORY]","Work Breakdown Structure (WBS)",
    "A work breakdown structure is a hierarchical decomposition of the total project work into smaller, manageable pieces. The top is the whole project; each level splits a piece further, until the lowest level — the work package — is small enough to estimate, assign to one owner and track.",
    ["Level 1 = major deliverables (requirements, design, development, testing…); level 2+ = work packages.",
     "100% rule: the children add up to exactly the parent's work — nothing missing, nothing extra.",
     "Work packages are nouns/deliverables ('Fee module'), sized for 1–10 weeks, with one owner.",
     "Each package gets a code (4.1, 4.2…) and a WBS-dictionary entry: deliverable, owner, estimate."],
    None,"WBS: eat the elephant one bite at a time — and number every bite.",
    "~8 min. Then show the full SIS WBS picture on the next slide.")
add_image_slide("S8 · Concept 1 · diagram","The SIS work breakdown structure (7 deliverables → 20 work packages)","s8_wbs.png",
    "Read top-down: the whole project → 7 level-1 deliverables → work packages. Codes (4.1, 4.2…) become task IDs in the software.")
add_table_slide("S8 · Concept 1 · scaffolding","WBS dictionary — a few SIS work packages",
    ["Code","Work package","Deliverable","Owner","Estimate"],
    [["2.1","Interview clerk, accountant, exam chief","Interview notes","Analyst","2 wk"],
     ["3.1","Database design","E-R model + table specs","Senior dev","3 wk"],
     ["4.1","Admission, Fees & Notices modules","Working, tested modules","Dev team","15 wk"],
     ["4.3","eSewa / Khalti integration","Payment API live in test","Developer 2","3 wk"],
     ["5.2","Import records to MySQL","1,800 students loaded","Developer 4","2 wk"],
     ["6.2","User acceptance test","Signed UAT report","Tester + clerks","2 wk"],
     ["7.1","Train clerks & teachers","Trained users, guide","Analyst","3 wk"]],
    widths=[0.8,3.0,2.4,1.4,1.0],
    note="The dictionary turns a box on the WBS into a commitment: what will exist, who owns it, how long it should take.")
add_examples_table("S8 · Concept 1 · examples","Bad vs good work packages — and the benefit of fixing them",
    ["Bad package","Problem","Better package(s)","Benefit"],
    [["'Do the software'","Too big to estimate or track","4.1 Fees module · 4.2 Results module…","Progress becomes measurable"],
     ["'Work on database'","A verb, no deliverable","3.1 Database design (E-R + specs)","Clear 'done' test"],
     ["'Fix bugs'","Never ends","6.1 Integration test (report signed)","Has an end date"],
     ["'Fees + Results + Training'","Mixes owners & skills","Split into 3 packages","One owner each"],
     ["'Rename a button'","Too small to plan","Fold into 3.2 UI prototype","Plan not cluttered"],
     ["(Data migration missing)","Breaks the 100% rule","Add 5 Data migration","No surprise work in Chaitra"],
     ["'Testing' counted twice","Work double-counted","One owner per package","Budget not inflated"]],
    widths=[2.1,2.0,2.6,1.8])
ca("S8 · Concept 1 · [THEORY]","Work Breakdown Structure",
    "The SIS WBS: 0 SIS project → 1 Project management, 2 Requirements, 3 Design, 4 Development, 5 Data migration, 6 Testing, 7 Training & go-live → 20 work packages such as 4.3 'eSewa/Khalti integration'. Each package has one owner and an estimate, so the PM can ask 'is 4.3 done?' instead of 'how is the software going?'.",
    "\"A WBS is a schedule.\" A WBS shows WHAT work exists (a hierarchy), not WHEN or in what order. Order and dates come next, from dependencies — drawn as a Gantt chart or network diagram. Another trap: listing activities as verbs ('coding') instead of deliverables.",
    "A work breakdown structure (WBS) is a hierarchical decomposition of the total work of a project into smaller deliverables and, at the lowest level, work packages that can be estimated, assigned to one owner and tracked. It follows the 100% rule — the lower levels contain all and only the work of the level above. The WBS is the basis for estimating, scheduling, budgeting and assigning responsibility.",
    "WBS · work package · 100% rule · WBS dictionary · deliverable · decomposition")

add_solved_problem("S8 · Solved problem 1 · [EXAMPLE]","Build a WBS for the SIS",
    "Model College's SIS must deliver six modules with data migrated and staff trained, in about 9 months. Build a 2-level WBS and check it.",
    ["Write the root: '0 SIS project'. Everything the contract pays for must sit under it.",
     "Level 1 — list the major deliverables in life-cycle order: 1 PM, 2 Requirements, 3 Design, 4 Development, 5 Data migration, 6 Testing, 7 Training & go-live.",
     "Level 2 — split each into 2–3 work packages that one owner can finish in 1–10 weeks (e.g. 4 → 4.1 Admission/Fees/Notices, 4.2 Exam/Results/Portal, 4.3 eSewa/Khalti).",
     "Check the 100% rule: is anything paid for but missing? (Data migration and training are often forgotten — add them.) Is anything counted twice?",
     "Check each package: a deliverable noun, one owner, estimable. Split 'Development' further if one owner cannot hold it.",
     "Number every package (1.1 … 7.3) and start the WBS dictionary: deliverable, owner, estimate."],
    "7 level-1 deliverables and 20 work packages (see the WBS diagram). The 10 schedule activities A–J used from now on group these packages: A = 1.1, B = 2.x, C = 3.1/3.3, D = 3.2, E = 4.1+4.3, F = 4.2, G = 5.x, H = 6.x, I = 7.1, J = 7.2/7.3.",
    "~4 min.")

cu("S8 · Concept 2 · [THEORY]","Activities, Durations & Dependencies",
    "To schedule, each work package becomes an activity with a duration and a list of predecessors — the activities that must happen before it. These dependencies decide the order: some activities must wait, others can run in parallel.",
    ["Finish-to-start (FS): B can start only when A finishes — the normal case.",
     "Start-to-start (SS): B can start once A starts (UI prototype alongside early requirements).",
     "Finish-to-finish (FF): B can finish only when A finishes (documentation with coding).",
     "Activities with no dependency between them can run in parallel — that is how projects get shorter."],
    None,"Predecessors decide the order; parallel paths decide how short the project can be.",
    "~8 min. The SIS activity table on the next slides is the data for the rest of the unit — make sure students copy it.")
add_comparison_table("S8 · Concept 2 · comparison","The four dependency types",
    ["Type","Meaning","SIS example","How common"],
    [["Finish-to-start (FS)","B starts after A finishes","Testing (H) starts after dev (E, F) ends","Most (default in software)"],
     ["Start-to-start (SS)","B starts after A starts","Data cleaning starts once design starts","Common"],
     ["Finish-to-finish (FF)","B finishes after A finishes","User guide finishes when Fees module does","Occasional"],
     ["Start-to-finish (SF)","B finishes after A starts","Old Excel fee sheet stops when SIS starts","Rare"]],
    widths=[1.9,2.2,3.2,1.6],
    note="This unit's SIS plan uses only finish-to-start links, as Valacich & George do. PM software lets you pick the type per link.")
add_table_slide("S8 · Concept 2 · data","The SIS activity list (weeks) — used for the rest of Unit 2",
    ["ID","Activity","WBS codes","Duration","Predecessors"],
    [[a,ACTS[a][0],w,f"{DUR[a]} wk",", ".join(PRED[a]) or "—"] for a,w in
     zip("ABCDEFGHIJ",["1.1","2.1–2.3","3.1, 3.3","3.2","4.1, 4.3","4.2","5.1–5.3","6.1–6.2","7.1","7.2–7.3"])],
    widths=[0.6,3.4,1.4,1.2,1.6],
    note="Durations are PERT expected times (computed in S9). Total work = 63 weeks, but parallel activities make the project 38 weeks long.")
ca("S8 · Concept 2 · [THEORY]","Activities, Durations & Dependencies",
    "SIS: E (Admission, Fees & Notices dev, 15 wk) needs BOTH C (database design) and D (UI prototype) finished — two predecessors. F (Exam & Results dev) only needs C, so F, E and G (data migration) can run in parallel from week 15. Adding up all durations gives 63 weeks, yet the project takes only 38 because of that parallel work.",
    "\"Project length = sum of all activity durations.\" Only if everything is in one line. Parallel activities overlap, so the project length is the LONGEST chain of dependent activities (the critical path, S9) — 38 weeks here, not 63.",
    "An activity is a unit of work with a duration and resources. Dependencies (precedence relationships) state which activities must come before others. The four types are finish-to-start (the usual), start-to-start, finish-to-finish and start-to-finish. Activities without a dependency between them can run in parallel, so the project's duration is set by the longest dependent chain, not the sum of all durations.",
    "activity · duration · predecessor · successor · dependency · FS / SS / FF / SF · parallel activities")

cu("S8 · Concept 3 · [THEORY]","Gantt Chart",
    "A Gantt chart is a horizontal bar chart of a project schedule: activities are listed down the side, time runs across the top, and each activity is a bar whose position shows when it happens and whose length shows how long it takes.",
    ["Easy to read: anyone can see what should be happening in a given week.",
     "Shows parallel work (bars overlapping), milestones (◆) and progress (shaded part of a bar).",
     "Dependencies can be added as arrows, but they get messy — order is not its strength.",
     "Best for communicating the timeline to sponsors and users, and for tracking progress."],
    None,"Gantt = WHEN and HOW LONG, on a calendar.",
    "~7 min. Read a few bars aloud: 'In Kartik who is working?'")
add_image_slide("S8 · Concept 3 · diagram","The SIS Gantt chart (BS months on top, weeks below)","s8_sis_gantt.png",
    "Every bar starts as early as its predecessors allow. In Mangsir three teams work in parallel: E, F and G.")
add_table_slide("S8 · Concept 3 · scaffolding","Reading a Gantt chart — element by element",
    ["Element","What it shows","In the SIS Gantt"],
    [["Row label","One activity (task)","'E Admission, Fees & Notices dev'"],
     ["Time scale","Calendar (weeks, months)","Weeks 0–40; Shrawan … Chaitra 2083"],
     ["Bar position","Start and finish dates","E: week 15 → week 30"],
     ["Bar length","Duration","E = 15 weeks — longest bar"],
     ["Overlapping bars","Work running in parallel","E, F, G all active in Mangsir"],
     ["Arrow (optional)","Dependency","C → E, F, G"],
     ["Diamond ◆","Milestone (zero-length event)","Go-live, end of week 38"]],
    widths=[1.8,2.6,3.4])
ca("S8 · Concept 3 · [THEORY]","Gantt Chart",
    "On the SIS Gantt the principal can see at a glance that development (E, F) fills Mangsir to Magh, that training (I) happens in Falgun, and that go-live is the ◆ at week 38, end of Chaitra 2083. Fewa Tech prints it on the meeting-room wall and shades each bar as work is completed.",
    "\"A Gantt chart shows which activities are critical.\" A plain Gantt does not show which bars can slip and which cannot; dependencies are hard to follow. You need the network diagram + CPM (S9) — or software that colours critical bars after computing them.",
    "A Gantt chart is a horizontal bar chart that represents a project schedule: tasks are listed vertically, time runs horizontally, and each task is a bar whose position and length show its start, finish and duration. It clearly shows timing, overlap of parallel tasks, milestones and progress, which makes it good for communicating and tracking schedules, but it shows dependencies poorly.",
    "Gantt chart · bar · time scale · milestone · parallel tasks · progress shading")

add_solved_problem("S8 · Solved problem 2 · [EXAMPLE]","Draw the Gantt chart for the SIS",
    "Using the SIS activity list (A–J with durations and predecessors), draw the Gantt chart and state the earliest go-live week.",
    ["Draw a time axis in weeks (0–40) and label BS months above it (≈ 4.35 weeks per month, starting Shrawan).",
     "List A–J down the left side in the order of the activity table.",
     "A has no predecessor → bar from week 0 to 3. B follows A → 3 to 10.",
     "C and D both follow B → both start at week 10: C 10–15, D 10–14 (they overlap — parallel).",
     "E needs C AND D → it waits for the LATER one: max(15, 14) = 15 → E 15–30. F and G need only C → 15–27 and 15–21.",
     "H needs E and F → max(30, 27) = 30 → 30–36. I needs E → 30–33. J needs G, H, I → max(21, 36, 33) = 36 → 36–38.",
     "Put a ◆ milestone at week 38: go-live."],
    "Earliest go-live = end of week 38 (≈ end of Chaitra 2083). Key rule: when an activity has several predecessors, its bar starts at the LATEST of their finishes. See the Gantt chart image — these bar positions are exactly the ES/EF values the CPM forward pass will produce in S9.",
    "~5 min.")

cu("S8 · Concept 4 · [THEORY]","Network Diagram (Activity-on-Node)",
    "A network diagram shows a project as boxes (nodes) for activities and arrows for dependencies. In the activity-on-node (AON) style each box is one activity; an arrow from A to B means 'A must finish before B starts'. It shows order and parallel paths clearly.",
    ["Read left to right: start → activities → finish; every path is one chain of dependent work.",
     "Parallel paths appear as separate branches (C, D after B; E, F, G after C).",
     "Not drawn to a time scale — box size says nothing about duration.",
     "It is the input for CPM: the forward/backward pass is done on the network (S9)."],
    None,"Network = ORDER and PATHS. Gantt = TIME. Same data, two views.",
    "~8 min. Trace two paths with a finger: A-B-C-E-H-J and A-B-C-G-J.")
add_image_slide("S8 · Concept 4 · diagram","The SIS network diagram (activity-on-node)","s8_network_aon.png",
    "Paths: A-B-C-E-H-J (38) · A-B-D-E-H-J (37) · A-B-C-F-H-J (35) · A-B-C-E-I-J (35) · A-B-D-E-I-J (34) · A-B-C-G-J (23) weeks.")
add_comparison_table("S8 · Concept 4 · comparison","Gantt chart vs network diagram",
    ["Dimension","Gantt chart","Network diagram (AON)"],
    [["Main message","WHEN and how long","ORDER and which activities depend on which"],
     ["Time scale","Yes — bars on a calendar","No — boxes are not to scale"],
     ["Dependencies","Weak (optional arrows get messy)","Strong — every arrow is a dependency"],
     ["Parallel work","Overlapping bars","Separate branches / paths"],
     ["Critical path","Not visible unless coloured by software","Found by CPM on the diagram"],
     ["Best audience","Sponsor, users, wall chart","PM and team planning the logic"],
     ["Tracking progress","Easy — shade the bars","Awkward"],
     ["SIS use","Monthly report to the principal","Finding what can't slip (S9)"]],
    widths=[1.8,3.0,3.4],
    note="AON (boxes = activities) is used by VG and all PM software. The older activity-on-arrow (AOA) style puts activities on the arrows.")
add_examples_table("S8 · Concept 4 · decide","Which chart for which job?",
    ["Situation","Use","Why"],
    [["Principal wants to know what happens in Falgun","Gantt","Calendar view, easy to read"],
     ["PM asks 'if D is late, what else moves?'","Network","Shows D's successors (E → H, I → J)"],
     ["Wall chart in Fewa Tech's office","Gantt","Shade bars as work completes"],
     ["Finding the critical path by hand","Network","Forward/backward pass needs the arrows"],
     ["Explaining why F can start before D ends","Network","F depends only on C, not D"],
     ["Weekly status meeting: are we on track?","Tracking Gantt","Baseline vs actual bars (S10)"],
     ["Exam question 'draw the precedence diagram'","Network (AON)","Precedence = dependencies"]],
    widths=[3.6,1.5,2.9])
ca("S8 · Concept 4 · [THEORY]","Network Diagram",
    "The SIS network shows at once that E has two incoming arrows (C and D) and that J has three (G, H, I). Following the arrows from D: D → E → H/I → J, so a delay in UI design can reach go-live, but a delay in data migration (G) only meaches J — through a short path with lots of spare time.",
    "\"The bigger or lower box takes longer / comes later.\" A network diagram is not to scale: position shows only order, never time. Read durations from the box, and dates from the Gantt chart or the CPM numbers.",
    "A network diagram represents a project as nodes and arrows. In activity-on-node form each node is an activity and each arrow a dependency (the predecessor must finish before the successor starts). It shows sequence, parallel paths and interdependencies clearly and is used to compute the critical path, but it is not drawn to a time scale. Gantt charts show timing; network diagrams show logic — they are two views of the same schedule.",
    "network diagram · activity-on-node (AON) · activity-on-arrow (AOA) · path · precedence · node")

add_activity("S8 — 'Draw the result-day network'  ·  ~5 min",
    ["Publishing semester results at Model College has 6 activities (days): P1 collect marks from departments (4) · P2 verify & moderate (3, after P1).",
     "P3 print mark-sheets (3, after P2) · P4 upload results to the SIS (1, after P2) · P5 SMS alert to students (1, after P4).",
     "P6 publish notice & hand out mark-sheets (1, after P3 and P5).",
     "In pairs: draw the AON network, then a Gantt chart. Which activities run in parallel? Keep your drawing for S9."],
    "Network: P1 → P2 → {P3, P4}; P4 → P5; P3 and P5 → P6. Parallel: P3 runs alongside P4–P5. Gantt: P1 0–4, P2 4–7, P3 7–10, P4 7–8, P5 8–9, P6 10–11 → results day = day 11.",
    "ACTIVITY [~5 min]. We reuse this network in S9 to find the critical path.")
add_quiz("S8 — Quick Check  ·  ~5 min",
    [("Q1.  The lowest level of a WBS is the:","q"),
     ("a) milestone   b) ✅ work package   c) critical path   d) baseline","a"),
     ("Q2.  Activity E has predecessors C (finishes wk 15) and D (finishes wk 14). E can start at week:","q"),
     ("a) 14   b) ✅ 15   c) 29   d) 10","a"),
     ("     Why: an activity waits for ALL predecessors — the latest finish.","o"),
     ("Q3.  Which chart is drawn to a time scale?","q"),
     ("a) network diagram   b) ✅ Gantt chart   c) WBS   d) all three","a"),
     ("Q4.  'B can start only when A is finished' is which dependency?","q"),
     ("a) ✅ finish-to-start   b) start-to-start   c) finish-to-finish   d) start-to-finish","a"),
     ("Discussion: why do the 10 SIS activities add up to 63 weeks but the project takes 38?","o")],
    "QUIZ [~5 min].")
add_summary("S8 · Summary  ·  [~2 min]",
    ["A WBS breaks the project into deliverables and work packages (100% rule, one owner, estimable).",
     "Activities + durations + predecessors make a schedule; an activity starts after the LATEST of its predecessors.",
     "Gantt chart = when & how long (good for communicating & tracking); network diagram = order & paths (basis for CPM)."],
    "Every tender response, donor proposal and software contract in Nepal asks for a work plan — usually a WBS and a Gantt chart. Drawing them correctly is a directly employable skill.",
    "S9 — put numbers on the network: PERT estimates, the CPM forward & backward pass, slack and the critical path.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S9
div("Session 9 · Lecture hour 3 (of 4)","Scheduling: PERT, CPM, Slack & the Critical Path",
    "Fewa Tech says the Admission & Fees module takes \"about 14 weeks\". The accountant warns that eSewa merchant approval alone took a cooperative two months. Which number goes into the plan? "
    "And of the ten SIS activities, which ones can slip by a week without anyone noticing — and which ones move the go-live date the moment they slip?",
    "OPENING HOOK [~5 min]. Agenda: PERT estimates → forward pass → backward pass → slack & critical path → what if it slips?")

cu("S9 · Concept 1 · [THEORY]","Estimating Durations — PERT Three-Point Estimate",
    "PERT (Program Evaluation and Review Technique) estimates each activity's duration from three guesses — optimistic (o), most likely (m) and pessimistic (p) — and combines them into an expected time: te = (o + 4m + p) / 6.",
    ["o = everything goes right; p = bad luck (but no disaster); m = the most likely case.",
     "The most-likely estimate gets weight 4; the extremes 1 each → total weight 6.",
     "A long pessimistic tail pulls te above m — PERT builds in realistic caution.",
     "Spread = p − o; σ = (p − o) / 6; variance σ² = ((p − o) / 6)². Wider range → less certain."],
    None,"te = (o + 4m + p) / 6 — 'one, four, one, over six'.",
    "~8 min. Do E on the board: (11 + 56 + 23)/6 = 15.")
add_comparison_table("S9 · Concept 1 · comparison","Optimistic vs most likely vs pessimistic — activity E (Fees module)",
    ["Estimate","Meaning","E: Admission, Fees & Notices","Weight"],
    [["Optimistic (o)","Shortest time if all goes well","11 wk — eSewa approval quick, no rework","1"],
     ["Most likely (m)","Most likely time","14 wk — normal approvals, some rework","4"],
     ["Pessimistic (p)","Longest reasonable time (no disaster)","23 wk — approval 2 months late, staff leave","1"],
     ["Expected (te)","Weighted average","(11 + 4×14 + 23) / 6 = 90 / 6 = 15 wk","—"],
     ["Spread (range)","Best-to-worst gap","23 − 11 = 12 wk","—"],
     ["Std. deviation (σ)","Uncertainty of the estimate","(23 − 11) / 6 = 2 wk","—"],
     ["Variance (σ²)","σ squared — adds along a path","((23 − 11) / 6)² = 4","—"]],
    widths=[1.7,2.4,3.6,0.8],
    note="Ask the people who will do the work for o, m and p — and ask about past projects (the cooperative's eSewa story is evidence for p).")
ca("S9 · Concept 1 · [THEORY]","PERT Three-Point Estimate",
    "Requirements (B): Fewa Tech's analyst says o = 5, m = 6, p = 13 weeks — p is high because the exam chief is busy during board exams. te = (5 + 24 + 13)/6 = 42/6 = 7 weeks. The plan uses 7, not the hopeful 6: the long tail of risk is priced in. All ten SIS durations (3, 7, 5, 4, 15, 12, 6, 6, 3, 2) were made this way.",
    "\"te is just the average of o, m and p.\" The simple average of 5, 6, 13 is 8; PERT gives 7 because the most-likely value is weighted 4×. Another trap: using only m — that ignores risk and produces plans that are always late.",
    "PERT estimates an activity's duration from three values: optimistic (o), most likely (m), and pessimistic (p). The expected time is te = (o + 4m + p)/6, a weighted average that gives the most-likely estimate four times the weight of each extreme. The standard deviation (p − o)/6 measures uncertainty. Using te instead of a single guess builds realistic caution into the schedule.",
    "PERT · optimistic · most likely (m) · pessimistic · expected time te · standard deviation σ")

add_solved_problem("S9 · Solved problem 1 · [EXAMPLE]","PERT expected times for all ten SIS activities",
    "Fewa Tech gives o / m / p (weeks) for each activity: A 2/3/4 · B 5/6/13 · C 4/5/6 · D 2/4/6 · E 11/14/23 · F 9/12/15 · G 3/5/13 · H 4/5/12 · I 2/3/4 · J 1/2/3. Compute te for each.",
    ["Write the formula: te = (o + 4m + p) / 6.",
     "A = (2 + 12 + 4)/6 = 18/6 = 3 · B = (5 + 24 + 13)/6 = 42/6 = 7 · C = (4 + 20 + 6)/6 = 30/6 = 5.",
     "D = (2 + 16 + 6)/6 = 24/6 = 4 · E = (11 + 56 + 23)/6 = 90/6 = 15 · F = (9 + 48 + 15)/6 = 72/6 = 12.",
     "G = (3 + 20 + 13)/6 = 36/6 = 6 · H = (4 + 20 + 12)/6 = 36/6 = 6 · I = (2 + 12 + 4)/6 = 3 · J = (1 + 8 + 3)/6 = 2.",
     "Notice B, G, H: te > m, because their pessimistic tails are long (exam season, messy Excel data, integration bugs).",
     "(Going further) σ on the critical path A,B,C,E,H,J: variances 0.11+1.78+0.11+4+1.78+0.11 = 7.89 → σ ≈ 2.8 wk."],
    "te (weeks): A 3 · B 7 · C 5 · D 4 · E 15 · F 12 · G 6 · H 6 · I 3 · J 2. These are the durations in the SIS activity list. "
    "Going further: with σ ≈ 2.8 weeks, finishing within 40 weeks (z = 2/2.8 ≈ 0.71) is about 76% likely — so promising 38 weeks exactly is only a 50% promise.",
    "~6 min. The σ step is optional (beyond VG).")
add_table_slide("S9 · Solved problem 1 · table","PERT table — the SIS (weeks)",
    ["ID · Activity","o / m / p","te = (o+4m+p)/6","σ = (p−o)/6"],
    [[f"{a} · {ACTS[a][0]}",f"{ACTS[a][1][0]} / {ACTS[a][1][1]} / {ACTS[a][1][2]}",
      f"{ACTS[a][1][0]+4*ACTS[a][1][1]+ACTS[a][1][2]} / 6 = {DUR[a]}",f"{(ACTS[a][1][2]-ACTS[a][1][0])/6:.2f}"] for a in ACTS],
    widths=[3.6,1.6,2.2,1.4])

cu("S9 · Concept 2 · [THEORY]","CPM — the Forward Pass and the Backward Pass",
    "The Critical Path Method (CPM) computes, for every activity, the earliest and latest times it can start and finish without delaying the project. A forward pass (left to right) gives the earliest times; a backward pass (right to left) gives the latest times.",
    ["Forward: ES = largest EF of all predecessors (0 at start); EF = ES + duration.",
     "Project duration = the largest EF of all activities.",
     "Backward: LF = smallest LS of all successors (= project duration at the end); LS = LF − duration.",
     "Merge rule: going forward take the MAX; going backward take the MIN."],
    "s9_node_legend.png","Forward = earliest, take the MAX. Backward = latest, take the MIN.",
    "~9 min. Use the node box: top row forward, bottom row backward.")
add_comparison_table("S9 · Concept 2 · comparison","ES, EF, LS, LF — four numbers, one box",
    ["Term","Meaning","Rule","SIS example (activity E)"],
    [["ES — earliest start","Soonest it can begin","Max EF of predecessors","max(C 15, D 14) = 15"],
     ["EF — earliest finish","Soonest it can end","ES + duration","15 + 15 = 30"],
     ["LF — latest finish","Latest end without delaying project","Min LS of successors","min(H 30, I 33) = 30"],
     ["LS — latest start","Latest begin without delaying project","LF − duration","30 − 15 = 15"],
     ["Slack","Spare time","LS − ES (= LF − EF)","15 − 15 = 0 → critical"]],
    widths=[2.0,2.6,2.0,2.4],
    note="Forward pass fills ES/EF (top row of the node). Backward pass fills LS/LF (bottom row). Slack sits in the bottom middle.")
ca("S9 · Concept 2 · [THEORY]","Forward and Backward Pass",
    "Forward on the SIS: A 0–3, B 3–10, C 10–15, D 10–14, E starts at max(15, 14) = 15 → 30, F 15–27, G 15–21, H max(30, 27) = 30 → 36, I 30–33, J max(21, 36, 33) = 36 → 38. Backward from 38: J LS 36; H LF 36 → LS 30; I LF 36 → LS 33; E LF = min(30, 33) = 30 → LS 15 … C LF = min(E 15, F 18, G 30) = 15.",
    "\"Going backward, take the LARGEST successor value too.\" No — backward you take the SMALLEST LS of the successors, because the activity must finish in time for the most urgent one. Using max for C would give LF 30 and hide that C is critical.",
    "CPM computes earliest and latest times for each activity. In the forward pass, ES of an activity is the maximum EF of its predecessors (0 for the first) and EF = ES + duration; the largest EF is the project duration. In the backward pass, LF is the minimum LS of its successors (the project duration for the last) and LS = LF − duration. The difference LS − ES is the activity's slack.",
    "CPM · forward pass · backward pass · ES · EF · LS · LF · merge (max / min) rule")

cu("S9 · Concept 3 · [THEORY]","Slack & the Critical Path",
    "Slack (float) is how long an activity can be delayed without delaying the whole project: slack = LS − ES. Activities with zero slack form the critical path — the longest path through the network, whose length is the project duration.",
    ["Any delay on a critical activity delays go-live by the same amount.",
     "A non-critical activity can slip up to its slack with no effect on the finish date.",
     "Free slack: delay possible without delaying even the NEXT activity's earliest start.",
     "The critical path can change: if a slack activity slips past its slack, it becomes critical."],
    None,"Critical = zero slack = longest path. Not 'most important' — just no spare time.",
    "~8 min. Ask: which SIS activities can slip a week safely?")
add_comparison_table("S9 · Concept 3 · comparison","Zero slack vs total slack vs free slack",
    ["Type","Definition","Formula","Example"],
    [["Zero slack (critical)","No spare time at all","LS − ES = 0","SIS: A, B, C, E, H, J"],
     ["Total slack","Delay possible without delaying the PROJECT","LS − ES","SIS: G = 30 − 15 = 15 weeks"],
     ["Free slack","Delay possible without delaying the NEXT activity","min ES(successors) − EF","Result day: P4 total 1, free 0"],
     ["Negative slack","Plan already misses the deadline","LS − ES < 0","SIS promised in 36 wk → −2 on critical path"]],
    widths=[2.0,2.8,2.2,2.6],
    note="Valacich & George use 'slack' = total slack. Free slack is beyond VG but appears in PM software (ProjectLibre shows both).")
add_examples_table("S9 · Concept 3 · examples","Critical vs non-critical SIS activities — what a 1-week delay does",
    ["Activity","Slack","1-week delay → go-live","What the PM does"],
    [["B Requirements","0 (critical)","Week 39","Protect: book the exam chief's time early"],
     ["C Database & system design","0 (critical)","Week 39","Senior dev full-time on C"],
     ["E Admission, Fees & Notices","0 (critical)","Week 39","Start eSewa approval in week 1"],
     ["D UI design & prototype","1","Week 38 (uses all slack)","Watch closely — no spare left"],
     ["F Exam, Results & Portal","3","Week 38","Can lend a developer to E for 2 wk"],
     ["I User training","3","Week 38","Can move training around Holi"],
     ["G Data migration","15","Week 38","Do it in a quiet period; low priority"]],
    widths=[2.6,1.4,2.0,3.0])
ca("S9 · Concept 3 · [THEORY]","Slack & the Critical Path",
    "SIS critical path: A → B → C → E → H → J = 3 + 7 + 5 + 15 + 6 + 2 = 38 weeks — the longest of the six paths. G (data migration) has 15 weeks of slack, so it can be scheduled whenever the server room is free. D has only 1 week — it is 'near-critical', and the PM watches it almost as closely as E.",
    "\"The critical path is the most important or most difficult work.\" Critical means only 'zero slack' — no spare time. Data migration may be hard and vital, yet it is not critical here. Also: the critical path is not fixed — delays can create a new one.",
    "Slack (float) is the amount of time an activity can be delayed without delaying the project: slack = LS − ES = LF − EF. The critical path is the sequence of activities with zero slack; it is the longest path through the network and its length equals the minimum project duration. Any delay in a critical activity delays the whole project, so the project manager monitors critical activities most closely.",
    "slack / float · total slack · free slack · critical path · critical activity · near-critical")

add_solved_problem("S9 · Solved problem 2 · [EXAMPLE]","Full CPM for the SIS — forward pass",
    "Using the SIS activity list (durations A3 B7 C5 D4 E15 F12 G6 H6 I3 J2; predecessors as listed), compute ES and EF for every activity and the project duration.",
    ["A: no predecessor → ES 0, EF 0 + 3 = 3.",
     "B (after A): ES 3, EF 10.   C (after B): ES 10, EF 15.   D (after B): ES 10, EF 14.",
     "E (after C, D): ES = max(15, 14) = 15, EF = 30.",
     "F (after C): ES 15, EF 27.   G (after C): ES 15, EF 21.",
     "H (after E, F): ES = max(30, 27) = 30, EF 36.   I (after E): ES 30, EF 33.",
     "J (after G, H, I): ES = max(21, 36, 33) = 36, EF 38.",
     "Project duration = largest EF = 38 weeks."],
    "ES–EF: A 0–3 · B 3–10 · C 10–15 · D 10–14 · E 15–30 · F 15–27 · G 15–21 · H 30–36 · I 30–33 · J 36–38. Project duration = 38 weeks → go-live at the end of week 38 (≈ end of Chaitra 2083). These are exactly the Gantt bar positions from S8.",
    "~5 min.")
add_solved_problem("S9 · Solved problem 3 · [EXAMPLE]","Full CPM for the SIS — backward pass, slack, critical path",
    "Continue from the forward pass (duration 38). Compute LF, LS and slack for every activity and identify the critical path.",
    ["Start at the end: J LF = 38, LS = 38 − 2 = 36.",
     "H (successor J): LF 36, LS 30.   I (successor J): LF 36, LS 33.   G (successor J): LF 36, LS 30.",
     "F (successor H): LF 30, LS 18.   E (successors H, I): LF = min(30, 33) = 30, LS 15.",
     "D (successor E): LF 15, LS 11.   C (successors E, F, G): LF = min(15, 18, 30) = 15, LS 10.",
     "B (successors C, D): LF = min(10, 11) = 10, LS 3.   A (successor B): LF 3, LS 0.",
     "Slack = LS − ES: A 0 · B 0 · C 0 · D 1 · E 0 · F 3 · G 15 · H 0 · I 3 · J 0.",
     "Critical path = zero-slack chain: A → B → C → E → H → J; check 3 + 7 + 5 + 15 + 6 + 2 = 38 ✓."],
    "Critical path A → B → C → E → H → J, duration 38 weeks. Slack: D 1, F 3, I 3, G 15 weeks; all others 0. Check: the critical path length equals the forward-pass duration, and every critical activity has ES = LS.",
    "~6 min.")
add_table_slide("S9 · Solved problem 3 · results","CPM results table — the SIS (weeks)",
    ["Activity","ES – EF","LS – LF","Slack","Critical?"],
    [[f"{a} · {ACTS[a][0]}",f"{ES[a]} – {EF[a]}",f"{LS[a]} – {LF[a]}",str(SL[a]),"✅ yes" if SL[a]==0 else "no"] for a in ACTS],
    widths=[3.6,1.4,1.4,1.0,1.2])
add_image_slide("S9 · Solved problem 3 · network","The solved CPM network — every box filled","s9_cpm_network.png",
    "Top row = forward pass (ES | Dur | EF). Bottom row = backward pass (LS | Slack | LF). Red = critical path, 38 weeks.")
add_image_slide("S9 · Solved problem 3 · Gantt","The same answer as a critical-path Gantt chart","s9_gantt_critical.png",
    "Red bars cannot move. Hatched blocks show how far each blue bar can slide: D 1, F 3, I 3, G 15 weeks.")

add_solved_problem("S9 · Solved problem 4 · [EXAMPLE]","What if D (UI design & prototype) slips 3 weeks?",
    "In Asoj the IT coordinator rejects the first screen prototype; D will now take 7 weeks instead of 4. What happens to go-live and the critical path? Compare with G or F slipping 3 weeks.",
    ["D's slack is 1 week. A slip of 3 uses up the 1 week of slack; the other 2 weeks push D's successor.",
     "New forward pass: D 10–17. E needs C (15) and D (17) → ES = 17, EF 32.",
     "H = max(E 32, F 27) = 32 → 38. I 32–35. J = max(G 21, H 38, I 35) = 38 → 40.",
     "Go-live moves from week 38 to week 40 (+2, not +3).",
     "Backward pass: the zero-slack chain is now A → B → D → E → H → J. C now has 2 weeks of slack (and 0 free slack).",
     "Compare: G slips 3 → 15 slack absorbs it → still 38. F slips 3 → slack 3 used up → still 38, but F becomes critical.",
     "Rule: delay to project = slip − slack (if positive)."],
    "D slipping 3 weeks delays go-live by 2 weeks (week 40, into Baisakh 2084) and makes A-B-D-E-H-J the new critical path. G or F slipping 3 weeks costs nothing (slack ≥ 3), but F then has zero slack. Any critical activity slipping 3 weeks → week 41.",
    "~6 min.")
add_image_slide("S9 · Solved problem 4 · diagram","After D slips 3 weeks — the new critical path","s9_whatif_gantt.png",
    "D is now red (critical) and C has gained 2 weeks of slack. The dashed line is the promised go-live (week 38).")
add_examples_table("S9 · Solved problem 4 · table","Each activity slips 3 weeks — effect on go-live",
    ["Activity slips 3 wk","Its slack","New go-live","Consequence"],
    [[f"{a} · {ACTS[a][0]}",str(SL[a]),f"week {_slip(a)[0]}",
      {"A":"+3: everything after shifts","B":"+3: exam-season interviews hurt","C":"+3: whole dev phase late",
       "D":"+2: D becomes critical (A-B-D-E-H-J)","E":"+3: biggest risk — watch eSewa",
       "F":"0: slack used, F becomes critical","G":"0: 12 weeks of slack still left",
       "H":"+3: testing squeezed or go-live late","I":"0: slack used, I becomes critical",
       "J":"+3: go-live into Baisakh 2084"}[a]] for a in ACTS],
    widths=[3.0,1.0,1.4,3.4],
    note="Computed by re-running CPM with the longer duration. Delay to go-live = slip − slack, never less than 0.")
add_examples_table("S9 · Solved problem 4 · recovery","Getting back on schedule — options, SIS example, price",
    ["Option","How","SIS example","Price / risk"],
    [["Crashing","Add resources to a CRITICAL activity","5th developer on E for 4 weeks","Cost ↑ (≈ NPR 1 lakh)"],
     ["Fast-tracking","Overlap activities planned in sequence","Start H testing on finished parts of E","Rework risk ↑"],
     ["Move people from slack","Borrow from non-critical work","Developer from F (slack 3) helps E","F loses its slack"],
     ["Reduce scope","Push a feature to phase 2","Parent portal after go-live","Users wait longer"],
     ["Overtime","Same team, longer hours","Saturday work in Poush","Fatigue, more bugs"],
     ["Accept the delay","Re-baseline with sponsor","Go-live in Baisakh, not Chaitra","Clashes with admissions"]],
    widths=[1.7,2.4,2.7,1.8],
    note="Only spending on CRITICAL activities shortens the project. Crashing G (slack 15) would waste money.")

add_comparison_table("S9 · PERT vs CPM","PERT vs CPM — partners, not rivals",
    ["Dimension","PERT","CPM"],
    [["Origin","US Navy Polaris project, 1958","DuPont chemical plants, 1957"],
     ["Durations","Uncertain → three estimates (o, m, p)","Known → one estimate per activity"],
     ["Main output","Expected time te and its uncertainty σ","ES/EF/LS/LF, slack, critical path"],
     ["Best for","New, uncertain work (software, research)","Repeated, well-known work (construction)"],
     ["Question answered","How long will it PROBABLY take?","Which activities can't slip?"],
     ["In the SIS","Estimated all 10 durations","Found A-B-C-E-H-J, 38 weeks"]],
    widths=[1.8,3.3,3.3],
    note="In practice they are combined (often called PERT/CPM): PERT gives the durations, CPM schedules them.")

add_activity("S9 — 'Find the critical path for result day'  ·  ~5 min",
    ["Use your S8 result-day network (days): P1 4 · P2 3 (P1) · P3 3 (P2) · P4 1 (P2) · P5 1 (P4) · P6 1 (P3, P5).",
     "Forward pass: ES and EF for each. Backward pass: LF and LS. Then slack.",
     "Name the critical path and the earliest results day.",
     "Bonus: P4 and P5 have the same total slack — do they have the same FREE slack?"],
    "ES–EF: P1 0–4, P2 4–7, P3 7–10, P4 7–8, P5 8–9, P6 10–11. LS–LF: P1 0–4, P2 4–7, P3 7–10, P4 8–9, P5 9–10, P6 10–11. Slack P4 1, P5 1, others 0 → critical path P1-P2-P3-P6, 11 days. Free slack: P4 = 0 (delaying it delays P5), P5 = 1.",
    "ACTIVITY [~5 min].")
add_quiz("S9 — Quick Check  ·  ~5 min",
    [("Q1.  o = 4, m = 7, p = 16 weeks. The PERT expected time is:","q"),
     ("a) 7   b) ✅ 8   c) 9   d) 27","a"),
     ("     Why: (4 + 28 + 16) / 6 = 48 / 6 = 8.","o"),
     ("Q2.  In the backward pass, an activity's LF is the ___ LS of its successors.","q"),
     ("a) largest   b) ✅ smallest   c) average   d) sum","a"),
     ("Q3.  In the SIS, G (data migration) has slack 15. If G slips 5 weeks, go-live is:","q"),
     ("a) ✅ still week 38   b) week 43   c) week 40   d) week 33","a"),
     ("Q4.  The critical path is the:","q"),
     ("a) shortest path   b) ✅ longest path (zero slack)   c) most expensive path   d) path with most activities","a"),
     ("Discussion: why is spending money to speed up a non-critical activity usually wasted?","o")],
    "QUIZ [~5 min].")
add_summary("S9 · Summary  ·  [~2 min]",
    ["PERT: te = (o + 4m + p) / 6 turns three guesses into one realistic duration; σ = (p − o) / 6 shows uncertainty.",
     "CPM: forward pass (ES = max EF of predecessors) and backward pass (LF = min LS of successors); slack = LS − ES.",
     "Critical path = zero-slack, longest path (SIS: A-B-C-E-H-J, 38 wk). Delay to project = slip − slack."],
    "When a client in Kathmandu asks 'can you go live a month earlier?', the critical path tells you exactly where extra money helps (E) and where it is wasted (G).",
    "S10 — let the software do this arithmetic: enter the SIS plan in ProjectLibre, add resources, save a baseline and track it (Lab 1).",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S10
div("Session 10 · Lecture hour 4 (of 4)","Using Project Management Software",
    "In S9 you computed 40 numbers by hand for 10 activities. Fewa Tech's real plan has 120 tasks, and something changes every week — a developer is sick, eSewa replies late, the principal adds a report. "
    "Nobody recomputes CPM by hand every Friday. The software does the arithmetic; your job is to give it the right logic and keep it honest.",
    "OPENING HOOK [~5 min]. If the lab is available, open ProjectLibre on the projector. Agenda: tools → workflow → resources & costs → baseline & tracking → Lab 1.")

cu("S10 · Concept 1 · [THEORY]","What Project Management Software Does",
    "Project management software stores a project's tasks, durations, dependencies, resources and costs, and automatically calculates the schedule — Gantt chart, network diagram, ES/EF/LS/LF, slack and critical path — then tracks progress against the approved plan.",
    ["You enter the logic (tasks, durations, links); the software computes dates and the critical path.",
     "Change one duration and every dependent date updates instantly — 'what-if' in seconds.",
     "It adds resources, costs, calendars (holidays) and reports that hand calculation can't manage.",
     "Desktop schedulers (ProjectLibre, MS Project) vs agile boards (Jira, Trello) serve different needs."],
    None,"Software does the arithmetic; the PM supplies the logic. Garbage in, garbage Gantt out.",
    "~7 min. Show the tool table; mention ProjectLibre is free and is what the lab uses.")
add_comparison_table("S10 · Concept 1 · comparison","PM tools compared — which one when",
    ["Tool","Cost / platform","Gantt + CPM?","Best for"],
    [["ProjectLibre","Free, open source; Win/Mac/Linux","Yes — Gantt, network, critical path","Lab 1; MS-Project-style planning"],
     ["Microsoft Project","Paid licence / cloud; Windows","Yes — industry standard","Large firms, donor-funded projects"],
     ["GanttProject","Free; Win/Mac/Linux","Gantt + critical path, simpler","Quick student plans"],
     ["Jira","Free tier, then paid; web","Boards, sprints; limited CPM","Scrum teams (Fewa Tech's sprints)"],
     ["Trello / ClickUp","Free tier; web & mobile","Kanban; Gantt in add-ons","Small teams, simple task lists"],
     ["Excel / Google Sheets","Usually available","Manual only","Tiny projects; error-prone"]],
    widths=[1.8,2.4,2.4,2.4],
    note="Fewa Tech uses BOTH: ProjectLibre for the 38-week contract plan the principal sees, Jira for the 2-week sprints inside E and F.")
ca("S10 · Concept 1 · [THEORY]","What PM Software Does",
    "Fewa Tech's PM keeps the 38-week SIS plan in ProjectLibre. When the eSewa approval slips, she changes E's duration from 15 to 18 weeks; the software instantly moves H, I and J and shows go-live at week 41 with the critical path in red — the same answer that took 10 minutes by hand in S9.",
    "\"The software makes the plan.\" It only calculates from what you type. Wrong links (e.g. forgetting that E needs D) give a confident, wrong critical path. You must still build the WBS, estimate durations and set dependencies yourself.",
    "Project management software (e.g. Microsoft Project, ProjectLibre, GanttProject) records tasks, durations, dependencies, resources and costs, and automatically produces the schedule: Gantt chart, network diagram, early and late dates, slack and the critical path. It recalculates instantly when anything changes, supports what-if analysis, resource management, baselines and progress tracking, and produces reports. The project manager still supplies the logic.",
    "PM software · ProjectLibre · MS Project · GanttProject · Jira · what-if analysis · task list")

cu("S10 · Concept 2 · [THEORY]","The 8-Step Workflow in PM Software",
    "Every scheduling tool follows the same workflow: set the project calendar, enter the tasks (the WBS), give durations, link the dependencies, add resources and costs, save a baseline, track actual progress, and report.",
    ["Steps 1–4 build the schedule; the critical path appears as soon as tasks are linked.",
     "Summary tasks (indented) mirror the WBS; leaf tasks are the work packages.",
     "Set the calendar first — holidays like Dashain–Tihar change every date after them.",
     "Save the baseline only after the sponsor approves the plan; never re-save it silently."],
    None,"Calendar → tasks → durations → links → resources → baseline → track → report.",
    "~8 min. Demo steps 1–4 live if possible.")
add_image_slide("S10 · Concept 2 · diagram","The 8-step workflow in any PM tool","s10_pm_software_workflow.png",
    "Steps 1–4 build the schedule (the software then computes dates, slack and the critical path); steps 5–8 add resources and control.")
add_table_slide("S10 · Concept 2 · steps","The workflow in ProjectLibre — what you enter for the SIS",
    ["Step","Where in ProjectLibre","What you enter for the SIS"],
    [["1 Project & calendar","File › New; Project › Project info; calendar","Start 1 Shrawan 2083; 5-day week; Dashain holidays"],
     ["2 Tasks (WBS)","Gantt view: type names; Indent ⇥","7 summary tasks, A–J under them"],
     ["3 Durations","Duration column ('3w')","3w, 7w, 5w, 4w, 15w, 12w, 6w, 6w, 3w, 2w"],
     ["4 Links","Predecessors column (or drag)","E: 'C;D' · H: 'E;F' · J: 'G;H;I'"],
     ["5 Resources","Resource sheet; assign in task form","PM, 4 developers, tester, analyst"],
     ["6 Baseline","Project › Save baseline","Once the principal signs the plan"],
     ["7 Track","Tracking Gantt; % complete; actual start","Every Friday status update"],
     ["8 Report / views","Network view; Reports; critical path","Monthly PDF to the principal"]],
    widths=[1.9,3.0,3.6],
    note="Menu names differ slightly between versions and MS Project — the order of steps is what matters.")
ca("S10 · Concept 2 · [THEORY]","The 8-Step Workflow",
    "In the lab you type the 10 SIS activities, give durations in weeks, and in the Predecessors column type 'C;D' for E. The moment the links are in, ProjectLibre shows go-live at the end of week 38 and colours A, B, C, E, H, J red — matching your hand calculation from S9. Then you save the baseline.",
    "\"Type fixed start dates for each task.\" That breaks the logic: if C slips, a task with a typed date doesn't move. Enter durations and links and let the software calculate dates. Use date constraints only for real fixed events (e.g. 'go-live not before 1 Chaitra').",
    "Using PM software follows a standard workflow: (1) define project information and calendar; (2) enter tasks, structured as the WBS with summary tasks; (3) enter durations; (4) link tasks with their dependencies, after which the software computes the schedule and critical path; (5) define and assign resources and costs; (6) save a baseline; (7) record actual progress; (8) produce Gantt, network and status reports.",
    "project calendar · summary task · predecessor column · link · constraint · baseline · view")

cu("S10 · Concept 3 · [THEORY]","Resources, Costs & Levelling",
    "A resource is anyone or anything needed to do the work — people, equipment, money. Assigning resources to tasks lets the software compute cost and spot over-allocation: a person given more work than their available time in some week.",
    ["Resource sheet: name, type (work/material/cost), max units (100% = full-time), rate.",
     "Assigning a resource to a task gives that task a cost; the software adds them up by WBS.",
     "Over-allocation: one developer on E and F full-time in the same week = 200% → flagged red.",
     "Levelling: delay or re-assign non-critical work (use its slack) to remove over-allocation."],
    None,"Level with slack first: move the task that can wait, not the critical one.",
    "~8 min. Show the budget table: it is the same NPR 28 lakh one-time cost Unit 4 tests (NPV +2,32,560).")
add_table_slide("S10 · Concept 3 · resources","SIS resource sheet (Fewa Tech + college)",
    ["Resource","Type","Max units","Used on"],
    [["Project manager (Fewa Tech)","Work","50%","A, status, closing"],
     ["Systems analyst","Work","100%","B, D, I"],
     ["Senior developer / Scrum Master","Work","100%","C, E, H"],
     ["Developers 1–4","Work","100% each","E, F, G"],
     ["Tester","Work","100%","H (and sprint testing)"],
     ["IT coordinator (college, PO)","Work","30%","B, D, sprint reviews, H"],
     ["Server & receipt printer","Material / cost","—","J (bought by college)"]],
    widths=[3.2,1.6,1.4,2.4])
add_table_slide("S10 · Concept 3 · budget","SIS one-time cost — NPR 28 lakh, mapped to the WBS and activities",
    ["Cost item (Unit 4 figures)","NPR","Share","WBS / activity it pays for"],
    [["Planning study","50,000","2%","1 Project management · A"],
     ["Development contract (Fewa Tech)","20,00,000","71%","2–4, 6 · B, C, D, E, F, H (team, PM, tester)"],
     ["Data conversion","1,50,000","5%","5 Data migration · G"],
     ["Training","1,50,000","5%","7.1 Train clerks & teachers · I"],
     ["Server (hardware)","3,50,000","13%","7.2 Install on server · J"],
     ["Site preparation","1,00,000","4%","Server room, network points · J"],
     ["TOTAL one-time","28,00,000","100%","= Unit 4 development (one-time) cost"]],
    widths=[2.8,1.4,0.9,3.6],
    note="Recurring NPR 4 lakh/yr (maintenance 2 L, hosting 0.6 L, SMS 0.6 L, gateway 0.3 L, IT support 0.5 L) and benefits NPR 12 lakh/yr are Unit 4 numbers, not project costs.")
add_examples_table("S10 · Concept 3 · examples","Over-allocation in the SIS — and how levelling fixes it",
    ["Problem the software flags","Why","Levelling fix","Effect"],
    [["Dev 1 on E and F, weeks 15–27","200% allocated","Dev 1 on E only; Dev 3 on F","No delay"],
     ["Analyst on B sign-off and D in week 10","B overruns into D","D starts week 11 (slack 1)","No delay — slack used"],
     ["Dev 4 on F and G, weeks 15–21","G overlaps F","Push G to weeks 22–27 (slack 15)","No delay"],
     ["Tester on H and on sprint tests","Double duty in wk 30","Sprint tests end before H","No delay"],
     ["Senior dev on C and E in week 15","C overruns 1 week","No slack on C or E","Go-live +1 wk or add help"],
     ["IT coordinator at 30% but UAT needs 80%","Under-planned","Free her from timetable duty","No delay; plan earlier"]],
    widths=[2.8,1.8,2.6,1.6],
    note="Levelling with slack is free. When the over-allocated work is critical, only extra people or a later go-live will do.")
ca("S10 · Concept 3 · [THEORY]","Resources, Costs & Levelling",
    "When the PM assigns Developer 4 to both F (Exam module) and G (data migration) from week 15, ProjectLibre shows him at 200% and flags the row red. Because G has 15 weeks of slack, she levels by moving G to weeks 22–27: the over-allocation disappears and go-live stays at week 38. Costs roll up to NPR 28 lakh across the WBS.",
    "\"Over-allocation means hire more people.\" Usually you level first: delay a NON-critical task within its slack or re-assign it. Hiring is for over-allocation on the critical path. Also, a plan without resources looks feasible on paper but may need the same person in two places.",
    "Resources are the people, equipment and materials needed to carry out tasks. PM software keeps a resource sheet (name, type, availability, rate), lets you assign resources to tasks, and computes task and project costs. It flags over-allocation when a resource is assigned more work than its availability; resource levelling resolves this by delaying non-critical tasks within their slack or reassigning work.",
    "resource · resource sheet · assignment · max units · cost · over-allocation · resource levelling")

cu("S10 · Concept 4 · [THEORY]","Baseline & Tracking Progress",
    "A baseline is a saved snapshot of the approved plan — dates, durations and costs. During executing, actual progress is entered and the software compares it with the baseline, showing variance and a forecast finish date.",
    ["Baseline = the promise. Actual = what happened. Forecast = what will happen if trends continue.",
     "Variance = forecast/actual − baseline (positive finish variance = late).",
     "Enter actual start/finish and % complete weekly; the software re-forecasts successors.",
     "Tracking Gantt shows baseline bars (grey) under actual bars — slips are visible at a glance."],
    None,"Baseline = promise, actual = reality, variance = the gap.",
    "~7 min. Then the tracking solved problem.")
add_image_slide("S10 · Concept 4 · diagram","Tracking Gantt — the SIS at the end of week 20 (Mangsir)","s10_tracking_gantt.png",
    "C finished 1 week late; E, F, G started a week late. E is only 20% done → forecast go-live week 40 vs baseline 38.")
add_comparison_table("S10 · Concept 4 · comparison","Baseline vs actual vs forecast vs variance",
    ["Term","Meaning","Changes when?","SIS example (week 20)"],
    [["Baseline","Approved plan, frozen","Only with sponsor approval","E 15–30; go-live 38"],
     ["Actual","What really happened","Entered weekly","C took 6 wk (10–16)"],
     ["Forecast","Expected finish if trends hold","Recalculated each update","E ends 32; go-live 40"],
     ["Variance","Forecast/actual − baseline","Every update","Go-live +2 weeks"],
     ["% complete","Share of the work done","Entered weekly","E: 20% (3 of 15 wk of work)"]],
    widths=[1.6,2.6,2.2,2.6])
add_examples_table("S10 · Concept 4 · examples","Status situations — what tracking shows and what the PM does",
    ["Situation (SIS)","Tracking shows","PM action"],
    [["G (migration) 2 weeks behind","Variance on G; slack 15 absorbs it","Note it; no escalation"],
     ["E 20% done at week 20 (plan 33%)","Go-live forecast slips to week 40","Crash E; tell principal now"],
     ["F ahead of plan","Positive progress on F","Lend an F developer to E"],
     ["Principal approves SMS-alert change","New task added; dates move","Re-baseline WITH sign-off"],
     ["Tester sick for 2 weeks in H","H, J slip 2 weeks","Borrow tester / extend; report"],
     ["All tasks on time, cost 10% over","Cost variance, no schedule variance","Review rates; tell sponsor early"],
     ["Nobody updated the plan for a month","Plan shows 'on time' — falsely","Weekly update rule, owner per task"]],
    widths=[3.0,2.8,2.6])
ca("S10 · Concept 4 · [THEORY]","Baseline & Tracking",
    "Week 3: the principal signs the plan and the PM saves the baseline (go-live 38). Week 20 (Mangsir): C finished a week late and E is only 20% done. The tracking Gantt shows E's blue bar ending at 32 against a grey baseline at 30, and forecast go-live at 40 — a +2 week variance the principal hears about in Mangsir, not in Chaitra.",
    "\"Update the baseline whenever the plan changes.\" Then variance is always zero and the plan can never be 'late'. The baseline changes only by an approved decision (re-baselining); actuals and forecasts change every week.",
    "A baseline is a saved copy of the approved project plan (dates, durations, costs) against which performance is measured. During execution, actual start and finish dates and percent complete are recorded; the software recalculates forecast dates and shows variances from the baseline, often in a tracking Gantt chart. Tracking lets the project manager detect slippage early and take corrective action.",
    "baseline · actual · forecast · variance · % complete · tracking Gantt · re-baselining")

add_solved_problem("S10 · Solved problem 1 · [LAB 1]","Lab practical 1 — schedule the SIS in ProjectLibre",
    "Enter the SIS plan (activities A–J, durations, predecessors) into ProjectLibre, check the software agrees with your hand CPM, add resources and save a baseline. Submit screenshots of the Gantt and network views.",
    ["File › New: name 'Model College SIS', start date 1 Shrawan 2083 (17 July 2026). Set a 5-day week; add Dashain–Tihar holidays to the calendar.",
     "Gantt view: type the 7 WBS summary names, then A–J under them; select A–J and click Indent.",
     "Duration column: 3w, 7w, 5w, 4w, 15w, 12w, 6w, 6w, 3w, 2w (the PERT te values).",
     "Predecessors column: B '1' (A's row number), C/D 'B', E 'C;D', F/G 'C', H 'E;F', I 'E', J 'G;H;I' — use row numbers.",
     "Check: project finish = end of week 38 (later if holidays fall on working days); critical tasks shown red = A, B, C, E, H, J.",
     "Open the Network view: compare each box's early/late dates and slack with your S9 table.",
     "Resource sheet: add PM, analyst, senior dev, Dev 1–4, tester; assign them; fix any red over-allocation by levelling G.",
     "Project › Save baseline. Export/screenshot Gantt, network and resource views for submission."],
    "Expected: ProjectLibre shows the same 38-week critical path A-B-C-E-H-J and slack D 1, F 3, I 3, G 15 weeks (shown as days/dates). If yours differs, a link is wrong — most often E missing D, or J missing G/I. Holidays only shift calendar dates, not the logic.",
    "~8 min demo; full practical in the lab session.")
add_solved_problem("S10 · Solved problem 2 · [EXAMPLE]","Tracking at week 20 — how late are we?",
    "Status at end of week 20: A, B, D finished on time. C took 6 weeks (weeks 10–16). E, F, G started at week 16. E (15 wk of work) is 20% complete; F 33%; G 50%. Forecast go-live and the variance. What should the PM do?",
    ["C finished at 16 (baseline 15) → E, F, G could only start at 16: 1 week lost on the critical path.",
     "E: 20% of 15 weeks = 3 weeks of work done → 12 weeks remain → forecast finish 20 + 12 = 32 (baseline 30).",
     "F: 33% of 12 = 4 done, 8 remain → 28 (H needs E, so F is not the problem). G: 3 remain → 23 (slack covers it).",
     "H starts at max(E 32, F 28) = 32 → 38. I 32–35. J starts max(G 23, H 38, I 35) = 38 → 40.",
     "Variance on go-live = 40 − 38 = +2 weeks. Critical activity E causes it.",
     "Recovery: crash E (move a developer from F, which has slack) and/or fast-track H; report to the principal now."],
    "Forecast go-live = week 40 (+2 weeks vs baseline 38): 1 week from C's overrun, 1 week from E's slow progress. Fix on the critical path only — move a developer from F to E, start testing finished parts of E early — and tell the sponsor this month. Do not re-save the baseline unless the principal approves a new date.",
    "~5 min.")

add_activity("S10 — Lab 1 brief: 'Your own project plan'  ·  ~5 min",
    ["Choose a small project at Model College: e.g. 'Annual sports week', 'Library automation', or 'Biometric attendance module' (capstone data).",
     "Write a WBS with 8–12 work packages, PERT estimates (o/m/p) and predecessors.",
     "Enter it in ProjectLibre: durations, links, 3–5 resources; level any over-allocation; save the baseline.",
     "Submit: WBS, PERT table, Gantt + network screenshots, critical path and duration, one 'what if X slips' answer."],
    "A good submission: the hand-calculated and software critical paths match; every work package has an owner; the what-if answer uses 'delay = slip − slack'. This lab is the first practical in the course (syllabus: 'use PM software to represent and schedule project plans').",
    "ACTIVITY / LAB BRIEF [~5 min].")
add_quiz("S10 — Quick Check  ·  ~5 min",
    [("Q1.  In PM software, the critical path appears as soon as you enter:","q"),
     ("a) resources   b) ✅ durations and task links   c) costs   d) the baseline","a"),
     ("Q2.  A saved copy of the approved plan used to measure progress is the:","q"),
     ("a) forecast   b) ✅ baseline   c) WBS   d) resource sheet","a"),
     ("Q3.  A developer is 200% allocated on F and G (G has slack 15). Best first fix?","q"),
     ("a) hire another developer   b) ✅ delay G within its slack (levelling)   c) delay F   d) ignore it","a"),
     ("Q4.  Baseline go-live 38, forecast 40. The finish variance is:","q"),
     ("a) −2 weeks   b) ✅ +2 weeks (late)   c) 0   d) 78 weeks","a"),
     ("Discussion: Fewa Tech uses ProjectLibre AND Jira. Why might a Scrum team still need a Gantt chart?","o")],
    "QUIZ [~5 min].")
add_summary("S10 · Summary  ·  [~2 min]",
    ["PM software (ProjectLibre, MS Project, GanttProject) computes dates, slack and the critical path from YOUR tasks, durations and links.",
     "Workflow: calendar → tasks (WBS) → durations → links → resources → baseline → track → report.",
     "Resources reveal over-allocation (level with slack first); baseline vs actual shows variance early enough to act."],
    "Nepali software houses, banks and INGOs ask for MS Project or ProjectLibre plans in every proposal and progress report. Lab 1 gives you a portfolio piece: a real, resource-loaded, baselined plan.",
    "Unit 4 — Planning: identifying and selecting projects, feasibility (is NPR 28 lakh worth it?) and the baseline project plan.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ CAPSTONE
add_solved_problem("Unit 2 · Capstone solved problem · [EXAMPLE]","SIS add-on: biometric attendance module — plan it end to end",
    "After go-live Model College wants a biometric attendance module. Activities (weeks, o/m/p, predecessors): P requirements 1/2/3 (—) · Q design screens 2/3/4 (P) · R buy & install devices 2/3/10 (P) · S develop module 4/6/8 (Q) · T integrate devices 2/3/4 (Q, R) · U test & launch 1/2/3 (S, T).",
    ["PERT te: P (1+8+3)/6 = 2 · Q (2+12+4)/6 = 3 · R (2+12+10)/6 = 4 · S (4+24+8)/6 = 6 · T 3 · U 2.",
     "Forward: P 0–2 · Q 2–5 · R 2–6 · S 5–11 · T = max(Q 5, R 6) = 6 → 9 · U = max(S 11, T 9) = 11 → 13.",
     "Backward from 13: U LS 11 · S LF 11, LS 5 · T LF 11, LS 8 · R LF = LS(T) 8, LS 4 · Q LF = min(S 5, T 8) = 5, LS 2 · P LF 2, LS 0.",
     "Slack: P 0 · Q 0 · R 2 · S 0 · T 2 · U 0 → critical path P → Q → S → U = 2 + 3 + 6 + 2 = 13 weeks.",
     "Free slack: R = ES(T) − EF(R) = 6 − 6 = 0 (any delay pushes T) although its total slack is 2; T's free slack = 11 − 9 = 2.",
     "What if R's supplier is 3 weeks late? Slip 3 − slack 2 = +1 → 14 weeks; new critical path P-R-T-U.",
     "In ProjectLibre: 6 tasks, links 'P', 'P', 'Q', 'Q;R', 'S;T'; baseline before ordering devices."],
    "Duration 13 weeks; critical path P-Q-S-U; R and T each have 2 weeks of total slack (R's free slack 0). A 3-week device delay costs 1 week. Phases: initiating (sponsor = principal), planning (this table), executing (track weekly), closing (acceptance + review).",
    "~8 min. Synthesises S7–S10.")

# ============================================================ END-OF-UNIT
add_cheatsheet("Unit 2 · Cheat Sheet","One-page revision reference",
    [("Project & PM (S7)","Project = temporary, unique, goal. Triple constraint: scope–time–cost (quality in middle). PM skills: leadership, management, customer relations, technical problem solving, conflict, team, risk & change. Phases: Initiating → Planning (baseline plan) → Executing (monitor, change control) → Closing down (contract, review)."),
     ("WBS, Gantt, network (S8)","WBS: hierarchy → work packages (100% rule, one owner). Dependencies FS (default), SS, FF, SF. Gantt = bars on a calendar (when/how long; tracking). Network (AON) = boxes + arrows (order/paths; CPM). Activity starts after the LATEST predecessor finishes."),
     ("PERT & CPM (S9)","te = (o + 4m + p)/6 · σ = (p − o)/6. Forward: ES = max EF(pred), EF = ES + d. Backward: LF = min LS(succ), LS = LF − d. Slack = LS − ES. Critical path = zero slack = longest path. Delay to project = slip − slack. Free slack = min ES(succ) − EF."),
     ("SIS numbers","A3 B7 C5 D4 E15 F12 G6 H6 I3 J2 wk. Critical A-B-C-E-H-J = 38 wk (end Chaitra 2083). Slack D1 F3 I3 G15. D +3 → 40 wk, new path A-B-D-E-H-J. One-time cost NPR 28 L (Fewa Tech contract 20 L)."),
     ("PM software (S10)","Calendar → tasks (WBS) → durations → links → resources → BASELINE → track → report. Over-allocation → level with slack. Variance = forecast − baseline. ProjectLibre (free), MS Project, GanttProject; Jira for sprints.")])

add_glossary("Unit 2 · Glossary","Key terms — quick reference",
    [("Project","temporary, unique set of activities with a goal, start and end."),
     ("Project management","initiating, planning, executing and closing down a project."),
     ("Triple constraint","scope, time and cost — change one, another must move."),
     ("Project manager","person accountable for delivering the project."),
     ("Initiating","phase that sets up the team, customer link and workbook."),
     ("Baseline project plan","the approved plan produced by the planning phase."),
     ("Statement of work (SOW)","document telling the customer what, when, how much."),
     ("Project workbook","central store of all project documents."),
     ("Closing down","acceptance, contract closure and post-project review."),
     ("WBS","hierarchical breakdown of project work into work packages."),
     ("Work package","lowest WBS item: estimable, one owner, trackable."),
     ("Predecessor","activity that must finish before another can start."),
     ("Finish-to-start","default dependency: B starts after A finishes."),
     ("Gantt chart","bar chart of tasks against a time scale."),
     ("Milestone","zero-duration event marking a key point (◆)."),
     ("Network diagram","nodes (activities) linked by dependency arrows."),
     ("Activity-on-node (AON)","network style where each box is an activity."),
     ("PERT","three-point estimate: te = (o + 4m + p)/6."),
     ("CPM","critical path method: early/late times, slack, critical path."),
     ("ES / EF","earliest start / earliest finish (forward pass)."),
     ("LS / LF","latest start / latest finish (backward pass)."),
     ("Slack (float)","delay possible without delaying the project: LS − ES."),
     ("Free slack","delay possible without delaying the next activity."),
     ("Critical path","zero-slack, longest path; sets project duration."),
     ("Crashing","adding resources to shorten a critical activity."),
     ("Fast-tracking","overlapping activities planned in sequence."),
     ("Resource levelling","removing over-allocation, usually by using slack."),
     ("Baseline","saved approved plan used to measure variance."),
     ("Variance","difference between actual/forecast and baseline.")])

div("Unit 2 · Revision","Consolidated end-of-unit quiz",
    "Twelve MCQs across the whole unit (answers shown), then short-answer, applied (calculation) and discussion questions to work from the concept slides and solved problems.",
    "15–20 min in-class quiz or take-home review. No IT 242 past paper was available — questions are built from the syllabus and Valacich & George ch3.")
add_quiz("Section A — Multiple choice (answers shown)",
    [("1.  A project is distinguished from operations by being   →  ✅ temporary and unique","a"),
     ("2.  Scope, time and cost together are the   →  ✅ triple constraint","a"),
     ("3.  The planning phase's deliverable   →  ✅ baseline project plan","a"),
     ("4.  Post-project review happens in   →  ✅ closing down","a"),
     ("5.  Lowest level of a WBS   →  ✅ work package","a"),
     ("6.  Chart drawn to a time scale   →  ✅ Gantt chart","a"),
     ("7.  o = 2, m = 5, p = 14 → te   →  ✅ (2 + 20 + 14)/6 = 6","a"),
     ("8.  Forward pass: ES of a merge activity   →  ✅ largest EF of its predecessors","a"),
     ("9.  Backward pass: LF of a burst activity   →  ✅ smallest LS of its successors","a"),
     ("10.  Slack =   →  ✅ LS − ES (or LF − EF)","a"),
     ("11.  Activity with slack 3 slips 5 weeks → project delay   →  ✅ 2 weeks","a"),
     ("12.  Saved approved plan used to measure progress   →  ✅ baseline","a")],
    "Consolidated quiz Section A.",compact=True)
add_quiz("Sections B–D — short answer, applied & discussion",
    [("Section B — Short answer","q"),
     ("13. Define project management and explain the triple constraint.   14. List the skills of a project manager.   15. Describe the four PM phases with one activity each.","o"),
     ("16. What is a WBS? State the 100% rule.   17. Differentiate a Gantt chart and a network diagram (four points).   18. Define slack and critical path.","o"),
     ("Section C — Applied","q"),
     ("19. Activities (weeks, pred.): A 4 (—), B 3 (A), C 5 (A), D 1 (B), E 4 (C, D), F 2 (E). Draw the AON network; find ES/EF/LS/LF, slack, critical path and duration.","o"),
     ("     Answer 19: ES–EF A 0–4, B 4–7, C 4–9, D 7–8, E 9–13, F 13–15; slack B 1, D 1, others 0 → critical A-C-E-F = 15 wk.","o"),
     ("20. For the SIS, what happens if I (training) slips 4 weeks? If C slips 1 week? Explain with slack.","o"),
     ("     Answer 20: I has slack 3 → 4 − 3 = +1 → week 39 (I becomes critical). C is critical → +1 → week 39.","o"),
     ("21. List the steps to schedule a project in ProjectLibre and explain the purpose of a baseline.","o"),
     ("Section D — Discussion","q"),
     ("22. 'With Scrum we don't need Gantt charts or a critical path.' Argue for and against, using the SIS (ProjectLibre + Jira).","o")],
    "Consolidated quiz Sections B–D. Model answers for 19–20 are on the face; others on the concept slides.",compact=True)

add_title("End of Unit 2  ·  IT 242",
          "S7–S10 complete: projects & the triple constraint · the project manager · initiating, planning, executing, closing down · "
          "WBS · Gantt charts & network diagrams · PERT · CPM forward/backward pass · slack & critical path · PM software, resources, baseline & tracking",
          "Built to COURSE_MATERIAL_STANDARD.md incl. the §7A depth rule · one verified SIS schedule (critical path A-B-C-E-H-J, 38 weeks) · "
          "self-contained, PDF-safe, Nepal-localised · Next: Unit 4 — Planning.")

if _LONG: print("\n".join(_LONG)); raise SystemExit("content limits exceeded")
_add_page_numbers()
save("IT242_Unit2.pptx")
