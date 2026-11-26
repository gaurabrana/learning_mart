/* IT 242 · Unit 1 · S3 — Developing Information Systems: the SDLC & the Heart of the Process (50 min). Source: ../Unit1_material.md (S3). */
const C=window.COL||{navy:'#0C2B4A',blue:'#185FA5',teal:'#0F6E56',amber:'#854F0B',coral:'#993C1D',green:'#1E8E3E',purple:'#5B3FA0'};
window.DECK={meta:{id:'it242-u1-s3',title:'IT 242 · U1 S3 — The SDLC: A Cycle, Not a Line',
  short:'IT 242 · Unit 1 · S3',sub:'Developing information systems: the SDLC & its heart · 50 min'},
slides:[

/* ================= HOOK (5 min) ================= */
{type:'title',kicker:'IT 242 · Unit 1 · Session 3',title:'You don’t pour concrete<br>before the drawings',sub:'Software has an order too — and that order is a cycle',emoji:'🏗️',min:0.5,
 say:['Welcome to Session 3: developing information systems through the SDLC.','Today: the SDLC definition and four phases, deliverables, recognising phases in real tasks, the analysis–design heart, and SDLC models.']},

{type:'scene',title:'Build a house — in the right order',chap:'Hook',cc:'c4',min:2,auto:2600,
 say:['Deliver the analogy: when you build a house you do not pour concrete before the drawings, or draw before knowing who will live there and what they can afford.','Software has the same natural order: decide whether to build, work out what is needed, design it, build it — then live with it for years.','That order has a name: the SDLC.','The analogy has a limit: houses are rarely redesigned once built, while software changes constantly. This sets up “cycle, not line.”'],
 actors:{
  fam:{x:230,y:520,color:C.teal,mood:'happy',pose:'hands',label:'Family'},
  student:{x:470,y:520,color:C.blue,mood:'think',pose:'think',label:'Sita'},
  architect:{x:1050,y:520,color:C.purple,mood:'happy',pose:'hold',hold:'📐',acc:'glasses',label:'Architect'},
  house:{kind:'emoji',e:'🏠',x:1390,y:470,size:150,label:'House',hidden:true},
  concrete:{kind:'emoji',e:'🧱',x:780,y:470,size:120,label:'Concrete',hidden:true},
  plans:{kind:'text',e:'📐 DRAWINGS',x:800,y:120,size:48,color:C.blue,hidden:true}},
 beats:[
  {cap:'First: who will live here — and what can they afford?',do:[['say','fam','Our needs and budget first!'],['mood','student','think']]},
  {cap:'Then decide whether the project should go ahead.',do:[['say','student','Can we afford it?'],['show','plans']]},
  {cap:'The architect draws the plan before construction.',do:[['show','plans'],['say','architect','Now we can design.'],['pose','architect','point']]},
  {cap:'Only then: construction. Later, people live there and repair it.',do:[['show','concrete'],['show','house'],['mood','fam','big']] } ]},

{type:'tally',title:'Put the house steps in order',chap:'Hook',cc:'c4',min:2,
 q:'Which step comes first — and what comes next?',
 opts:[{e:'💰',t:'Budget & permission'},{e:'👨‍👩‍👧',t:'Family’s needs'},{e:'📐',t:'Architect’s drawings'},{e:'🏗️',t:'Construction'},{e:'🛠️',t:'Living in it & repairs'}],
 say:['Ask students to put the five house steps in order on the board: budget and permission → family’s needs → architect’s drawings → construction → living in it and repairs.','Without commenting on their answers, write the four SDLC phase names beside the house steps. Let students see the mapping.','Land the agenda: SDLC definition and four phases → deliverables → recognising phases in real tasks → the analysis–design heart → SDLC as a family of models.']},

{type:'reveal',title:'Today’s route',chap:'Agenda',cc:'c5',cols:4,min:0.5,
 items:[{e:'🔄',t:'SDLC & four phases',s:'activities + deliverables'},{e:'🧭',t:'Recognise a phase',s:'whether / what / how / build'},{e:'❤️',t:'Analysis–design heart',s:'continuous iteration'},{e:'🛤️',t:'SDLC models',s:'different paths'}],
 say:['Preview the five parts of today’s session: SDLC definition and four phases; deliverables; recognising phases in real tasks; the analysis–design heart; SDLC as a family of models.']},

/* ================= CONCEPT 1 — SDLC (8 min) ================= */
{type:'big',title:'The SDLC is a cycle',chap:'1 · SDLC',cc:'c1',min:1,
 emoji:'🔄',reveal:true,
 lines:['The systems development life cycle (SDLC)',{t:'The traditional methodology used to develop, maintain, and replace information systems.',small:true}],
 say:['DEFINITION (word for word): “The systems development life cycle (SDLC) is the traditional methodology used to develop, maintain, and replace information systems.”','Valacich and George describe four phases: Planning, Analysis, Design, and Implementation & Maintenance. Each phase has its own activities and deliverables.']},

{type:'cycle',title:'Four phases — one repeating cycle',chap:'1 · SDLC',cc:'c1',min:1.2,
 items:[{e:'',t:'1 · Planning',s:'Why build it? Is it worth it?'},{t:'2 · Analysis',s:'What must it do?'},
        {t:'3 · Design',s:'How will it work?'},{t:'4 · Implementation & maintenance',s:'Build · test · run · fix'}],
 center:'A <b>cycle</b>: maintenance requests start new planning',
 script:['Every information system goes through the same four phases. Let\'s build the cycle one phase at a time.',
  'PLANNING asks: why build it, and is it worth it? For Model College — do we really need an SIS?',
  'ANALYSIS asks: what must the system do? We talk to the clerks and the accountant and write down requirements.',
  'DESIGN asks: how will it work? Tables, screens, reports — the specification.',
  'IMPLEMENTATION and MAINTENANCE: build it, test it, run it, and keep fixing it for years.',
  'Watch the dot: it does not stop. Maintenance requests — like a new TU grading rule — start new planning. That is why we call it a CYCLE. Units 4, 5, 6 and 7 are exactly these four phases.'],
 say:['Walk around the four phases: Planning → Analysis → Design → Implementation & Maintenance.','The arrow back matters: maintenance needs eventually trigger new planning, and the system goes round again.','Units 4, 5, 6, and 7 are literally these four phases: U4 planning, U5 analysis, U6 design, U7 implementation.']},

{type:'flow',title:'What happens in each phase?',chap:'1 · SDLC',cc:'c1',min:1.5,
 steps:[
  {e:'🗓️',t:'Planning',s:'Identify the need; assess worth; plan the project'},
  {e:'🔍',t:'Analysis',s:'Study the current system; determine and model requirements'},
  {e:'📐',t:'Design',s:'Specify database, forms, reports, interfaces and programs'},
  {e:'🛠️',t:'Implementation & maintenance',s:'Code, test, install, document, train; then fix and improve'}],
 hi:3,note:'Each phase produces a <b>deliverable</b> for the next.',
 say:['Planning — identify the need, decide whether it is worth doing, and plan the project.','Analysis — study the current system; determine and model the requirements.','Design — specify the database, forms, reports, interfaces, and programs.','Implementation & maintenance — code, test, install, document, and train; then fix and improve the system for the rest of its working life.','Each phase ends with a deliverable that the next phase uses as its input. That makes the process checkable.']},

{type:'cards',title:'Guess the deliverable',chap:'1 · SDLC',cc:'c1',min:1.4,cols:4,
 punch:'A phase is checkable because it hands something forward.',
 cards:[
  {e:'🗓️',f:'Planning ends with…',b:'Baseline project plan',s:'scope, schedule, resources'},
  {e:'🔍',f:'Analysis ends with…',b:'Requirements + models',s:'DFD and E-R'},
  {e:'📐',f:'Design ends with…',b:'Design specifications',s:'how the system will work'},
  {e:'🛠️',f:'Implementation ends with…',b:'Working system + docs',s:'then updates over time'}],
 say:['Ask students to guess each card before flipping.','Planning deliverable: baseline project plan. Analysis deliverable: requirements and models, such as DFD and E-R. Design deliverable: design specifications. Implementation and maintenance deliverables: working system and documentation, then updates.','The next phase uses the previous phase’s deliverable as its input.']},

{type:'scene',title:'Model College builds its SIS',chap:'1 · SDLC',cc:'c1',min:1.5,auto:2800,
 actors:{
  principal:{x:220,y:520,color:C.coral,mood:'happy',pose:'point',acc:'tie',label:'Principal'},
  analyst:{x:680,y:520,color:C.blue,mood:'think',pose:'think',acc:'glasses',label:'Analyst'},
  clerk:{x:1110,y:520,color:C.teal,mood:'happy',pose:'hold',hold:'📋',label:'Clerk'},
  plan:{kind:'text',e:'📅 PLAN · NPR budget · 9 months · team',x:430,y:70,size:30,color:C.blue,hidden:true},
  req:{kind:'text',e:'📄 REQUIREMENTS + DFDs + E-R',x:1170,y:70,size:30,color:C.teal,hidden:true},
  spec:{kind:'text',e:'📐 DESIGN SPECIFICATION',x:430,y:125,size:30,color:C.purple,hidden:true},
  system:{kind:'text',e:'✅ WORKING SIS + USER MANUAL',x:1170,y:125,size:30,color:C.green,hidden:true}},
 beats:[
  {cap:'Planning: the principal asks for an SIS; check cost, benefit and feasibility.',do:[['say','principal','We need an SIS.'],['show','plan']]},
  {cap:'Scope: admission, fee and exam. Plan budget, 9 months and team.',do:[['show','plan'],['say','analyst','Check feasibility and scope.']]},
  {cap:'Analysis: interview clerks and accountant; study registers and Excel sheets.',do:[['say','clerk','Here are our registers.'],['show','req']]},
  {cap:'Model the requirements with DFDs and an E-R diagram.',do:[['show','req'],['pose','analyst','point']]},
  {cap:'Design: STUDENT, FEE and MARKS tables; payment screen, result report and menus.',do:[['show','spec'],['say','analyst','Now specify how it works.']]},
  {cap:'Implement: code, test last year’s data, install, train and go live before admissions.',do:[['show','system'],['mood','clerk','big']] } ] ,
 say:['Walk through the fictional Model College SIS in order.','Planning: principal requests an SIS; analyst checks cost, benefit and feasibility; scope is admission, fee and exam. Deliverable: baseline project plan (budget in NPR, 9 months, team).','Analysis: interview clerks and accountant; study registers and Excel sheets; draw DFDs and an E-R diagram. Deliverable: requirements document, DFDs and E-R model.','Design: design STUDENT, FEE and MARKS tables, fee-payment screen, result report and menus. Deliverable: design specification.','Implementation: code, test with last year’s data, install on server, train staff and go live before admissions. Deliverable: working SIS and user manual.']},

{type:'scene',title:'Year 3: TU changes the grading scheme',chap:'1 · SDLC',cc:'c1',min:1.2,auto:2800,
 actors:{
  exam:{x:240,y:520,color:C.coral,mood:'shocked',pose:'hold',hold:'📄',label:'Exam chief'},
  analyst:{x:760,y:520,color:C.blue,mood:'think',pose:'think',acc:'glasses',label:'Analyst'},
  sis:{kind:'emoji',e:'🖥️',x:1300,y:470,size:150,label:'College SIS'},
  change:{kind:'text',e:'🔔 NEW TU GRADING RULE',x:800,y:120,size:42,color:'#C62828',hidden:true},
  cycle:{kind:'text',e:'PLAN → ANALYSE → REDESIGN → TEST',x:800,y:230,size:38,color:C.teal,hidden:true}},
 beats:[
  {cap:'Year 1: the college builds the SIS through all four phases.',do:[['say','exam','The SIS is live!']]},
  {cap:'Year 3: TU changes its grading scheme.',do:[['show','change'],['mood','exam','shocked'],['say','exam','The grading rule changed!']]},
  {cap:'The change request starts a small new trip around the cycle.',do:[['show','cycle'],['pose','analyst','point']]},
  {cap:'Plan the change; analyse the new rule; redesign result calculation; implement and test.',do:[['show','cycle'],['mood','analyst','happy'],['fx','sis','pulse']]}],
 say:['Year 1: Model College builds the SIS through all four phases.','Year 3: TU changes its grading scheme. That change request starts a small new trip around the cycle: plan the change, analyse the new rule, redesign the result calculation, implement and test it.','Maintenance includes adding Khalti after year 1, fixing a rounding bug, and handling a new TU grading rule. Change requests lead to new versions.','The SDLC never really ends while the system is in use.']},

{type:'myth',title:'Myth buster · Maintenance',chap:'1 · SDLC',cc:'c1',min:0.7,
 myth:'Maintenance is a small final step after the “real” project.',
 fact:'Maintenance lasts for the system’s <b>whole working life</b> and consumes <b>most lifetime cost</b>.',
 say:['Correction: maintenance usually lasts for the system’s whole working life and consumes most of its lifetime cost.','Systems must be designed and documented with maintenance in mind from day one.','Maintenance is not a tiny final task; it includes fixing and improving the system throughout its working life.']},

{type:'exam',title:'Exam line · SDLC',chap:'1 · SDLC',cc:'c1',min:0.7,
 q:'Define the SDLC and explain its four phases.',
 a:'The SDLC is the traditional methodology for developing, maintaining, and replacing information systems. In Valacich & George’s model it has four phases: **Planning** (identify the need, assess feasibility, plan the project), **Analysis** (determine and model requirements), **Design** (specify database, interfaces, and programs), and **Implementation & Maintenance** (code, test, install, train, then support and improve). Each phase produces a **deliverable** for the next, and maintenance needs restart the cycle.',
 say:['Model answer — the exam-ready answer is on the card.','Emphasise the cycle and deliverable hand-off, not just memorising four labels.']},

/* ================= CONCEPT 2 — PHASE RECOGNITION (6 min) ================= */
{type:'big',title:'Exam questions describe tasks, not labels',chap:'2 · Recognise phases',cc:'c2',min:0.8,reveal:true,
 emoji:'🧭',lines:['Find the phase by asking its key question:',{t:'WHETHER → WHAT → HOW → BUILD / RUN',small:true}],
 say:['Exam questions and real projects describe tasks, not phase names. The skill is to read a task and place it in the right phase by asking its key question.','Planning decides WHETHER to build; analysis discovers WHAT it must do; design specifies HOW it will work; implementation and maintenance BUILD and RUN it.']},

{type:'flow',title:'Four questions identify the phase',chap:'2 · Recognise phases',cc:'c2',min:1.2,
 steps:[
  {e:'🤔',t:'WHETHER?',s:'Feasibility, cost–benefit, scope, schedule'},
  {e:'🔍',t:'WHAT?',s:'Interviews, questionnaires, DFDs, E-R, requirements'},
  {e:'📐',t:'HOW?',s:'Table structures, screen layouts, report formats, program specs'},
  {e:'🛠️',t:'BUILD / RUN?',s:'Coding, testing, installing, training, bug fixes, upgrades'}],
 hi:1,note:'Use the <b>question</b> to justify the phase.',
 say:['Feasibility, cost–benefit, scope and schedule are planning clues.','Interviews, questionnaires, DFDs, E-R models and requirements are analysis clues.','Table structures, screen layouts, report formats and program specifications are design clues.','Coding, testing, installing, training, bug fixes and upgrades are implementation and maintenance clues.']},

{type:'sort',title:'Classify the task — then explain why',chap:'2 · Recognise phases',cc:'c2',min:1.5,ask:'WHETHER, WHAT, HOW or BUILD? 🤔',
 q:'Call the phase. Use the clue — not a guess.',
 bins:[
  {id:'p',t:'🗓️ Planning',c:'#854F0B'},
  {id:'a',t:'🔍 Analysis',c:'#185FA5'},
  {id:'d',t:'📐 Design',c:'#0F6E56'},
  {id:'i',t:'🛠️ Implementation',c:'#5B3FA0'}],
 items:[
  {t:'Estimate cost versus SIS savings',bin:'p',w:'WHETHER — cost–benefit'},
  {t:'Interview accountant about dues',bin:'a',w:'WHAT — discover requirements'},
  {t:'Draw fee-collection DFD',bin:'a',w:'WHAT — model requirements'},
  {t:'Choose FEE table columns',bin:'d',w:'HOW — database structure'},
  {t:'Sketch online result-sheet layout',bin:'d',w:'HOW — report design'},
  {t:'Write PHP eSewa callback code',bin:'i',w:'BUILD — coding'},
  {t:'Test SIS with last year’s marks',bin:'i',w:'BUILD — testing'},
  {t:'Train exam-section staff',bin:'i',w:'BUILD — installation and training'}],
 say:['Ask students to call the phase and explain the clue before each item moves.','Estimating whether the SIS saves more than it costs = Planning: deciding WHETHER (cost–benefit).','Interviewing the accountant about dues = Analysis: discovering WHAT is needed.','Drawing a DFD of fee collection = Analysis: modelling requirements.','Deciding FEE table columns roll_no, amount and paid_on = Design: specifying HOW (database).','Sketching the online result-sheet layout = Design: specifying HOW (report/form).','Writing PHP code for the eSewa callback = Implementation: building.','Running the SIS on last year’s marks to catch errors = Implementation: testing.','Training exam-section staff before results = Implementation: installation and training.']},

{type:'scene',title:'Questionnaire or font choice?',chap:'2 · Recognise phases',cc:'c2',min:1.2,auto:2800,
 actors:{
  analyst:{x:350,y:520,color:C.blue,mood:'happy',pose:'hold',hold:'📝',acc:'glasses',label:'Analyst'},
  students:{x:820,y:520,color:C.teal,mood:'happy',pose:'hands',label:'Students'},
  board:{kind:'emoji',e:'📋',x:1280,y:470,size:140,label:'Result notice'},
  q:{kind:'text',e:'📝 QUESTIONNAIRE · 200 STUDENTS',x:800,y:120,size:40,color:C.blue,hidden:true},
  font:{kind:'text',e:'🔤 FONT + LAYOUT',x:800,y:220,size:42,color:C.purple,hidden:true}},
 beats:[
  {cap:'An exam task: questionnaire for 200 students about the result notice board.',do:[['say','analyst','What do students need?'],['show','q']]},
  {cap:'A questionnaire discovers WHAT users need: Analysis.',do:[['show','q'],['say','students','Tell us what we need!']]},
  {cap:'Different task: choose the font and layout of the result notice.',do:[['show','font'],['pose','analyst','point']]},
  {cap:'Font and layout specify HOW it will look: Design.',do:[['show','font'],['mood','analyst','big']]}],
 say:['Worked example: “The analyst prepared a questionnaire for 200 students about the result notice board.” No phase is named. A questionnaire discovers WHAT users need, so it is Analysis.','If the question instead says the analyst chose the font and layout of the result notice, that is Design: it specifies HOW it will look.']},

{type:'myth',title:'Myth buster · Diagrams',chap:'2 · Recognise phases',cc:'c2',min:0.6,
 myth:'Drawing any diagram means you are doing design.',
 fact:'DFDs and E-R diagrams used to understand requirements are <b>analysis</b> models.',
 say:['Correction: DFDs and E-R diagrams drawn to understand requirements are analysis models.','Design diagrams specify the build, such as table structures and screen layouts.','Ask what the diagram is FOR. The purpose, not the fact that it is a diagram, determines the phase.']},

{type:'exam',title:'Exam line · Classify a task',chap:'2 · Recognise phases',cc:'c2',min:0.7,
 q:'How do you identify the SDLC phase of a task?',
 a:'Apply each phase’s key question: **Planning** decides whether the project is worthwhile (feasibility, scope, schedule); **Analysis** determines what the system must do (interviews, questionnaires, DFDs, E-R models); **Design** specifies how it will work (database structures, forms, reports, program specs); **Implementation and maintenance** build, test, install, train, and later change the system.',
 say:['Model answer — classify by the question and justify with the task’s purpose.']},

/* ================= CONCEPT 3 — HEART OF THE PROCESS (7 min) ================= */
{type:'big',title:'The middle of the SDLC loops',chap:'3 · The heart',cc:'c3',min:0.8,reveal:true,
 emoji:'❤️',lines:['Analysis  ⇄  Design',{t:'The heart of systems development — not a one-way hand-off.',small:true}],
 say:['The cycle diagram makes the phases look like a neat ring, but in practice the phases are not a straight line.','Valacich and George call analysis and design the “heart” of systems development.','They iterate continuously: designing a solution exposes missing requirements, and new requirements change the design.','Planning sets the scope going in; implementation draws a finished system out — but the middle loops.']},

{type:'diagram',title:'The heart: analysis ↔ design',chap:'3 · The heart',cc:'c3',min:1.2,
 nodes:[{id:'p',x:170,y:330,w:240,h:110,t:'Planning',s:'sets the scope',c:'#0F6E56'},
        {id:'a',x:740,y:170,w:420,h:110,t:'ANALYSIS',s:'what is needed?',c:'#185FA5'},
        {id:'d',x:740,y:490,w:420,h:110,t:'DESIGN',s:'how to provide it?',c:'#854F0B'},
        {id:'i',x:1310,y:330,w:260,h:110,t:'Implementation',s:'builds it',c:'#993C1D'}],
 edges:[{f:'p',t:'a',curve:-40},{f:'a',t:'d',curve:-170,c:'#185FA5',label:'a design idea exposes a missing requirement'},
        {f:'d',t:'a',curve:-170,c:'#854F0B',label:'a new requirement changes the design',id:'back'},{f:'d',t:'i',curve:-40}],
 steps:[['p'],['p>a','a'],['a>d','d'],['back'],['d>i','i']],
 note:'Real projects <b>loop</b> here — not a straight line.',
 script:['Planning feeds the project in: it sets the scope — what is in, what is out.',
  'Then ANALYSIS — what is needed?',
  'Analysis feeds DESIGN — how do we provide it? Example: a screen mock-up shown to users reveals a requirement nobody mentioned…',
  '…and a design question — “can a student have two guardians?” — sends the team BACK to analysis. Watch the dots go round: this loop is the HEART of the process.',
  'Only when the loop settles does implementation draw the finished system out.',
  'So remember: real projects loop between analysis and design — they are never a straight line.'],
 say:['Use the diagram: Planning feeds in on the left; Implementation draws out on the right; Analysis and Design are the two chambers in the middle, with arrows in both directions.','A screen mock-up shown to users can reveal a requirement nobody mentioned.','A database design question such as “can a student have two guardians?” sends the team back to analysis.','Each loop sharpens both the requirements and the design.','Modern methods — prototyping, spiral and agile — are ways of organising this loop deliberately.']},

{type:'scene',title:'One student, two programmes?',chap:'3 · The heart',cc:'c3',min:1.5,auto:2800,
 actors:{
  analyst:{x:300,y:520,color:C.blue,mood:'think',pose:'think',acc:'glasses',label:'Analyst'},
  chief:{x:850,y:520,color:C.coral,mood:'happy',pose:'hands',acc:'tie',label:'Exam chief'},
  db:{kind:'emoji',e:'🗄️',x:1330,y:470,size:150,label:'SIS database'},
  question:{kind:'text',e:'❓ ONE PROGRAMME PER STUDENT?',x:800,y:120,size:40,color:'#C62828',hidden:true},
  enrol:{kind:'text',e:'✅ ENROLMENT TABLE',x:800,y:230,size:48,color:C.green,hidden:true}},
 beats:[
  {cap:'While designing the SIS database, a question appears.',do:[['say','analyst','Can one student take two programmes?'],['show','question']]},
  {cap:'Nobody had thought about this requirement.',do:[['mood','analyst','confused'],['fx','db','shake']]},
  {cap:'Back in analysis, the exam chief confirms BIM students sometimes take a BBA elective.',do:[['say','chief','Yes — BIM students sometimes take a BBA elective!'],['mood','analyst','shocked']]},
  {cap:'The design changes: replace one-programme assumption with an ENROLMENT table.',do:[['show','enrol'],['pose','analyst','point'],['mood','chief','big']] } ] ,
 say:['Local worked example: while designing the SIS database, the analyst asks, “Can one student be enrolled in two programmes?” Nobody had thought about it.','Back in analysis, the exam chief confirms BIM students sometimes take a BBA elective.','The design changes from “one programme per student” to a separate ENROLMENT table.','That back-and-forth is the heart of the process: design exposes a missing requirement; analysis clarifies it; design changes.']},

{type:'cards',title:'What can design reveal?',chap:'3 · The heart',cc:'c3',min:1.3,cols:3,
 punch:'Each loop improves <b>both</b> requirements and design.',
 cards:[
  {e:'👨‍👩‍👧',f:'STUDENT table: two guardians?',b:'Separate GUARDIAN table',s:'Father abroad; mother local'},
  {e:'🎓',f:'Fee screen: scholarship entry?',b:'Discount field + approval step',s:'Scholarships reduce dues'},
  {e:'📊',f:'Result report: grade or percentage?',b:'Two report formats',s:'TU wants both on different documents'},
  {e:'💳',f:'eSewa succeeds, SIS is down?',b:'Daily reconciliation report',s:'Accountant needs a reconciliation list'},
  {e:'👪',f:'Do parents log in too?',b:'Parent role with limited access',s:'Parents see dues and attendance'},
  {e:'📝',f:'Back-paper students pay different fees?',b:'Fee rule table',s:'Do not hard-code the rule'}],
 say:['Flip each example: the design question reveals a requirement that analysis must clarify.','STUDENT table: can a student have two guardians? Yes — father abroad, mother local. Design: separate GUARDIAN table.','Fee-screen mock-up shown to accountant: where do I enter a scholarship? Scholarships reduce dues. Design: discount field plus approval step.','Result report: does TU want grade or percentage? Both, on different documents. Design: two report formats.','eSewa payment succeeds but SIS is down: accountant needs a reconciliation list. Design: daily reconciliation report.','Login: do parents log in too? Yes, to see dues and attendance. Design: parent role with limited access.','Exam form: back-paper students pay different fees. Design: fee rule table, not hard-coded.']},

{type:'myth',title:'Myth buster · One-way process',chap:'3 · The heart',cc:'c3',min:0.7,
 myth:'Finish all analysis completely, then start design. Never go back.',
 fact:'Real projects iterate continuously. Models differ in <b>how</b> they manage the loop.',
 say:['Correction: real projects iterate between analysis and design continuously.','Models differ in how they manage that loop, not in whether it happens.','A strict one-way sequence would discover missing requirements after coding, when changes cost far more.']},

{type:'exam',title:'Exam line · The heart',chap:'3 · The heart',cc:'c3',min:0.8,
 q:'Explain the heart of the systems development process.',
 a:'The heart of the systems development process is the **continuous iteration between analysis and design**: designing a solution reveals missing or unclear requirements, and refined requirements change the design. Planning sets scope at the start and implementation delivers the system at the end, but in the middle **analysis and design loop** until requirements and design agree.',
 say:['Model answer — the key phrase is continuous iteration between analysis and design.','Connect to the next sessions: waterfall tries to stop this loop; S5–S6 models embrace it.']},

/* ================= CONCEPT 4 — SDLC MODELS (5 min) ================= */
{type:'big',title:'Same activities. Different paths.',chap:'4 · SDLC models',cc:'c4',min:0.7,reveal:true,
 emoji:'🛤️',lines:['Plan · Analyse · Design · Build · Test · Maintain',{t:'What differs is the PATH through those activities.',small:true}],
 say:['All development methods work through the same activities — plan, analyse, design, build, test and maintain. What differs is the path.','These paths are called SDLC models, or process models.']},

{type:'cards',title:'Four ways to walk the SDLC',chap:'4 · SDLC models',cc:'c4',min:1.4,cols:4,
 punch:'Same activities — very different experience for users.',
 cards:[
  {e:'📉',f:'Waterfall',b:'Each phase once, in order',s:'Users see software near the end · S4'},
  {e:'🧪',f:'Prototyping',b:'Quick model → feedback → refine',s:'Users see a prototype very early · S5'},
  {e:'🌀',f:'Spiral',b:'Repeated loops with risk analysis',s:'Each loop starts by checking risk · S5'},
  {e:'🏃',f:'Agile (Scrum, XP)',b:'Short sprints; small working pieces',s:'Every 1–4 weeks · S6'}],
 say:['Waterfall: each phase once, in order, signed off; users see working software only near the end. Session 4.','Prototyping: quick model, feedback, refine, then build; users see a prototype very early. Session 5.','Spiral: repeated loops, each starting with risk analysis; users see results after each loop. Session 5.','Agile (Scrum, XP): short sprints, each a mini plan–analyse–design–build–test; users see working software every 1–4 weeks. Session 6.']},

{type:'flow',title:'Two broad model families',chap:'4 · SDLC models',cc:'c4',min:1.1,
 steps:[
  {e:'📋',t:'Plan-driven',s:'Plan everything first, then follow the plan'},
  {e:'🔁',t:'Iterative / incremental',s:'Repeat the cycle; deliver more each time'}],
 note:'Choose based on <b>stability, size, risk and user availability</b>.',
 say:['Plan-driven models plan everything first, then follow the plan.','Iterative and incremental models repeat the cycle, delivering more each time.','The choice depends on how stable the requirements are, the size, the risk and the users’ availability.','S4–S6 cover each model; S6 ends with how to choose.']},

{type:'scene',title:'One SIS — four possible journeys',chap:'4 · SDLC models',cc:'c4',min:1.1,auto:2800,
 actors:{
  principal:{x:250,y:520,color:C.coral,mood:'happy',pose:'hands',acc:'tie',label:'Principal'},
  analyst:{x:790,y:520,color:C.blue,mood:'think',pose:'think',acc:'glasses',label:'Analyst'},
  users:{x:1320,y:520,color:C.teal,mood:'happy',pose:'wave',label:'Clerks'},
  paths:{kind:'text',e:'WATERFALL · PROTOTYPE · SPIRAL · AGILE',x:800,y:120,size:40,color:C.purple,hidden:true},
  agile:{kind:'text',e:'FEE: MONTH 2  →  EXAMS: MONTH 4',x:800,y:230,size:38,color:C.green,hidden:true}},
 beats:[
  {cap:'Same fictional college SIS. Four ways to build it.',do:[['say','principal','Which approach should we use?'],['show','paths']]},
  {cap:'Waterfall: deliver the whole SIS at once after 9 months.',do:[['show','paths'],['say','analyst','One planned sequence.']]},
  {cap:'Prototyping: show screens to clerks in week 2.',do:[['show','paths'],['say','users','We can react early!']]},
  {cap:'Spiral: first loop checks whether eSewa integration is feasible.',do:[['show','paths'],['pose','analyst','point']]},
  {cap:'Agile: fee module live in month 2; exams in month 4.',do:[['show','agile'],['mood','users','big'],['pose','users','up']] } ] ,
 say:['The same college SIS could be built four ways.','Waterfall: 9 months, delivered at once.','Prototyping: show screens to clerks in week 2.','Spiral: first loop checks whether eSewa integration is feasible.','Agile: fee module live in month 2, exams in month 4.','Same activities — very different experience for the users.']},

{type:'myth',title:'Myth buster · SDLC and agile',chap:'4 · SDLC models',cc:'c4',min:0.7,
 myth:'The SDLC and agile are opposites.',
 fact:'Agile still uses SDLC activities — in <b>small slices every sprint</b>.',
 say:['Correction: Agile still plans, analyses, designs, builds and tests — it just does all of them in small slices every sprint.','SDLC is the set of activities; waterfall and agile are different models of walking through them.']},

{type:'exam',title:'Exam line · SDLC models',chap:'4 · SDLC models',cc:'c4',min:0.8,
 q:'What is an SDLC model? Distinguish the two broad families.',
 a:'An SDLC model (process model) is a particular way of organising the SDLC’s activities. **Plan-driven models** such as waterfall perform each phase once in sequence; **iterative and incremental models** — prototyping, spiral and agile — repeat the cycle, delivering and refining the system in steps. The right model depends on **requirement stability, size, risk and user involvement**.',
 say:['Model answer — the exam-ready answer is on the card.']},

/* ================= ACTIVITY (5 min) ================= */
{type:'timer',title:'Activity · Put eight tasks into phases',chap:'Activity',cc:'c5',min:5,secs:120,label:'2 min individually · then compare',
 task:[
  {e:'🗓️',t:'Sort: feasibility study + schedule estimate'},
  {e:'🔍',t:'Sort: user interviews + E-R diagram'},
  {e:'📐',t:'Sort: screen layout'},
  {e:'🛠️',t:'Sort: unit testing + staff training + post-launch bug fix'}],
 say:['Run individually for 2 minutes: students place these eight tasks into the SDLC phases.','Pairs compare for 1 minute and mark any disagreement.','Class review for 2 minutes: settle disagreements using the whether / what / how / build question.','Answer key: Planning — feasibility study, schedule estimate. Analysis — user interviews, E-R diagram (conceptual). Design — screen layout. Implementation — unit testing, staff training. Maintenance — bug fix after launch.','Point out that the activity contains five phase placements, because implementation and maintenance are separate task categories within the fourth SDLC phase.']},

/* ================= QUIZ + DISCUSSION (5 min) ================= */
{type:'poll',title:'Quick check 1',chap:'Quiz',cc:'c5',min:1,ans:1,
 q:'What is the planning phase deliverable?',
 opts:['Working code','A baseline project plan','Design specifications','A user manual'],
 why:'Planning decides whether and how to proceed; its output is the plan — scope, schedule and resources.',
 say:['Take a quick vote before revealing the answer.','Correct answer: B, a baseline project plan. Planning decides whether and how to proceed; its output is the plan — scope, schedule and resources.']},

{type:'poll',title:'Quick check 2',chap:'Quiz',cc:'c5',min:1,ans:1,
 q:'A screen design reveals a requirement nobody mentioned. This illustrates…',
 opts:['Waterfall','The analysis–design heart','Maintenance','Feasibility'],
 why:'Design exposes requirements; requirements change design. They iterate.',
 say:['Take a quick vote before revealing the answer.','Correct answer: B, the analysis–design heart. Design exposes requirements, and requirements change design — they iterate.']},

{type:'poll',title:'Quick check 3',chap:'Quiz',cc:'c5',min:1,ans:3,
 q:'Over a system’s whole life, most cost usually goes to…',
 opts:['Planning','Analysis','Design','Maintenance'],
 why:'Maintenance runs for the system’s entire working life.',
 say:['Take a quick vote before revealing the answer.','Correct answer: D, maintenance. Maintenance runs for the system’s entire working life.']},

{type:'big',title:'Discuss · Cycle or line?',chap:'Quiz',cc:'c5',min:2,
 emoji:'💬',reveal:true,
 lines:['Why is it called a life <b>CYCLE</b>, not a life LINE?',{t:'Maintenance needs trigger new planning; analysis and design also loop.',small:true}],
 say:['Give students time to discuss why it is called a life cycle and not a life line.','Listen for two ideas: maintenance needs eventually trigger new planning; and analysis and design iterate continuously as design exposes missing requirements.','Ask one or two students to explain how a TU grading change sends the SIS around the cycle again.']},

/* ================= REAL LIFE + SUMMARY (5 min) ================= */
{type:'big',title:'Your task is part of a hand-off',chap:'Real life',cc:'c5',min:3,
 emoji:'🤝',reveal:true,
 lines:['Know what must exist <b>before</b> your task.',{t:'Know what your task must hand to the next person.',small:true},
        'That is how you organise a real project.'],
 say:['The SDLC is the backbone of this course: Units 4, 5, 6 and 7 are literally its phases.','If you can place a task in its phase, you can organise any project you join.','You will know what must already exist before you start your task, and what your task must hand to the next person.','Knowing the phase helps you work with the right input and produce the deliverable the next person needs.']},

{type:'reveal',title:'Three things to take away',chap:'Summary',cc:'c5',min:2,cols:3,
 items:[
  {e:'🔄',t:'SDLC = four phases',s:'Each phase has a deliverable; maintenance restarts the cycle'},
  {e:'🧭',t:'Classify by the question',s:'Whether · What · How · Build & run'},
  {e:'❤️',t:'Analysis ↔ design is the heart',s:'They iterate; models are different paths'}],
 punch:'Next S4: <b>Waterfall</b> — its logic, flaws and where it still wins.',
 say:['Recap: SDLC = Planning → Analysis → Design → Implementation & Maintenance; each phase has a deliverable, and maintenance restarts the cycle.','Classify any task by its question: whether (planning), what (analysis), how (design), build and run (implementation).','Analysis and design are the heart: they iterate. SDLC models are different paths through the same phases.','Next session (S4): the oldest path through the SDLC — the waterfall model, its logic, its flaws and where it still wins.']}

]};
