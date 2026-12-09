/* IT 242 · Unit 2 · S9 + S10 — Scheduling, then controlling the plan (50 min).
   Source: Unit 2 session material, S9 + S10. On-screen text is brief;
   full explanations are in simple spoken-English presenter scripts. */

const C=window.COL||{navy:'#0C2B4A',blue:'#185FA5',teal:'#0F6E56',amber:'#854F0B',coral:'#993C1D',green:'#1E8E3E',purple:'#5B3FA0'};
window.DECK={meta:{id:'it242-u2-s9-10',title:'IT 242 · U2 S9 + S10 — Schedule it. Then keep it honest.',
  short:'IT 242 · Unit 2 · S9 + S10',sub:'PERT, CPM & Project Management Software · 50 min',min:50},
slides:[

/* ================= HOOK + AGENDA (4 min) ================= */
{type:'title',kicker:'IT 242 · Unit 2 · S9 + S10',title:'Schedule it.<br>Then keep it honest.',sub:'PERT, CPM & Project Management Software',emoji:'🗓️',min:0.5,
 say:['Today connects two sessions: first calculate a realistic schedule; then use software to maintain it.','The running case throughout is the fictional Model College Student Information System (SIS).'],
 script:['Welcome. In the first half, we will calculate activity durations and find which tasks control the finish date. In the second half, we will put that same logic into ProjectLibre and track whether the project is still on schedule.']},

{type:'scene',title:'“About 14 weeks” — or two months late?',chap:'Hook',cc:'c4',min:2.5,
 actors:{
  pm:{x:260,y:520,color:C.blue,mood:'neutral',pose:'think',acc:'glasses',label:'Fewa Tech PM'},
  accountant:{x:1120,y:520,color:C.teal,mood:'worried',pose:'hands',label:'Accountant'},
  calendar:{kind:'emoji',e:'🗓️',x:750,y:475,size:125,label:'SIS schedule'},
  fourteen:{kind:'text',e:'About 14 weeks?',x:430,y:70,size:38,color:'#185FA5'},
  risk:{kind:'text',e:'eSewa approval: 2 months',x:1170,y:70,size:34,color:'#C62828',hidden:true},
  question:{kind:'text',e:'Which tasks can slip?',x:800,y:125,size:38,color:'#0F6E56',hidden:true}},
 beats:[
  {cap:'Fewa Tech estimates the Admission & Fees module at about 14 weeks.',do:[['say','pm','About 14 weeks for fees.'],['show','calendar'],['show','fourteen']]},
  {cap:'The accountant points out the eSewa merchant-approval delay.',do:[['say','accountant','Approval took two months.'],['show','risk'],['mood','pm','worried']]},
  {cap:'The PM must price uncertainty into the schedule.',do:[['show','question'],['pose','pm','think']]},
  {cap:'Some tasks have spare time; others control go-live.',do:[['say','pm','Which slips move go-live?'],['mood','accountant','confused']]}],
 say:['Fewa Tech says the Admission & Fees module takes about 14 weeks. The accountant warns that eSewa merchant approval alone took a cooperative two months.','Ask students which number belongs in the plan, and whether every activity can slip without affecting go-live.','A spread of estimates is uncertainty. PERT gives us a disciplined way to price it; CPM shows which tasks can move and which cannot.'],
 script:[
  'Picture Fewa Tech planning the Model College SIS. The team says the Admission and Fees module will take “about 14 weeks.” Ask the class: would you put 14 into the schedule, or something bigger? Take two quick responses.',
  'The accountant adds an important warning: eSewa merchant approval alone took a cooperative two months. That is evidence that the optimistic estimate may be unsafe. A schedule must reflect plausible risk, not just hope.',
  'Now ask: if one activity slips by a week, does the go-live date always move? Students often assume yes. Today we will calculate the spare time, called slack, before deciding.',
  'Some activities can slip without changing the finish date; a critical activity has no spare time. First we calculate with PERT and CPM. Then we use project software to keep the plan current.']},

{type:'reveal',title:'Today’s route',chap:'Agenda',cc:'c5',cols:4,min:1.5,
 q:'Two connected sessions. What comes first?',
 items:[{e:'📐',t:'PERT estimates',s:'Three guesses → one duration'},{e:'🧭',t:'CPM & slack',s:'Find the finish-controlling path'},{e:'🖥️',t:'PM software',s:'Enter logic and resources'},{e:'📊',t:'Baseline & tracking',s:'Compare plan with reality'}],
 punch:'Calculate the plan → control the plan.',
 say:['S9 covers PERT, forward and backward passes, slack, the critical path and schedule changes.','S10 uses the same schedule in ProjectLibre: workflow, resources, baseline and progress tracking.'],
 script:[
  'Today we merge two sessions into one class. Ask: before software can keep a schedule under control, what must we have first? Take one answer: we need a calculated, trustworthy plan.',
  'We begin with PERT estimates. PERT turns three guesses for an uncertain activity into one expected duration.',
  'Next, CPM calculates early and late dates. Slack tells us which tasks can move, and the critical path identifies the sequence that controls project duration.',
  'Then we move from hand calculations to project management software. The software stores tasks, durations, dependencies, resources and costs.',
  'Finally, we save an approved baseline and track actual progress against it, so we can see early whether go-live is slipping.',
  'The punchline: calculate the plan, then control it. Software can only keep a plan honest if the numbers we feed it were worked out properly first.']},

/* ================= S9: PERT + CPM ================= */
{type:'reveal',title:'PERT: price uncertainty',chap:'S9 · PERT',cc:'c1',min:2,
 q:'Which estimate should carry the most weight?',
 items:[{e:'☀️',t:'Optimistic (o)',s:'Everything goes right · weight 1'},{e:'🎯',t:'Most likely (m)',s:'Normal conditions · weight 4'},{e:'🌧️',t:'Pessimistic (p)',s:'Bad luck, no disaster · weight 1'}],
 punch:'te = (o + 4m + p) / 6',
 say:['DEFINITION (word for word): PERT (Program Evaluation and Review Technique) estimates each activity\'s duration from three guesses — optimistic (o), most likely (m) and pessimistic (p) — and combines them into an expected time: te = (o + 4m + p) / 6.','o means everything goes right; p means bad luck but no disaster; m is the most likely case.','The most-likely estimate gets weight 4; the extremes get weight 1 each, for total weight 6. A long pessimistic tail pulls te above m.','Spread (range) = p − o; standard deviation σ = (p − o) / 6; variance σ² = ((p − o) / 6)². The wider the range, the less certain the estimate. Ask people doing the work for estimates and use past projects as evidence.'],
 script:[
  'Ask: when a task has uncertainty, should we simply choose the middle of three guesses? Let students answer before revealing the three estimates.',
  'Optimistic, or o, means everything goes right. It is the shortest reasonable duration and receives weight one.',
  'Most likely, or m, is the most likely duration under normal conditions. PERT gives this estimate weight four because it is the central expectation.',
  'Pessimistic, or p, means bad luck but no disaster, such as eSewa approval dragging on. It also receives weight one, so the three weights add up to six.',
  'Put it together: te, the expected time, equals o plus four m plus p, divided by six. Because m carries four of the six weights, te stays close to the most likely value, but a long pessimistic tail still pulls it upward. The spread, sigma equals p minus o over six, tells us how uncertain the estimate is.']},

{type:'big',emoji:'🧮',min:0.5,reveal:true,lines:['te = (o + 4m + p) / 6',{t:'Most-likely estimate gets 4× weight.',small:true}],
 say:['For activity E, o = 11, m = 14, p = 23 weeks.','Worked calculation: (11 + 4×14 + 23) / 6 = (11 + 56 + 23) / 6 = 90 / 6 = 15 weeks.','The schedule uses 15, not 14: the eSewa approval risk is priced in. σ = (23 − 11) / 6 = 2 weeks.'],
 script:[
  'Read the formula aloud: o plus four m plus p, over six. Think of it as one, four, one, over six. This single number, te, is what goes into the schedule.',
  'Why four times? The most likely case is what usually happens, so it should dominate; the extremes still count, so risk is not ignored. For activity E, Admission, Fees and Notices, the estimates are 11, 14 and 23 weeks, so 14 is counted four times.']},

{type:'reveal',title:'Activity E: calculate it',chap:'S9 · PERT worked example',cc:'c1',cols:3,min:1.5,
 q:'What expected time does the formula produce?',
 items:[{e:'➕',t:'11 + 56 + 23',s:'Weighted total = 90'},{e:'➗',t:'90 ÷ 6',s:'Divide by total weight'},{e:'✅',t:'15 weeks',s:'Plan for 15, not 14'}],
 punch:'σ = (23 − 11) / 6 = 2 weeks',
 say:['Step 1: write te = (o + 4m + p) / 6.','Step 2: substitute E: (11 + 4×14 + 23) / 6.','Step 3: calculate (11 + 56 + 23) / 6 = 90 / 6 = 15 weeks.','Step 4: calculate uncertainty: σ = (23 − 11) / 6 = 2 weeks.'],
 script:[
  'Ask the class to calculate E before anything is revealed: optimistic 11, most likely 14, pessimistic 23 weeks. Give them thirty seconds with the formula.',
  'The weighted total is 11 plus 56 plus 23, which equals 90. Notice that the most-likely estimate contributes 56 because 14 is multiplied by four.',
  'Divide 90 by six, the total weight: one plus four plus one. Dividing by the total weight turns the weighted sum back into weeks.',
  'The expected duration is 15 weeks, so the plan says 15 rather than the hopeful 14. That extra week prices in the eSewa approval risk the accountant warned us about.',
  'The standard deviation is 23 minus 11, divided by six: two weeks. A wider range means a less certain estimate.']},

{type:'table',title:'PERT estimates: all ten SIS activities',chap:'S9 · Worked example',cc:'c1',min:2,
 head:['Activity','o / m / p','te = (o+4m+p)/6','σ = (p−o)/6'],
 rows:[
 ['A · Initiate & plan','2 / 3 / 4','18/6 = **3**','0.33'],
 ['B · Requirements','5 / 6 / 13','42/6 = **7**','1.33'],
 ['C · DB & system design','4 / 5 / 6','30/6 = **5**','0.33'],
 ['D · UI design & prototype','2 / 4 / 6','24/6 = **4**','0.67'],
 ['E · Admission, Fees & Notices','11 / 14 / 23','90/6 = **15**','2.00'],
 ['F · Exam, Results & Portal','9 / 12 / 15','72/6 = **12**','1.00'],
 ['G · Data migration','3 / 5 / 13','36/6 = **6**','1.67'],
 ['H · Integration testing','4 / 5 / 12','36/6 = **6**','1.33'],
 ['I · User training','2 / 3 / 4','18/6 = **3**','0.33'],
 ['J · Install & go-live','1 / 2 / 3','12/6 = **2**','0.33']],
 say:['The ten PERT expected durations are A 3, B 7, C 5, D 4, E 15, F 12, G 6, H 6, I 3 and J 2 weeks.','B, G and H have te greater than m because their pessimistic tails are long: exam season, messy Excel data and integration bugs.','The σ column shows the uncertain activities: E (2.00), G (1.67), B and H (1.33).'],
 script:[
  'Here are all ten SIS activities with their three estimates. For each row: weight the most likely four times, add the extremes, divide by six — and the σ column, p minus o over six, tells us how uncertain it is.',
  'A, initiate and plan: 2, 3 and 4. Two plus twelve plus four is 18, over six is 3 weeks. σ is 0.33 — a very certain estimate.',
  'B, requirements: 5, 6 and 13 gives 42 over six, 7 weeks — one more than the most likely 6, because exam season can stretch requirements work a long way. σ is 1.33.',
  'C, database and system design: 4, 5 and 6 gives exactly 5 weeks. A narrow range, so σ is only 0.33.',
  'D, UI design and prototype: 2, 4 and 6 gives 4 weeks, σ 0.67.',
  'E, the fees module: 11, 14 and 23 gives 15 weeks — the one we just calculated. σ is 2.00, the most uncertain activity in the project, because of the eSewa approval risk.',
  'F, exam, results and portal: 9, 12 and 15 gives 12 weeks, σ 1.00. Symmetric estimates give te equal to m.',
  'G, data migration: 3, 5 and 13 gives 6 weeks. σ is 1.67 — messy Excel data creates a long pessimistic tail.',
  'H, integration testing: 4, 5 and 12 gives 6 weeks, σ 1.33 — integration bugs are the risk.',
  'I, user training: 2, 3 and 4 gives 3 weeks, σ 0.33.',
  'J, install and go-live: 1, 2 and 3 gives 2 weeks, σ 0.33. These ten te values are the durations CPM will now schedule.']},

{type:'reveal',title:'PERT: spread, standard deviation, variance',chap:'S9 · PERT uncertainty',cc:'c1',cols:3,min:1.5,
 q:'How uncertain is activity E (o = 11, m = 14, p = 23)?',
 items:[{e:'↔️',t:'p − o',s:'<b>Spread (range)</b><br>E: 23 − 11 = 12 weeks'},
        {e:'📏',t:'σ = (p − o) / 6',s:'<b>Standard deviation</b><br>E: 12 ÷ 6 = 2 weeks'},
        {e:'🟦',t:'σ² = ((p − o) / 6)²',s:'<b>Variance</b><br>E: 2² = 4'}],
 punch:'Along a path, add <b>variances</b>, then take √ → critical path σ² = 7.89, σ ≈ 2.8 weeks',
 say:['Spread (range) = p − o: the distance between the best and worst case.','Standard deviation σ = (p − o) / 6: how uncertain one activity is. Bigger σ = less certain.','Variance σ² = ((p − o) / 6)² = σ squared.','Along a path, ADD VARIANCES (never standard deviations), then take the square root: critical path A, B, C, E, H, J → 0.11 + 1.78 + 0.11 + 4 + 1.78 + 0.11 = 7.89 → σ ≈ 2.8 weeks.'],
 script:[
  'PERT gives us more than one duration — it also tells us how uncertain each estimate is. Take activity E: o 11, m 14, p 23. How much could it really vary? Take a guess.',
  'First, the SPREAD, or range: pessimistic minus optimistic, p minus o. For E that is 23 minus 11, so 12 weeks between the best and the worst case.',
  'The STANDARD DEVIATION, sigma, divides that spread by six: p minus o over six. For E, 12 over 6 is 2 weeks. A bigger sigma means a less certain estimate — E is the riskiest activity in the SIS.',
  'The VARIANCE is sigma squared: p minus o over six, all squared. For E, 2 squared is 4. Write the brackets carefully in the exam — divide by six first, then square.',
  'Why do we need variance? Because along a path we ADD the variances, never the sigmas, then take the square root. On the critical path A, B, C, E, H, J the variances are 0.11, 1.78, 0.11, 4, 1.78 and 0.11 — total 7.89 — so the project sigma is about 2.8 weeks. That is why promising exactly 38 weeks is only about a fifty-fifty promise.']},

{type:'myth',title:'PERT misconception',chap:'S9 · PERT',cc:'c1',min:0.5,
 myth:'PERT is the simple average of o, m and p.',
 fact:'No. m is weighted 4×; each extreme is weighted 1×.',
 say:['For B, the simple average of 5, 6 and 13 is 8; PERT gives 7 because the most-likely value is weighted four times.','Using only m ignores risk and produces plans that are always late.'],
 script:[
  'A common mistake is to calculate the simple average of the three estimates. Ask the class whether that is the PERT formula.',
  'It is not. For B, the simple average of 5, 6 and 13 is 8, but PERT gives 7 because the most-likely value receives four times the weight of either extreme. Using only m also ignores risk.']},

{type:'exam',title:'Exam line · PERT',chap:'S9 · Exam-ready answer',cc:'c1',min:0.5,
 q:'Define PERT and explain its estimate.',
 a:'**PERT** estimates an activity\'s duration from three values: **optimistic (o), most likely (m), and pessimistic (p)**. The expected time is **te = (o + 4m + p)/6**, a weighted average that gives the most-likely estimate four times the weight of each extreme. The standard deviation **σ = (p − o)/6** measures uncertainty, and the variance is **σ² = ((p − o)/6)²**; along a path, variances add. Using te instead of a single guess builds realistic caution into the schedule.',
 say:['Preserve the definition, formula, weighting, σ = (p − o)/6 and variance σ² in exam answers.'],
 script:[
  'Exam question: define PERT and explain its estimate. Give students a moment to identify the three values and the formula.',
  'The model answer names optimistic, most likely and pessimistic estimates. It gives the formula te equals o plus four m plus p, divided by six. The most-likely estimate is weighted four times, and the standard deviation, p minus o over six, measures uncertainty. Its square is the variance — and along a path you add variances, not standard deviations.']},

{type:'reveal',title:'CPM: two passes, opposite directions',chap:'S9 · CPM',cc:'c2',min:2,
 q:'At a merge, which predecessor or successor controls the date?',
 items:[{e:'➡️',t:'Forward: MAX EF',s:'Wait for every predecessor'},{e:'⬅️',t:'Backward: MIN LS',s:'Meet the most urgent successor'},{e:'➕',t:'EF = ES + duration',s:'Earliest finish'},{e:'➖',t:'LS = LF − duration',s:'Latest start'}],
 punch:'Forward = earliest. Backward = latest.',
 say:['DEFINITION (word for word): The Critical Path Method (CPM) computes, for every activity, the earliest and latest times it can start and finish without delaying the project. A forward pass (left to right) gives the earliest times; a backward pass (right to left) gives the latest times.','Forward: ES = largest EF of all predecessors (0 at the start); EF = ES + duration. Project duration = the largest EF of all activities.','Backward: LF = smallest LS of all successors (= project duration at the end); LS = LF − duration.','Merge rule: going forward take the MAX; going backward take the MIN. Forward uses max because all predecessors must finish; backward uses min because the activity must meet its most urgent successor.'],
 script:[
  'CPM, the Critical Path Method, computes the earliest and latest times each activity can start and finish without delaying the project. Ask: if a task depends on two earlier tasks, can it start when only one is finished? Take answers.',
  'Forward pass runs left to right. At a merge, ES is the largest EF among predecessors, or zero at the start, because the task must wait for every predecessor. In the SIS, E needs C, finishing at 15, and D, finishing at 14, so E starts at week 15.',
  'Backward pass runs right to left. At a merge, LF is the smallest LS among successors, or the project duration for the last activity, because the activity must finish in time for its most urgent successor. C feeds E, F and G with latest starts 15, 18 and 30, so C must finish by week 15.',
  'Earliest finish is simply earliest start plus duration. A starts at 0 and lasts 3 weeks, so it finishes at 3. The largest EF of all activities is the project duration: 38 weeks for the SIS.',
  'Latest start is latest finish minus duration. J has LF 38 and lasts 2 weeks, so it must start by week 36 at the latest.',
  'Forward gives the earliest dates; backward gives the latest. Memory hook: forward take MAX, backward take MIN. Reverse them and your dates will be wrong.']},

{type:'diagram',title:'CPM: follow the logic around the loop',chap:'S9 · CPM',cc:'c2',min:1.5,
 nodes:[
 {id:'f',x:250,y:300,w:230,h:105,t:'Forward pass',s:'ES = max EF',c:'#185FA5',shape:'box'},
 {id:'e',x:590,y:300,w:230,h:105,t:'Earliest dates',s:'EF = ES + duration',c:'#0F6E56',shape:'box'},
 {id:'b',x:930,y:300,w:230,h:105,t:'Backward pass',s:'LF = min LS',c:'#854F0B',shape:'box'},
 {id:'l',x:1270,y:300,w:230,h:105,t:'Latest dates',s:'LS = LF − duration',c:'#5B3FA0',shape:'box'}],
 edges:[{f:'f',t:'e',label:'left to right'},{f:'e',t:'b',label:'project finish'},{f:'b',t:'l',label:'right to left'},{f:'l',t:'f',label:'compare dates',curve:-120}],
 steps:[['f'],['f>e','e'],['e>b','b'],['b>l','l'],['l>f']],
 note:'Slack = LS − ES (or LF − EF)',
 say:['A CPM activity node places ES, duration and EF on the top row; LS, slack and LF on the bottom row.','Forward pass fills ES and EF. Backward pass fills LS and LF. Slack is LS − ES, equivalently LF − EF.','The material visual uses activity F: top row 15 | 12 | 27; bottom row 18 | 3 | 30. F can start at week 15 but may wait until week 18, so slack is 3.'],
 script:[
  'The first box is the forward pass. We move from left to right through the network to calculate earliest dates.',
  'Earliest dates are calculated with ES equal to the maximum predecessor EF, and EF equal to ES plus duration.',
  'After finding the project finish, we move backward. The backward pass calculates the latest dates without delaying that finish.',
  'For latest dates, LF is the minimum LS of successors, and LS is LF minus duration.',
  'Compare earliest and latest dates. Slack equals LS minus ES, or LF minus EF. For activity F, the top row is 15, 12, 27; the bottom row is 18, 3, 30. It can wait three weeks.',
  'The note is the calculation to remember: slack equals LS minus ES, or LF minus EF. Both give the same number because start and finish move together; if your two answers differ, you have made an arithmetic mistake.']},

{type:'reveal',title:'Slack: how much can a task move?',chap:'S9 · Slack & critical path',cc:'c3',min:1.5,
 q:'Which kind of slack protects the whole project?',
 items:[{e:'⏱️',t:'Total slack',s:'Delay without delaying project'},{e:'➡️',t:'Free slack',s:'Delay without delaying next task'},{e:'🚫',t:'Negative slack',s:'Plan already misses deadline'}],
 punch:'Slack = LS − ES = LF − EF',
 say:['DEFINITION (word for word): Slack (float) is how long an activity can be delayed without delaying the whole project: slack = LS − ES. Activities with zero slack form the critical path — the longest path through the network, whose length is the project duration.','Any delay on a critical activity delays go-live by the same amount. A non-critical activity can slip up to its slack without affecting the finish date.','Free slack is the delay possible without delaying even the next activity’s earliest start. The critical path can change if a slack activity slips past its slack.','Negative slack means the plan already misses the deadline: LS − ES is less than zero.'],
 script:[
  'Slack, also called float, is how long an activity can be delayed without delaying the whole project. Ask: which kind of slack protects the whole project? Take a guess before we look.',
  'Total slack measures delay possible without delaying the whole project. In the SIS, F has three weeks of total slack: it can start anywhere from week 15 to week 18 and go-live stays at 38.',
  'Free slack is stricter: it measures delay possible without delaying even the next activity’s earliest start. Use it when you do not want to disturb the team waiting for your output.',
  'Negative slack means the plan already misses its deadline: LS minus ES is less than zero. It is a warning to act, by adding people or renegotiating the date, before the work even starts.',
  'The formula: slack equals LS minus ES, which equals LF minus EF. Watch out: if a task slips beyond its slack, it becomes critical and the critical path can change.']},

{type:'big',emoji:'🔴',min:1,reveal:true,lines:['Critical = zero slack.',{t:'Longest path. Project duration.',small:true}],
 say:['The SIS critical path is A → B → C → E → H → J = 3 + 7 + 5 + 15 + 6 + 2 = 38 weeks.','G has 15 weeks of slack; D has only 1 week and is near-critical.','Critical does not mean most important or most difficult. It means zero spare time. Data migration may be hard and vital but is not critical in this network.'],
 script:[
  'Read the rule: critical means zero slack. Any delay on a critical activity delays go-live by the same amount. Critical does not mean most important or most difficult: G, data migration, is hard and vital, yet it has 15 weeks of slack.',
  'The critical path is the longest path through the network, and its length equals the project duration. For the SIS, the path is A, B, C, E, H and J. Add 3, 7, 5, 15, 6 and 2: the result is 38 weeks. The path is not fixed; delays can create a different one.']},

{type:'table',title:'Our data: the SIS activity list',chap:'S9 · Worked example',cc:'c2',min:1.5,
 head:['Activity','Predecessors','Duration te (weeks)'],
 rows:[
 ['A · Initiate & plan','—','3'],
 ['B · Requirements','A','7'],
 ['C · DB & system design','B','5'],
 ['D · UI design & prototype','B','4'],
 ['E · Admission, Fees & Notices','C, D','15'],
 ['F · Exam, Results & Portal','C','12'],
 ['G · Data migration','C','6'],
 ['H · Integration testing','E, F','6'],
 ['I · User training','E','3'],
 ['J · Install & go-live','G, H, I','2']],
 say:['This is the data every CPM calculation today works on: ten activities, their predecessors and their PERT durations (te).','Durations add to 63 weeks, but parallel work makes the project 38 weeks.'],
 script:[
  'Before we read slack, here is the data we are working on: the ten SIS activities, who must finish before each one can start, and the PERT durations we just calculated. Copy this — every CPM step uses it.',
  'A, initiate and plan: no predecessor, so it starts the project. 3 weeks.',
  'B, requirements: after A. 7 weeks.',
  'C, database and system design: after B. 5 weeks.',
  'D, UI design and prototype: also after B, so C and D run in parallel. 4 weeks.',
  'E, the fees module: needs BOTH C and D — a merge point, so in the forward pass it waits for the later of the two. 15 weeks.',
  'F, exam, results and portal: after C only. 12 weeks.',
  'G, data migration: also after C. 6 weeks.',
  'H, integration testing: needs both E and F. 6 weeks.',
  'I, user training: after E. 3 weeks.',
  'J, install and go-live: needs G, H and I — the final merge. 2 weeks. Add all the durations and you get 63 weeks, yet the project takes 38: that overlap is exactly what CPM measures.']},

{type:'table',title:'SIS CPM result: dates and slack',chap:'S9 · Worked example',cc:'c2',min:1.5,
 head:['Activity','ES – EF','LS – LF','Slack = LS − ES'],
 rows:[
 ['A','0 – 3','0 – 3','**0** 🔴'],
 ['B','3 – 10','3 – 10','**0** 🔴'],
 ['C','10 – 15','10 – 15','**0** 🔴'],
 ['D','10 – 14','11 – 15','1'],
 ['E','15 – 30','15 – 30','**0** 🔴'],
 ['F','15 – 27','18 – 30','3'],
 ['G','15 – 21','30 – 36','15'],
 ['H','30 – 36','30 – 36','**0** 🔴'],
 ['I','30 – 33','33 – 36','3'],
 ['J','36 – 38','36 – 38','**0** 🔴']],
 say:['Forward pass: E starts at max(15,14)=15; H at max(30,27)=30; J at max(21,36,33)=36 → project = 38 weeks.','Backward pass: E LF=min(30,33)=30; C LF=min(15,18,30)=15; B LF=min(10,11)=10. Backward merge uses MIN, not MAX.','Slack = LS − ES: A0, B0, C0, D1, E0, F3, G15, H0, I3, J0. Critical path A-B-C-E-H-J = 38 weeks.'],
 script:[
  'Now run both passes on that data. Forward pass gives the earliest start and finish; backward pass, from week 38, gives the latest. Slack is latest start minus earliest start. Let us fill it row by row.',
  'A: 0 to 3 in both passes. Slack zero — critical.',
  'B: 3 to 10 in both passes. Slack zero.',
  'C: 10 to 15 in both passes. Its latest finish is the minimum of its successors’ latest starts — 15, 18 and 30 — so 15. Slack zero.',
  'D: earliest 10 to 14, latest 11 to 15. One week of slack.',
  'E: starts at the maximum of C’s 15 and D’s 14, so 15, and finishes at 30. Latest is also 15 to 30. Slack zero.',
  'F: earliest 15 to 27, latest 18 to 30. Three weeks of slack.',
  'G: earliest 15 to 21, but it need not finish until 36. Fifteen weeks of slack — lots of room.',
  'H: starts at the maximum of E 30 and F 27, so 30, finishes 36. Slack zero.',
  'I: earliest 30 to 33, latest 33 to 36. Three weeks of slack.',
  'J: starts at the maximum of G 21, H 36 and I 33 — so 36 — and finishes at 38. Slack zero. Join the red zeros: A, B, C, E, H, J — the critical path, 38 weeks.']},

{type:'table',title:'SIS: slack tells the PM what to watch',chap:'S9 · Slack & critical path',cc:'c3',min:2,
 head:['Activity','Slack','1-week delay'],
 rows:[
 ['A, B, C, E, H, J','0','Go-live +1 week'],
 ['D · UI design','1','Uses all slack'],
 ['F · Exam & portal','3','No finish-date change'],
 ['I · Training','3','No finish-date change'],
 ['G · Migration','15','No finish-date change']],
 say:['DEFINITION: The critical path is the sequence of activities with zero slack; it is the longest path through the network and its length equals the minimum project duration.','The SIS slack values are A 0, B 0, C 0, D 1, E 0, F 3, G 15, H 0, I 3 and J 0 weeks.','Protect zero-slack activities; watch D closely; use F, I and G slack as a reserve of people and time.','For the slack comparison: critical/zero slack = LS − ES = 0; total slack delays the project; free slack delays no next activity; negative slack means the deadline is already missed.'],
 script:[
  'This table turns slack into management decisions. For each activity, ask the class: if it slips by one week, what happens to go-live?',
  'A, B, C, E, H and J have zero slack, so a one-week delay to any of them moves go-live by one week, to week 39. The PM protects them: book the exam chief\'s time early for B, keep the senior developer full-time on C, and start eSewa approval in week 1 for E.',
  'D, UI design, has one week of slack. A one-week delay uses all of it, so go-live stays at 38 but there is no spare time left. D is near-critical: watch it closely.',
  'F, exam, results and portal, has three weeks of slack. A one-week delay does not change the project finish, and F can even lend a developer to E for two weeks.',
  'I, user training, also has three weeks of slack. Training can be moved around Holi without changing go-live.',
  'G, data migration, has fifteen weeks of slack. It can be done in a quiet period as low priority. The lesson: protect critical tasks, watch D, and use non-critical slack as a reserve of people and time.']},

{type:'myth',title:'CPM misconception',chap:'S9 · CPM',cc:'c2',min:0.5,
 myth:'Backward pass also takes the largest value.',
 fact:'No. Take the MINIMUM successor LS — the most urgent one.',
 say:['If students use max for C, they get LF 30 and hide that C is critical.','The critical path is not the most expensive or most difficult path; it is the longest, zero-slack path.'],
 script:[
  'Ask whether the backward pass should also use the largest successor value. This is a common calculation error.',
  'No. Backward, take the smallest LS among successors because the activity must finish in time for the most urgent successor. Using the maximum for C would give LF 30 and hide that C is critical.']},

{type:'exam',title:'Exam line · CPM & critical path',chap:'S9 · Exam-ready answer',cc:'c2',min:0.5,
 q:'Explain CPM, slack and the critical path.',
 a:'**CPM** computes earliest and latest times for each activity. Forward: **ES = maximum EF of predecessors** (0 for the first) and **EF = ES + duration**; the largest EF is project duration. Backward: **LF = minimum LS of successors** (project duration for the last) and **LS = LF − duration**. **Slack = LS − ES = LF − EF.** The **critical path** is the longest, zero-slack sequence; a delay to any critical activity delays the project.',
 say:['The exam response should include the two passes, MAX/MIN rules, slack formula and zero-slack longest path.'],
 script:[
  'Exam question: explain CPM, slack and the critical path. Ask students what calculation rule they must not reverse.',
  'The model answer explains the forward pass using maximum predecessor EF, and the backward pass using minimum successor LS. It defines slack as LS minus ES, and the critical path as the longest sequence with zero slack. A delay to any critical activity delays the project.']},

{type:'reveal',title:'What if D slips three weeks?',chap:'S9 · What-if analysis',cc:'c3',min:1.5,
 q:'D has 1 week of slack. What happens after a 3-week slip?',
 items:[{e:'🧮',t:'3 − 1 = 2',s:'One week absorbed; two remain'},{e:'📅',t:'Go-live: week 40',s:'Baseline was week 38'},{e:'🔴',t:'New path: A-B-D-E-H-J',s:'D becomes critical'}],
 punch:'Delay to project = slip − slack (if positive)',
 say:['D grows from 4 to 7 weeks. Its one week of slack absorbs one week; the remaining two delay the project.','New forward dates: D 10–17; E starts max(C15,D17)=17 and ends 32; H 32–38; I 32–35; J 38–40.','The new zero-slack chain is A-B-D-E-H-J. C gains 2 weeks of slack.','If G slips 3 weeks, its 15 weeks of slack absorb it and finish remains 38. If F slips 3 weeks, it uses its 3 weeks and becomes critical but finish remains 38.'],
 script:[
  'Ask students to predict the effect of D taking seven weeks instead of four. D currently has one week of slack.',
  'The three-week slip uses one week of slack. The remaining two weeks push the successor, so the project finish moves by two weeks, not three.',
  'Check it with a forward pass. D now runs from week 10 to 17. E must wait for both C at 15 and D at 17, so E runs 17 to 32. H runs 32 to 38, I 32 to 35, and J 38 to 40. Go-live moves from week 38 to week 40.',
  'The new critical path is A-B-D-E-H-J: D has become critical, and C, which used to be critical, now has two weeks of slack.',
  'Compare G and F. G can slip three weeks inside its 15 weeks of slack, so go-live stays at 38. F can slip three weeks inside its three weeks of slack; it becomes critical, but the finish date still stays 38.']},

{type:'table',title:'PERT and CPM work together',chap:'S9 · Wrap-up',cc:'c3',min:1,
 head:['Question','PERT','CPM'],
 rows:[
 ['Main purpose','Estimate uncertain time','Schedule activities'],
 ['Input','o / m / p','Durations + links'],
 ['Output','te and σ','Dates, slack, path'],
 ['SIS result','10 durations','A-B-C-E-H-J · 38 wk']],
 say:['PERT answers how long will it probably take? CPM answers which activities cannot slip?','PERT supplied all ten SIS durations; CPM found A-B-C-E-H-J and the 38-week duration.','In practice they are combined and called PERT/CPM: PERT gives durations, CPM schedules them.'],
 script:[
  'Ask students: are PERT and CPM competing methods, or partners? Take a quick answer.',
  'Main purpose: PERT estimates uncertain time; it answers how long will this probably take? CPM schedules activities; it answers which activities cannot slip?',
  'Input: PERT needs three estimates per activity, o, m and p. CPM needs a duration for each activity plus the dependency links between them.',
  'Output: PERT gives te and sigma. CPM gives early and late dates, slack and the critical path. Notice that PERT\'s output, te, becomes CPM\'s input.',
  'In the SIS, PERT produced the ten activity durations, and CPM used them to find the critical path A-B-C-E-H-J and a 38-week project. That is why in practice they are combined and called PERT/CPM.']},

/* ================= BRIDGE + S10 SOFTWARE ================= */
{type:'big',emoji:'➡️',min:0.5,reveal:true,lines:['We know the schedule.',{t:'Now let software calculate and track it.',small:true}],
 say:['S9 calculated the schedule by hand. S10 uses project management software to store tasks, durations, dependencies, resources and costs, calculate the schedule and track progress.'],
 script:[
  'We have calculated the SIS schedule: 38 weeks, with a critical path and slack values. But Fewa Tech has 120 tasks and something changes every week. Nobody recomputes CPM by hand every Friday.',
  'That leads directly to S10: the software handles the arithmetic, while the project manager supplies correct logic and keeps the plan honest.']},

{type:'reveal',title:'What does PM software do?',chap:'S10 · PM software',cc:'c4',min:1.5,
 q:'Who supplies the project logic?',
 items:[{e:'🧑‍💼',t:'Project manager',s:'Tasks, estimates and links'},{e:'🖥️',t:'Software',s:'Dates, Gantt, network, slack'},{e:'🔁',t:'What-if analysis',s:'Change duration; recalculate'},{e:'📈',t:'Progress control',s:'Resources, baseline, reports'}],
 punch:'Garbage in, garbage Gantt out.',
 say:['DEFINITION (word for word): Project management software stores a project\'s tasks, durations, dependencies, resources and costs, and automatically calculates the schedule — Gantt chart, network diagram, ES/EF/LS/LF, slack and critical path — then tracks progress against the approved plan.','The PM enters logic; software computes dates and critical path. Changing one duration updates dependent dates instantly.','It adds resources, costs, calendars and reports. Desktop schedulers include ProjectLibre and MS Project; agile boards include Jira and Trello. ProjectLibre is free and used in the lab.','The software does not make the plan. Wrong links, such as forgetting E needs D, produce a confident but wrong critical path.'],
 script:[
  'Ask: does project software decide what the project should do, or does the project manager? Take two answers.',
  'The project manager supplies the logic: the tasks, the estimates and the links between them. Only the PM knows, for example, that E needs both C and D.',
  'The software stores tasks, durations, dependencies, resources and costs. It automatically calculates the Gantt chart, network diagram, early and late dates, slack and critical path.',
  'Change one duration and every dependent date updates instantly. This is what-if analysis: type 7 weeks for D and the software shows go-live at week 40, the same answer we worked out by hand.',
  'The software also controls progress: it manages resources, costs and calendars, keeps the approved baseline and produces reports. ProjectLibre is free and is our lab tool.',
  'Remember the warning: garbage in, garbage Gantt out. If the team forgets that E depends on D, the software calculates a wrong critical path very confidently.']},

{type:'table',title:'Choose the right planning tool',chap:'S10 · Tool comparison',cc:'c4',min:1.5,
 head:['Tool','Strength','Best fit'],
 rows:[
 ['ProjectLibre','Free; Gantt + network + CPM','Lab; MS Project-style plans'],
 ['MS Project','Paid; Gantt + CPM','Large firms, donor projects'],
 ['GanttProject','Free; simpler Gantt + path','Quick student plans'],
 ['Jira','Boards and sprints; limited CPM','Scrum teams'],
 ['Trello / ClickUp','Kanban; Gantt add-ons','Small teams, task lists'],
 ['Excel / Sheets','Manual only','Tiny projects; error-prone']],
 say:['ProjectLibre is free, open source and runs on Windows, Mac and Linux; it provides Gantt, network and critical path views.','MS Project is paid and an industry standard for large firms and donor-funded projects. GanttProject is free and simpler.','Jira supports boards and sprints but has limited CPM. Trello and ClickUp are Kanban tools with Gantt add-ons. Excel and Google Sheets require manual calculations.','Fewa Tech uses ProjectLibre for the 38-week contract plan and Jira for two-week sprints inside E and F.'],
 script:[
  'Ask students which tool they have seen used for planning. This table compares the tools by strength and best fit.',
  'ProjectLibre is free, open source and available on Windows, Mac and Linux. It provides Gantt, network and critical path views, so it is used in Lab 1 for MS Project-style plans.',
  'Microsoft Project is paid and an industry standard for large firms and donor-funded projects, which often ask for plans in this format.',
  'GanttProject is free and simpler: a Gantt chart with a critical path, good enough for a quick student plan.',
  'Jira supports boards and sprints but has limited critical-path management, so it suits Scrum teams planning two weeks at a time.',
  'Trello and ClickUp are Kanban tools, with Gantt available through add-ons. They work well for small teams managing task lists.',
  'Excel and Google Sheets are usually available but rely on manual scheduling and are error-prone. Fewa Tech uses ProjectLibre for the full 38-week plan and Jira for two-week sprints inside E and F.']},

{type:'flow',title:'The 8-step PM software workflow',chap:'S10 · Workflow',cc:'c4',min:2,
 steps:[
 {e:'🗓️',t:'1 · Calendar',s:'Start date + holidays'},
 {e:'🧱',t:'2 · Tasks / WBS',s:'Summary + work packages'},
 {e:'⏱️',t:'3 · Durations',s:'PERT te values'},
 {e:'🔗',t:'4 · Dependencies',s:'Predecessor links'},
 {e:'👥',t:'5 · Resources',s:'People, costs, rates'},
 {e:'📌',t:'6 · Baseline',s:'Approved plan snapshot'},
 {e:'📊',t:'7 · Track',s:'Actuals + % complete'},
 {e:'📄',t:'8 · Report',s:'Variance + forecast'}],
 hi:7,note:'Steps 1–4 build the schedule; 5–8 control it.',
 say:['DEFINITION: Every scheduling tool follows the same workflow: set the project calendar, enter the tasks (the WBS), give durations, link the dependencies, add resources and costs, save a baseline, track actual progress, and report.','Steps 1–4 build the schedule; the critical path appears as soon as tasks are linked. Summary tasks mirror the WBS; leaf tasks are work packages.','Set the calendar first: holidays such as Dashain–Tihar change every date after them.','Save the baseline only after the sponsor approves the plan; never re-save it silently.'],
 script:[
  'Every scheduling tool, ProjectLibre or MS Project, follows the same eight-step workflow. Ask: if you opened ProjectLibre today, what would you enter first? Take a guess.',
  'First set the project calendar: the start date and holidays. Working days affect every calculated date; Dashain–Tihar shifts every date after it.',
  'Second, enter tasks using the WBS. Summary tasks are indented, and the leaf tasks are the work packages.',
  'Third, enter durations. For the SIS, use the PERT expected times: 3, 7, 5, 4, 15, 12, 6, 6, 3 and 2 weeks.',
  'Fourth, link dependencies. In the SIS, E depends on both C and D. The critical path appears as soon as tasks are linked.',
  'Fifth, define and assign resources and costs. This lets the software identify over-allocation and calculate cost.',
  'Sixth, save a baseline only after the principal or sponsor approves the plan. It is the reference point for later comparison.',
  'Seventh, enter actual progress and percentage complete each week. The software recalculates the forecast.',
  'Eighth, report the Gantt, network, critical path, variance and cost to the sponsor.',
  'Notice the split: steps one to four build the schedule, and steps five to eight control it. Report is highlighted because that is where control becomes visible: variance and forecast tell the principal early whether go-live is at risk.']},

{type:'myth',title:'Workflow misconception',chap:'S10 · Workflow',cc:'c4',min:0.5,
 myth:'Type fixed start dates for every task.',
 fact:'Enter durations and links; let the software calculate dates.',
 say:['Fixed dates break dependency logic: if C slips, a task with a typed date may not move.','Use date constraints only for genuine fixed events, such as “go-live not before 1 Chaitra”.','The SIS example: enter “C;D” as E’s predecessors. ProjectLibre then shows week 38 and critical tasks A, B, C, E, H and J.'],
 script:[
  'Ask students why typing a fixed start date for every task might be dangerous.',
  'It breaks the logic. If C slips, a task with a manually typed date may not move with it. Enter durations and links, and let the software calculate dates. Use constraints only for genuine fixed events.']},

{type:'reveal',title:'Resources, cost and levelling',chap:'S10 · Resources',cc:'c4',min:1.5,
 q:'A developer is assigned full-time to E and F. What does software flag?',
 items:[{e:'👤',t:'Resource',s:'People, equipment, money'},{e:'📋',t:'Resource sheet',s:'Type, availability, rate'},{e:'🔴',t:'Over-allocation',s:'200% in the same week'},{e:'⚖️',t:'Levelling',s:'Move non-critical work within slack'}],
 punch:'Level with slack first.',
 say:['DEFINITION (word for word): A resource is anyone or anything needed to do the work — people, equipment, money. Assigning resources to tasks lets the software compute cost and spot over-allocation: a person given more work than their available time in some week.','Resource sheet fields include name, type (work/material/cost), max units and rate. 100% max units means full-time.','Assigning a resource to a task gives that task a cost; the software adds costs by WBS. A developer assigned full-time to E and F in the same week is at 200% and flagged red.','Levelling delays or reassigns non-critical work using slack. Usually level first; hire for over-allocation on the critical path.'],
 script:[
  'Ask: a developer is assigned full-time to both E and F. What will the software flag? Hold the answer while we build the vocabulary.',
  'A resource is anyone or anything needed to do the work: people, equipment or money. In the SIS, that means the analyst, the developers and the tester, but also the server and the receipt printer.',
  'A resource sheet records the name, type, maximum units and rate. One hundred percent maximum units means full-time availability. When a resource is assigned to a task, the software calculates that task’s cost and rolls costs up through the WBS.',
  'If one developer is assigned full-time to both E and F in the same week, the allocation is 200 percent and the software flags it red. That is over-allocation: more work than the person’s available time.',
  'Levelling delays or reassigns non-critical work within its slack, so nobody is above 100 percent and go-live does not move.',
  'Level with slack first, because it is free: using F’s or G’s spare time costs nothing, while hiring costs money. Hiring or extra help is needed only when the over-allocation is on the critical path.']},

{type:'table',title:'SIS: level work without moving go-live',chap:'S10 · Resources',cc:'c4',min:1.5,
 head:['Over-allocation','Levelling fix','Effect'],
 rows:[
 ['Dev 1 on E + F','Dev 1 on E; Dev 3 on F','No delay'],
 ['Analyst on B + D','D starts week 11','Uses D slack 1'],
 ['Dev 4 on F + G','Move G to weeks 22–27','No delay'],
 ['Tester on H + sprint tests','Finish sprint tests before H','No delay'],
 ['Senior dev on C + E','Add help or accept delay','Go-live +1 wk'],
 ['IT coordinator 30%; UAT 80%','Free her from timetable duty','No delay']],
 say:['Dev 4 assigned to F and G from week 15 appears at 200%. G has 15 weeks of slack, so move G to weeks 22–27; go-live remains week 38.','Other fixes: separate Dev 1 across E and F; move D to week 11 using its one week of slack; finish sprint tests before H.','If the senior developer is needed on C and E in the same week, neither has slack: go-live may move one week or extra help is needed.','The resource sheet includes PM 50%, analyst 100%, senior developer 100%, developers 1–4 at 100% each, tester 100%, IT coordinator 30%, and server/receipt printer as material or cost.','SIS one-time cost totals NPR 28 lakh: planning study 50,000; development contract 20,00,000; data conversion 1,50,000; training 1,50,000; server 3,50,000; site preparation 1,00,000.'],
 script:[
  'This table shows how to solve over-allocation without changing the finish date wherever slack allows it.',
  'Dev 1 is assigned to E and F at the same time. Assign Dev 1 to E and Dev 3 to F; the schedule does not move.',
  'The analyst is needed for B sign-off and D in week 10. Move D to week 11, using its one week of slack.',
  'Dev 4 is on F and G from week 15. Move G to weeks 22 to 27; G has 15 weeks of slack, so go-live stays at 38.',
  'The tester is double-booked on H and sprint tests. Finish sprint tests before H begins.',
  'The senior developer is on C and E in week 15, but neither task has slack. The choices are extra help or accepting a one-week delay. Levelling with slack is free; levelling critical work is not.',
  'The IT coordinator is planned at 30 percent, but UAT needs 80 percent of her time. Free her from timetable duty for those weeks: no delay, but the lesson is to plan her time earlier.']},

{type:'exam',title:'Exam line · Resources',chap:'S10 · Exam-ready answer',cc:'c4',min:0.5,
 q:'Explain resources, over-allocation and levelling.',
 a:'**Resources** are the people, equipment and materials needed to carry out tasks. PM software keeps a resource sheet (name, type, availability, rate), assigns resources to tasks and computes costs. It flags **over-allocation** when a resource is assigned more work than its availability; **resource levelling** resolves this by delaying non-critical tasks within their slack or reassigning work.',
 say:['Include the resource definition, resource sheet, cost calculation, over-allocation and levelling in the answer.'],
 script:[
  'Exam question: explain resources, over-allocation and levelling. Ask students to name the information stored in a resource sheet.',
  'The model answer defines resources as people, equipment and materials. The software records name, type, availability and rate, assigns resources to tasks and computes cost. It flags over-allocation when assigned work exceeds availability. Levelling delays non-critical work within slack or reassigns it.']},

{type:'reveal',title:'Baseline, actual, forecast, variance',chap:'S10 · Tracking',cc:'c5',min:1.5,
 q:'Which value is frozen after approval?',
 items:[{e:'📌',t:'Baseline',s:'Approved plan snapshot'},{e:'🧾',t:'Actual',s:'What really happened'},{e:'🔮',t:'Forecast',s:'Expected finish if trends hold'},{e:'↔️',t:'Variance',s:'Forecast / actual − baseline'}],
 punch:'Baseline = promise. Actual = reality.',
 say:['DEFINITION (word for word): A baseline is a saved snapshot of the approved plan — dates, durations and costs. During executing, actual progress is entered and the software compares it with the baseline, showing variance and a forecast finish date.','Baseline is the promise; actual is what happened; forecast is what will happen if trends continue. Positive finish variance means late.','Enter actual start/finish and percentage complete weekly; software re-forecasts successors. Tracking Gantt shows baseline bars (grey) under actual bars.','Only change the baseline by an approved decision. If it is re-saved casually, variance is always zero and the plan can never appear late.'],
 script:[
  'Ask: which value should stay fixed so that we can measure performance honestly? The answer is the approved baseline.',
  'A baseline is a saved snapshot of the approved plan: dates, durations and costs. It is the promise. For the SIS, the principal signs the plan at week 3 and the PM saves it with go-live at week 38.',
  'Actual is what really happened. Each week the PM enters actual start and finish dates and percentage complete for every task.',
  'Forecast is the expected finish if current trends continue. From the actuals, the software recalculates the dates of every successor task.',
  'Variance is the difference between forecast or actual and the baseline. A positive finish variance means late. The tracking Gantt shows grey baseline bars under the actual or forecast bars, so slips are visible at a glance.',
  'Baseline is the promise, actual is the reality. Do not update the baseline every time the plan changes; only an approved decision can re-baseline. Otherwise variance becomes zero and the plan can never be shown as late.']},

{type:'table',title:'Week 20: plan versus reality',chap:'S10 · Tracking example',cc:'c5',min:2,
 head:['Activity','Baseline','Week 20 / forecast'],
 rows:[
 ['C · Design','10–15','Finished at 16 (+1)'],
 ['E · Fees','15–30','20% done; finish 32'],
 ['F · Exam','15–27','33% done; finish 28'],
 ['G · Migration','15–21','50% done; finish 23'],
 ['H · Integration','30–36','32–38'],
 ['I · Training','30–33','32–35'],
 ['J · Go-live','36–38','38–40 (+2)']],
 say:['At week 3 the principal signs the plan and the PM saves the baseline: go-live week 38.','At week 20, A, B and D finished on time. C took six weeks, from week 10 to 16, one week late. E, F and G started at week 16.','E is 20% of 15 weeks: 3 weeks of work done, 12 remain; finish forecast 20 + 12 = 32. F is 33% of 12: 4 done, 8 remain; finish 28. G is 50% of 6: 3 done, 3 remain; finish 23.','H starts at max(32,28)=32 and finishes 38. I runs 32–35. J starts at max(23,38,35)=38 and finishes 40.','Forecast go-live is week 40, two weeks later than baseline 38: one week from C overrun and one week from E slow progress. G lateness is absorbed by slack.','Recovery: crash E by moving a developer from F, and/or fast-track H by testing finished parts of E early. Report to the principal now. Do not re-save baseline unless the principal approves a new date.'],
 script:[
  'The baseline was approved in week three: go-live at week 38. Now look at the status at the end of week 20.',
  'C, database and system design, was planned for weeks 10 to 15 but finished at week 16. That is one week late.',
  'E started at week 16 and is 20 percent complete. Twenty percent of 15 weeks is 3 weeks of work, leaving 12. From week 20, its forecast finish is week 32.',
  'F is 33 percent complete. That is four of its 12 weeks done, leaving eight; its forecast finish is week 28, one week after its baseline 27.',
  'G is 50 percent complete: three of its six weeks done, three remain, so its forecast finish is week 23 instead of 21.',
  'H needs E and F. It starts at the later date, week 32, and finishes at 38 instead of 36.',
  'I, user training, starts after E, so it moves from weeks 30 to 33 to weeks 32 to 35.',
  'J needs G, H and I. The latest of those finishes is week 38, so J runs 38 to 40. Forecast go-live is week 40, two weeks later than the baseline. That variance comes from C’s one-week overrun and E’s slow progress. G’s lateness is absorbed by its slack. The PM should move a developer from F to E, consider testing finished parts of E early, and tell the principal now. Do not re-save the baseline without approval.']},

{type:'myth',title:'Tracking misconception',chap:'S10 · Tracking',cc:'c5',min:0.5,
 myth:'Update the baseline whenever the plan changes.',
 fact:'Only re-baseline after an approved decision; update actuals weekly.',
 say:['If the baseline is changed casually, variance is always zero and the project can never appear late.','Actuals and forecasts change every week; baseline changes only with sponsor approval.','A plan nobody updates for a month always looks on time. Tracking is only as honest as its weekly update rule and task owner.'],
 script:[
  'Ask whether the baseline should be re-saved every time a task changes.',
  'No. If the baseline changes casually, variance is always zero and the plan can never be late. Actuals and forecasts change every week; the baseline changes only after an approved decision.']},

{type:'exam',title:'Exam line · Baseline & tracking',chap:'S10 · Exam-ready answer',cc:'c5',min:0.5,
 q:'Define a baseline and explain progress tracking.',
 a:'A **baseline** is a saved copy of the approved project plan (dates, durations and costs) against which performance is measured. During execution, actual start and finish dates and **percent complete** are recorded; the software recalculates forecast dates and shows **variances** from the baseline, often in a tracking Gantt chart. Tracking lets the project manager detect slippage early and take corrective action.',
 say:['Include what is frozen, which actuals are recorded, how forecasts and variances are calculated, and why tracking matters.'],
 script:[
  'Exam question: define a baseline and explain progress tracking. Give students a moment to identify what must be saved.',
  'The model answer defines the baseline as a saved copy of the approved plan: dates, durations and costs. During execution, actual dates and percent complete are recorded. The software recalculates forecast dates and shows variance in a tracking Gantt so the PM can detect slippage early and take corrective action.']},

{type:'poll',title:'Quick check 1 · PERT',chap:'Check for understanding',cc:'c5',min:1,
 q:'o = 4, m = 7, p = 16 weeks. What is te?',
 opts:['7 weeks','8 weeks','9 weeks','27 weeks'],ans:1,
 why:'(4 + 4×7 + 16) / 6 = 48 / 6 = 8.',
 say:['Ask students to calculate before revealing.','Correct answer: 8 weeks. Substitute into te = (o + 4m + p) / 6: (4 + 28 + 16) / 6 = 48 / 6 = 8.'],
 script:[
  'Ask the class to calculate the expected time: optimistic 4, most likely 7, pessimistic 16. Give them a few seconds before revealing.',
  'The correct answer is 8 weeks. Four plus four times seven plus sixteen equals 48; divide by six.']},

{type:'poll',title:'Quick check 2 · Backward pass',chap:'Check for understanding',cc:'c5',min:1,
 q:'LF is the ___ LS of an activity’s successors.',
 opts:['Largest','Smallest','Average','Sum'],ans:1,
 why:'The activity must finish in time for its most urgent successor.',
 say:['Ask students to choose before revealing.','Correct answer: smallest. The backward pass uses MIN because the activity must meet the most urgent successor.'],
 script:[
  'Ask: in the backward pass, is LF based on the largest or smallest successor LS? Vote now.',
  'The correct answer is smallest. The activity must finish in time for its most urgent successor.']},

{type:'poll',title:'Quick check 3 · Software workflow',chap:'Check for understanding',cc:'c5',min:1,
 q:'When does the critical path appear in PM software?',
 opts:['After adding resources','After entering durations and task links','After entering costs','After saving baseline'],ans:1,
 why:'CPM needs durations and dependencies; resources and baseline are later workflow steps.',
 say:['Ask students to choose before revealing.','Correct answer: after durations and task links are entered. CPM needs activity durations and dependencies; resources, costs and baseline are later steps.'],
 script:[
  'Ask: when does the critical path appear in project software? Choose from the four options.',
  'It appears as soon as durations and task links are entered. CPM needs durations and dependencies; resources, costs and the baseline are not prerequisites for calculating the path.']},

{type:'big',emoji:'💬',min:1,reveal:true,lines:['Why use Gantt + Jira?',{t:'Two-week sprints live inside a 38-week plan.',small:true}],
 say:['Discussion: Fewa Tech uses ProjectLibre and Jira. Why might a Scrum team still need a Gantt chart?','Jira plans the next two weeks for the team. The principal’s contract needs the whole 38 weeks: milestones, payment instalments, training, go-live dates and activities that cannot slip. Sprints live inside activities E and F of the Gantt.'],
 script:[
  'Ask the class: Fewa Tech uses ProjectLibre and Jira. Why might a Scrum team still need a Gantt chart? Give pairs 30 seconds to discuss.',
  'Jira plans the next two weeks for the team. The principal’s contract needs the whole 38 weeks: milestones, payment instalments, training and go-live dates, and which activities cannot slip. The sprints live inside activities E and F of the Gantt.']},

{type:'big',emoji:'🇳🇵',min:2,reveal:true,lines:['A plan is a professional deliverable.',{t:'Gantt + tracking report = evidence of control.',small:true}],
 say:['Nepali software houses, banks and INGOs ask for MS Project or ProjectLibre plans in proposals and progress reports.','Lab 1 creates a portfolio piece: a resource-loaded, baselined plan. A printed Gantt and tracking report show an interviewer that the student can schedule and control a project.'],
 script:[
  'This is not just a classroom exercise. Nepali software houses, banks and INGOs ask for MS Project or ProjectLibre plans in proposals and progress reports.',
  'Lab 1 gives you a portfolio piece: a real, resource-loaded, baselined plan. Taking a printed Gantt and tracking report to an interview demonstrates that you can schedule and control a project.']},

{type:'timer',secs:120,label:'Pair task · choose a Model College project',min:2,
 task:[{e:'🏫',t:'Choose: sports week, library automation or biometric attendance.'},{e:'🧱',t:'Name the first three WBS work packages.'},{e:'🔗',t:'Suggest one dependency and one possible risk.'}],
 say:['Students choose a small Model College project: annual sports week, library automation or biometric attendance module.','They will create a WBS with 8–12 work packages, PERT estimates (o/m/p) and predecessors.','In ProjectLibre they enter durations and links, assign 3–5 resources, level over-allocation and save a baseline.','Submission: WBS, PERT table, Gantt and network screenshots, critical path and duration, and one what-if answer. A good submission has matching hand/software critical paths, an owner for every work package, and uses delay = slip − slack.'],
 script:[
  'Work in pairs for two minutes. Choose one small Model College project: annual sports week, library automation or biometric attendance module. Name the first three work packages, then identify one dependency and one possible risk.']},

{type:'big',emoji:'🧭',min:0.5,reveal:true,lines:['The software calculates.',{t:'The PM owns the logic, people and decisions.',small:true}],
 say:['PM software computes dates, slack and critical path from the tasks, durations and links entered by the PM.','The workflow is calendar → tasks/WBS → durations → links → resources → baseline → track → report.','Resources reveal over-allocation; level with slack first. Baseline versus actual shows variance early enough to act.','Next: Unit 4 — Planning: identifying and selecting projects, feasibility (is NPR 28 lakh worth it?) and the baseline project plan. The official syllabus has no Unit 3, so Unit 4 follows Unit 2 directly.'],
 script:[
  'The software calculates: dates, slack and the critical path, from the tasks, durations and links we enter. Remember the workflow: calendar, tasks and WBS, durations, links, resources, baseline, tracking and reporting.',
  'But the project manager owns the logic, the people and the decisions. The tool cannot rescue wrong links; resource assignments reveal over-allocation, and you level with slack first; baseline versus actual reveals variance early enough to act. Next is Unit 4, Planning: selecting projects, feasibility, including whether NPR 28 lakh is worth it, and the baseline project plan. The syllabus has no Unit 3, so Unit 4 follows directly.']}
]};
