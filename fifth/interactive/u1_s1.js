/* IT 242 · Unit 1 · S1 — Information Systems, Software & the Systems Analyst (50 min)
   Source of truth: ../Unit1_material.md (S1). Every `say` list = the must-cover points for that slide. */
const C=window.COL||{navy:'#0C2B4A',blue:'#185FA5',teal:'#0F6E56',amber:'#854F0B',coral:'#993C1D',green:'#1E8E3E',purple:'#5B3FA0'};
window.DECK={meta:{id:'it242-u1-s1',title:'IT 242 · U1 S1 — Why systems fail & who builds them right',
  short:'IT 242 · Unit 1 · S1',sub:'Information systems, software & the systems analyst · 50 min'},
slides:[

/* ================= HOOK (5 min) ================= */
{type:'title',kicker:'IT 242 · Unit 1 · Session 1',title:'Why do systems<br>fail?',
 sub:'…and who makes sure they get built right',emoji:'💥',min:0.5,
 say:['Welcome; this unit is the map of the whole course.','Today: what a system is, why software must be built systematically, and who the systems analyst is.']},

{type:'scene',title:'Story 1 · Result day',say:['Tell it as a story — click through slowly.','Ask: has this happened to you?'],chap:'Hook',cc:'c4',min:1,auto:3000,
 actors:{
  a:{x:180,y:520,color:C.blue,mood:'happy',pose:'hold',hold:'📱',label:'Sita',acc:'bun'},
  b:{x:390,y:520,color:C.teal,mood:'happy',pose:'hold',hold:'📱',label:'Ram',acc:'cap'},
  c:{x:600,y:520,color:C.purple,mood:'happy',pose:'hold',hold:'📱',label:'Hari'},
  srv:{kind:'emoji',e:'🖥️',x:1230,y:470,size:170,label:'Results website'},
  boom:{kind:'emoji',e:'💥',x:1230,y:300,size:150,hidden:true},
  err:{kind:'text',e:'503 Service Unavailable',x:1230,y:120,size:44,color:C.red||'#C62828',hidden:true}},
 beats:[
  {cap:'Result day. 10:00 AM. Results are out!',do:[['say','a','Results are out!!'],['mood','a','big']]},
  {cap:'Thousands of students press refresh at the same moment…',do:[['say','b','Refresh!'],['say','c','Refresh!!'],['fx','srv','shake']]},
  {cap:'The site freezes.',do:[['show','boom'],['show','err'],['fx','boom','pulse'],['mood','a','shocked'],['mood','b','shocked'],['mood','c','shocked']]},
  {cap:'Hours later — still nothing.',do:[['show','err'],['mood','a','angry'],['pose','c','facepalm'],['mood','c','sad'],['mood','b','angry'],['think','b','Who built this?!']]}]},

{type:'scene',title:'Story 2 · The cooperative',say:['A cooperative\'s new software loses a month of deposit entries.'],chap:'Hook',cc:'c4',min:0.7,auto:3000,
 actors:{
  clerk:{x:420,y:520,color:C.teal,mood:'happy',pose:'type',label:'Clerk'},
  pc:{kind:'emoji',e:'💻',x:520,y:430,size:90},
  mgr:{x:1050,y:520,color:C.navy,mood:'happy',pose:'wave',acc:'tie',label:'Manager'},
  gone:{kind:'text',e:'📉 1 month of deposits: MISSING',x:760,y:120,size:46,color:'#C62828',hidden:true}},
 beats:[
  {cap:'A savings cooperative gets new software.',do:[['say','mgr','New software! 🎉']]},
  {cap:'One month later…',do:[['pose','mgr','stand'],['say','clerk','Where are the deposit entries?']]},
  {cap:'A whole month of deposit entries — gone.',do:[['show','gone'],['fx','gone','shake'],['mood','clerk','shocked'],['sweat','clerk',true],['mood','mgr','angry'],['pose','mgr','facepalm']]}]},

{type:'scene',title:'Story 3 · The app nobody uses',say:['A college pays for an app nobody in the office uses.'],chap:'Hook',cc:'c4',min:0.8,auto:3000,
 actors:{
  pr:{x:250,y:520,color:C.coral,mood:'happy',pose:'point',acc:'tie',label:'Principal'},
  app:{kind:'emoji',e:'📦',x:620,y:500,size:130,label:'Shiny new app'},
  web:{kind:'emoji',e:'🕸️',x:620,y:340,size:90,hidden:true},
  acc:{x:1150,y:520,color:C.amber,mood:'happy',pose:'type',label:'Accountant'},
  xl:{kind:'emoji',e:'📊',x:1255,y:430,size:80,label:'Excel'}},
 beats:[
  {cap:'A college pays for a brand-new app.',do:[['say','pr','We bought an app!'],['fx','app','bounce']]},
  {cap:'The office keeps doing what it always did.',do:[['say','acc','I\'ll stay with Excel.']]},
  {cap:'Months later the app collects dust.',do:[['show','web'],['mood','pr','confused'],['pose','pr','shrug'],['think','pr','But… we paid for it!']]}]},

{type:'big',emoji:'🤔',min:0.5,reveal:true,lines:['None of these teams <b>planned</b> to fail.',
  {t:'They just didn\'t build the system <b>systematically</b>.',small:true}],
 say:['None of these teams planned to fail — they didn\'t build systematically.']},

{type:'tally',title:'Which one has happened to YOU?',chap:'Hook',cc:'c4',min:1.5,
 opts:[{e:'📉',t:'Results site down'},{e:'📝',t:'Exam-form portal stuck'},{e:'🏦',t:'Bank / wallet app error'},{e:'🎫',t:'Ticket booking failed'},{e:'❓',t:'Something else'}],
 say:['Ask for hands per row; tap once per hand.','Ask 1–2 students "what happened?" — keep this list on the board; we return to it in the activity.','Then ask: what IS a system, and who makes sure it gets built right?']},

{type:'reveal',title:'Today\'s 4 questions',chap:'Agenda',cc:'c5',cols:4,min:0.5,
 items:[{e:'🧩',t:'What is an information system?'},{e:'⚠️',t:'Why build software systematically?'},
        {e:'📐',t:'What are analysis & design?'},{e:'🌉',t:'Who is the systems analyst?'}],
 say:['Agenda: information system → why software is hard → systems analysis & design → the systems analyst.']},

/* ================= CONCEPT 1 — Information system (8 min) ================= */
{type:'reveal',title:'Mystery: the unused SIS app',chap:'1 · Information system',cc:'c1',min:1.5,
 q:'Model College bought a <b>working</b> SIS app. 3 months later fees are still in Excel. <b>Why?</b>',cols:3,
 items:[{e:'👤',t:'Accountant never trained',s:'PEOPLE',c:C.coral},
        {e:'📋',t:'No rule says the app is the official record',s:'PROCEDURES',c:C.coral},
        {e:'🗄️',t:'Old student data never imported',s:'DATA',c:C.coral}],
 punch:'The software works. <b>The system doesn\'t exist yet.</b>',
 say:['Let students guess before each reveal.','People, procedures and data were missing — the software itself was fine.','Model College is our fictional running case for the whole course.']},

{type:'orbit',title:'An information system has 6 parts',chap:'1 · Information system',cc:'c1',min:2,
 center:'Information<br>System',r:205,
 items:[{e:'👥',t:'People',g:'h'},{e:'📋',t:'Procedures',g:'h'},{e:'🗄️',t:'Data',g:'h'},
        {e:'💾',t:'Software',g:'it'},{e:'🖥️',t:'Hardware',g:'it'},{e:'🌐',t:'Network',g:'it'}],
 groups:{it:{t:'IT = what you can buy',c:'#185FA5'},h:{t:'The human side',c:'#993C1D'}},
 final:'"We bought software" ≠ "we have a system"',
 say:['DEFINITION (write on board): an IS is a set of interrelated components — people, procedures, data, software, hardware, networks — that collect, process, store and distribute information to support operations and decisions.',
      'IT = hardware, software, network only. The IS adds people, procedures and data.',
      'A perfect app fails if people or procedures are missing — "an expensive screen saver".']},

{type:'flow',title:'A system works as a cycle',chap:'1 · Information system',cc:'c1',min:1.5,
 steps:[{e:'💵',t:'Input',s:'Student pays the fee'},{e:'⚙️',t:'Process',s:'Ledger is updated'},
        {e:'🧾',t:'Output',s:'Receipt + dues report'},{e:'🔔',t:'Feedback',s:'Accountant reminds who still owes'}],
 loop:'feedback goes back in as new input',
 say:['Input → processing → output → feedback, using the college fee example.','Feedback = output that is used to control/adjust the system (dues report → reminders).']},

{type:'sort',title:'IT or the human side?',chap:'1 · Information system',cc:'c1',min:1.5,ask:'IT or human side? 🤔',
 q:'I show a thing — you shout <b>"IT!"</b> or <b>"HUMAN!"</b>',
 bins:[{id:'it',t:'💻 IT (buyable)',c:'#185FA5'},{id:'h',t:'👥 Human side',c:'#993C1D'}],
 items:[{t:'MySQL database',bin:'it',w:'software'},{t:'The accountant',bin:'h',w:'people'},
        {t:'"Clear fees before the exam form"',bin:'h',w:'procedure'},{t:'Receipt printer',bin:'it',w:'hardware'},
        {t:'Student marks',bin:'h',w:'data'},{t:'Campus Wi-Fi',bin:'it',w:'network'}],
 say:['Students shout first, then reveal.','Point out: only 3 of the 6 components are IT.']},

{type:'myth',title:'Myth buster',chap:'1 · Information system',cc:'c1',min:0.8,
 myth:'An information system is just the software / the computer.',
 fact:'That\'s <b>IT</b>. A system also needs <b>people</b>, <b>procedures</b> and <b>data</b>.',
 say:['Most failed projects had working software and a missing human or procedural part.']},

{type:'exam',title:'Exam line',chap:'1 · Information system',cc:'c1',min:0.7,
 q:'Define an information system. How is it different from IT?',
 a:'An information system is a set of interrelated components — **people, procedures, data, software, hardware and networks** — that collect, process, store and distribute information to support operations and decision-making. **IT** (hardware, software, networks) is only the technical part; the IS adds people, procedures and data, so **buying software alone does not create a working system.**',
 say:['Tell students to copy this — it is the model answer.']},

/* ================= CONCEPT 2 — Why systematic (8 min) ================= */
{type:'reveal',title:'Why is software so easy to get wrong?',chap:'2 · Why systematic',cc:'c2',cols:3,min:1.5,
 items:[{e:'👻',t:'Invisible',s:'you can\'t walk around half-built code',c:C.teal},{e:'🔄',t:'Easy to change',s:'so people keep changing it',c:C.teal},{e:'🧩',t:'Complex',s:'many parts, many rules',c:C.teal}],
 punch:'So it\'s <b>easy to start coding</b> before anyone agrees what to build.',
 say:['Software is invisible, easy to change and complex.','A half-built house shows its gaps; a half-built program hides them until late.']},

{type:'scene',title:'The fee app nobody planned',say:['Freelancer guessed the fee rules because nobody wrote them down.','Lesson: a one-week requirements study costs far less than a failed app.'],chap:'2 · Why systematic',cc:'c2',min:1.5,auto:3200,
 actors:{
  pr:{x:200,y:520,color:C.coral,mood:'happy',pose:'point',acc:'tie',label:'Principal'},
  fl:{x:620,y:520,color:C.purple,mood:'happy',pose:'type',label:'Freelancer'},
  pc:{kind:'emoji',e:'💻',x:720,y:430,size:90},
  acc:{x:1180,y:520,color:C.amber,mood:'happy',pose:'stand',label:'Accountant',hidden:true},
  bugs:{kind:'text',e:'❌ wrong dues on half the invoices',x:1000,y:120,size:42,color:'#C62828',hidden:true},
  xl:{kind:'emoji',e:'📊',x:1300,y:440,size:90,label:'back to Excel',hidden:true}},
 beats:[
  {cap:'"Just make us a fee app."',do:[['say','pr','Make us a fee app!']]},
  {cap:'Nobody wrote down how scholarships, back-paper fees or late fines work.',do:[['think','fl','Scholarships? Fines? I\'ll… guess.'],['mood','fl','confused']]},
  {cap:'One month later…',do:[['show','acc'],['show','bugs'],['fx','bugs','shake'],['mood','acc','angry'],['say','acc','Half the invoices are wrong!']]},
  {cap:'The accountant goes back to Excel.',do:[['move','acc',1180],['show','xl'],['show','bugs'],['pose','acc','type'],['mood','pr','sad'],['pose','pr','facepalm']]},
  {cap:'A one-week requirements study would have cost far less.',do:[['mood','fl','worried'],['show','xl'],['show','bugs']]}]},

{type:'cards',title:'Guess the cause',chap:'2 · Why systematic',cc:'c2',cols:4,min:2.5,
 punch:'Each unit of this course <b>removes one cause</b> of failure.',
 cards:[{e:'📉',f:'Results site freezes on result day',b:'No capacity planning',s:'→ Unit 6 design'},
  {e:'⏳',f:'"3-month" software takes 11 months',b:'Poor estimation',s:'→ Units 2 & 4'},
  {e:'🙅',f:'Clerks reject the screen layout',b:'Users not involved',s:'→ prototyping, participation'},
  {e:'💸',f:'eSewa payment charged twice',b:'No testing',s:'→ Unit 7'},
  {e:'🚪',f:'Only one developer understood it — then left',b:'No documentation',s:'→ Unit 7'},
  {e:'➕',f:'Principal adds features every week',b:'No change control',s:'→ baseline & scope (Unit 2)'},
  {e:'🔍',f:'No re-totaling request feature',b:'Unclear requirements',s:'→ Unit 5 analysis'},
  {e:'🏥',f:'Hospital staff can\'t operate the new system',b:'Feasibility ignored',s:'→ Unit 4'}],
 say:['Students guess each cause before the flip; link back to the failures they named in the tally.','Most failures are NOT coding errors: unclear requirements, poor planning, little user involvement, no testing.','The "software crisis" (1960s onward): projects late, over budget, unreliable — SAD exists because of it.']},

{type:'flow',title:'The systematic process',chap:'2 · Why systematic',cc:'c2',min:1.2,
 steps:[{e:'👂',t:'Understand'},{e:'🗓️',t:'Plan'},{e:'📐',t:'Design'},{e:'⌨️',t:'Build',s:'= coding'},{e:'🧪',t:'Test'},{e:'🔧',t:'Maintain'}],
 hi:3,note:'Coding is just <b>one box</b>. Most projects fail <b>before</b> it or <b>after</b> it.',
 say:['Systematic development = a defined process (understand → plan → design → build → test → maintain) so the right system is built on time, within budget, and stays maintainable.','Software keeps changing after release — build it to be maintained.','A defined process makes work visible, checkable and shareable.']},

{type:'myth',title:'Myth buster',chap:'2 · Why systematic',cc:'c2',min:0.6,
 myth:'Development = coding. A good programmer is all you need.',
 fact:'Coding the wrong thing perfectly is <b>still failure</b>.',
 say:['Coding is one activity late in the process.']},

{type:'exam',title:'Exam line',chap:'2 · Why systematic',cc:'c2',min:0.7,
 q:'Why must software be developed systematically?',
 a:'Because software is **invisible, changeable and complex**, and most failures come from **unclear requirements, poor planning, little user involvement and inadequate testing** — not from coding. A defined process (**understand, plan, design, build, test, maintain**) makes work visible and checkable, so the right system is delivered on time, within budget, and remains maintainable.',
 say:['Model answer — copy it.']},

/* ================= CONCEPT 3 — SAD (7 min) ================= */
{type:'flow',title:'One rule travels through three levels',chap:'3 · Analysis & design',cc:'c3',min:2,
 steps:[{e:'🔍',t:'ANALYSIS = WHAT',s:'"Dues must block the exam form"',c:'#854F0B'},
        {e:'📐',t:'DESIGN = HOW',s:'exam form checks <code>fee_balance = 0</code>',c:'#854F0B'},
        {e:'⌨️',t:'PROGRAMMING',s:'the code that does the check',c:'#854F0B'}],
 note:'Same rule — three levels of detail.',
 say:['DEFINITION: SAD is the organised process of studying a business problem, deciding WHAT an IS must do (analysis) and specifying HOW it will do it (design).','Analysis = understand the current situation and the requirements (interviews, documents, models).','Design = turn requirements into specs (tables, screens, reports, logic) precise enough to build from.']},

{type:'scene',title:'"Result processing is slow!"',say:['Symptom vs real problem: analysis finds the root cause.','Design = one marks-entry screen with fixed columns + validation; part of the fix is a new procedure.'],chap:'3 · Analysis & design',cc:'c3',min:1.5,auto:3200,
 actors:{
  ex:{x:220,y:520,color:C.coral,mood:'angry',pose:'hands',label:'Exam chief'},
  an:{x:760,y:520,color:C.blue,mood:'happy',pose:'think',acc:'glasses',label:'Analyst'},
  f1:{kind:'emoji',e:'📊',x:1120,y:330,size:80,label:'BIM format',hidden:true},
  f2:{kind:'emoji',e:'📈',x:1290,y:330,size:80,label:'BBA format',hidden:true},
  f3:{kind:'emoji',e:'📉',x:1460,y:330,size:80,label:'BBS format',hidden:true},
  one:{kind:'text',e:'✅ ONE marks-entry screen + ONE format rule',x:1180,y:520,size:36,color:'#0F6E56',hidden:true}},
 beats:[
  {cap:'The complaint (a symptom).',do:[['say','ex','Result processing is SLOW!']]},
  {cap:'ANALYSIS: the analyst asks, reads, observes…',do:[['think','an','Is it really slow PCs?'],['show','f1'],['show','f2'],['show','f3']]},
  {cap:'Real problem: every department sends marks in a different Excel format.',do:[['show','f1'],['show','f2'],['show','f3'],['fx','f2','shake'],['mood','an','shocked'],['say','an','3 formats → all retyped!']]},
  {cap:'DESIGN: one screen with fixed columns + a new PROCEDURE.',do:[['show','one'],['pose','an','point'],['mood','an','big'],['mood','ex','happy']]},
  {cap:'Part of the fix is a procedure, not only code.',do:[['show','one'],['pose','ex','up'],['mood','ex','big']]}]},

{type:'sort',title:'Analysis or design?',chap:'3 · Analysis & design',cc:'c3',min:2,ask:'WHAT or HOW? 🤔',
 q:'Shout <b>"WHAT!"</b> (analysis) or <b>"HOW!"</b> (design)',
 bins:[{id:'a',t:'🔍 Analysis — WHAT',c:'#854F0B'},{id:'d',t:'📐 Design — HOW',c:'#0F6E56'}],
 items:[{t:'Interview the accountant',bin:'a'},{t:'Decide the fee table\'s columns',bin:'d'},
        {t:'Find out how late fines work',bin:'a'},{t:'Sketch the exam-form screen',bin:'d'},
        {t:'Draw today\'s process (DFD)',bin:'a'},{t:'Dropdown or text box?',bin:'d'}],
 say:['SAD is a problem-solving method, not a programming method — sometimes the answer is "change the procedure".','Its outputs are models & documents: DFDs, E-R diagrams, UML, specifications.']},

{type:'exam',title:'Exam line',chap:'3 · Analysis & design',cc:'c3',min:0.6,
 q:'What is systems analysis and design?',
 a:'The organised process of understanding a business problem and developing an information system to solve it. **Analysis** determines **what** the system must do (requirements, models of current and proposed processes and data); **design** specifies **how** it will do it (database, interfaces, logic, programs). Its outputs are **models and specifications** from which the system is built.',
 say:['Myth to kill: "analysis & design are paperwork before the real work" — they ARE the real work of deciding what to build; skipping them moves the thinking into coding, where changes cost far more (cost-of-change curve in S4).']},

/* ================= CONCEPT 4 — Analyst (7 min) ================= */
{type:'scene',title:'Three people, one word',say:['dues / clearance / fee_balance all mean the same thing.','The analyst gets one agreed rule and writes it into the spec the developer codes — the bridge in action.'],chap:'4 · The analyst',cc:'c4',min:2,auto:3200,
 actors:{
  ac:{x:180,y:520,color:C.amber,mood:'happy',pose:'hands',label:'Accountant'},
  ex:{x:470,y:520,color:C.coral,mood:'happy',pose:'hands',label:'Exam chief'},
  dv:{x:1380,y:520,color:C.teal,mood:'happy',pose:'type',label:'Developer'},
  pc:{kind:'emoji',e:'💻',x:1480,y:430,size:80},
  an:{x:1900,y:520,color:C.blue,mood:'happy',pose:'stand',acc:'glasses',label:'Systems analyst'},
  deal:{kind:'text',e:'🤝 RULE: balance = 0 by the exam-form deadline',x:800,y:120,size:40,color:'#0F6E56',hidden:true}},
 beats:[
  {cap:'Everyone talks about the same thing…',do:[['say','ac','Dues!']]},
  {cap:'…in a different language.',do:[['say','ex','Clearance!'],['say','dv','fee_balance?']]},
  {cap:'Nobody understands anybody.',do:[['mood','ac','confused'],['mood','ex','confused'],['mood','dv','confused'],['fx','dv','shake']]},
  {cap:'Enter the systems analyst.',do:[['move','an',920],['pose','an','wave'],['mood','ac','confused'],['mood','ex','confused'],['mood','dv','confused']]},
  {cap:'The analyst discovers: dues = clearance = fee_balance.',do:[['move','an',920],['pose','an','hands'],['say','an','You all mean the same thing!']]},
  {cap:'One agreed rule — written into the specification.',do:[['move','an',920],['show','deal'],['fx','deal','pulse'],['pose','an','up'],['mood','ac','big'],['mood','ex','big'],['mood','dv','big'],['pose','ac','up'],['pose','ex','up']]},
  {cap:'The analyst = a BRIDGE (translator) between business and technology.',do:[['move','an',920],['show','deal'],['pose','an','up'],['mood','ac','big'],['mood','ex','big'],['mood','dv','big']]}]},

{type:'cards',title:'The analyst\'s 4 skill areas',chap:'4 · The analyst',cc:'c4',cols:4,min:2,
 punch:'Only <b>one</b> of the four is technical.',
 cards:[{e:'🔍',f:'Analytical',b:'Find WHY results are late',s:'format chaos, not slow PCs'},
  {e:'🛠️',f:'Technical',b:'Know eSewa/Khalti offer merchant APIs',s:'what tech can & can\'t do'},
  {e:'📅',f:'Management',b:'Plan data migration over the Dashain break',s:'time, resources, risk, change'},
  {e:'🗣️',f:'Interpersonal',b:'Get accountant + exam chief to agree on one "dues" rule',s:'interview, listen, negotiate, write'}],
 say:['DEFINITION: a systems analyst studies an organisation\'s problems and needs and works with users, managers and programmers to design an IS that meets them.','Four skill areas (Valacich & George): analytical, technical, management, interpersonal.','Half the job is getting people to agree on what they actually need.']},

{type:'table',title:'Who\'s who in the SIS project',chap:'4 · The analyst',cc:'c4',min:1.3,
 head:['Role','Cares about','In the SIS project'],
 rows:[['Sponsor / owner','Pays; wants business value','Principal & management committee'],
       ['End users','Use it daily; want it easy','Clerks, accountant, teachers, students'],
       ['Systems analyst','Right system, well specified','<b>You — the bridge</b>'],
       ['Project manager','On time, within budget','Coordinator from the IT firm'],
       ['Developers','Build & unit-test the code','A Pokhara software company'],
       ['Testers / QA','Find defects before users do','QA checking fee calculations'],
       ['Network / DB admin','Keep it running & secure','Campus IT officer']],
 say:['Stakeholder = anyone affected by or influencing the system.','The analyst is the one role that must talk to every other row.']},

{type:'myth',title:'Myth buster',chap:'4 · The analyst',cc:'c4',min:0.5,
 myth:'A systems analyst is just a senior programmer.',
 fact:'The analyst may <b>never write production code</b>. The job: understand the business and specify the system.',
 say:['Communication and analytical skills matter as much as technical ones.']},

{type:'exam',title:'Exam line',chap:'4 · The analyst',cc:'c4',min:0.5,
 q:'Who is a systems analyst? What skills are needed?',
 a:'A systems analyst studies an organisation\'s problems and needs and, working with **users, managers and developers**, designs an information system to meet them — acting as a **bridge** that translates business requirements into technical specifications. The role needs **analytical, technical, management and interpersonal** skills.',
 say:['Model answer — copy it.']},

/* ================= ACTIVITY (5 min) ================= */
{type:'timer',title:'Pair activity · Diagnose the failure',chap:'Activity',cc:'c5',min:5,secs:120,label:'2 min in pairs · tap to start',
 task:[{e:'📱',t:'Pick a Nepali app or website that <b>failed you</b>'},
       {e:'🔍',t:'Name the most likely <b>cause</b> (from our 8 cards)'},
       {e:'🧩',t:'Name the <b>weakest component</b>: people, procedures, data, software, hardware or network'}],
 say:['2 min pairs, then take 3 answers aloud (3 min).','Typical: results site down = no capacity planning; exam form rejects valid payments = data/procedure mismatch; app nobody uses = users not involved.','Draw out: most causes sit BEFORE or AFTER coding.']},

/* ================= QUIZ (5 min) ================= */
{type:'poll',title:'Quick check 1',chap:'Quiz',cc:'c5',min:1,ans:3,
 q:'Which is NOT a component of an information system?',
 opts:['People','Procedures','Data','The company\'s logo'],
 why:'The six components are people, procedures, data, software, hardware, network.',
 say:['Hands up per option first, then reveal.']},
{type:'poll',title:'Quick check 2',chap:'Quiz',cc:'c5',min:1,ans:1,
 q:'Analysis answers ___ ; design answers ___.',opts:['HOW / WHAT','WHAT / HOW','WHO / WHEN','COST / TIME'],
 why:'Analysis = WHAT the system must do; design = HOW it will do it.',say:['Reveal after hands.']},
{type:'poll',title:'Quick check 3',chap:'Quiz',cc:'c5',min:1,ans:2,
 q:'Getting two departments to agree on one rule uses which skill?',opts:['Technical','Analytical','Interpersonal','Programming'],
 why:'Negotiating agreement between people = interpersonal (listening, negotiating, writing).',say:['Reveal after hands.']},
{type:'big',title:'Discuss',chap:'Quiz',cc:'c5',min:2,emoji:'💬',reveal:true,
 lines:['A programmer who <b>never talks to users</b> — is that systems analysis?',{t:'No. Analysis means discovering what users need — impossible without them.',small:true}],
 say:['Let 2–3 students argue before revealing.']},

/* ================= REAL LIFE + SUMMARY (5 min) ================= */
{type:'big',emoji:'💼',min:3,reveal:true,
 lines:['First job. The project goes wrong.',{t:'Don\'t ask "whose code is broken?"',small:true},
        'Ask: <b>which component did we neglect?</b>'],
 say:['Every organisation — bank, cooperative, hospital, college — runs on information systems.','Knowing the system is more than its software separates an analyst from a coder.']},

{type:'reveal',title:'Take these 3 home',chap:'Summary',cc:'c5',min:2,
 items:[{e:'🧩',t:'IS = people + procedures + data + software + hardware + network',s:'IT is only the last three'},
        {e:'⚠️',t:'Build software systematically',s:'most failures: requirements, planning, testing — not code'},
        {e:'🌉',t:'Analysis = WHAT · Design = HOW',s:'the analyst bridges business & technology with 4 skill sets'}],
 punch:'Next (S2): how systems analysis & design <b>evolved</b> — the modern approach.',
 say:['Recap the three takeaways.','Full notes for revision: the IT 242 Unit 1 PDF handout.','Check the teacher panel for any un-ticked points before students leave.']}
]};
