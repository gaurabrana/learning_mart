#!/usr/bin/env python3
"""IT242 (fifth) Unit 4 deck — Planning (S11–S15), built to COURSE_MATERIAL_STANDARD.md INCLUDING the
§7A depth rule: every confusable set is a comparison table, every 'X vs not-X' concept a concrete-example
table, claims get scaffolding tables — each table on its OWN slide, paginated. Self-contained & PDF-safe.
Imports fifth/deckkit.py (projector edition). Diagrams in images/ (build_unit4_images.py).
Running case EVERYWHERE: Model College Student Information System (SIS) — FICTIONAL (CASE_BIBLE.md).
Source: syllabus (course.txt) + Valacich & George 9e ch4–5 (mapped in Unit4_content_outline.md §0).
All economic-feasibility arithmetic is COMPUTED below (and asserted) — slide strings are built from it.
Run: /usr/bin/python3 build_unit4_pptx.py -> IT242_Unit4.pptx
"""
from deckkit import *

# ============================================================ ECONOMICS (CASE_BIBLE numbers, verified)
DEV=2800000; OPS=400000; BEN=1200000; RATE=0.10; YEARS=5
DF=[round(1/(1+RATE)**y,4) for y in range(YEARS+1)]                 # 4-dp factors students use by hand
B=[0]+[BEN]*YEARS; C=[DEV]+[OPS]*YEARS
PVB=[round(b*d) for b,d in zip(B,DF)]; PVC=[round(c*d) for c,d in zip(C,DF)]
NET=[b-c for b,c in zip(PVB,PVC)]
CUM=[sum(NET[:i+1]) for i in range(YEARS+1)]
TPVB=sum(PVB); TPVC=sum(PVC); NPV=TPVB-TPVC; ROI=NPV/TPVC*100
K=next(i for i,v in enumerate(CUM) if v>=0)                        # first year cumulative >= 0
BE_RATIO=(NET[K]-CUM[K])/NET[K]; BEP=(K-1)+BE_RATIO
ANNUITY=sum(DF[1:])
# sensitivity: benefits only NPR 10,00,000 / yr
PVB10=sum(round(1000000*d) for d in DF[1:]); NPV10=PVB10-TPVC
# exact (unrounded) NPV for the footnote
NPV_EXACT=round(sum((B[y]-C[y])/(1+RATE)**y for y in range(YEARS+1)))
# weighted scoring
CRIT=[("Strategic alignment",30),("Potential benefits",25),("Resource availability",15),("Project size / duration",10),("Technical difficulty / risk",20)]
PROJ={"A  SIS":[5,5,3,2,3],"B  Library system":[3,3,4,4,4],"C  E-learning portal":[4,3,3,3,2]}
WS={k:sum(s*w for s,(_,w) in zip(v,CRIT))/100 for k,v in PROJ.items()}

assert DF==[1.0,0.9091,0.8264,0.7513,0.683,0.6209]
assert TPVB==4548840 and TPVC==4316280 and NPV==232560, (TPVB,TPVC,NPV)
assert abs(ROI-5.39)<0.01 and K==5 and abs(BEP-4.53)<0.01, (ROI,K,BEP)
assert NPV10==-525580 and NPV_EXACT==232629
assert WS=={"A  SIS":4.0,"B  Library system":3.45,"C  E-learning portal":3.1}, WS

def npr(x):
    """Nepali digit grouping: 2800000 -> 28,00,000 (negative with a minus sign)."""
    s=str(abs(int(round(x))))
    if len(s)>3:
        h,t=s[:-3],s[-3:]; parts=[]
        while len(h)>2: parts.insert(0,h[-2:]); h=h[:-2]
        if h: parts.insert(0,h)
        s=",".join(parts)+","+t
    return ("−" if x<0 else "")+s
MONTHS=round(BE_RATIO*12,1)

CASE="Model College SIS (fictional running case)"

# ============================================================
add_title("Unit 4 — Planning",
          "IT 242: Software Design and Development  ·  BIM 5th Semester  ·  Sessions S11–S15 (5 lecture hours)",
          "Self-contained slides with depth: every concept grounded in comparison & concrete-example TABLES. "
          "Running case everywhere: Model College Student Information System (fictional). "
          "Worked NPV / ROI / break-even with every figure shown. Exports to PDF with no information lost.")

add_outcomes("Unit 4 — Learning Outcomes","planning  ·  s11–s15",
    "By the end of this unit, you will be able to:",
    ["Describe how projects are identified, ranked and selected, and apply weighted scoring to choose one (S11)",
     "Explain corporate strategic planning and IS planning, and contrast top-down with bottom-up planning (S12)",
     "Describe project initiation and planning activities, write a scope statement, and name the six feasibility types (S13)",
     "Classify costs and benefits and compute NPV, ROI and the break-even point with discounting (S14)",
     "Assess technical risk and the other feasibility types; build and review a Baseline Project Plan (S15)"],
    "Planning is the FIRST phase of the SDLC (Unit 1). It decides whether the SIS is built at all. Its output — the "
    "Baseline Project Plan — is what Analysis (Unit 5) starts from, and its schedule uses Unit 2's Gantt charts.")

add_roadmap("Unit 4 — Roadmap","Where each session fits (S11–S15)",
    ["S11  Identifying & selecting systems development projects",
     "S12  Corporate & information systems planning",
     "S13  Initiating & planning projects; the six feasibility types",
     "S14  Economic feasibility — costs, benefits, NPV, ROI, break-even",
     "S15  Technical, operational, schedule, legal & political feasibility; the Baseline Project Plan"],
    ["Unit 1  Systems development environment (done)",
     "Unit 2  Project management (done)",
     "Unit 5  Analysis (requirements, DFDs, E-R)",
     "Unit 6  Design (database, forms, interfaces)",
     "Unit 7  Implementation & maintenance",
     "Unit 8  Object-oriented development (UML)",
     "(The official syllabus has no Unit 3.)"],
    label="THIS UNIT  ·  S11–S15")

add_table_slide("Unit 4 · Running case","Our running case — the numbers this unit uses",
    ["Item","Detail (Model College SIS — fictional)"],
    [["Organisation","Model College, Lakeside Road, Pokhara — ~1,800 BIM/BBA/BBS students"],
     ["Today","Admission in a paper register, fees in Excel, marks in separate sheets per department"],
     ["Proposed system","SIS: admission, fees (cash/eSewa/Khalti), exam forms, results, SMS, parent portal"],
     ["Who builds it","Fewa Tech, Pokhara (fictional) — Scrum team; IT coordinator is Product Owner"],
     ["One-time cost","NPR 28,00,000 (development, hardware, data conversion, training)"],
     ["Recurring cost","NPR 4,00,000 per year (maintenance contract, hosting, SMS)"],
     ["Tangible benefit","NPR 12,00,000 per year (overtime saved, fee leakage recovered, paper saved)"],
     ["Life & rate","5-year life · discount rate 10% · ~9 months to build, start Shrawan 2083"]],
    widths=[1.5,5.0],
    note="These figures are used in every Unit 4 solved problem — and must agree with Unit 2's budget.")

# ============================================================ S11
add_divider("Session 11 · Lecture hour 1 (of 5)","Identifying & Selecting Systems Development Projects",
    "The principal of Model College has about NPR 30 lakh for IT this year. Accounts wants a fee system, the librarian wants a library system, and the BIM teachers want an e-learning portal. All three are good ideas. There is money for one. Who decides — and on what basis?",
    "OPENING HOOK [~5 min]. Take a quick show of hands: which project would you fund? Agenda: sources of requests → 3-step process → criteria → weighted scoring.")

concept_understand("S11 · Concept 1 · [THEORY]","Where Project Requests Come From",
    "Systems development projects are identified by four kinds of sources: top management, a steering committee, user departments, and the IS (IT) group. Each source sees the organisation from a different height, so each tends to propose a different kind of project.",
    ["Top management proposes big, strategic, long projects (\"one SIS for the whole college\").",
     "A steering committee — managers from several departments — weighs cross-department value and cost.",
     "User departments propose small, local fixes fast (\"an Excel macro for late fees\").",
     "The IS group proposes technical integration and upgrades (\"move the server to the cloud\")."],
    None,"The higher the source, the bigger and more strategic the project.",
    "~8 min. Ask which source the three hook projects came from.")
add_comparison_table("S11 · Concept 1 · comparison","Four sources of project requests (adapted from Valacich & George)",
    ["Source","Typical focus","Typical project","Strength","Weakness"],
    [["Top management","Strategic, whole-organisation","College-wide SIS","Big strategic payoff","Large, long, risky"],
     ["Steering committee","Cross-department","Shared fee + exam module","Formal cost-benefit; balanced","Slow; politics between members"],
     ["User department","Narrow, local, non-strategic","Late-fee Excel tool (accounts)","Fast; few approvals","Islands of data; duplication"],
     ["IS / IT group","Integration, technology","Move server to cloud; backups","Fits existing systems","Less attention to business value"]],
    widths=[1.5,1.8,2.0,1.9,1.9],
    note="Real colleges mix these: at Model College the principal sponsors the SIS, a steering committee ranks requests, and the IT officer advises.")
add_examples_table("S11 · Concept 1 · examples","Requests at Model College — who asked, and what it means",
    ["Request","Source","Size","What happens if it is chosen"],
    [["One SIS for admission, fees, exams, results","Principal (top management)","Large · 9 months","Whole college changes; big benefit, big risk"],
     ["Block exam form until dues are cleared","Steering committee","Medium","Fee and exam offices must agree on one rule"],
     ["SMS reminder for unpaid fees","Accounts (user dept.)","Small · 2 weeks","Quick win; may duplicate the student list"],
     ["Online library catalogue","Librarian (user dept.)","Medium","Useful, but separate from student records"],
     ["Daily cloud backup of Excel files","IT officer (IS group)","Small","Safer data; no new business feature"],
     ["Parent login to see marks and dues","Principal + steering committee","Medium","Better parent trust; needs SIS data first"]],
    widths=[2.7,2.0,1.4,2.9])
concept_apply("S11 · Concept 1 · [THEORY]","Where Project Requests Come From",
    "At Model College the accountant asks for an SMS-reminder app (user department), the IT officer asks for cloud backup (IS group), and the principal asks for one integrated SIS (top management). The steering committee — principal, accountant, exam chief, IT officer — receives all three and must rank them.",
    "\"Requests only come from the IT department.\" Most requests come from users and managers who feel a business pain. The IT group is only one of four sources — and often the least strategic one.",
    "Project requests come from four sources: top management (strategic, large, long projects), a steering committee (cross-functional projects with formal cost-benefit review), user departments (narrow, fast, local projects), and the IS group (projects that integrate with existing systems). The source shapes the project's size, scope and strategic value.",
    "top management · steering committee · user department · IS development group · strategic focus")

concept_understand("S11 · Concept 2 · [THEORY]","The Identification & Selection Process",
    "Project identification and selection is a three-step process: (1) identify potential development projects, (2) classify and rank them using agreed criteria, and (3) select the projects to fund and start. Its output is a schedule of approved projects.",
    ["Identify: collect all requests (from the four sources) into one list.",
     "Classify & rank: score each request on the same criteria, with weights agreed in advance.",
     "Select: fund the top projects that fit the budget and staff; the rest wait or are dropped.",
     "Repeat every year — and re-decide after each phase (incremental commitment)."],
    "s11_selection_process.png","Collect → compare → commit. Same yardstick for every request.",
    "~8 min. Walk the picture left to right with the three college requests.")
add_table_slide("S11 · Concept 2 · scaffolding","The three steps — what happens at Model College",
    ["Step","Key question","Activity","SIS example"],
    [["1  Identify","What could we build?","Gather requests from all four sources","List: SIS, library system, e-learning portal"],
     ["2  Classify & rank","Which matters most?","Score each request on weighted criteria","Steering committee scores the three (S11 solved problem)"],
     ["3  Select","What do we fund now?","Match top-ranked projects to budget and staff","SIS approved; library deferred to next year"],
     ["Output","What did we decide?","Schedule of approved projects","SIS starts Shrawan 2083; library reconsidered 2084"]],
    widths=[1.5,1.9,2.6,3.0])
add_examples_table("S11 · Concept 2 · examples","Incremental commitment — decision points in the SIS project",
    ["After this phase…","Decision options","What the college learns","Benefit of deciding again"],
    [["Project selection","Fund / defer / drop","SIS ranks first (4.00)","Money goes to the most valuable idea"],
     ["Planning (Unit 4)","Go / redirect / cancel","NPV positive but small (NPR 2.3 lakh)","Can still stop before big spending"],
     ["Analysis (Unit 5)","Continue / cut scope","Parent portal needs more than expected","Scope trimmed before design"],
     ["Design (Unit 6)","Build / change design","Payment link needs a different API","Fix on paper, not in code"],
     ["Each sprint review","Next sprint / re-plan","Clerks find the fee screen slow","Course corrected within 2 weeks"],
     ["After go-live","Maintain / enhance / retire","Usage data on modules","Investment kept under review"]],
    widths=[1.8,1.8,2.6,2.4],
    note="Incremental commitment = you never sign a blank cheque. The project earns the next phase's money at each step.")
concept_apply("S11 · Concept 2 · [THEORY]","The Identification & Selection Process",
    "The college's steering committee lists the three requests (identify), scores them on five weighted criteria — SIS 4.00, library 3.45, e-learning 3.10 (classify & rank) — and funds the SIS this year while the library system is deferred (select). Their minute is the 'schedule of approved projects'.",
    "\"Once a project is selected, it is committed until the end.\" Selection is incremental commitment: after planning, analysis and design the project is re-evaluated and can be redirected or cancelled.",
    "Project identification and selection has three steps: identifying potential projects from all sources; classifying and ranking them on agreed, weighted criteria; and selecting the projects to fund, matched to available resources. The deliverable is a schedule of specific IS development projects. Decisions follow incremental commitment — each project is re-evaluated after every phase.",
    "identification · classification & ranking · selection · schedule of projects · incremental commitment")

concept_understand("S11 · Concept 3 · [THEORY]","Evaluation Criteria for Ranking Projects",
    "Projects are ranked on criteria such as strategic alignment, potential benefits, resource availability, project size and duration, and technical difficulty or risk. Value-chain analysis helps by showing where in the organisation's activities a system adds the most value.",
    ["Strategic alignment: does it move the organisation toward its mission and objectives?",
     "Benefits vs resources: how much value, and do we have the money, people and time?",
     "Size & risk: larger, newer-technology projects are riskier and score lower on those criteria.",
     "Weights reflect priorities; agree them BEFORE scoring so no project is favoured."],
    None,"Agree the ruler before you measure the projects.",
    "~8 min. Stress: weights agreed first, then scores.")
add_table_slide("S11 · Concept 3 · scaffolding","Evaluation criteria — the question behind each one",
    ["Criterion","Question it asks","SIS answer","Library-system answer"],
    [["Strategic alignment","Does it serve the mission/objectives?","Yes — 'faster, transparent services'","Partly — supports study, not admin"],
     ["Value chain","Which core activity does it improve?","Admission, fees, exams (core)","Library service (support)"],
     ["Potential benefits","How much value, tangible + intangible?","NPR 12 lakh/yr + parent trust","Fewer lost books; smaller"],
     ["Resource availability","Money, people, time available?","Needs most of the budget","Fits budget easily"],
     ["Size / duration","How big and how long?","Large — 9 months","Small — 3 months"],
     ["Technical risk","How new / uncertain is the technology?","Medium — payment APIs new","Low — standard package"]],
    widths=[1.7,2.4,2.4,2.2])
add_examples_table("S11 · Concept 3 · examples","Strong vs weak project candidates (college first, then other Nepal cases)",
    ["Candidate","Verdict","Why (criteria)","Consequence if funded"],
    [["Model College SIS","Strong","High alignment + benefits; medium risk","Core processes fixed; trust rises"],
     ["Model College new website theme","Weak","Low benefit; no strategic change","Money spent, no pain removed"],
     ["Model College e-learning portal (now)","Medium","Aligned, but no student data yet; risky","Built on Excel data — rework later"],
     ["Cooperative mobile app before core system","Weak","Builds on unreliable records","App shows wrong balances"],
     ["Hospital token/queue system","Strong","Small, cheap, visible benefit","Shorter OPD queues quickly"],
     ["Municipality custom ERP from scratch","Weak","Huge size + high risk; no IT staff","Late, over budget, abandoned"],
     ["Bank's eSewa/Khalti QR integration","Strong","Strategic; proven technology","More digital payments, fewer cash queues"]],
    widths=[2.4,1.0,2.7,2.6])
concept_apply("S11 · Concept 3 · [THEORY]","Evaluation Criteria",
    "The steering committee agrees weights first: strategic alignment 30, benefits 25, resources 15, size 10, technical risk 20. The SIS scores high on alignment and benefits but low on size; the library system scores high on resources and risk but low on alignment. Weighted totals, not gut feeling, decide.",
    "\"Pick the project with the biggest benefit.\" A big benefit with unavailable resources or very high risk can lose to a smaller, surer project. Ranking uses ALL criteria, weighted.",
    "Projects are evaluated on criteria such as strategic alignment, value-chain contribution, potential tangible and intangible benefits, resource availability, project size and duration, and technical difficulty and risk. The organisation agrees weights for these criteria in advance, scores each project, and ranks them by weighted total so that selection is consistent and defensible.",
    "evaluation criteria · strategic alignment · value-chain analysis · weighting · technical risk")

add_comparison_table("S11 · Solved problem · data","Weighted scoring — the data (scores 1–5, 5 = best; for risk, 5 = LOWEST risk)",
    ["Criterion (weight)","A  SIS","B  Library system","C  E-learning portal"],
    [[f"{c} ({w})"]+[str(PROJ[p][i]) for p in PROJ] for i,(c,w) in enumerate(CRIT)]+
    [["Weighted total (÷100)"]+[f"{WS[p]:.2f}" for p in PROJ]],
    widths=[2.6,1.4,1.8,1.8],
    note="Weights add to 100. Weighted total = Σ (score × weight) ÷ 100, so the maximum possible is 5.00.")
add_solved_problem("S11 · Solved problem · [EXAMPLE]","Choose one of three college projects by weighted scoring",
    "Model College can fund ONE project this year: (A) the SIS, (B) a library management system, (C) an e-learning portal. The steering committee agreed weights: strategic alignment 30, potential benefits 25, resource availability 15, size/duration 10, technical risk 20. Scores (1–5) are in the previous table. Which project should be selected?",
    ["Check the weights add to 100: 30 + 25 + 15 + 10 + 20 = 100. ✔",
     "A (SIS): 5×30 + 5×25 + 3×15 + 2×10 + 3×20 = 150 + 125 + 45 + 20 + 60 = 400 → 400 ÷ 100 = 4.00.",
     "B (Library): 3×30 + 3×25 + 4×15 + 4×10 + 4×20 = 90 + 75 + 60 + 40 + 80 = 345 → 3.45.",
     "C (E-learning): 4×30 + 3×25 + 3×15 + 3×10 + 2×20 = 120 + 75 + 45 + 30 + 40 = 310 → 3.10.",
     "Rank: A 4.00 > B 3.45 > C 3.10. Sanity check: A loses on size and resources but wins strongly on the two heaviest criteria."],
    f"Select the SIS (weighted score {WS['A  SIS']:.2f} of 5.00). The library system ({WS['B  Library system']:.2f}) is the runner-up and can be scheduled next year; the e-learning portal ({WS['C  E-learning portal']:.2f}) should wait until the SIS provides clean student data. Always show the multiplication, the totals, AND one sentence explaining why the winner wins.",
    "~6 min. Let pairs compute B and C before revealing.")
add_image_slide("S11 · Solved problem · picture","The weighted scores, criterion by criterion",
    "s11_weighted_scores.png","Each coloured block = score × weight ÷ 100. The SIS wins on the two heaviest criteria (alignment, benefits).")

add_activity("S11 — 'Change the weights'  ·  ~5 min",
    ["In pairs: the college board says 'we have little money this year' — raise resource availability to 35 and cut strategic alignment to 10 (others unchanged).",
     "Recompute the three weighted totals using the same scores.",
     "Does the winner change? Write one sentence explaining why.",
     "Share: what does this tell you about who sets the weights?"],
    "New totals: A = (50+125+105+20+60)/100 = 3.60; B = (30+75+140+40+80)/100 = 3.65; C = (40+75+105+30+40)/100 = 2.90. The library system now narrowly wins. Lesson: weights encode priorities — agree them before scoring, openly, or the ranking can be steered.",
    "ACTIVITY [~5 min]. Have one pair show working on the board.")
add_quiz("S11 — Quick Check  ·  ~5 min",
    [("Q1.  Which source typically proposes small, fast, local projects?","q"),
     ("a) top management   b) steering committee   c) ✅ user departments   d) the board","a"),
     ("     Why: user departments see one local pain and want it fixed quickly.","o"),
     ("Q2.  The correct order of the selection process is:","q"),
     ("a) select → rank → identify   b) ✅ identify → classify & rank → select   c) rank → identify → select","a"),
     ("Q3.  'Re-deciding after each phase whether to continue' is called:","q"),
     ("a) scope creep   b) ✅ incremental commitment   c) bottom-up planning   d) baselining","a"),
     ("Q4.  Weights 40/40/20, scores 3, 4, 5. Weighted total?","q"),
     ("✅ (3×40 + 4×40 + 5×20) ÷ 100 = (120 + 160 + 100) ÷ 100 = 3.80","a"),
     ("Discussion: who should sit on the college's steering committee, and why not only the IT officer?","o")],
    "QUIZ [~5 min].")
add_summary("S11 · Summary  ·  [~2 min]",
    ["Requests come from top management, a steering committee, user departments, and the IS group — each with its own focus.",
     "Process: identify → classify & rank on weighted criteria → select; output = a schedule of approved projects.",
     "Weighted scoring makes choices consistent; incremental commitment lets you stop or redirect after every phase."],
    "Every college, bank and ministry in Nepal has more IT ideas than money. The analyst who can rank them transparently — with a table, not a hunch — earns management's trust.",
    "S12 — corporate strategic planning and IS planning: where the 'strategic alignment' score actually comes from.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S12
add_divider("Session 12 · Lecture hour 2 (of 5)","Corporate & Information Systems Planning",
    "Five years ago the accounts office bought a fee program, the exam section built its own marks sheets, and the library bought a catalogue app. Each worked alone. Today none of them share a student list, and every student is typed in three times. Nobody planned this — and that is exactly the problem.",
    "OPENING HOOK [~5 min]. Ask: whose job was it to stop this? Agenda: why plan → corporate strategic plan → IS plan → top-down vs bottom-up.")

concept_understand("S12 · Concept 1 · [THEORY]","Why a Planning-Based Approach?",
    "A planning-based approach selects projects because they fit a written organisational plan, rather than ad hoc — whoever asks loudest. Without a plan, organisations build islands of systems that duplicate data, cannot talk to each other, and do not serve the strategy.",
    ["Ad hoc selection reacts to today's pain; planned selection serves the next 3–5 years.",
     "A plan shows which systems must come first (shared data before reports built on it).",
     "It lets managers compare projects against the same strategic goals.",
     "Planning costs time, but prevents rework and duplicate spending later."],
    None,"No plan → islands of systems. A plan → one connected system.",
    "~6 min. Use the hook story as the 'before' picture.")
add_examples_table("S12 · Concept 1 · examples","Ad hoc vs planned project selection — what actually happens",
    ["Situation","Ad hoc result","Planned result","Benefit of planning"],
    [["Accounts wants a fee app","Buys its own; own student list","Fee module of one SIS","One student record, no re-typing"],
     ["Exam wants faster results","Bigger Excel sheets","Marks module reads SIS data","Results linked to dues and courses"],
     ["Parents want online marks","Separate parent site","Parent portal on SIS data","No double data entry"],
     ["Library wants a catalogue","Stand-alone app","Scheduled after SIS, linked to students","Borrowing tied to enrolment"],
     ["IT officer wants a new server","Bought before needs are known","Sized for the SIS plan","No under/over-buying"],
     ["Bank: branches buy own tools","Customer data in 50 places","Central core-banking first","One view of each customer"]],
    widths=[2.2,2.3,2.4,2.3])
concept_apply("S12 · Concept 1 · [THEORY]","Why a Planning-Based Approach?",
    "Before planning, Model College paid three times for three systems that each stored the student list. With a plan, the steering committee decides: build the SIS student database first, then add fees, exams, parent portal and — next year — the library, all on the same data.",
    "\"Planning delays real work, so skip it and start coding.\" Unplanned projects are fast to start but expensive to live with: duplicated data, systems that can't connect, and repeated purchases. Planning is cheap compared to rebuilding.",
    "A planning-based approach selects and sequences IS projects according to the organisation's strategic plan and IS plan rather than ad hoc requests. It prevents isolated systems with duplicated, inconsistent data, ensures shared foundations are built first, and lets projects be compared against common strategic goals.",
    "ad hoc selection · planning-based approach · islands of information · sequencing")

concept_understand("S12 · Concept 2 · [THEORY]","Corporate Strategic Planning",
    "Corporate strategic planning is the ongoing process of defining an organisation's mission, objectives and strategies. It describes where the organisation is now (current enterprise), where it wants to be (future enterprise), and the plan to move between them.",
    ["Mission statement: why the organisation exists — its purpose, in a few sentences.",
     "Objective statements: measurable goals that move it toward the mission.",
     "Competitive strategy: how it will win — low cost, differentiation, or focus on a niche.",
     "IS planning then asks which information systems support these choices."],
    "s12_strategic_planning.png","Mission = why. Objectives = what, measurably. Strategy = how we win.",
    "~8 min. Build Model College's mission and objectives with the class.")
add_table_slide("S12 · Concept 2 · scaffolding","Model College's strategic plan (fictional)",
    ["Element","Model College","What IS must support"],
    [["Mission","Affordable, quality management education with transparent, caring services","Services that are fast, fair and visible"],
     ["Objective 1","Admission processed within 1 day (now 1 week) by 2084","Online admission module"],
     ["Objective 2","Fee dues known in real time; leakage below 1%","Fee module with eSewa/Khalti + receipts"],
     ["Objective 3","Results published within 30 days of exams","Marks & results module"],
     ["Objective 4","Every parent can see marks & dues online","Parent portal + SMS"],
     ["Competitive strategy","Differentiation: 'most transparent college in Pokhara'","An SIS that parents and students trust"]],
    widths=[1.7,4.0,2.6])
add_comparison_table("S12 · Concept 2 · comparison","Three competitive strategies — with Nepal examples",
    ["Strategy","Meaning","Nepal example","IS that supports it"],
    [["Low-cost producer","Win by being cheapest","Budget airline; low-fee community campus","Cost control, automation, lean staff"],
     ["Product differentiation","Win by being different/better","Hospital with online reports; Model College's transparency","Customer portals, quality tracking"],
     ["Product focus / niche","Win by serving one segment very well","Trekking agency for one region; IT-only college","Specialised CRM, niche booking"]],
    widths=[1.7,2.0,2.8,2.4])
concept_apply("S12 · Concept 2 · [THEORY]","Corporate Strategic Planning",
    "Model College's mission promises 'transparent, caring services'. Objective: fee dues known in real time with leakage under 1%. Strategy: differentiation — be the most transparent college in Pokhara. That chain is why the SIS scored 5 on strategic alignment in S11: it directly delivers objectives 1–4.",
    "\"A mission statement is a slogan on the website.\" A real mission drives objectives, objectives drive projects. If no objective needs a proposed system, the system has no strategic alignment.",
    "Corporate strategic planning is an ongoing process that defines the organisation's mission (why it exists), objectives (measurable goals) and competitive strategy (low-cost, differentiation or focus) to move from the current enterprise to a desired future enterprise. It must come before IS planning, which identifies the information systems that support it.",
    "corporate strategic planning · mission statement · objective statements · competitive strategy · current vs future enterprise")

concept_understand("S12 · Concept 3 · [THEORY]","Information Systems Planning (ISP)",
    "Information systems planning is an orderly way to assess the information needs of an organisation and define the systems, databases and technologies that will best satisfy them. It is done in three steps: describe the current situation, set the future direction, and develop a transformation plan.",
    ["Current situation: which systems, data, people and technology exist today?",
     "Future direction: which systems and data does the strategic plan require?",
     "Transformation plan: which projects, in what order, with what resources?",
     "Planning matrices link functions, data and locations to spot shared data."],
    None,"ISP turns the strategic plan into a list of systems and the order to build them.",
    "~8 min. Show the matrix — students meet these entities again in Unit 5 E-R.")
add_table_slide("S12 · Concept 3 · matrix","A planning matrix: college functions × data entities (C = create, U = use)",
    ["Function","STUDENT","FEE_INVOICE / PAYMENT","MARKS","COURSE"],
    [["Admission","C","—","—","U"],
     ["Fee collection","U","C","—","—"],
     ["Exam form processing","U","U (dues = 0?)","—","U"],
     ["Marks & results","U","—","C","U"],
     ["Parent portal","U","U","U","U"],
     ["Library (later)","U","U (fines)","—","—"]],
    widths=[2.2,1.3,2.2,1.3,1.3],
    note="Read down a column: STUDENT is used by EVERY function — so the shared student database must be built first. That is the transformation plan's first step.")
add_table_slide("S12 · Concept 3 · scaffolding","Outline of the college's Information Systems Plan",
    ["Section","Contents","Model College example"],
    [["Organisational mission & strategy","From the corporate plan","Transparency; objectives 1–4"],
     ["IS mission & constraints","Role of IS; budget, staff, policy limits","'IS makes every service visible'; NPR 30 lakh; 1 IT officer"],
     ["Current situation","Systems, data, hardware, skills today","Register, Excel, Facebook page, 12 PCs"],
     ["Long-term plan (3–5 yrs)","Target systems and data","SIS + library + e-learning on one database"],
     ["Short-term plan (1 yr)","Projects to start now","SIS (fees, exams, results) — this year"],
     ["Conclusions","Risks, dependencies, review dates","Data migration risk; review each Chaitra"]],
    widths=[2.3,2.5,3.6])
concept_apply("S12 · Concept 3 · [THEORY]","Information Systems Planning",
    "Model College's IS plan: current situation — register, Excel and a Facebook page; future direction — one SIS database used by every office; transformation plan — year 1 SIS (fees, exams, results, parent portal), year 2 library, year 3 e-learning. The function-to-data matrix proved STUDENT must come first.",
    "\"IS planning means deciding which computers to buy.\" Hardware is a small part. ISP decides which SYSTEMS and DATA the organisation needs and in which order; technology choices follow from that.",
    "Information systems planning is an orderly means of assessing an organisation's information needs and defining the systems, databases and technologies that best satisfy them. It describes the current situation, determines the future direction from the corporate strategic plan, and develops a transformation plan of projects. Planning matrices link functions, data and locations.",
    "information systems planning (ISP) · transformation plan · planning matrix · function-to-data entity · IS plan")

concept_understand("S12 · Concept 4 · [THEORY]","Top-Down vs Bottom-Up Planning",
    "Top-down planning starts from the organisation's mission and strategy and works down to the systems and projects needed. Bottom-up planning starts from current business problems in individual departments and builds projects up from them. Valacich & George favour top-down for IS planning.",
    ["Top-down gives a broad view; systems fit together and share data.",
     "Top-down needs senior managers' time and commitment.",
     "Bottom-up fixes local pain quickly but can miss the big picture.",
     "Bottom-up projects often overlap or leave gaps between departments."],
    "s12_is_planning.png","Top-down: strategy → systems. Bottom-up: problems → systems.",
    "~7 min. Point back to the hook: that college grew bottom-up.")
add_comparison_table("S12 · Concept 4 · comparison","Top-down vs bottom-up planning",
    ["Dimension","Top-down","Bottom-up"],
    [["Starting point","Mission, objectives, strategy","Current problems in departments"],
     ["Who drives it","Senior management + steering committee","Department heads and users"],
     ["View","Broad, whole organisation","Narrow, one office at a time"],
     ["Integration","Systems planned to share data","Islands of systems likely"],
     ["Speed to first result","Slower to start","Fast, quick wins"],
     ["Main risk","Plan too abstract if managers disengage","Duplication, gaps, misalignment"],
     ["Model College example","Plan says: shared SIS first, then library","Each office buys its own tool (the hook story)"]],
    widths=[1.8,3.0,3.0],
    note="In practice: plan top-down, then collect bottom-up requests and check each one against the plan.")
concept_apply("S12 · Concept 4 · [THEORY]","Top-Down vs Bottom-Up Planning",
    "Bottom-up, Model College got three disconnected tools. Top-down, the principal and steering committee start from 'transparent services' and derive one SIS on shared data. They still collect bottom-up requests — e.g. the accountant's SMS reminder — but now it becomes a feature of the SIS, not a separate app.",
    "\"Bottom-up is wrong and should never be used.\" Bottom-up requests reveal real pain. The trap is using ONLY bottom-up; good planning sets direction top-down and fits bottom-up requests into it.",
    "Top-down planning derives information systems from the organisation's mission, objectives and strategy, giving a broad, integrated view but needing management commitment. Bottom-up planning starts from current departmental problems, giving quick, practical results but risking duplicated data, gaps and poor alignment. IS planning is preferably top-down, informed by bottom-up requests.",
    "top-down planning · bottom-up planning · integration · alignment · islands of systems")

add_activity("S12 — 'Mission to project'  ·  ~5 min",
    ["In groups of 3, choose ONE Model College objective from the strategic-plan table.",
     "Name the system or module that supports it.",
     "Name the data entities it needs (STUDENT, FEE_INVOICE, MARKS…) — does another function already create them?",
     "Decide: top-down or bottom-up — which way did you just plan?"],
    "Example: Objective 3 'results in 30 days' → marks & results module → needs STUDENT, COURSE, MARKS; STUDENT is created by admission, so admission must be built first. Working from objective to system is top-down planning.",
    "ACTIVITY [~5 min].")
add_quiz("S12 — Quick Check  ·  ~5 min",
    [("Q1.  'Results published within 30 days of exams' is a:","q"),
     ("a) mission statement   b) ✅ objective statement   c) competitive strategy   d) transformation plan","a"),
     ("     Why: it is a measurable goal that moves the college toward its mission.","o"),
     ("Q2.  A college that wins by being the most transparent follows which strategy?","q"),
     ("a) low-cost   b) ✅ differentiation   c) focus   d) bottom-up","a"),
     ("Q3.  ISP's three steps are current situation, future direction, and:","q"),
     ("a) coding   b) ✅ transformation plan   c) walkthrough   d) NPV","a"),
     ("Q4.  Main risk of bottom-up planning?","q"),
     ("✅ Isolated systems with duplicated data that do not serve the overall strategy","a"),
     ("Discussion: name a Nepali organisation whose systems clearly grew bottom-up. What would a plan have changed?","o")],
    "QUIZ [~5 min].")
add_summary("S12 · Summary  ·  [~2 min]",
    ["Plan-based selection avoids islands of systems; ad hoc selection rewards whoever asks loudest.",
     "Corporate strategic planning sets mission, objectives and competitive strategy; IS planning derives systems, data and their order.",
     "Prefer top-down planning (strategy → systems), then fit bottom-up requests into the plan."],
    "Every large Nepali institution — banks moving to one core-banking system, ministries joining the Nagarik App — is paying today for years of bottom-up IT. Analysts who plan top-down prevent that bill.",
    "S13 — the SIS is chosen. How is the project initiated and planned, and what are the six feasibility questions?",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S13
add_divider("Session 13 · Lecture hour 3 (of 5)","Initiating & Planning the Project; the Six Feasibility Types",
    "The steering committee has selected the SIS. The principal phones Fewa Tech: 'Good news — can you start coding on Monday?' The senior developer replies: 'Not yet. We don't know the scope, the budget, the risks, or whether the clerks will even use it.' What has to happen between 'selected' and 'start building'?",
    "OPENING HOOK [~5 min]. Agenda: the SSR → initiation → planning & scope → six feasibility types.")

concept_understand("S13 · Concept 1 · [THEORY]","The System Service Request (SSR)",
    "A System Service Request (SSR) is the standard form an organisation uses to formally ask for a new or changed information system. It names the requester, describes the problem and the service wanted, and states urgency and contacts. An approved SSR triggers project initiation.",
    ["Written by the business side (the user or manager who feels the problem), not by IT.",
     "Describes the PROBLEM and the desired service — not a technical solution.",
     "Reviewed by the steering committee alongside other SSRs (S11 process).",
     "Once approved, a project manager is assigned and initiation begins."],
    None,"SSR = the formal 'please help us' that starts the SDLC.",
    "~6 min. Show the SSR table as if it were the real form.")
add_table_slide("S13 · Concept 1 · scaffolding","The SIS System Service Request — field by field",
    ["SSR field","Model College SIS entry"],
    [["Requested by","Principal (sponsor); contact: IT coordinator"],
     ["Date / urgency","Baisakh 2083 · HIGH — must be live before next admission season"],
     ["Type of request","New system (replaces register + Excel files)"],
     ["Problem statement","Student typed 3×; dues found late; results take 2+ months; parents phone daily"],
     ["Service requested","One SIS: admission, fees, exam forms, results, notices/SMS, parent portal"],
     ["Liaison","IT coordinator (later Product Owner); accountant; exam section chief"],
     ["Sponsor sign-off","Principal — approved by steering committee after weighted scoring (S11)"]],
    widths=[1.8,6.0])
concept_apply("S13 · Concept 1 · [THEORY]","The System Service Request",
    "Model College's principal submits an SSR: problem — the same student is typed three times, dues surface only at exam-form time, results take two months; service — one integrated SIS; urgency — live before next admission. The steering committee approves it and Fewa Tech's senior analyst is named project manager.",
    "\"The SSR should specify the technology — Laravel, MySQL, cloud.\" An SSR states the business problem and the service needed. Choosing technology is a later design decision; fixing it in the SSR closes off better options.",
    "A System Service Request is a standard form used to request the development or change of an information system. It records the requester and sponsor, the problem, the service requested, urgency and a liaison contact. It describes the business need rather than a technical solution, and its approval by the steering committee starts project initiation and planning.",
    "System Service Request (SSR) · sponsor · liaison · problem statement · project initiation")

concept_understand("S13 · Concept 2 · [THEORY]","Project Initiation",
    "Project initiation is the first part of the planning phase: it assembles the team and organises the project so that planning can begin. Its activities are forming the team, building a relationship with the customer, writing an initiation plan, setting management procedures, and setting up the project environment and workbook.",
    ["Team: project manager, analysts, developers, user representatives.",
     "Customer relationship: who decides, who must be consulted, how often you meet.",
     "Procedures: how to report progress, handle changes, store documents.",
     "Project workbook: one shared place for every plan, minute and deliverable."],
    "s13_initiation_planning.png","Initiation organises the people; planning organises the work.",
    "~7 min. Left half of the picture.")
add_table_slide("S13 · Concept 2 · scaffolding","Initiation activities — done for the SIS",
    ["Initiation activity","What it means","Model College SIS"],
    [["Establish the initiation team","Who works on planning","Fewa Tech senior analyst + IT coordinator + accountant"],
     ["Relationship with the customer","Know the customer and decision-makers","Weekly meeting with the principal; IT coordinator = day-to-day contact"],
     ["Establish the initiation plan","How initiation itself will run","Two-week plan: interviews, SSR review, draft scope"],
     ["Management procedures","Reporting, change, communication rules","Friday status email; change requests via IT coordinator"],
     ["Project environment & workbook","Tools and shared document store","Shared Google Drive 'SIS-Workbook'; Trello board; Git repo"]],
    widths=[2.4,2.4,3.6])
concept_apply("S13 · Concept 2 · [THEORY]","Project Initiation",
    "In week 1 Fewa Tech forms the SIS initiation team, agrees with the principal that the IT coordinator speaks for the college day to day, sets a Friday status email and a change-request rule, and opens a shared 'SIS-Workbook' folder. Only then does detailed planning start.",
    "\"Initiation is paperwork — skip it and start planning.\" Without agreed contacts, procedures and a workbook, every later decision is argued again and documents are lost. Most early project fights are initiation failures.",
    "Project initiation organises the project so planning can begin. Its activities are establishing the initiation team, building the relationship with the customer, establishing the initiation plan, setting management procedures for reporting, change and communication, and establishing the project management environment and project workbook.",
    "project initiation · initiation team · management procedures · project workbook · customer relationship")

concept_understand("S13 · Concept 3 · [THEORY]","Project Planning & the Scope Statement",
    "Project planning defines clear, separate activities and the work needed for each. Its first step is describing the project scope — what the system will and will not do — together with alternatives and feasibility. It then divides work into tasks, estimates resources, schedules them, and plans communication, risk and budget.",
    ["Scope statement: in-scope and out-of-scope features, written down and agreed.",
     "Alternatives: build, buy a package, or extend Excel — compared on feasibility.",
     "Tasks, time, people and cost: the Gantt chart and budget from Unit 2.",
     "Outputs: the Baseline Project Plan and a Statement of Work (SOW)."],
    None,"If it isn't written as in scope, it is out of scope.",
    "~8 min. Spend time on out-of-scope items — that's where disputes start.")
add_table_slide("S13 · Concept 3 · scaffolding","Planning activities — done for the SIS",
    ["Planning activity","Model College SIS result"],
    [["Describe scope, alternatives, feasibility","Scope table (next slide); 3 alternatives; six feasibility checks (S14–S15)"],
     ["Divide the project into tasks","Work breakdown: admission, fees, exams, results, notices, parent portal"],
     ["Estimate resources & schedule","6-person team; ~9 months from Shrawan 2083 (Gantt from Unit 2)"],
     ["Communication plan","Friday email; sprint review every 2 weeks; monthly steering meeting"],
     ["Standards & procedures","Coding standard; BS dates on receipts; Git branching"],
     ["Identify & assess risk","Payment API, data migration, user resistance (S15)"],
     ["Preliminary budget","NPR 28,00,000 one-time + NPR 4,00,000/yr (S14)"],
     ["Statement of Work + Baseline Project Plan","SOW for the principal to sign; BPP reviewed in a walkthrough (S15)"]],
    widths=[3.0,5.4])
add_examples_table("S13 · Concept 3 · examples","SIS scope — in or out? (and what happens if it is unclear)",
    ["Feature","In / out of scope","Reason","If left unclear…"],
    [["Online admission form","IN","Core objective 1","—"],
     ["Fee payment by eSewa/Khalti","IN","Core objective 2","—"],
     ["Marks entry & result publication","IN","Core objective 3","—"],
     ["Parent portal + SMS","IN","Core objective 4","—"],
     ["Library management","OUT (year 2)","Deferred in S11 selection","Team builds it 'for free' → schedule slips"],
     ["Staff payroll","OUT","Not a student service; HR has its own","Accountant expects it → dispute at go-live"],
     ["Hostel & transport","OUT","Few users; separate request later","Scope creep from hostel warden"],
     ["Mobile app (Android/iOS)","OUT (web works on phones)","Budget; responsive web is enough","Vendor and college argue over 'app'"]],
    widths=[2.4,1.6,2.4,2.6],
    note="Scope creep = uncontrolled growth of scope after agreement. A written out-of-scope list is the cheapest defence.")
concept_apply("S13 · Concept 3 · [THEORY]","Project Planning & the Scope Statement",
    "Fewa Tech's planning for the SIS produces a scope statement (admission, fees, exams, results, notices, parent portal IN; library, payroll, hostel, native mobile app OUT), a task list, a 9-month schedule, a communication plan, a risk list and a budget of NPR 28 lakh plus NPR 4 lakh a year — all feeding the Baseline Project Plan.",
    "\"Scope is obvious — everyone knows what an SIS is.\" Each person imagines a different SIS (the accountant imagines payroll in it). Unwritten scope is the main cause of scope creep and end-of-project disputes.",
    "Project planning defines the activities and work needed to complete the project. It describes the scope, alternatives and feasibility; divides the work into tasks; estimates resources and creates a schedule; and develops communication, standards, risk and budget plans. Its outputs are the Statement of Work and the Baseline Project Plan.",
    "project planning · scope statement · scope creep · work breakdown · Statement of Work (SOW)")

concept_understand("S13 · Concept 4 · [THEORY]","The Six Types of Feasibility",
    "Feasibility assessment asks whether the proposed project is worth doing and can succeed. Valacich & George name six types: economic, technical, operational, schedule, legal and contractual, and political. A project must pass all six — failing any one can sink it.",
    ["Economic: do benefits exceed costs over the system's life? (S14)",
     "Technical: can we build it with available technology and skills? (S15)",
     "Operational / schedule: will people use it, and can it be ready in time?",
     "Legal & contractual / political: any legal block, and who may resist?"],
    "s13_feasibility_six.png","Six questions: worth it? buildable? used? on time? legal? accepted?",
    "~8 min. Each type gets one line now; S14–S15 go deep.")
add_comparison_table("S13 · Concept 4 · comparison","The six feasibility types compared",
    ["Type","Key question","Evidence used","Model College SIS answer"],
    [["Economic","Do benefits outweigh costs?","NPV, ROI, break-even","NPV +NPR 2.3 lakh, break-even 4.5 yrs (S14)"],
     ["Technical","Can we build it with our technology & skills?","Risk factors: size, structure, familiarity","Medium risk — payment API new (S15)"],
     ["Operational","Will it solve the problem and be used?","User interviews, process fit","Yes if clerks are trained; fears overtime loss"],
     ["Schedule","Can it be ready when needed?","Gantt, critical path, deadline","9 months fits before admission — tight"],
     ["Legal & contractual","Any law, regulation or contract issue?","Acts, TU rules, vendor contract","Privacy Act; eSewa merchant terms; contract"],
     ["Political","Will key people support or block it?","Stakeholder analysis","Exam chief may resist losing control of marks"]],
    widths=[1.5,2.4,2.2,3.0])
add_examples_table("S13 · Concept 4 · examples","Feasibility red flags — one per type (college first, then other Nepal cases)",
    ["Red flag","Feasibility type","Consequence if ignored","Early fix"],
    [["SIS benefits barely beat costs","Economic","Money lost if benefits slip","Sensitivity check; phase the spend"],
     ["Vendor never used eSewa/Khalti APIs","Technical","Payment module late or buggy","Prototype the payment link first"],
     ["Clerks fear the SIS will cut overtime","Operational","System bypassed; Excel returns","Involve clerks; retrain; reassign work"],
     ["Admission season starts in 9 months","Schedule","Go-live in peak season = chaos","Release fees/admission first"],
     ["Hospital stores patient data abroad","Legal","Privacy Act breach, penalty","Local hosting; consent; legal review"],
     ["Ward chairs lose power to e-system","Political","Quiet sabotage, low use","Give them a role; show benefits"]],
    widths=[2.6,1.5,2.4,2.4])
concept_apply("S13 · Concept 4 · [THEORY]","The Six Types of Feasibility",
    "For the SIS: economic — small positive NPV; technical — medium risk from the new payment API; operational — clerks need reassurance and training; schedule — 9 months is tight before admission; legal — student data under the Individual Privacy Act and eSewa/Khalti merchant terms; political — the exam chief must be won over.",
    "\"Feasibility means 'can it be coded?'\" That is only technical feasibility. Many technically perfect Nepali systems failed operationally (nobody used them) or politically (someone powerful blocked them).",
    "Feasibility assessment evaluates whether a proposed system is worth doing and can succeed. Valacich & George identify six types: economic (benefits vs costs), technical (ability to build with available technology and skills), operational (whether it solves the problem and will be used), schedule (ready in time), legal and contractual (laws, regulations, contracts), and political (stakeholder support).",
    "feasibility · economic · technical · operational · schedule · legal & contractual · political")

add_activity("S13 — 'Guard the scope'  ·  ~5 min",
    ["The accountant emails mid-project: 'Please add staff salary slips to the SIS — it's small.'",
     "In pairs: is this in scope? Check the scope table.",
     "Which feasibility types does the request affect? Name at least two.",
     "Write the reply the IT coordinator should send (2 sentences)."],
    "Out of scope (payroll is explicitly OUT). Affects schedule (extra weeks before admission season) and economic feasibility (extra cost), maybe technical (new data). Reply: 'Payroll is outside the agreed SIS scope. Please submit a separate SSR; the steering committee will rank it for next year.'",
    "ACTIVITY [~5 min].")
add_quiz("S13 — Quick Check  ·  ~5 min",
    [("Q1.  The form that formally starts a request for a new system is the:","q"),
     ("a) BPP   b) ✅ System Service Request   c) Statement of Work   d) Gantt chart","a"),
     ("Q2.  Setting up the shared project workbook belongs to:","q"),
     ("a) ✅ initiation   b) planning   c) analysis   d) implementation","a"),
     ("Q3.  'Will the clerks actually use it?' is which feasibility type?","q"),
     ("a) technical   b) political   c) ✅ operational   d) schedule","a"),
     ("     Why: operational feasibility asks whether the system solves the problem and will be used.","o"),
     ("Q4.  Name the six feasibility types.","q"),
     ("✅ Economic, technical, operational, schedule, legal & contractual, political","a"),
     ("Discussion: which feasibility type do you think kills most Nepali government IT projects? Why?","o")],
    "QUIZ [~5 min].")
add_summary("S13 · Summary  ·  [~2 min]",
    ["An approved System Service Request starts the project; it states the business problem, not the technology.",
     "Initiation organises people and procedures; planning sets scope, tasks, schedule, risk and budget → BPP + SOW.",
     "Six feasibility types: economic, technical, operational, schedule, legal & contractual, political — all must pass."],
    "Written scope and a six-way feasibility check are what let a Nepali vendor and a client agree on what 'done' means — before money changes hands.",
    "S14 — economic feasibility in full: classify costs and benefits, then compute NPV, ROI and break-even for the SIS.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S14
add_divider("Session 14 · Lecture hour 4 (of 5)","Economic Feasibility — Costs, Benefits, NPV, ROI, Break-even",
    "The SIS costs NPR 28 lakh now and then saves NPR 8 lakh a year (12 lakh benefit − 4 lakh running cost). Quick maths: 28 ÷ 8 = 3.5 years to get the money back. The principal is happy. But NPR 8 lakh received in year 4 is NOT worth NPR 8 lakh today. So when does the SIS really pay for itself?",
    "OPENING HOOK [~5 min]. Write 28 ÷ 8 = 3.5 on the board; come back to it at the end (true answer ≈ 4.53). Agenda: benefits → costs → time value → NPV, ROI, break-even → solved problems.")

concept_understand("S14 · Concept 1 · [THEORY]","Tangible vs Intangible Benefits",
    "A tangible benefit can be measured in money with reasonable certainty — e.g. overtime saved. An intangible benefit is real but hard to measure in money — e.g. better parent trust. Both must be listed; only tangible ones go into the NPV calculation.",
    ["Tangible: fewer errors, less overtime, less paper, recovered fee leakage — priced in NPR.",
     "Intangible: better decisions, staff morale, reputation, faster service — described in words.",
     "Try to make benefits tangible: 'calmer result day' → hours of overtime saved.",
     "A small positive NPV plus strong intangibles is a stronger case than NPV alone."],
    None,"If you can put a rupee on it, it's tangible. If not, still write it down.",
    "~7 min. Ask class to suggest SIS benefits and sort them live.")
add_examples_table("S14 · Concept 1 · examples","SIS benefits — tangible or intangible? (with value)",
    ["Benefit","Tangible / intangible","Value per year","Why it matters"],
    [["Clerk overtime saved (no 3× typing)","Tangible","NPR 4,50,000","Directly reduces salary cost"],
     ["Fee leakage recovered (dues tracked)","Tangible","NPR 5,50,000","Money that was never collected"],
     ["Printing & paper saved","Tangible","NPR 2,00,000","Receipts, registers, notices online"],
     ["Parents trust the college more","Intangible","—","More admissions; better reputation"],
     ["Calm result day, faster results","Intangible","—","Fewer complaints; student satisfaction"],
     ["Principal sees dues & marks live","Intangible","—","Better, faster decisions"],
     ["Total tangible benefit","—",f"NPR {npr(BEN)}","This figure enters the NPV table"]],
    widths=[2.9,1.6,1.6,2.6])
concept_apply("S14 · Concept 1 · [THEORY]","Tangible vs Intangible Benefits",
    f"The SIS's tangible benefits are NPR 4,50,000 overtime + NPR 5,50,000 fee leakage + NPR 2,00,000 paper = NPR {npr(BEN)} a year. Its intangible benefits — parent trust, calm result days, live dashboards for the principal — are listed beside the NPV in the Baseline Project Plan.",
    "\"Intangible benefits don't count because they can't be measured.\" They count in the decision; they just can't go into the NPV formula. Ignoring them under-sells projects like the SIS whose biggest gain is trust.",
    "A tangible benefit is one that can be measured in money with reasonable certainty, such as reduced overtime, fewer errors or recovered revenue. An intangible benefit cannot easily be measured in money, such as improved morale, reputation or decision quality. Tangible benefits enter NPV, ROI and break-even calculations; intangible benefits are listed and weighed qualitatively.",
    "tangible benefit · intangible benefit · cost-benefit analysis · quantify")

concept_understand("S14 · Concept 2 · [THEORY]","Classifying Costs — Tangible/Intangible, One-time/Recurring",
    "Costs are classified on two questions. Tangible or intangible: can it be measured in money? One-time or recurring: is it paid once at start-up, or again every year of operation? One-time costs sit in year 0; recurring costs repeat in years 1–5.",
    ["One-time: development, hardware, data conversion, training, site preparation.",
     "Recurring: maintenance contract, hosting, SMS, licences, support staff time.",
     "Intangible costs: staff stress, productivity dip at changeover, loss of a familiar routine.",
     "Fixed vs variable is a third view: SMS cost rises with use; hosting does not."],
    "s14_cost_benefit_grid.png","One-time = year 0. Recurring = every year after.",
    "~8 min. Use the grid; then the classification table.")
add_comparison_table("S14 · Concept 2 · comparison","Four cost/benefit categories compared",
    ["Category","Meaning","Where it goes","SIS example"],
    [["Tangible","Measurable in money","Into NPV / ROI / break-even","AMC NPR 2,00,000 per year"],
     ["Intangible","Real but hard to price","Listed beside the numbers","Clerks' stress at changeover"],
     ["One-time","Paid once, at start-up","Year 0 of the cash-flow table",f"Development NPR {npr(DEV)} in total"],
     ["Recurring","Paid every year of operation","Years 1–5 of the table",f"Operating NPR {npr(OPS)} per year"]],
    widths=[1.4,2.2,2.4,2.6],
    note="Every item gets TWO labels: tangible/intangible AND one-time/recurring.")
concept_apply("S14 · Concept 2 · [THEORY]","Classifying Costs",
    f"The SIS's one-time costs (development contract, server, data conversion, training, site prep, planning study) total NPR {npr(DEV)} in year 0. Its recurring costs (AMC, hosting, SMS, payment charges, IT support) total NPR {npr(OPS)} every year for 5 years. The clerks' changeover stress is an intangible one-time cost.",
    "\"Training and data conversion are recurring because people keep learning.\" Initial training and loading old records happen once at start-up — one-time. Only ongoing refresher costs would be recurring.",
    "System costs are classified as tangible (measurable in money) or intangible (hard to measure, such as lost productivity), and as one-time (incurred once at project start, e.g. development, hardware, data conversion, training) or recurring (incurred throughout the system's life, e.g. maintenance, hosting, licences, support). One-time costs fall in year 0; recurring costs repeat each year.",
    "tangible cost · intangible cost · one-time cost · recurring cost · fixed vs variable")

concept_understand("S14 · Concept 3 · [THEORY]","The Time Value of Money",
    "The time value of money (TVM) means a rupee today is worth more than a rupee in the future, because today's rupee could be invested to earn a return. Future amounts are converted to present value (PV) by dividing by (1 + i)ⁿ, where i is the discount rate and n the year.",
    ["Present value: PV = F ÷ (1 + i)ⁿ  (F = future amount, i = discount rate, n = years).",
     "Discount factor = 1 ÷ (1 + i)ⁿ; at 10%: 0.9091, 0.8264, 0.7513, 0.6830, 0.6209.",
     "The discount rate is the organisation's cost of capital or required return (the SIS uses 10%).",
     "Only after discounting can money from different years be added fairly."],
    "s14_tvm.png","A rupee tomorrow is worth less than a rupee today.",
    "~7 min. Work NPR 1,00,000 in 3 years on the board: 1,00,000 × 0.7513 = 75,130.")
add_table_slide("S14 · Concept 3 · table","Discount factors at 10% — and what NPR 1,00,000 is worth today",
    ["Year (n)","Calculation","Discount factor (4 dp)","PV of NPR 1,00,000"],
    [[str(y),f"1 ÷ (1.10)^{y}",f"{DF[y]:.4f}",f"NPR {npr(100000*DF[y])}"] for y in range(YEARS+1)]+
    [["Sum yrs 1–5","Annuity factor",f"{ANNUITY:.4f}","Used for a constant yearly amount"]],
    widths=[1.3,2.2,2.3,2.6],
    note="Students use these 4-decimal factors throughout the unit, so every hand calculation matches the slides exactly.")
concept_apply("S14 · Concept 3 · [THEORY]","The Time Value of Money",
    f"The SIS saves NPR 8,00,000 net in year 4. At 10%, its present value is 8,00,000 × {DF[4]:.4f} = NPR {npr(800000*DF[4])}. So the 'NPR 8 lakh' of year 4 is really worth about NPR 5.46 lakh in today's money — which is why the hook's 3.5-year payback was too optimistic.",
    "\"Add up all five years of benefits — NPR 60 lakh — and compare with costs.\" Rupees from different years can't be added directly. Discount each year first, then add the present values.",
    "The time value of money is the concept that money available today is worth more than the same amount in the future, because it can earn a return. Future cash flows are converted to present value using PV = F ÷ (1 + i)ⁿ, where i is the discount rate (cost of capital) and n the number of years; 1 ÷ (1 + i)ⁿ is the discount factor.",
    "time value of money · present value (PV) · discount rate · discount factor · cost of capital")

concept_understand("S14 · Concept 4 · [THEORY]","NPV, ROI and Break-even Analysis",
    "Net present value (NPV) is the total present value of benefits minus the total present value of costs. Return on investment (ROI) is NPV divided by the total PV of costs. Break-even analysis finds when the cumulative present value of benefits first equals the cumulative present value of costs.",
    ["NPV = Σ PV(benefits) − Σ PV(costs). NPV > 0 → economically feasible at that rate.",
     "ROI = NPV ÷ Σ PV(costs) × 100% — profit per rupee invested; compares projects of different sizes.",
     "Break-even: first year cumulative net PV ≥ 0, then interpolate within that year.",
     "Ratio = (yearly net PV − cumulative net PV) ÷ yearly net PV; add to previous whole years."],
    None,"NPV = how much. ROI = how efficient. Break-even = how soon.",
    "~8 min. Formulas here; the worked problem follows.")
add_comparison_table("S14 · Concept 4 · comparison","NPV vs ROI vs break-even — three questions, three answers",
    ["Measure","Question it answers","Formula","Decision rule","SIS result"],
    [["NPV","How much value does it add, in today's rupees?","Σ PV benefits − Σ PV costs","Accept if NPV > 0",f"NPR {npr(NPV)}"],
     ["ROI","How much return per rupee invested?","NPV ÷ Σ PV costs × 100%","Higher is better; compare with alternatives",f"{ROI:.2f}%"],
     ["Break-even","When does it pay back?","Year + (yearly net PV − cumulative) ÷ yearly net PV","Sooner is better; must be within system life",f"≈ {BEP:.2f} years"]],
    widths=[1.2,2.3,2.6,2.2,1.6],
    note="Use all three: a project can have positive NPV but a break-even too close to the end of its life (like the SIS) — a warning sign.")
concept_apply("S14 · Concept 4 · [THEORY]","NPV, ROI and Break-even",
    f"For the SIS: Σ PV benefits = NPR {npr(TPVB)}, Σ PV costs = NPR {npr(TPVC)}. NPV = NPR {npr(NPV)} (positive → feasible). ROI = {npr(NPV)} ÷ {npr(TPVC)} = {ROI:.2f}%. Break-even ≈ {BEP:.2f} years — inside the 5-year life, but only just.",
    "\"Break-even = one-time cost ÷ yearly net saving (28 ÷ 8 = 3.5 years).\" That ignores the time value of money. Discounted break-even for the SIS is about 4.53 years — a full year later.",
    "Net present value is the sum of the present values of all benefits minus the sum of the present values of all costs over the system's life; a positive NPV means the project is economically feasible at that discount rate. ROI is NPV divided by the present value of total costs. Break-even analysis finds the point at which cumulative discounted benefits equal cumulative discounted costs.",
    "net present value (NPV) · return on investment (ROI) · break-even analysis · cumulative PV · discounted payback")

# ---- S14 solved problems
add_solved_problem("S14 · Solved problem 1 · [EXAMPLE]","Classify the SIS's costs and benefits",
    "Classify each item as tangible/intangible and one-time/recurring, and as cost or benefit: development contract NPR 20,00,000; server & network 3,50,000; data conversion 1,50,000; training 1,50,000; site prep 1,00,000; planning study 50,000; AMC 2,00,000/yr; hosting 60,000/yr; SMS 60,000/yr; payment charges 30,000/yr; IT support 50,000/yr; staff stress at changeover; overtime saved 4,50,000/yr; fee leakage 5,50,000/yr; paper 2,00,000/yr; parent trust.",
    ["Ask of each item: is it paid/gained once at start-up, or every year? → one-time vs recurring.",
     "Ask: can it be priced in NPR with reasonable certainty? → tangible vs intangible.",
     "One-time tangible costs: 20,00,000 + 3,50,000 + 1,50,000 + 1,50,000 + 1,00,000 + 50,000 = 28,00,000. ✔",
     "Recurring tangible costs: 2,00,000 + 60,000 + 60,000 + 30,000 + 50,000 = 4,00,000 per year. ✔",
     "Recurring tangible benefits: 4,50,000 + 5,50,000 + 2,00,000 = 12,00,000 per year. ✔",
     "Intangible: staff stress (one-time cost); parent trust (recurring benefit) — listed, not in NPV."],
    "One-time tangible costs = NPR 28,00,000 (year 0). Recurring tangible costs = NPR 4,00,000/yr. Recurring tangible benefits = NPR 12,00,000/yr. Intangibles: staff stress at changeover (cost), parent trust (benefit). These three totals are exactly the inputs to the NPV table in problem 2.",
    "~5 min.")
add_table_slide("S14 · Solved problem 1 · answer table","Classification answer — every item, two labels",
    ["Item","Cost / benefit","Tangible?","One-time / recurring","NPR"],
    [["Development contract (Fewa Tech)","Cost","Tangible","One-time","20,00,000"],
     ["Server & network equipment","Cost","Tangible","One-time","3,50,000"],
     ["Data conversion (old records)","Cost","Tangible","One-time","1,50,000"],
     ["User training","Cost","Tangible","One-time","1,50,000"],
     ["Site preparation (campus LAN)","Cost","Tangible","One-time","1,00,000"],
     ["Planning study / project mgmt","Cost","Tangible","One-time","50,000"],
     ["Annual maintenance contract","Cost","Tangible","Recurring","2,00,000 / yr"],
     ["Cloud hosting + domain","Cost","Tangible","Recurring","60,000 / yr"],
     ["SMS gateway","Cost","Tangible","Recurring","60,000 / yr"],
     ["eSewa/Khalti gateway charges","Cost","Tangible","Recurring","30,000 / yr"],
     ["IT officer support time","Cost","Tangible","Recurring","50,000 / yr"],
     ["Staff stress / productivity dip","Cost","Intangible","One-time","—"],
     ["Overtime saved","Benefit","Tangible","Recurring","4,50,000 / yr"],
     ["Fee leakage recovered","Benefit","Tangible","Recurring","5,50,000 / yr"],
     ["Printing & paper saved","Benefit","Tangible","Recurring","2,00,000 / yr"],
     ["Parent trust, college image","Benefit","Intangible","Recurring","—"]],
    widths=[3.0,1.3,1.3,1.8,1.6])

add_table_slide("S14 · Solved problem 2 · step A","Step A — present value of BENEFITS (NPR 12,00,000 per year, years 1–5)",
    ["Year","Benefit (NPR)","Discount factor","PV of benefit (NPR)"],
    [[str(y),npr(B[y]),f"{DF[y]:.4f}",npr(PVB[y])] for y in range(YEARS+1)]+[["Total","60,00,000 (undiscounted)","—",npr(TPVB)]],
    widths=[1.0,2.4,2.0,2.6],
    note="Check: 12,00,000 × annuity factor 3.7907 = 45,48,840 ✔ (same as the row-by-row sum).")
add_table_slide("S14 · Solved problem 2 · step B","Step B — present value of COSTS (28,00,000 in year 0; 4,00,000 per year)",
    ["Year","Cost (NPR)","Discount factor","PV of cost (NPR)"],
    [[str(y),npr(C[y]),f"{DF[y]:.4f}",npr(PVC[y])] for y in range(YEARS+1)]+[["Total","48,00,000 (undiscounted)","—",npr(TPVC)]],
    widths=[1.0,2.4,2.0,2.6],
    note="Year-0 costs are not discounted (factor 1.0000) — they are already in today's money.")
add_table_slide("S14 · Solved problem 2 · step C","Step C — net PV year by year, and cumulative (the NPV table)",
    ["Year","PV benefits","PV costs","Net PV this year","Cumulative net PV"],
    [[str(y),npr(PVB[y]),npr(PVC[y]),npr(NET[y]),npr(CUM[y])] for y in range(YEARS+1)]+
    [["Total",npr(TPVB),npr(TPVC),f"NPV = {npr(NPV)}","—"]],
    widths=[1.0,1.9,1.9,2.2,2.3],
    note=f"Cumulative turns positive in year {K} → break-even happens during year 5. (With unrounded factors NPV = {npr(NPV_EXACT)}; the NPR {NPV_EXACT-NPV} gap is rounding.)")
add_solved_problem("S14 · Solved problem 2 · [EXAMPLE]","Five-year NPV of the SIS at 10%",
    f"Using CASE_BIBLE figures — one-time cost NPR {npr(DEV)} (year 0), operating cost NPR {npr(OPS)}/yr and tangible benefit NPR {npr(BEN)}/yr for 5 years, discount rate 10% — compute the NPV of the SIS. Is it economically feasible?",
    [f"Discount factors at 10%: {', '.join(f'{d:.4f}' for d in DF[1:])} (year 0 = 1.0000).",
     f"PV benefits = 12,00,000 × each factor → {', '.join(npr(x) for x in PVB[1:])}; total {npr(TPVB)} (step A).",
     f"PV costs = 28,00,000 (year 0) + 4,00,000 × each factor → {', '.join(npr(x) for x in PVC[1:])}; total {npr(TPVC)} (step B).",
     f"NPV = {npr(TPVB)} − {npr(TPVC)} = NPR {npr(NPV)}.",
     "NPV > 0 at the college's 10% cost of capital → the SIS is economically feasible (but the margin is small)."],
    f"NPV = NPR {npr(NPV)} (positive) → economically feasible at 10%. The margin is only about 5% of PV costs, so the Baseline Project Plan should also present the intangible benefits and a sensitivity check (problem 4).",
    "~8 min. Students fill steps A and B in pairs first.")
add_solved_problem("S14 · Solved problem 3 · [EXAMPLE]","ROI and break-even point of the SIS",
    f"From problem 2 (NPV = NPR {npr(NPV)}, PV costs = NPR {npr(TPVC)}, cumulative net PV in step C), calculate the overall ROI and the break-even point. Compare with the 'naive' payback of 28 ÷ 8 = 3.5 years.",
    [f"ROI = NPV ÷ PV costs = {npr(NPV)} ÷ {npr(TPVC)} = {NPV/TPVC:.4f} → {ROI:.2f}%.",
     f"Break-even year: cumulative net PV is {npr(CUM[K-1])} at end of year {K-1} and +{npr(CUM[K])} at end of year {K} → break-even falls in year {K}.",
     f"Year-{K} net PV cash flow = {npr(NET[K])}. Ratio = (yearly − cumulative) ÷ yearly = ({npr(NET[K])} − {npr(CUM[K])}) ÷ {npr(NET[K])} = {BE_RATIO:.3f}.",
     f"Break-even = {K-1} + {BE_RATIO:.3f} = {BEP:.2f} years ≈ {K-1} years {MONTHS:.0f} months.",
     f"Naive payback (no discounting) = 3.5 years — about {BEP-3.5:.1f} year too optimistic."],
    f"ROI = {ROI:.2f}% over 5 years. Break-even ≈ {BEP:.2f} years (≈ {K-1} years {MONTHS:.0f} months) — inside the 5-year life, but late. Discounting moved payback a full year later than 28 ÷ 8 = 3.5.",
    "~6 min.")
add_image_slide("S14 · Solved problem 3 · chart","Break-even chart — where the cumulative PV lines cross",
    "s14_breakeven.png",f"Cumulative PV of costs starts at 28 lakh; benefits catch up and cross at ≈ {BEP:.2f} years. Right of the line = profit zone.")
add_solved_problem("S14 · Solved problem 4 · [EXAMPLE]","Sensitivity check — what if benefits are only NPR 10 lakh a year?",
    "The accountant warns that fee-leakage recovery may be smaller than estimated, so tangible benefits might be NPR 10,00,000 per year instead of 12,00,000. Costs are unchanged. Recompute NPV. What does this mean for the decision?",
    [f"PV benefits = 10,00,000 × annuity factor {ANNUITY:.4f} = NPR {npr(PVB10)}.",
     f"PV costs unchanged = NPR {npr(TPVC)}.",
     f"NPV = {npr(PVB10)} − {npr(TPVC)} = NPR {npr(NPV10)} (negative).",
     "A 17% drop in benefits turns the project from feasible to not feasible — the SIS is sensitive to the benefit estimate.",
     "Action: verify the fee-leakage figure from last year's records; phase spending; count intangibles."],
    f"NPV becomes NPR {npr(NPV10)} → not economically feasible on tangibles alone. The decision therefore depends on (a) checking the fee-leakage estimate and (b) the intangible benefits. Showing this sensitivity honestly is part of a good Baseline Project Plan.",
    "~4 min.")

add_activity("S14 — 'Your own NPV'  ·  ~5 min",
    ["The library system (from S11) costs NPR 6,00,000 one-time, NPR 50,000/yr to run, and saves NPR 2,00,000/yr for 5 years.",
     "In pairs: net yearly saving = ? Multiply by the annuity factor 3.7907.",
     "Subtract the one-time cost to get NPV. Is it feasible?",
     "Compute ROI = NPV ÷ PV of total costs."],
    "Net saving 1,50,000/yr × 3.7907 = 5,68,605; NPV = 5,68,605 − 6,00,000 = −31,395 → not feasible over 5 years at 10%. PV costs = 6,00,000 + 50,000 × 3.7907 = 7,89,535; ROI = −31,395 ÷ 7,89,535 ≈ −3.98%. Another reason the library waits.",
    "ACTIVITY [~5 min]. Calculators allowed.")
add_quiz("S14 — Quick Check  ·  ~5 min",
    [("Q1.  Annual maintenance contract is a:","q"),
     ("a) one-time tangible cost   b) ✅ recurring tangible cost   c) intangible benefit   d) one-time intangible cost","a"),
     ("Q2.  PV of NPR 5,00,000 received in year 2 at 10%?","q"),
     ("✅ 5,00,000 × 0.8264 = NPR 4,13,200","a"),
     ("Q3.  NPV of the SIS is positive. This means:","q"),
     ("a) it pays back in year 1   b) ✅ discounted benefits exceed discounted costs at 10%   c) ROI is 100%","a"),
     ("Q4.  Cumulative net PV −2,64,160 (yr 4), +2,32,560 (yr 5); yr-5 net PV 4,96,720. Break-even?","q"),
     ("✅ 4 + (4,96,720 − 2,32,560) ÷ 4,96,720 = 4 + 0.532 ≈ 4.53 years","a"),
     ("Discussion: should a college ever approve a project with negative NPV? When?","o")],
    "QUIZ [~5 min].")
add_summary("S14 · Summary  ·  [~2 min]",
    ["Label every item twice: tangible/intangible and one-time/recurring; only tangibles enter the calculation.",
     "Discount with PV = F ÷ (1 + i)ⁿ before adding years; at 10% the factors are 0.9091 … 0.6209.",
     f"SIS: NPV = NPR {npr(NPV)}, ROI = {ROI:.2f}%, break-even ≈ {BEP:.2f} yrs — feasible but sensitive to the benefit estimate."],
    "Boards and banks in Nepal approve IT budgets on NPV and payback. An analyst who can show the discounted table — and its sensitivity — gets the project funded, or stops a bad one early.",
    "S15 — the other five feasibility types (technical risk first), then building and reviewing the Baseline Project Plan.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S15
add_divider("Session 15 · Lecture hour 5 (of 5)","Technical, Operational, Schedule, Legal & Political Feasibility — and the Baseline Project Plan",
    "The NPV says yes. But the clerks quietly fear the SIS will end their overtime pay, Fewa Tech has never connected to eSewa, admission season will not wait, student data is now protected by law, and the exam chief likes controlling the marks sheets. Money is only one of six questions.",
    "OPENING HOOK [~5 min]. Agenda: technical risk → the other four feasibility types → building the BPP → reviewing it in a structured walkthrough.")

concept_understand("S15 · Concept 1 · [THEORY]","Technical Feasibility & Project Risk Factors",
    "Technical feasibility asks whether the organisation can build and run the system with available technology and skills — mainly by assessing project risk. Valacich & George name four risk factors: project size, project structure, the team's familiarity with the technology, and the user group's familiarity with such systems.",
    ["Larger projects (more people, time, departments) are riskier.",
     "Low structure (unclear, changing requirements) raises risk.",
     "Risk rises when the team or the users are unfamiliar with the technology or application.",
     "Combine the factors (matrix) to judge overall risk, then plan mitigation."],
    "s15_risk_matrix.png","Big + unclear + unfamiliar = danger.",
    "~8 min. Place the two stars: core modules vs payment link.")
add_table_slide("S15 · Concept 1 · scaffolding","The four technical-risk factors — what raises risk",
    ["Risk factor","Lower risk when…","Higher risk when…","Other Nepal example (higher risk)"],
    [["Project size","Few people, short time, one department","Many people, long time, many departments","Nationwide land-records system"],
     ["Project structure","Requirements clear and stable","Requirements unclear, changing","Startup app still finding its market"],
     ["Team familiarity with technology","Team has used the tools before","New language, API or platform","First-time blockchain pilot at a bank"],
     ["User group familiarity","Users know computers and similar systems","Users new to computers / this type of system","Rural cooperative's first core system"]],
    widths=[2.0,2.3,2.4,2.4])
concept_apply("S15 · Concept 1 · [THEORY]","Technical Feasibility & Risk",
    "SIS core modules: medium size, fairly clear rules, and Fewa Tech knows Laravel/MySQL — low risk. The eSewa/Khalti payment link: new to Fewa Tech — higher risk. The clerks are new to integrated systems — user-side risk. Overall: MEDIUM risk with a clear mitigation plan (worked next).",
    "\"Technical feasibility = does the technology exist?\" The technology almost always exists. The real question is whether THIS team, for THESE users, on THIS size of project, can use it — that is risk.",
    "Technical feasibility assesses the organisation's ability to construct the proposed system, largely by assessing development risk. Risk factors are project size, project structure (how clear and stable requirements are), the development group's familiarity with the technology and application, and the user group's familiarity. High risk is not fatal if it is identified and managed.",
    "technical feasibility · project risk · project size · project structure · familiarity with technology")

add_solved_problem("S15 · Solved problem 1 · [EXAMPLE]","Technical-risk assessment of the SIS",
    "Rate each risk factor for the SIS as Low / Medium / High (1 / 2 / 3), give the reason, total the score (4 = lowest, 12 = highest risk), locate the project on the risk matrix, and propose one mitigation per factor. Facts: 6-person team, 9 months, 6 modules; fee & result rules partly unclear; Fewa Tech knows Laravel/MySQL but not eSewa/Khalti APIs; clerks have used only Excel.",
    ["Project size: 6 people, 9 months, 6 modules, 4 offices → Medium (2).",
     "Project structure: admission & fee rules known; scholarship & back-paper rules unclear → Medium (2).",
     "Team familiarity: Laravel/MySQL familiar; payment APIs new → Medium (2) overall; High for the payment module.",
     "User familiarity: clerks used only Excel; parents new to portals → High (3).",
     "Total = 2 + 2 + 2 + 3 = 9 of 12 → MEDIUM-HIGH. Matrix: core = low-structure × high familiarity → LOW; payment link = low familiarity → HIGH."],
    "Overall technical risk: MEDIUM-HIGH (9/12), concentrated in two places — the payment integration and the users. Mitigations: (1) prototype the eSewa/Khalti link in sprint 1 using their sandbox; (2) clarify scholarship and back-paper rules with the exam chief before sprint 3; (3) release in increments, fees first; (4) train clerks early and keep Excel in parallel for one term. Verdict: technically feasible with these mitigations.",
    "~6 min.")
add_table_slide("S15 · Solved problem 1 · table","SIS risk register — factor, rating, mitigation",
    ["Risk factor","Rating (1–3)","Evidence","Mitigation"],
    [["Project size","2 — Medium","6 people, 9 months, 6 modules","Incremental releases; fees module first"],
     ["Project structure","2 — Medium","Scholarship & back-paper rules unclear","Rules workshop with exam chief before sprint 3"],
     ["Team familiarity","2 — Medium","Laravel known; eSewa/Khalti API new","Sprint-1 prototype on payment sandbox"],
     ["User familiarity","3 — High","Clerks used only Excel","Early training; parallel Excel for one term"],
     ["Total","9 / 12","MEDIUM-HIGH","Feasible with mitigations"]],
    widths=[1.8,1.5,2.7,2.8])

concept_understand("S15 · Concept 2 · [THEORY]","Operational, Schedule, Legal & Political Feasibility",
    "Operational feasibility asks whether the system will solve the problem and be used. Schedule feasibility asks whether it can be ready in time. Legal and contractual feasibility checks laws, regulations and contracts. Political feasibility asks how key stakeholders will react — who gains or loses power.",
    ["Operational: fits how people work; users accept it; solves the SSR's problem.",
     "Schedule: realistic timeline vs hard deadlines (admission season, fiscal year).",
     "Legal & contractual: data privacy, e-transaction law, licences, vendor contract terms.",
     "Political: information is power — a system that moves control can be resisted."],
    None,"Will they use it? On time? Legally? Without a fight?",
    "~8 min. Each type has a table row with SIS evidence.")
add_comparison_table("S15 · Concept 2 · comparison","The four 'non-money, non-tech' feasibility types — SIS verdict",
    ["Type","Question","SIS evidence","Verdict & action"],
    [["Operational","Will it solve the problem and be used?","Removes 3× typing; clerks fear losing overtime","Feasible if clerks are involved and reassigned"],
     ["Schedule","Ready before the deadline?","9 months; admission season fixed","Tight — release admission & fees first"],
     ["Legal & contractual","Any legal or contract obstacle?","Student data; online payments; vendor contract","Feasible — privacy policy, merchant agreement, IP & AMC clauses"],
     ["Political","Will powerful people support it?","Exam chief controls marks sheets today","Feasible if exam chief becomes module owner"]],
    widths=[1.6,2.2,2.6,2.8])
add_examples_table("S15 · Concept 2 · examples","Legal & contractual checklist for the SIS (and what goes wrong if skipped)",
    ["Issue","Law / document","What the SIS must do","Consequence if ignored"],
    [["Student personal data","Individual Privacy Act, 2075","Consent, access control, purpose limit","Legal complaint; reputation damage"],
     ["Electronic receipts & records","Electronic Transactions Act, 2063","Valid e-records; audit trail; backups","Receipts disputed; audit failure"],
     ["Online fee collection","eSewa/Khalti merchant agreement","Follow settlement & refund terms","Payments frozen; reconciliation errors"],
     ["Exam & result rules","TU / university regulations","Grading, re-totaling, back-paper rules","Results challenged; TU objection"],
     ["Who owns the code","Vendor contract (IP clause)","College owns source code & data","Locked in to Fewa Tech forever"],
     ["Support after go-live","AMC contract (NPR 2 lakh/yr)","Response times, bug-fix terms","Bugs unfixed; no one responsible"]],
    widths=[2.0,2.4,2.4,2.4],
    note="Check current versions of the Acts with the college's legal adviser — this table shows WHAT to check, not legal advice.")
concept_apply("S15 · Concept 2 · [THEORY]","Operational, Schedule, Legal & Political Feasibility",
    "Model College SIS: operational — clerks get new roles (data verification, help desk) instead of retyping; schedule — admission and fees go live first, results later; legal — privacy consent on the admission form, eSewa/Khalti merchant agreement, college owns the code; political — the exam chief is made owner of the marks module.",
    "\"If the system is good, people will use it.\" Users who fear losing overtime, status or control can quietly bypass a good system. Operational and political feasibility are about people, not features.",
    "Operational feasibility assesses whether the system will solve the business problem and be accepted and used. Schedule feasibility assesses whether it can be completed within the required time. Legal and contractual feasibility assesses legal, regulatory and contractual obligations. Political feasibility assesses how key stakeholders will view the system and whether they may resist it.",
    "operational · schedule · legal & contractual · political feasibility · stakeholder resistance")

concept_understand("S15 · Concept 3 · [THEORY]","Building the Baseline Project Plan (BPP)",
    "The Baseline Project Plan is the main deliverable of project initiation and planning. It records everything learned in planning — scope, alternatives, feasibility and management plans — and becomes the agreed baseline against which later progress and changes are measured.",
    ["1 Introduction: overview, recommendation and scope.",
     "2 System description: alternatives considered and the chosen solution.",
     "3 Feasibility assessment: economic, technical, operational, schedule, legal, political.",
     "4 Management issues: team, communication plan, standards, schedule."],
    "s15_bpp_structure.png","BPP = the plan everyone signs; changes later are measured against it.",
    "~7 min. Map each section to a session of this unit.")
add_table_slide("S15 · Concept 3 · scaffolding","The SIS Baseline Project Plan — section by section",
    ["BPP section","Contents","Model College SIS content","Came from"],
    [["1  Introduction","Overview, recommendation, scope","Build one SIS; scope table (6 modules IN; library, payroll OUT)","S13"],
     ["2  System description","Alternatives, chosen solution","Build (Fewa Tech) vs buy package vs extend Excel → build web SIS","S13"],
     ["3a  Economic","Costs, benefits, NPV, ROI, break-even",f"NPV {npr(NPV)}; ROI {ROI:.2f}%; break-even ≈ {BEP:.2f} yrs; sensitivity","S14"],
     ["3b  Other feasibility","Technical, operational, schedule, legal, political","Medium-high risk + mitigations; legal checklist; exam chief role","S15"],
     ["4  Management issues","Team, communication, standards, schedule","Scrum team of 6; Friday email; BS dates; 9-month Gantt","S13 + Unit 2"]],
    widths=[1.7,2.2,3.6,1.1])
add_comparison_table("S15 · Concept 3 · comparison","SSR vs Statement of Work vs Baseline Project Plan",
    ["Document","Who writes it","When","Purpose","SIS example"],
    [["System Service Request","The business (requester)","Before selection","Ask for help with a problem","Principal's request for one SIS"],
     ["Statement of Work","Project manager / vendor","End of planning","Short summary of work, deliverables, timing for sign-off","2-page SOW signed by the principal"],
     ["Baseline Project Plan","Analysts + project manager","End of planning","Full plan: scope, alternatives, feasibility, management","~30-page BPP reviewed in a walkthrough"]],
    widths=[1.8,1.8,1.4,2.6,2.2])
concept_apply("S15 · Concept 3 · [THEORY]","Building the Baseline Project Plan",
    f"Fewa Tech's SIS BPP: introduction (recommend building the SIS; scope table), system description (build vs buy vs Excel → build), feasibility (NPV NPR {npr(NPV)}, ROI {ROI:.2f}%, break-even ≈ {BEP:.2f} yrs, medium-high technical risk, legal checklist) and management issues (Scrum team, Friday reports, 9-month Gantt).",
    "\"The BPP is written once and filed away.\" It is the BASELINE: every later change request is compared against it, and it is updated (with approval) as the project learns more.",
    "The Baseline Project Plan is the main outcome of project initiation and planning. It contains an introduction (overview, recommendation, scope), a system description (alternatives and chosen solution), a feasibility assessment (economic, technical, operational, schedule, legal and contractual, political), and management issues (team, communication, standards, schedule). It is the baseline for tracking and controlling change.",
    "Baseline Project Plan (BPP) · baseline · Statement of Work · system description · management issues")

concept_understand("S15 · Concept 4 · [THEORY]","Reviewing the BPP — the Structured Walkthrough",
    "A structured walkthrough is a peer-group review of a project deliverable, such as the BPP, held to find errors, omissions and problems early. It follows a set agenda and fixed roles; issues are recorded, not solved, in the meeting, and the author fixes them afterwards.",
    ["Roles: coordinator, presenter, user, secretary, standards bearer, maintenance oracle.",
     "Short (1–2 hours); reviewers read the document beforehand.",
     "Outcome: accept, accept with revisions, or reject and re-review.",
     "Held after each major deliverable — cheap error-finding before money is spent."],
    "s15_walkthrough.png","Find problems in the room, not in production.",
    "~7 min. Assign the six roles to students for the activity.")
add_table_slide("S15 · Concept 4 · scaffolding","Walkthrough roles — who does what in the SIS BPP review",
    ["Role","Responsibility","SIS walkthrough"],
    [["Coordinator","Plans and runs the meeting; keeps it on agenda","Fewa Tech's senior analyst"],
     ["Presenter","Explains the deliverable; usually its author","Analyst who wrote the BPP"],
     ["User","Checks it meets real needs","College accountant and exam chief"],
     ["Secretary","Records issues and actions","Junior developer"],
     ["Standards bearer","Checks the work follows agreed standards","Fewa Tech QA lead"],
     ["Maintenance oracle","Asks 'can this be maintained later?'","College IT officer"]],
    widths=[2.0,3.2,3.2])
add_examples_table("S15 · Concept 4 · examples","What the SIS walkthrough caught — and what it would have cost later",
    ["Issue found","Raised by","Fix in the BPP","Cost if found after go-live"],
    [["Back-paper fee missing from scope","User (exam chief)","Added to fee module scope","Back-paper students can't pay; rework"],
     ["No BS-date standard for receipts","Standards bearer","Standard added: BS dates on all receipts","Receipts reprinted; audit queries"],
     ["Hosting credentials held only by vendor","Maintenance oracle","College holds admin access","Locked out if vendor leaves"],
     ["Benefit estimate not sensitivity-tested","Coordinator","Added 10-lakh scenario","Board surprised if benefits fall"],
     ["Training placed during exam week","User (accountant)","Training moved to Dashain break","Clerks absent; poor adoption"],
     ["No parallel run before cut-over","Maintenance oracle","One term of Excel in parallel","Data loss with no fallback"]],
    widths=[2.6,1.8,2.4,2.4])
concept_apply("S15 · Concept 4 · [THEORY]","The Structured Walkthrough",
    "The SIS BPP walkthrough (90 min): the coordinator runs the agenda, the analyst presents, the accountant and exam chief act as users, the QA lead is standards bearer, the IT officer is maintenance oracle, a junior developer records. Six issues are logged; outcome — 'accept with revisions'.",
    "\"A walkthrough is where the boss grades the analyst.\" It is a PEER review to find problems, not to judge people or fix things in the meeting. Managers are usually kept out so people speak freely.",
    "A structured walkthrough is a peer-group review of a system development deliverable, such as the Baseline Project Plan, to find errors and omissions early. It uses defined roles — coordinator, presenter, user, secretary, standards bearer and maintenance oracle — records issues without solving them in the meeting, and ends with accept, accept with revisions, or re-review.",
    "structured walkthrough · coordinator · presenter · standards bearer · maintenance oracle · peer review")

add_solved_problem("S15 · Capstone solved problem · [EXAMPLE]","Should Model College approve the SIS? — a six-way feasibility verdict",
    f"As the analyst, write the feasibility verdict for the SIS BPP using all of Unit 4: weighted score {WS['A  SIS']:.2f}; NPV NPR {npr(NPV)}; ROI {ROI:.2f}%; break-even ≈ {BEP:.2f} yrs; sensitivity NPV NPR {npr(NPV10)} at 10 lakh benefits; technical risk 9/12; clerks fear overtime loss; 9 months to admission season; privacy and payment-contract duties; exam chief may resist.",
    ["Strategic: highest weighted score (4.00) and serves all four college objectives → strong alignment.",
     f"Economic: NPV +{npr(NPV)}, ROI {ROI:.2f}%, break-even {BEP:.2f} yrs → feasible but thin; sensitive to the fee-leakage estimate.",
     "Technical: medium-high risk (9/12), concentrated in payment API and user familiarity → feasible with sprint-1 prototype and training.",
     "Operational & political: clerks and exam chief may resist → give new roles and module ownership.",
     "Schedule & legal: tight deadline → fees & admission first; privacy consent, merchant agreement, code ownership in the contract.",
     "Decide: approve, with conditions — this is incremental commitment, re-checked after analysis."],
    "RECOMMEND: approve the SIS, with conditions — (1) verify the fee-leakage estimate before signing; (2) prototype the eSewa/Khalti link in sprint 1; (3) release admission & fees before admission season; (4) make the exam chief owner of the marks module and retrain clerks; (5) include privacy, IP and AMC clauses in the contract. Re-evaluate after analysis (incremental commitment).",
    "~6 min. Ask students to defend or attack the verdict.")

add_activity("S15 — 'Mini walkthrough'  ·  ~5 min",
    ["Groups of 6: assign the six walkthrough roles.",
     "The presenter reads the SIS scope + schedule in 1 minute.",
     "Every role raises ONE issue from its point of view; the secretary records them — no solving.",
     "Coordinator announces: accept, accept with revisions, or re-review."],
    "Typical issues: user — 'hostel fees not covered'; standards bearer — 'no naming standard for reports'; maintenance oracle — 'who renews the SSL certificate?'. Most groups should reach 'accept with revisions'. Point out that nobody fixed anything in the meeting — that's correct.",
    "ACTIVITY [~5 min].")
add_quiz("S15 — Quick Check  ·  ~5 min",
    [("Q1.  Which is NOT a Valacich & George technical risk factor?","q"),
     ("a) project size   b) project structure   c) team familiarity   d) ✅ office colour scheme","a"),
     ("Q2.  The exam chief resisting loss of control over marks is a ___ feasibility issue.","q"),
     ("a) technical   b) economic   c) ✅ political   d) schedule","a"),
     ("Q3.  NPV, ROI and break-even appear in which BPP section?","q"),
     ("a) introduction   b) system description   c) ✅ feasibility assessment   d) management issues","a"),
     ("Q4.  In a walkthrough, who asks 'can this be maintained later?'","q"),
     ("a) presenter   b) secretary   c) ✅ maintenance oracle   d) user","a"),
     ("Discussion: why should managers usually NOT attend a structured walkthrough?","o")],
    "QUIZ [~5 min].")
add_summary("S15 · Summary  ·  [~2 min]",
    ["Technical feasibility = risk: size, structure, team familiarity, user familiarity — rate, then mitigate.",
     "Operational, schedule, legal & contractual, political feasibility are about people, time, law and power.",
     "The BPP (intro · system description · feasibility · management) is reviewed in a structured walkthrough with six roles."],
    "In Nepal, IT projects rarely fail because code can't be written — they fail on adoption, deadlines, contracts and politics. A BPP that faces all six feasibility questions, reviewed by peers, is the cheapest insurance a project can buy.",
    "Unit 5 — Analysis: with the BPP approved, we determine the SIS's detailed requirements and model its processes (DFDs) and data (E-R).",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============= END-OF-UNIT REVISION AIDS =============
add_cheatsheet("Unit 4 · Cheat Sheet","One-page revision reference",
    [("Selecting projects (S11)","Sources: top management · steering committee · user departments · IS group. Process: identify → classify & rank → select → schedule of projects. Criteria: strategic alignment, value chain, benefits, resources, size, technical risk. Weighted total = Σ score × weight ÷ 100. Incremental commitment: re-decide after each phase."),
     ("Planning (S12)","Corporate strategic plan: mission (why) · objectives (measurable) · competitive strategy (low-cost / differentiation / focus); current → future enterprise. ISP: current situation → future direction → transformation plan; planning matrices (function × data). Prefer top-down (strategy → systems) over bottom-up (problems → systems)."),
     ("Initiation & planning (S13)","SSR starts it. Initiation: team, customer relationship, initiation plan, procedures, workbook. Planning: scope & alternatives, feasibility, tasks, schedule, resources, communication, standards, risk, budget → SOW + BPP. Six feasibility types: economic · technical · operational · schedule · legal & contractual · political."),
     ("Economic feasibility (S14)",f"Tangible vs intangible; one-time (yr 0) vs recurring. PV = F ÷ (1+i)ⁿ; 10% factors 0.9091 · 0.8264 · 0.7513 · 0.6830 · 0.6209 (sum 3.7907). NPV = ΣPV benefits − ΣPV costs. ROI = NPV ÷ ΣPV costs. Break-even = yr + (yearly − cumulative) ÷ yearly. SIS: NPV {npr(NPV)} · ROI {ROI:.2f}% · BEP ≈ {BEP:.2f} yrs."),
     ("Other feasibility & BPP (S15)","Technical risk factors: size · structure · team familiarity · user familiarity. Operational (used?), schedule (in time?), legal & contractual (laws, contracts), political (power). BPP: 1 Introduction · 2 System description · 3 Feasibility assessment · 4 Management issues. Walkthrough roles: coordinator, presenter, user, secretary, standards bearer, maintenance oracle.")])

add_glossary("Unit 4 · Glossary","Key terms — quick reference",
    [("Steering committee","cross-department managers who review and rank project requests."),
     ("Project identification & selection","identify → classify & rank → select IS projects."),
     ("Incremental commitment","re-deciding after each phase whether to continue."),
     ("Weighted scoring","Σ score × weight to rank projects on agreed criteria."),
     ("Value-chain analysis","finding which organisational activities a system improves most."),
     ("Corporate strategic planning","defining mission, objectives and competitive strategy."),
     ("Mission statement","why the organisation exists."),
     ("Objective statement","a measurable goal toward the mission."),
     ("Competitive strategy","low-cost, differentiation, or niche focus."),
     ("IS planning (ISP)","assessing information needs and defining systems, data and technology."),
     ("Top-down planning","deriving systems from strategy."),
     ("Bottom-up planning","deriving systems from departmental problems."),
     ("System Service Request (SSR)","formal request for a new or changed system."),
     ("Project workbook","shared store of all project documents."),
     ("Scope statement","what the system will and will not do."),
     ("Statement of Work (SOW)","short document describing work, deliverables and timing for sign-off."),
     ("Feasibility","whether a project is worth doing and can succeed (six types)."),
     ("Tangible / intangible","measurable in money / hard to measure in money."),
     ("One-time / recurring cost","paid once at start-up / paid every year."),
     ("Time value of money","money today is worth more than money later."),
     ("Discount rate / factor","required return i; factor = 1 ÷ (1+i)ⁿ."),
     ("Net present value (NPV)","Σ PV benefits − Σ PV costs."),
     ("Return on investment (ROI)","NPV ÷ Σ PV costs."),
     ("Break-even point","when cumulative PV benefits equal cumulative PV costs."),
     ("Baseline Project Plan (BPP)","planning-phase deliverable: intro, system description, feasibility, management."),
     ("Structured walkthrough","peer review of a deliverable with defined roles.")])

add_divider("Unit 4 · Revision","Consolidated end-of-unit quiz",
    "Twelve MCQs across the whole unit (answers shown), then short-answer, applied, and discussion questions to work from the concept slides and solved problems.",
    "15–20 min in-class quiz or take-home review. No IT 242 past paper was available — questions are built from the syllabus and Valacich & George.")
add_quiz("Section A — Multiple choice (answers shown)",
    [("1.  Source proposing large, strategic, long projects   →  ✅ top management","a"),
     ("2.  Second step of project selection   →  ✅ classify & rank","a"),
     ("3.  Re-deciding after each phase   →  ✅ incremental commitment","a"),
     ("4.  'Why the organisation exists' is its   →  ✅ mission statement","a"),
     ("5.  Planning from strategy down to systems   →  ✅ top-down planning","a"),
     ("6.  Form that starts a system request   →  ✅ System Service Request (SSR)","a"),
     ("7.  'Will users actually use it?'   →  ✅ operational feasibility","a"),
     ("8.  Data conversion at start-up is a   →  ✅ one-time tangible cost","a"),
     ("9.  Discount factor for year 3 at 10%   →  ✅ 0.7513","a"),
     ("10.  NPV = ΣPV benefits − ΣPV costs; SIS NPV   →  ✅ NPR 2,32,560","a"),
     ("11.  Technical-risk factor NOT in VG's list   →  ✅ the vendor's office location","a"),
     ("12.  Walkthrough role checking standards   →  ✅ standards bearer","a")],
    "Consolidated quiz Section A.",compact=True)
add_quiz("Sections B–D — short answer, applied & discussion",
    [("Section B — Short answer","q"),
     ("13. List the four sources of project requests.   14. Name the three elements of a corporate strategic plan.   15. Distinguish top-down and bottom-up planning.","o"),
     ("16. List the six feasibility types.   17. Distinguish tangible/intangible and one-time/recurring costs with examples.   18. Name the four sections of a BPP.","o"),
     ("Section C — Applied","q"),
     ("19. A project costs NPR 10,00,000 now, NPR 1,00,000/yr to run, and saves NPR 4,00,000/yr for 4 years. Compute NPV, ROI and break-even at 10%.","o"),
     ("20. Score three projects of your choice on five weighted criteria and select one.   21. Assess technical risk for a hospital's first patient-record system.","o"),
     ("Section D — Discussion","q"),
     ("22. 'If NPV is positive, the project should be approved.' Argue for and against, using the other five feasibility types.","o")],
    "Consolidated quiz Sections B–D. Q19 key: 3,00,000×3.1698=9,50,940; NPV −49,060 → not feasible over 4 yrs.",compact=True)

add_title("End of Unit 4  ·  IT 242",
          "S11–S15 complete: identifying & selecting projects (weighted scoring) · corporate & IS planning · "
          "initiation, planning & scope · six feasibility types · economic feasibility (NPV, ROI, break-even) · "
          "technical risk · the Baseline Project Plan & structured walkthrough",
          "Built to COURSE_MATERIAL_STANDARD.md incl. the §7A depth rule · comparison & concrete-example tables throughout · "
          "self-contained, PDF-safe · running case: Model College SIS · Next: Unit 5 — Analysis.")

_add_page_numbers()
save("IT242_Unit4.pptx")
