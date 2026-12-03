/* IT 242 · Unit 1 · S4 — The Waterfall SDLC (50 min). Source: ../Unit1_material.md (S4). */
const C=window.COL||{navy:'#0C2B4A',blue:'#185FA5',teal:'#0F6E56',amber:'#854F0B',coral:'#993C1D',green:'#1E8E3E',purple:'#5B3FA0'};
window.DECK={meta:{id:'it242-u1-s4',title:'IT 242 · U1 S4 — Waterfall: Plan, Sign, Freeze',
  short:'IT 242 · Unit 1 · S4',sub:'The Waterfall SDLC · 50 min'},
slides:[

/* ================= HOOK (5 min) ================= */
{type:'title',kicker:'IT 242 · Unit 1 · Session 4',title:'Waterfall: plan, sign, freeze',sub:'Why can a careful plan still build the wrong system?',emoji:'🌊',min:0.5,
 say:['Welcome back. Today we study the waterfall SDLC: how it works, where it struggles, and when it is genuinely the right choice.','Keep one question in mind: can a project follow its plan perfectly and still deliver the wrong system?'],
 script:['Today we are looking at the waterfall SDLC. We will see why a disciplined plan can create predictable work, but can also make late learning expensive. Our running example is a university results system.']},

{type:'scene',title:'The results-system contract',chap:'Hook',cc:'c4',min:2,auto:3000,
 say:['Tell the story slowly. A university exam section requests a results system.','The team writes 80 pages of requirements, gets them signed, and codes for eight months.','On demo day the exam controller asks about re-totaling and back-paper results. Nobody asked for them.','Now every change means reopening signed documents.'],
 script:[
 'Here is a story. A university exam section asks a software team for a results system. The exam controller is happy: soon results will be computerised.',
 'First, the analyst writes the requirements: 80 pages of them. Everything the exam section said in the interviews is carefully documented.',
 'The exam section signs those 80 pages, and coding begins. From now on the requirements are frozen; the design and the code are built from that signed document.',
 'Eight months later, it is demo day. The team has followed the approved plan exactly, and the exam controller says: show us the results system.',
 'Then the problem appears. The exam controller asks: “Where is re-totaling? Where is the back-paper result?” Nobody ever asked for these, so they are not in the signed requirements.',
 'Now adding them is not just typing two new features. The team must reopen the signed documents and revisit the design and code built from them. That is the central tension we examine today: a careful plan can still deliver the wrong system.'],
 actors:{
  exam:{x:250,y:520,color:C.coral,mood:'happy',pose:'hands',label:'Exam controller',acc:'tie'},
  analyst:{x:650,y:520,color:C.blue,mood:'happy',pose:'type',label:'Analyst',acc:'glasses'},
  docs:{kind:'emoji',e:'📚',x:1050,y:470,size:130,label:'80 pages signed'},
  code:{kind:'emoji',e:'💻',x:1370,y:470,size:110,label:'8 months coding'},
  missing:{kind:'text',e:'❓ Re-totaling? Back-paper?',x:800,y:70,size:40,color:'#C62828',hidden:true}},
 beats:[
  {cap:'The exam section requests a results system.',do:[['say','exam','We need a results system.']]},
  {cap:'The team writes 80 pages of requirements.',do:[['show','docs'],['say','analyst','Requirements are documented.']]},
  {cap:'The requirements are signed. Coding begins.',do:[['fx','docs','pulse'],['show','code'],['say','analyst','Approved. We can build.']]},
  {cap:'Eight months later: the demo.',do:[['mood','exam','happy'],['say','exam','Show us the results system.']]},
  {cap:'The missing requirements appear.',do:[['show','missing'],['mood','exam','shocked'],['say','exam','Where is re-totaling?']]},
  {cap:'Every change reopens signed work.',do:[['mood','analyst','worried'],['pose','analyst','facepalm'],['fx','docs','shake'],['say','analyst','We must reopen the documents.']]}]},

{type:'big',emoji:'🤔',min:0.8,reveal:true,lines:['How did a careful plan produce the wrong system?',
 {t:'Was the analyst careless — or is there a structural problem?',small:true}],
 say:['Ask students for reactions. Take a few answers, especially if they blame the analyst for not asking.','Do not resolve the question yet. By the end of Concept 2, students should see that even a good analyst cannot discover every need up front.'],
 script:[
 'Here is the question: how did a careful plan produce the wrong system? Was the analyst careless, or is there a structural problem in the way the work was organised?',
 'Take a few answers. Students may say the analyst should simply have asked better questions. Hold that thought. We will see why even excellent analysts cannot capture everything before users see working software.']},

{type:'tally',title:'What would you blame first?',chap:'Hook',cc:'c4',min:1.2,
 opts:[{e:'🧑‍💼',t:'Analyst missed a requirement'},{e:'📄',t:'Too much paperwork'},{e:'⏳',t:'Feedback came too late'},{e:'🔒',t:'Signed requirements were frozen'}],
 say:['Take a quick show of hands for each explanation.','Do not announce the answer yet. Tell students to keep their choice in mind as we study the model.'],
 script:['Vote by raised hands: what would you blame first — the analyst, the paperwork, late feedback, or frozen requirements? Give students about 20 seconds. Do not reveal the answer yet; we will return to these choices after understanding waterfall.']},

{type:'reveal',title:'Today: four questions',chap:'Agenda',cc:'c5',cols:4,min:0.5,
 items:[{e:'🌊',t:'What is waterfall?'},{e:'⚠️',t:'Why does change become costly?'},{e:'🎯',t:'When is waterfall right?'},{e:'🧮',t:'Can we apply the tests?'}],
 say:['The route is: define waterfall, understand its problems and cost of change, identify when it fits, and solve a project-selection problem.'],
 script:[
 'Here is our route for today. We will answer four questions, one after another. Watch them appear.',
 'Question one: what is waterfall? We will define it as a plan-driven model where each phase is finished, documented and signed off before the next begins.',
 'Question two: why does change become costly? We will see how late user feedback and frozen documents make every late change ripple through design and code.',
 'Question three: when is waterfall right? It is not obsolete; we will find the project conditions where its predictability is exactly what you want.',
 'Question four: can we apply the tests? We will use four simple tests on three real-style Nepal projects and choose a model for each.']},

/* ================= CONCEPT 1 — WATERFALL (7 min) ================= */
{type:'scene',title:'A project moves by approval',chap:'1 · Waterfall',cc:'c1',min:1.2,auto:2800,
 say:['Model College hires Fewa Tech under a milestone contract.','Requirements are signed before design begins; design is approved before implementation.','Each stage has an output that can be reviewed and approved.'],
 script:[
 'Model College hires a vendor, Fewa Tech, to build its Student Information System. The principal says: build our SIS. Notice the contract is organised around stages, not one continuous stream of unfinished work.',
 'First, the analyst writes the requirements and the college reviews them. The banner shows the planned route: requirements, then design, then build. The specification is the output of this stage.',
 'Now the sponsor, the principal, signs off. Once signed, the requirements are approved and frozen, and the project is allowed to move to the next stage.',
 'Fewa Tech now designs from the signed requirements, not from fresh conversations with users. This is the basic management logic of waterfall: finish a phase, document its output, get approval, then move down to the next phase.'],
 actors:{
  principal:{x:230,y:520,color:C.coral,mood:'happy',pose:'point',label:'Principal',acc:'tie'},
  analyst:{x:650,y:520,color:C.blue,mood:'happy',pose:'hold',hold:'📄',label:'Analyst',acc:'glasses'},
  vendor:{x:1100,y:520,color:C.teal,mood:'happy',pose:'hands',label:'Fewa Tech'},
  tick:{kind:'emoji',e:'✅',x:1370,y:470,size:110,label:'Sign-off'},
  doc:{kind:'text',e:'Requirements → Design → Build',x:800,y:70,size:40,color:'#185FA5',hidden:true}},
 beats:[
  {cap:'Model College hires Fewa Tech.',do:[['say','principal','Build our SIS.']]},
  {cap:'Requirements are written and reviewed.',do:[['say','analyst','Here is the specification.'],['show','doc']]},
  {cap:'The sponsor signs off.',do:[['show','tick'],['say','principal','Approved. Move on.']]},
  {cap:'Design begins from the signed requirements.',do:[['say','vendor','We design from this.'],['fx','tick','pulse']]}]},

{type:'cycle',title:'The five waterfall phases',chap:'1 · Waterfall',cc:'c1',min:1.5,open:false,
 items:[{t:'1 · Planning',s:'Project plan + feasibility'},
 {t:'2 · Analysis',s:'Requirements specification'},
 {t:'3 · Design',s:'DB, screens, programs'},
 {t:'4 · Implementation',s:'Tested, installed system'},
 {t:'5 · Maintenance',s:'New versions'}],
 center:'Sequential phases<br>with sign-off',
 say:['DEFINITION (word for word): “The waterfall SDLC is a plan-driven model in which the phases are carried out one after another — each phase is completed, documented, and signed off before the next begins, like water flowing down steps.”','The five phases are planning, analysis, design, implementation and maintenance.','Going back upstream is possible, but difficult and expensive. The model discourages going back; it does not forbid it.'],
 script:[
 'Waterfall is a plan-driven SDLC model. Here is the definition: the waterfall SDLC is a plan-driven model in which the phases are carried out one after another — each phase is completed, documented, and signed off before the next begins, like water flowing down steps. Let us see the five phases.',
 'The first phase is planning. A request from management leads to a project plan and feasibility report, which the sponsor or management approves.',
 'Next is analysis. The project plan is the input, and the output is a requirements specification signed off by users and the sponsor.',
 'Design follows analysis. The requirements specification becomes a design specification covering the database, screens and programs. The technical lead and users approve it.',
 'Implementation uses the approved design to produce a tested, installed system and documentation. Users sign off through acceptance testing.',
 'Finally, maintenance starts from the working system and change requests, producing new versions of the system.',
 'The centre sums it up: sequential phases with sign-off. Each phase hands an approved output down to the next. Going back upstream is possible, but difficult and expensive — the model discourages going back; it does not forbid it.']},

{type:'reveal',title:'Four features define waterfall',chap:'1 · Waterfall',cc:'c1',cols:2,min:1.2,
 q:'What makes this more than a simple phase list?',
 items:[{e:'➡️',t:'Strict sequence',s:'Planning → analysis → design → implementation → maintenance'},
 {e:'📄',t:'Frozen documents',s:'Each phase is reviewed and signed off'},
 {e:'🏁',t:'Milestone progress',s:'Completed documents measure progress'},
 {e:'👥',t:'Limited user contact',s:'Mostly start and acceptance testing'}],
 punch:'The control comes from <b>documents + sign-off + milestones</b>.',
 say:['Strict sequence: planning → analysis → design → implementation → maintenance.','Each phase produces documents that are reviewed and frozen through sign-off.','Progress is measured by completed documents and milestones.','Users mostly participate at the start, during requirements, and at the end, during acceptance testing.'],
 script:[
 'Ask the class: what makes waterfall more than a simple list of phases? Every model has phases. Take two or three answers before I reveal the four features.',
 'First — strict sequence. Planning, analysis, design, implementation and maintenance happen one after another; design does not start until analysis is finished.',
 'Second — frozen documents. Each phase produces documents that are reviewed and signed off. After sign-off they are frozen, and the next phase builds on them.',
 'Third — milestone progress. Progress is measured through completed documents and milestones. A team reports that the specification or the design milestone is complete.',
 'Fourth — limited user contact. Users mostly take part at the beginning, when requirements are gathered, and at the end, during acceptance testing. There is much less feedback between those points.',
 'So the control comes from documents, sign-off and milestones together. That combination makes the work predictable. It also creates the rigidity we will examine next.']},

{type:'table',title:'What gets signed at each stage?',chap:'1 · Waterfall',cc:'c1',min:1.2,
 head:['Stage','Frozen output','Signed off by'],
 rows:[['Planning','Project plan + feasibility','Sponsor / management'],
 ['Analysis','Requirements specification','Users + sponsor'],
 ['Design','Design specification','Technical lead + users'],
 ['Implementation','Tested, installed system','Users (acceptance test)'],
 ['Maintenance','New versions','Change-control board']],
 say:['Walk through the outputs, not every detail in the table.','Planning starts from management’s request; analysis starts from the project plan; design starts from the requirements; implementation starts from the design; maintenance starts from the working system and change requests.','The signed-off-by column explains both predictability and rigidity: returning to a phase means reopening approved documents.'],
 script:[
 'This table shows, for every stage, what gets frozen and who signs it. Read the three columns: the stage, the frozen output, and the person who signs it off.',
 'Planning starts from management’s request. Its frozen output is the project plan and feasibility report, signed by the sponsor or management.',
 'Analysis starts from the approved project plan. It produces the requirements specification, signed off by the users and the sponsor.',
 'Design starts from the signed requirements. It produces the design specification for the database, screens and programs, approved by the technical lead and users.',
 'Implementation starts from the approved design. It produces the tested, installed system with its documentation, and users sign it off through acceptance testing.',
 'Maintenance starts from the working system and change requests, and produces new versions approved by a change-control board. Look at the last column: those signatures give predictability, but they also create rigidity — returning to a phase means reopening approved documents and revising downstream work.']},

{type:'scene',title:'The contract makes the sequence visible',chap:'1 · Waterfall',cc:'c1',min:1.2,auto:2800,
 say:['Model College’s contract with Fewa Tech pays by milestones: requirements signed 20%, design approved 20%, system delivered 40%, and after a 3-month warranty 20%.','That payment structure is waterfall thinking: each phase must be finished and signed before money and work move to the next.','Waterfall is not stupid. It is a natural way to manage a contract because each step has a clear output someone can approve and pay for.'],
 script:[
 'Here is the local contract example. Model College pays Fewa Tech by milestones, shown at the top: 20, 20, 40 and 20 percent. The first milestone is the requirements being signed, and that triggers the first 20 percent.',
 'Next, the design is approved. That triggers the second 20 percent. Again, the money moves only after a stage is finished and signed.',
 'Then the system is delivered. That is the largest milestone, 40 percent of the contract value.',
 'The final 20 percent is paid only after a three-month warranty is completed. That payment structure is waterfall thinking. Waterfall is not stupid: it is a natural way to manage a contract because each step has a clear output someone can approve and pay for.'],
 actors:{
  principal:{x:220,y:520,color:C.coral,mood:'happy',pose:'point',label:'Model College',acc:'tie'},
  vendor:{x:650,y:520,color:C.teal,mood:'happy',pose:'hold',hold:'📄',label:'Fewa Tech'},
  money:{kind:'emoji',e:'💰',x:1120,y:470,size:130,label:'Milestone payment'},
  percentages:{kind:'text',e:'20%  ·  20%  ·  40%  ·  20%',x:800,y:70,size:40,color:'#0F6E56',hidden:true}},
 beats:[
  {cap:'Requirements signed: payment milestone.',do:[['say','principal','Requirements approved.'],['show','percentages']]},
  {cap:'Design approved: the next milestone.',do:[['say','vendor','Design approved.'],['show','money']]},
  {cap:'System delivered: the largest milestone.',do:[['say','principal','System delivered.']]},
  {cap:'Final payment follows a 3-month warranty.',do:[['show','percentages'],['say','vendor','Warranty completed.']] } ]},

{type:'myth',title:'Myth: waterfall never goes back',chap:'1 · Waterfall',cc:'c1',min:0.7,
 myth:'In waterfall, you can never return to an earlier phase.',
 fact:'You <b>can</b> go back — but reopening signed work is slow and expensive.',
 say:['Correct the misconception explicitly: waterfall does not forbid returning to an earlier phase.','It discourages it because signed documents, designs and code built on them must be reopened.'],
 script:[
 'A common misconception is that waterfall never allows a team to return to an earlier phase. That is not correct.',
 'A team can go back, but it is slow and expensive because signed documents, designs and the code built on them may all need to be reopened. Waterfall discourages going back; it does not forbid it.']},

{type:'exam',title:'Exam line · Waterfall definition',chap:'1 · Waterfall',cc:'c1',min:0.8,
 q:'Define the waterfall SDLC and state its main features.',
 a:'The waterfall SDLC is a **sequential, plan-driven model** in which each phase — planning, analysis, design, implementation and maintenance — is completed, documented and **signed off** before the next begins. Progress is measured by **milestones and documents**; returning to an earlier phase is possible but **costly**, so requirements are effectively frozen early.',
 say:['Students should learn the key terms: sequential, plan-driven, sign-off, milestone and frozen requirements.'],
 script:[
 'For an exam, define waterfall as a sequential, plan-driven model. Each phase — planning, analysis, design, implementation and maintenance — is completed, documented and signed off before the next begins.',
 'Add the control features: progress is measured by milestones and documents. Returning to an earlier phase is possible but costly, so requirements are effectively frozen early.']},

/* ================= CONCEPT 2 — PROBLEMS & COST OF CHANGE (8 min) ================= */
{type:'scene',title:'The missing feature becomes expensive',chap:'2 · Problems & change',cc:'c2',min:1.2,auto:2800,
 say:['Return to the results-system story. During requirements, re-totaling would have been one sentence.','On demo day, it requires a design change, new tables, new screens, changes to finished result code, full retesting and a contract amendment.','The requirement is the same; the timing changes the cost. The material describes it as roughly a hundred times the cost.'],
 script:[
 'Return to the missing re-totaling feature. Suppose the exam controller had said “we need re-totaling” during the requirements interview. The team would simply add one sentence to the requirements document.',
 'But in our story the request arrives on demo day. The design is finished and the code already exists, so the analyst is worried.',
 'Now the same request means a design change, new tables, new screens, changes to the finished result code, and retesting the whole result module.',
 'And because the requirements were signed, the contract needs an amendment too. It is the same requirement, but the timing changed the cost — the material describes it as roughly a hundred times higher. That is the cost of late discovery.'],
 actors:{
  exam:{x:230,y:520,color:C.coral,mood:'shocked',pose:'point',label:'Exam controller'},
  analyst:{x:700,y:520,color:C.blue,mood:'worried',pose:'think',acc:'glasses',label:'Analyst'},
  code:{kind:'emoji',e:'💻',x:1200,y:470,size:130,label:'Finished system'},
  cost:{kind:'text',e:'ONE LINE → REDESIGN + RETEST + AMENDMENT',x:800,y:70,size:34,color:'#C62828',hidden:true}},
 beats:[
  {cap:'During requirements: one sentence would do.',do:[['say','exam','We need re-totaling.']]},
  {cap:'On demo day: design and code already exist.',do:[['show','code'],['mood','analyst','worried']]},
  {cap:'New tables, screens, code changes and retesting.',do:[['show','cost'],['fx','code','shake']]},
  {cap:'A contract amendment is needed too.',do:[['say','analyst','This is much bigger now.'],['show','cost']]}]},

{type:'big',emoji:'⚠️',min:0.8,reveal:true,lines:['Waterfall freezes requirements early.',
 {t:'But users discover what they need by seeing the system.',small:true}],
 say:['State the root weakness before listing symptoms: waterfall assumes requirements can be fully known and frozen at the start.','In reality, users discover what they need by seeing the system. In waterfall they see working software only near the end.','The structural problem is late feedback, not lazy analysis.'],
 script:[
 'Here is the root weakness, before we list the symptoms: waterfall freezes requirements early. It assumes requirements can be fully known and frozen at the start of the project.',
 'But users discover what they need by seeing the system. They may not know which screen, report or rule is missing until they try the software, and in waterfall they see working software only near the end. So feedback arrives when change is already expensive. The structural problem is late feedback, not lazy analysis.']},

{type:'reveal',title:'Six problems share one root cause',chap:'2 · Problems & change',cc:'c2',cols:3,min:1.5,
 q:'What happens when requirements are frozen before users see the system?',
 items:[{e:'🔒',t:'Frozen requirements',s:'Needed features are missed'},
 {e:'⏰',t:'Late feedback',s:'Problems appear near the end'},
 {e:'💸',t:'Costly changes',s:'Signed work must be revised'},
 {e:'🙋',t:'Passive users',s:'Little involvement mid-project'},
 {e:'📄',t:'Document-heavy progress',s:'Paperwork looks like progress'},
 {e:'🚀',t:'Big-bang delivery',s:'Everything goes live at once'}],
 punch:'One root cause: <b>users see working software too late</b>.',
 say:['Requirements are frozen early, before users fully know what they need; this is why re-totaling and back-paper results are missing.','Late feedback means mistakes are discovered in month 9 rather than month 1.','Changes ripple through signed documents, design and code, so fixes require re-approval and rework.','Users are passive between sign-off and acceptance and may feel the system is not theirs.','Progress is document-heavy rather than measured by working software; a project can look 80% complete while nothing runs.','Big-bang delivery means everything goes live at once, so one serious bug can block the whole system.'],
 script:[
 'Ask: what happens when requirements are frozen before users see the system? Take two or three answers, then we will reveal six connected problems.',
 'First, frozen requirements. Requirements are frozen early, before users have really discovered what they need. In our results-system story, that is why re-totaling and back-paper results are missing.',
 'Second, late feedback. Users see working software only near the end, so mistakes appear in month nine rather than month one.',
 'Third, costly changes. A change ripples through signed documents, design and code, so each fix can require re-approval and rework.',
 'Fourth, passive users. Between sign-off and acceptance, users have little involvement. They may feel the delivered system is not theirs.',
 'Fifth, document-heavy progress. Progress is measured by paperwork, not working software. A project may look 80 percent complete while nothing actually runs.',
 'Sixth, big-bang delivery. Everything goes live at once, so one serious bug can block the whole results system.',
 'All six problems trace back to one root cause: users see working software too late.']},

{type:'cards',title:'When was the gap discovered?',chap:'2 · Problems & change',cc:'c2',cols:3,min:1.8,
 punch:'The later the error is found, the <b>more it costs</b>.',
 cards:[{e:'📝',f:'Requirements interview',b:'×1',s:'Add one line'},
 {e:'📐',f:'Design review',b:'×5',s:'Revise spec, add table + screen'},
 {e:'⌨️',f:'During coding',b:'×10',s:'Redesign + new and changed code'},
 {e:'🧪',f:'During testing',b:'×25',s:'All above + full module retest'},
 {e:'📣',f:'After release',b:'×100',s:'Correct results, complaints, retraining'},
 {e:'🙈',f:'Never found',b:'Hidden ongoing cost',s:'Paper applications continue'}],
 say:['The ratios are illustrative; the shape of the cost curve is the lesson.','During requirements, add one line: relative cost ×1. During design, update the requirements and add a table and screen: ×5.','During coding, redesign and change existing result code: ×10. During testing, do all that and retest the whole result module: ×25.','After release, correct published results, handle public complaints and retrain staff: ×100.','If the gap is never found, students keep filing paper applications and the manual process continues with hidden ongoing cost.'],
 script:[
 'Let us take the same missing re-totaling requirement and ask: what does it cost to fix, depending on when it is discovered? Each card is a different moment. Guess the cost before I flip each card.',
 'If the gap is found in the requirements interview, the team adds one line to the requirements document. That is the baseline cost, times one.',
 'At design review, the team must revise the specification and add a table and a screen. The illustrative relative cost is times five.',
 'During coding, the team must redesign, write new code and change the existing result code. The cost rises to times ten.',
 'During testing, all those changes must be made and the whole result module must be retested. The cost is times twenty-five.',
 'After release, the team must also correct published results, handle public complaints and retrain staff. The cost is times one hundred.',
 'And if the gap is never found? Students keep filing paper applications and the manual process continues forever. That is a hidden, ongoing cost.',
 'So the later the error is found, the more it costs. These ratios are illustrative; focus on the steep upward shape rather than the exact numbers.']},

{type:'flow',title:'The cost-of-change curve',chap:'2 · Problems & change',cc:'c2',min:1.1,
 steps:[{e:'📝',t:'Requirements',s:'One line · ×1'},
 {e:'📐',t:'Design',s:'Revise spec · ×5'},
 {e:'⌨️',t:'Coding',s:'Redesign + code · ×10'},
 {e:'🧪',t:'Testing',s:'Retest module · ×25'},
 {e:'📣',t:'After release',s:'Correct + retrain · ×100'}],
 hi:4,note:'Illustrative ratios — the <b>rising shape</b> is the lesson.',
 say:['The cost rises steeply as an error moves from requirements to design, coding, testing and after release.','The ratios are illustrative; the lesson is the shape, not an exact universal multiplier.','Find requirements errors early. Waterfall makes that difficult because users see working software late.'],
 script:[
 'Now let us put those costs on one line as the cost-of-change curve. We will follow an error from left to right, through the stages.',
 'At requirements, fixing it means adding one line to a document. Cost: times one.',
 'At design, the team must revise the specification and add design elements. Cost: times five.',
 'During coding, the team must redesign and change written code. Cost: times ten.',
 'During testing, the team must also retest the whole module. Cost: times twenty-five.',
 'After release, it may have to correct published results and retrain staff. Cost: times one hundred.',
 'Look at the highlighted end: the cost rises steeply at every stage. The ratios are illustrative; the rising shape is the lesson. Find requirements errors early — but remember that waterfall makes early discovery difficult because users see working software late.']},

{type:'myth',title:'Myth: the analyst was not good enough',chap:'2 · Problems & change',cc:'c2',min:0.7,
 myth:'Waterfall fails only because the team wrote poor requirements.',
 fact:'Even excellent analysts cannot capture everything upfront. The structural problem is <b>late feedback</b>.',
 say:['Users learn what they need by seeing software. Better interviews help, but they cannot remove the structural problem of late feedback.','The analyst in the hook was not necessarily lazy. The model gives users little opportunity to react during development.'],
 script:[
 'A common explanation is that waterfall fails because the team did not write good enough requirements. That explanation is incomplete.',
 'Even excellent analysts cannot capture everything up front. Users learn what they need by seeing software, and waterfall delays that experience until late in the project. The structural problem is late feedback, not lazy analysis.']},

{type:'exam',title:'Exam line · Waterfall problems',chap:'2 · Problems & change',cc:'c2',min:0.9,
 q:'Explain the main problems of the waterfall model.',
 a:'Waterfall freezes requirements early, so users give feedback only near the end. Changes then ripple through signed documents, design and code, making late changes **very costly**. Users are passive between sign-off and acceptance; progress is measured in documents rather than working software; and everything is delivered at once (**big-bang delivery**). The cost of fixing an error rises steeply the later it is found, making late feedback risky when requirements are uncertain.',
 say:['Emphasise frozen requirements, late feedback, costly change, passive users, document-heavy progress and big-bang delivery.','Explain the cost principle: an error found later requires more downstream work to revise and retest.'],
 script:[
 'For the exam: explain the main problems of the waterfall model. Think for a moment about how you would structure the answer. Start with the root cause: waterfall freezes requirements early, so users provide feedback only near the end.',
 'Here is the model answer. Changes ripple through signed documents, design and code, making late changes very costly. Users are passive between sign-off and acceptance, progress is measured in documents rather than working software, and everything is delivered at once in a big bang. Finish with the cost principle: the cost of fixing an error rises steeply the later it is found, which makes late feedback a serious risk when requirements are uncertain.']},

/* ================= CONCEPT 3 — WHEN WATERFALL FITS (6 min) ================= */
{type:'poll',title:'Is waterfall always wrong?',chap:'3 · When it fits',cc:'c3',min:0.8,ans:2,
 q:'Which project sounds most suitable for waterfall?',
 opts:['A startup app changing weekly','A new technology with high uncertainty','A payroll system with fixed government rules','A system where users cannot describe needs'],
 why:'Stable, documented requirements make waterfall predictable.',
 say:['Ask for a vote before revealing.','Use the answer to pivot: waterfall is not obsolete; its suitability depends on the project conditions.'],
 script:[
 'Before we discuss the ideal conditions, vote: which project sounds most suitable for waterfall? Give students about 20 seconds.',
 'The best answer is the payroll system with fixed government rules. Waterfall is not obsolete. It is useful when requirements are clear and stable, technology is understood, and predictability and documentation matter.']},

{type:'reveal',title:'Four conditions favour waterfall',chap:'3 · When it fits',cc:'c3',cols:2,min:1.3,
 q:'When is predictability worth more than flexibility?',
 items:[{e:'📌',t:'Stable requirements',s:'Law, standard or existing manual process'},
 {e:'📝',t:'Fixed-price contracts',s:'Government tenders need signed specs'},
 {e:'🛡️',t:'Safety / regulation',s:'Documentation and approval trails'},
 {e:'🌍',t:'Large, distributed teams',s:'A written plan aligns multiple sites'}],
 punch:'If <b>little will change</b>, waterfall’s predictability is valuable.',
 say:['Waterfall works when requirements are clear and stable, technology is well understood, and work must be fixed by contract, regulation or safety.','Stable requirements may come from a law, a standard or an existing manual process.','Fixed-price contracts and government tenders need signed specifications and milestones.','Safety-critical or regulated systems need full documentation and approval trails.','Large teams across sites need a written plan everyone can follow. When little will change, late feedback costs less and predictability is worth more.'],
 script:[
 'Ask: when is predictability worth more than flexibility? Take two or three answers before I reveal the four conditions.',
 'First, stable requirements: a law, a standard or an existing manual process may already define exactly what the system must do.',
 'Second, fixed-price contracts and government tenders need signed specifications and milestones. Those approvals define what is being delivered and when.',
 'Third, safety-critical or regulated systems need full documentation and approval trails so decisions and changes can be checked.',
 'Fourth, large teams working across different sites need a written plan that everyone can follow.',
 'So waterfall fits when requirements are clear and stable, the technology is well understood, and the work is fixed by contract, regulation or safety. The rule of thumb: when little will change, waterfall’s weakness — late feedback — costs less, while its strength — predictability — is worth a lot.']},

{type:'scene',title:'Model College payroll module',chap:'3 · When it fits',cc:'c3',min:1,auto:2800,
 say:['The staff-payroll module must follow fixed government pay scales, provident-fund and income-tax rules.','The auditor wants signed documents. The rules are set by law and will not change mid-project.','Waterfall fits this module, even if student-facing modules are built iteratively.'],
 script:[
 'Consider Model College’s staff-payroll module. The accountant points out that pay must follow the government pay scales, which are fixed.',
 'Provident-fund and income-tax rules also apply. These rules are set by law, so they are clear and not expected to change in the middle of the project.',
 'The auditor needs an approval trail, so a signed payroll specification is exactly what is wanted here.',
 'Stable rules plus a need for signed documents make waterfall a sensible fit for this module. Notice that one organisation can use different approaches for different modules: student-facing modules may still be built iteratively.'],
 actors:{
  accountant:{x:230,y:520,color:C.amber,mood:'happy',pose:'hold',hold:'📄',label:'Accountant'},
  auditor:{x:650,y:520,color:C.coral,mood:'happy',pose:'point',label:'Auditor'},
  rules:{kind:'emoji',e:'⚖️',x:1050,y:470,size:130,label:'Fixed rules'},
  tick:{kind:'text',e:'SIGNED PAYROLL SPECIFICATION',x:800,y:70,size:38,color:'#0F6E56',hidden:true}},
 beats:[
  {cap:'Payroll follows fixed government rules.',do:[['say','accountant','The pay rules are fixed.']]},
  {cap:'Provident fund and income-tax rules apply.',do:[['show','rules'],['say','accountant','PF and tax rules apply.']]},
  {cap:'The auditor requires signed documents.',do:[['say','auditor','I need an approval trail.'],['show','tick']]},
  {cap:'Stable rules make waterfall a sensible fit.',do:[['mood','accountant','big'],['mood','auditor','happy'],['show','tick']]}]},

{type:'cards',title:'Waterfall fit: test the project',chap:'3 · When it fits',cc:'c3',cols:4,min:1.2,
 punch:'Clear + stable + understood → <b>waterfall</b>.',
 cards:[{e:'💼',f:'Fixed-rule payroll',b:'YES',s:'Stable government rules'},
 {e:'🏛️',f:'Government e-procurement tender',b:'YES',s:'Signed specs + milestones'},
 {e:'🏥',f:'Drug-dosage calculator',b:'YES',s:'Safety-critical; heavy testing'},
 {e:'🏦',f:'Core-banking migration',b:'MOSTLY',s:'Defined scope; regulator plans'},
 {e:'🍔',f:'Startup food-delivery app',b:'NO',s:'Needs change weekly → agile'},
 {e:'🎓',f:'SIS users cannot describe needs',b:'NO',s:'See screens → prototyping'},
 {e:'🚁',f:'First drone medicine tracker',b:'NO',s:'High technical risk → spiral'},
 {e:'📱',f:'Fintech wallet adding monthly features',b:'NO',s:'Constant change → agile'}],
 say:['Waterfall fits fixed-rule payroll, government e-procurement tenders, and safety-critical drug-dosage systems with heavy testing.','A core-banking migration is mostly suitable because scope is well-defined and the regulator wants plans; phased waterfall may be used.','A startup food-delivery app changes weekly, so agile is better. A college SIS with unclear user needs suits prototyping.','A first-ever drone medicine-delivery tracker has high technical risk, so spiral is a better fit. A fintech wallet adding features every month suits agile.'],
 script:[
 'Let us test eight projects. For each card, decide: is waterfall a good fit, yes or no? Guess before I flip each one.',
 'A payroll system following fixed government pay-scale rules: yes. The requirements are stable.',
 'A government e-procurement portal delivered through a public tender: yes. The contract needs signed specifications and milestones.',
 'A hospital drug-dosage calculator: yes, because it is safety-critical and needs documentation — but it needs heavy testing.',
 'A bank core-banking migration: mostly. The scope is well defined and the regulator wants plans, so a phased waterfall may be used.',
 'A startup food-delivery app: no. Its requirements change weekly with users, so agile is better.',
 'A college SIS where clerks cannot describe what they want: no. Prototyping is better, because users can react to screens.',
 'A first-ever drone medicine-delivery tracking system: no. The technical risk is high, so the risk-driven spiral model fits better.',
 'A fintech wallet adding features every month: no. Constant change means agile is the better fit.',
 'The pattern: when requirements are clear, stable and the technology is understood, choose waterfall. When needs are vague, changing or risky, choose an iterative model.']},

{type:'myth',title:'Myth: agile is always better',chap:'3 · When it fits',cc:'c3',min:0.6,
 myth:'Waterfall is always wrong; agile is always better.',
 fact:'Choose by project conditions: stable and documented → waterfall; uncertain or changing → iterative.',
 say:['Each model fits some projects. Waterfall suits stable, well-understood, contract-bound or safety-critical work.','It is a poor fit when requirements are uncertain or keep changing; iterative models reduce that risk.'],
 script:[
 'Do not turn this lesson into “waterfall is bad and agile is good.” Every model has conditions where it works well.',
 'Waterfall suits stable, well-understood, contract-bound or safety-critical work. It is a poor fit when requirements are uncertain or keep changing, where iterative models reduce risk.']},

{type:'exam',title:'Exam line · When waterfall fits',chap:'3 · When it fits',cc:'c3',min:0.8,
 q:'When is the waterfall model appropriate?',
 a:'Waterfall is appropriate when requirements are **clear, complete and stable**, the technology is well understood, and **predictability and documentation** are required — for example, fixed-price or tendered contracts, regulated or safety-critical systems, and large multi-site teams. It is a poor fit for uncertain or rapidly changing requirements, where iterative models reduce risk.',
 say:['Model answer: state the conditions, give examples, and contrast uncertain or rapidly changing projects.'],
 script:[
 'For the exam, state that waterfall is appropriate when requirements are clear, complete and stable, the technology is well understood, and predictability and documentation are required.',
 'Give examples such as fixed-price or tendered contracts, regulated or safety-critical systems, and large multi-site teams. Then contrast it with uncertain or rapidly changing projects, where iterative models reduce risk.']},

/* ================= SOLVED PROBLEM (5 min) ================= */
{type:'big',title:'Solved problem · Choose the model',chap:'Worked example',cc:'c5',min:0.8,emoji:'🧮',reveal:true,
 lines:['Three projects. One reusable set of tests.',
 {t:'Clear? Stable? Familiar technology? Contract or regulation?',small:true}],
 say:['Introduce the problem: decide whether waterfall suits A, B and C, and justify each decision.','The reusable method is to test clarity, stability, technology familiarity, and whether contract or regulation requires sign-off.'],
 script:[
 'Now apply the selection method to three projects. We are not guessing from the project name; we are testing its conditions.',
 'Ask four questions: are the requirements clear, are they stable, is the technology familiar, and is there a contract or regulation that requires sign-off? Keep these four tests visible as we work through A, B and C.']},

{type:'reveal',title:'Apply the four tests',chap:'Worked example',cc:'c5',cols:3,min:1.5,
 q:'What do the tests tell us?',
 items:[{e:'🏦',t:'A · NRB report generator',s:'Fixed circular format; clear + stable'},
 {e:'🥾',t:'B · Trekking agency app',s:'“Like Airbnb” is vague and changing'},
 {e:'📚',t:'C · College library system',s:'Manual issue / return / fine process'}],
 punch:'A = waterfall · B = agile / prototype · C = waterfall acceptable',
 say:['Problem A: a Nepal Rastra Bank-mandated monthly report generator has a format fixed by an NRB circular. The output is defined, stable and familiar database reporting technology; regulator requirements favour exact output.','Problem B: a trekking agency wants “something like Airbnb for guides.” The requirements are vague and will change as guides and tourists react; market risk is high.','Problem C: a college library system replaces a well-run manual register. The existing issue, return and fine process defines the requirements, and library systems are well understood.','Therefore A uses waterfall, B should use agile or prototyping first, and C can use waterfall; a quick screen prototype is a cheap safety net.'],
 script:[
 'Ask: when we apply the four tests to three projects, what do they tell us? Take two or three answers, then we go through each project.',
 'Project A is a Nepal Rastra Bank-mandated monthly report generator. The format is fixed by an NRB circular, so requirements are clear and stable. The regulator wants the exact output, and generating reports from a database is familiar technology. The tests pass.',
 'Project B is a new mobile app for a trekking agency that wants “something like Airbnb for guides.” That phrase is vague. The requirements will change as guides and tourists react, and there is market risk. The tests fail.',
 'Project C is a college library system replacing a well-run manual register. The existing process already defines issuing, returning and fines, and library systems are well understood. The tests mostly pass.',
 'The decisions: A uses waterfall because requirements are fixed and regulated. B should use agile or a prototype first because requirements are vague and will change. C can use waterfall because the process is stable — a quick screen prototype is a cheap safety net.']},

{type:'flow',title:'The reusable decision method',chap:'Worked example',cc:'c5',min:1.2,
 steps:[{e:'🔍',t:'Check clarity',s:'Are needs defined?'},
 {e:'📌',t:'Check stability',s:'Will they change?'},
 {e:'🛠️',t:'Check technology',s:'Is it familiar?'},
 {e:'📜',t:'Check constraints',s:'Contract / regulation?'},
 {e:'🎯',t:'Choose model',s:'Pass → waterfall'}],
 hi:4,note:'Vague / changing → agile or prototype · high technical risk → spiral',
 say:['The solved problem has five steps. First list the test questions: clarity, stability, familiar technology, and contract or regulation.','Then apply them to each project rather than choosing a model by habit.','If the tests pass, waterfall is suitable. If requirements are vague or changing, choose prototyping or agile. If technical risk is high, choose spiral.'],
 script:[
 'Here is the method we just used, as steps you can reuse on any project. Do not choose a model by habit; test the project.',
 'Step one: check clarity. Are the requirements clearly defined, like the NRB report format?',
 'Step two: check stability. Will the requirements change once users react, like the trekking app?',
 'Step three: check the technology. Is it familiar, like database reporting or a library system?',
 'Step four: check constraints. Does a contract or regulation require signed approval and documentation?',
 'Step five: choose the model. If the tests pass, waterfall is suitable.',
 'And if they fail, the note tells you where to go: vague or changing requirements point to agile or prototyping, and high technical risk points to the spiral model.']},

/* ================= ACTIVITY (5 min) ================= */
{type:'timer',title:'Pair activity · Find the frozen requirement',chap:'Activity',cc:'c5',min:5,secs:180,label:'3 min in pairs · then share',
 task:[{e:'🎓',t:'Imagine the SIS arrives after 9 months of waterfall'},
 {e:'💡',t:'List 3 needs users discover only after seeing it'},
 {e:'📝',t:'For each, say when it was cheapest to catch'}],
 say:['Give pairs three minutes. Ask them to imagine the college SIS was built with strict waterfall and delivered after nine months.','Likely answers: scholarship or discount entry, parent login, SMS on dues, back-paper fee rules, and Nepali-date (BS) support on receipts.','For each, ask where it was cheapest to catch. The answer is during analysis, ideally by showing users early screens — which previews prototyping in S5.','Use the final two minutes for student examples and reinforce that early user feedback is the safety net.'],
 script:[
 'Work in pairs for three minutes. Imagine the college SIS was built using strict waterfall and delivered after nine months. List three requirements that clerks or students might only realise they need after seeing the system, and for each one decide when it would have been cheapest to catch. Possible examples: scholarship or discount entry, a parent login, SMS notifications about dues, back-paper fee rules, or Nepali-date support on receipts. When sharing, the answer to “cheapest when?” is during analysis — ideally by showing users early screens. That brings feedback forward, which is exactly what we study through prototyping in S5.']},

/* ================= QUIZ (5 min) ================= */
{type:'poll',title:'Quick check 1',chap:'Quiz',cc:'c5',min:1,ans:1,
 q:'Waterfall’s biggest weakness is…',
 opts:['Too much testing','Late feedback; requirements frozen early','No documentation','Too many releases'],
 why:'Users see working software only near the end, when changes cost most.',
 say:['Ask for a vote, then reveal the correct option and reason.'],
 script:[
 'Question one: what is waterfall’s biggest weakness? Choose one option and give students about 15 seconds to vote.',
 'The correct answer is late feedback with requirements frozen early. Users see working software only near the end, when changes cost the most. Waterfall actually relies heavily on documentation; lack of documentation is not its defining weakness.']},

{type:'poll',title:'Quick check 2',chap:'Quiz',cc:'c5',min:1,ans:2,
 q:'An error is cheapest to fix when found during…',
 opts:['Testing','Coding','Requirements','After release'],
 why:'At requirements, it may be one line in a document; later it ripples through design, code and tests.',
 say:['Ask for a vote before revealing.','Reinforce the cost-of-change sequence.'],
 script:[
 'Question two: when is an error cheapest to fix? Ask students to vote before revealing.',
 'The correct answer is during requirements. At that point, the team may only need to add one line to a document. Later, the same change can affect design, code and testing, and after release it can affect published results and users.']},

{type:'poll',title:'Quick check 3',chap:'Quiz',cc:'c5',min:1,ans:1,
 q:'Which is the BEST waterfall fit?',
 opts:['Startup app changing weekly','Payroll with fixed government rules','Untested new technology','Users cannot describe needs'],
 why:'Clear, stable and documented requirements make waterfall predictable.',
 say:['Ask for a vote before revealing.','Contrast the payroll case with agile, spiral and prototyping examples.'],
 script:[
 'Question three: which project is the best waterfall fit? Give students a short moment to choose.',
 'The correct answer is payroll with fixed government rules. The requirements are clear, stable and documented, which makes waterfall predictable. A weekly-changing startup app suits agile, untested technology with high technical risk suits spiral, and users who cannot describe their needs may benefit from prototyping.']},

{type:'big',title:'Discuss · Government tenders',chap:'Quiz',cc:'c5',min:2,emoji:'💬',reveal:true,
 lines:['Why do government tenders in Nepal tend to force waterfall?',
 {t:'Think: signed specifications, milestones, approval and payment.',small:true}],
 say:['Let two or three students explain before revealing the key idea.','Government tenders commonly require a fixed scope, signed specifications, milestone approvals and predictable payment. Those contractual conditions encourage waterfall.','The practical lesson is not to reject the contract model, but to add early prototypes and requirement walkthroughs as safety nets.'],
 script:[
 'Discuss this question: why do government tenders in Nepal tend to force a waterfall approach? Give students about one minute to think, then invite two or three responses.',
 'Here is the hint: think about signed specifications, milestones, approval and payment. The key reason is contractual control: tenders require a fixed scope, signed specifications, milestone approvals and predictable payment, which naturally encourage a sequential, plan-driven approach. The practical point is not to reject the contract model, but to add safety nets like early prototypes and requirement walkthroughs before the design and code are fixed.']},

/* ================= REAL LIFE + SUMMARY (5 min) ================= */
{type:'big',title:'This matters in your first job',chap:'Real life',cc:'c5',min:3,emoji:'🇳🇵',reveal:true,
 lines:['Many Nepal projects are waterfall-style by contract.',
 {t:'Tenders · bank compliance · government systems',small:true},
 'Add early prototypes and requirement walkthroughs.'],
 say:['Many projects students may encounter in Nepal — tenders, bank compliance and government systems — are run waterfall-style because of contract requirements.','Knowing waterfall’s blind spot, late feedback, helps you add safety nets such as early prototypes and requirement walkthroughs, even inside a waterfall contract.','The point is to preserve predictability without waiting until the end to discover what users need.'],
 script:[
 'This matters in professional work: many projects you may meet in Nepal are run waterfall-style, not because a team chose it, but because the contract requires it.',
 'Where will you see this? Government tenders, bank compliance projects and government systems. All of them need signed specifications, milestones and approval trails.',
 'So if you understand waterfall’s blind spot — late feedback — you can manage it. Add early prototypes and requirement walkthroughs so users react before the project is too far along. You keep the contract’s milestones and documentation, but you stop discovering missing requirements at the final demo.']},

{type:'reveal',title:'Three takeaways',chap:'Summary',cc:'c5',min:2,
 items:[{e:'🌊',t:'Waterfall = sequential + signed-off phases',s:'Going back is possible, but costly'},
 {e:'⚠️',t:'Its weakness is late feedback',s:'Frozen requirements make change expensive'},
 {e:'🎯',t:'Use it when requirements are stable',s:'Contractual, regulated, understood work'}],
 punch:'Next S5: <b>prototyping and Boehm’s risk-driven spiral</b> bring feedback forward.',
 say:['Recap: waterfall runs phases in strict sequence, with documents and sign-off; going back is possible but costly.','Its weakness is late feedback on frozen requirements, and errors cost far more the later they are found.','It remains useful for stable, well-understood, contract-bound, regulated or safety-critical projects.','Next session: prototyping and Boehm’s risk-driven spiral bring feedback forward.'],
 script:[
 'Let us close with three takeaways from today. Try to recall them before each one appears.',
 'First, waterfall runs phases in strict sequence, with each phase documented and signed off before the next. Going back is possible, but costly.',
 'Second, its main weakness is late feedback on frozen requirements. Users see working software late, and errors cost far more the later they are found.',
 'Third, waterfall still fits stable, well-understood, contract-bound, regulated or safety-critical projects.',
 'Next time, in S5, we move to two approaches that bring feedback forward: prototyping and Boehm’s risk-driven spiral.']}

]};
