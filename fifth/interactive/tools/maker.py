from pathlib import Path

content = r"""/* IT 242 · Unit 1 · S5 — Prototyping & Spiral Development (50 min).
   Source: Unit 1, S5 session material. On-screen text is deliberately brief;
   full explanations are in simple spoken-English presenter scripts. */

const C=window.COL||{navy:'#0C2B4A',blue:'#185FA5',teal:'#0F6E56',amber:'#854F0B',coral:'#993C1D',green:'#1E8E3E',purple:'#5B3FA0'};
window.DECK={meta:{id:'it242-u1-s5',title:'IT 242 · U1 S5 — Show it early. Manage risk early.',
  short:'IT 242 · Unit 1 · S5',sub:'Prototyping & Spiral Development · 50 min'},
slides:[

/* ================= HOOK + AGENDA (5 min) ================= */
{type:'title',kicker:'IT 242 · Unit 1 · Session 5',title:'Show it early.<br>Learn faster.',sub:'Prototyping & Spiral Development',emoji:'🧩',min:0.5,
 say:['Welcome back. Today we will look at two ways to learn before spending too much time and money: prototyping and the spiral model.'],
 script:['Today we are looking at two practical ideas. First, show users an early model so they can react. Second, check project risks in small loops before committing to the full system.']},

{type:'scene',title:'The billing screen',chap:'Hook',cc:'c4',min:1.5,auto:3000,
 actors:{
  shop:{x:260,y:520,color:C.teal,mood:'confused',pose:'think',label:'Shopkeeper'},
  analyst:{x:1120,y:520,color:C.blue,mood:'happy',pose:'hold',hold:'📄',acc:'glasses',label:'Analyst'},
  screen:{kind:'emoji',e:'🧾',x:760,y:470,size:130,label:'Rough screen'},
  vat:{kind:'text',e:'VAT goes here!',x:800,y:70,size:38,color:'#0F6E56',hidden:true},
  date:{kind:'text',e:'Use Nepali dates!',x:800,y:125,size:38,color:'#185FA5',hidden:true}},
 beats:[
  {cap:'The analyst asks what billing screen the shopkeeper wants.',do:[['say','analyst','Describe your ideal screen.']]},
  {cap:'The shopkeeper struggles to explain it.',do:[['say','shop','I am not sure how to explain.'],['mood','shop','confused']]},
  {cap:'A rough screen makes the needs clear.',do:[['show','screen'],['say','shop','VAT goes here!'],['show','vat'],['show','date'],['mood','shop','happy']]},
  {cap:'A real example gives users something to react to.',do:[['pose','analyst','point'],['say','analyst','Now we can improve it.']]}],
 say:['Tell the story slowly. The shopkeeper cannot easily describe the screen in words.','When the analyst shows a rough screen, the shopkeeper immediately points out that VAT belongs in a different place and Nepali dates are needed.','The lesson is that users often react more clearly to something they can see.'],
 script:[
  'Imagine we ask a shopkeeper to describe the billing screen they want. They may find it difficult to explain every detail. That does not mean they do not know their work. It means the screen is easier to judge when they can see it.',
  'Now show a rough screen. The shopkeeper can point and say, “No, VAT goes here, and I need Nepali dates.” The model has helped us discover requirements.',
  'Notice what happened. We did not build the whole product. We showed a simple model and learned from the reaction.',
  'That is the central idea for today: users may struggle to describe a system, but they can often react to an example.']},

{type:'poll',title:'What if users saw it in week two?',chap:'Hook',cc:'c4',min:2,
 q:'What could an early model save us?',opts:['Time and rework','User feedback','Requirements','All of these'],
 ans:3,why:'An early model helps reveal requirements and misunderstandings before the expensive build.',
 say:['Ask students to vote before revealing the answer.','Connect to the previous session: the results-system team could have discovered the re-totaling requirement much earlier.'],
 script:[
  'Ask the class: “What if we showed users something real in week two instead of month nine? What could that save?” Give students a few seconds to choose.',
  'The best answer is all of these. An early model can reveal missing requirements, collect user feedback and reduce expensive rework. In our earlier results-system example, the team could have discovered the re-totaling requirement in week two.']},

{type:'big',emoji:'🧠',min:0.5,reveal:true,lines:['People struggle to describe systems.',{t:'They react quickly to something they can see.',small:true}],
 say:['State the main idea in one sentence. Then introduce the four parts of today’s lesson.'],
 script:['Keep this sentence in mind: people may struggle to describe a system, but they can react quickly when they see a model. We will use this idea first in prototyping, then connect it to risk-driven development.']},

{type:'reveal',title:'Today’s four stops',chap:'Agenda',cc:'c5',cols:4,min:0.5,
 items:[{e:'🧩',t:'Prototyping',s:'Build, show, revise'},{e:'🗑️',t:'Throwaway vs evolutionary',s:'Discard or grow'},{e:'🌀',t:'Spiral model',s:'Four risk-driven quadrants'},{e:'🏫',t:'The SIS project',s:'Follow the loops'}],
 say:['Agenda: prototyping, the two prototype types, the spiral model, and a worked SIS example.'],
 script:['Here is our route. We will define prototyping, compare throwaway and evolutionary prototypes, learn the four quadrants of the spiral model, and then follow the Model College SIS through a series of loops.']},

/* ================= CONCEPT 1 — PROTOTYPING (8 min) ================= */
{type:'reveal',title:'What is prototyping?',chap:'1 · Prototyping',cc:'c1',min:1.5,cols:3,
 q:'What should the team do when requirements are unclear?',
 items:[{e:'⚡',t:'Build a quick model',s:'Start with basic requirements'},{e:'👀',t:'Show it to users',s:'Let them try it'},{e:'🔁',t:'Revise from feedback',s:'Repeat until confirmed'}],
 punch:'Learn from a working model — not guesses.',
 say:['DEFINITION (word for word): Prototyping is an iterative development approach in which a quick, working model of the system (or part of it) is built, shown to users, and revised repeatedly based on their feedback — so that real requirements are discovered by reacting to something concrete.','Start with basic, partly-known requirements. Build a prototype fast: screens and key functions, without polish.','Users try it and give feedback; revise and repeat. Stop when users confirm that it meets their needs, then finalise it or rebuild it properly.','Prototyping speeds up the analysis–design heart: each prototype is a design; each user reaction is analysis.'],
 script:[
  'Prototyping is an iterative development approach. That means we repeat a small cycle instead of trying to decide every detail at the beginning. We build a quick working model, show it to users, and improve it using their feedback.',
  'We begin with basic requirements that are only partly known. We build the important screens or functions quickly. The goal is learning, not making the model beautiful.',
  'Users try the model and tell us what is missing or confusing. We revise it and show it again. We stop when users confirm that we understand what they need. Then we either finalise the system or rebuild it properly.',
  'This connects to our earlier session on systems analysis and design. Every prototype is a design we can show. Every user reaction gives us new analysis.']},

{type:'flow',title:'The prototype feedback loop',chap:'1 · Prototyping',cc:'c1',min:1.5,
 steps:[{e:'📝',t:'Basic needs',s:'Partly known'},{e:'⚡',t:'Build model',s:'Screens + key functions'},{e:'👥',t:'User review',s:'Try and comment'},{e:'🔧',t:'Revise',s:'Use feedback'}],
 loop:'Repeat the review and revision',
 note:'Users agree → finalise or rebuild properly',
 say:['Walk through the cycle in order: basic requirements, fast prototype, user review, revision, and repeat.','The cycle ends when users confirm the model meets their needs; then finalise it or rebuild it properly.'],
 script:[
  'Follow the arrows. First, we identify the basic requirements. We do not need every detail yet.',
  'Second, we build a quick model. It may contain only the main screens and important functions.',
  'Third, users try it and give feedback. They may point out a missing field, a confusing button or a step that does not match their work.',
  'Fourth, we revise the model. Then we show it again. We repeat this until users confirm that it represents what they need.',
  'At that point, the team can finalise the system or rebuild it properly. The prototype is a way to discover requirements, not automatically the finished product.']},

{type:'scene',title:'The SIS fee screen',chap:'1 · Prototyping',cc:'c1',min:1.5,auto:3000,
 actors:{
  analyst:{x:300,y:520,color:C.blue,mood:'happy',pose:'point',acc:'glasses',label:'Analyst'},
  accountant:{x:1120,y:520,color:C.teal,mood:'happy',pose:'think',label:'Accountant'},
  figma:{kind:'emoji',e:'🖥️',x:750,y:470,size:130,label:'Figma fee screen'},
  field:{kind:'text',e:'Scholarship field',x:800,y:70,size:38,color:'#0F6E56',hidden:true},
  bs:{kind:'text',e:'Nepali BS date',x:800,y:125,size:38,color:'#185FA5',hidden:true}},
 beats:[
  {cap:'Week two: the analyst shows a clickable fee screen.',do:[['say','analyst','Please try this fee screen.'],['show','figma']]},
  {cap:'The accountant spots a missing field.',do:[['say','accountant','Where is the scholarship field?'],['show','field']]},
  {cap:'The accountant asks for Nepali dates.',do:[['say','accountant','Receipts need BS dates.'],['show','bs']]},
  {cap:'The screen also needs separate payment records.',do:[['say','accountant','Separate eSewa and cash.'],['pose','accountant','point']]}],
 say:['In week 2 of the SIS project, the analyst shows the accountant a clickable Figma fee screen.','Within ten minutes the accountant asks for a scholarship field, Nepali (BS) dates on receipts, and separate eSewa and cash records.','These are three requirements that an interview did not reveal. They were found for the cost of an afternoon.'],
 script:[
  'Now let us use our fictional Model College SIS. In week two, the analyst shows the accountant a clickable Figma fee screen. This is not the final fee system. It is a model for feedback.',
  'The accountant immediately asks for a scholarship field. That is a requirement the team had not captured.',
  'Next, the accountant says that receipts must show the Nepali Bikram Sambat date. Again, the team has learned something specific by showing the screen.',
  'Finally, the accountant asks for eSewa and cash to be shown separately. Three useful requirements have appeared in a short review. The material says these were found for the cost of an afternoon.']},

{type:'cards',title:'Where does prototyping help?',chap:'1 · Prototyping',cc:'c1',cols:3,min:1.5,
 cards:[
  {e:'🧾',f:'Clerks cannot describe fee entry',b:'Yes — show a screen',s:'Reacting reveals needs'},
  {e:'🌾',f:'Farmers have low digital literacy',b:'Yes — test usability',s:'Use real users'},
  {e:'🎓',f:'Online exam form for 1,800 students',b:'Yes — test the flow',s:'Errors are costly at scale'},
  {e:'📊',f:'Principal wants “useful numbers”',b:'Yes — mock up a dashboard',s:'Make vague needs concrete'},
  {e:'📐',f:'NRB interest formula',b:'Less useful',s:'Logic is fixed by rule'},
  {e:'🗄️',f:'Nightly database backup job',b:'No',s:'No user interface; clear needs'}],
 punch:'Best fit: uncertain needs + important user interface.',
 say:['Ask students to guess before each card is flipped.','Prototyping helps with fee-entry screens, mobile apps for farmers with low digital literacy, online exam-form flows, and vague dashboards.','It is less useful for fixed-rule calculations, nightly backups, and back-end batch payroll where correctness matters more than look and feel.','Prototyping shines where requirements are uncertain and the user interface matters. It adds little for stable, rule-defined, back-end logic.'],
 script:[
  'Before flipping each card, ask the class: would a prototype help here? Let them guess.',
  'Yes for the fee-entry screen. If clerks cannot describe the screen, a model lets them react. Yes for a mobile app for farmers with low digital literacy, because real users need to test whether it is usable.',
  'Yes for the online exam-form flow for 1,800 students, because mistakes in the flow can affect many students. A dashboard for a principal is also a good case when the request is simply “show me useful numbers.”',
  'Now compare the other cases. The NRB interest formula is already fixed by a rule, so a visual prototype adds less. A nightly database backup has no user interface, and its requirements are clear. The same applies to a large back-end batch payroll run.',
  'The rule is simple: prototyping is most useful when requirements are uncertain and the user interface matters. It adds little for stable, rule-defined back-end logic.']},

{type:'myth',title:'Myth buster',chap:'1 · Prototyping',cc:'c1',min:0.5,
 myth:'A prototype is the first version of the product.',
 fact:'Not always. It may be a quick model with shortcuts, built to discover requirements.',
 say:['A prototype may use fake data and may have no security or error handling.','Shipping it as-is creates a fragile system unless it was planned as an evolutionary prototype.'],
 script:[
  'A common misunderstanding is that every prototype is simply the first version of the final product. That is not true.',
  'A prototype may be a quick model with shortcuts. It may have no security, fake data and no error handling. It is meant to help us discover requirements. Shipping that model as-is creates a fragile system, unless the team planned it as an evolutionary prototype.']},

{type:'exam',title:'Exam line',chap:'1 · Prototyping',cc:'c1',min:0.5,
 q:'Define prototyping. State its uses.',
 a:'Prototyping is an **iterative approach** in which a quick working model is built, shown to users, and repeatedly refined from their feedback. It uncovers **real requirements early**, increases user involvement, and reduces the risk of building the wrong system. It is most useful when **requirements are unclear** and the **user interface is important**.',
 say:['Ask students to note the model answer.'],
 script:['For an exam, define prototyping as an iterative approach: build a quick working model, show it to users and refine it from their feedback. Then state its value: it discovers requirements early, increases user involvement and reduces the risk of building the wrong system. It is most useful when requirements are unclear and the user interface matters.']},

/* ================= CONCEPT 2 — PROTOTYPE TYPES (7 min) ================= */
{type:'big',title:'Two prototypes. Two different futures.',chap:'2 · Prototype types',cc:'c2',min:0.5,reveal:true,
 lines:['Throwaway = learn, then discard.',{t:'Evolutionary = improve it into the product.',small:true}],
 say:['Introduce the key difference: one is a learning tool that is discarded; the other grows into the final system.'],
 script:['There are two important types. A throwaway prototype helps us learn and is then discarded. An evolutionary prototype is built carefully and improved until it becomes the final system. Do not mix these two plans.']},

{type:'table',title:'Throwaway or evolutionary?',chap:'2 · Prototype types',cc:'c2',min:1.5,
 head:['Dimension','Throwaway','Evolutionary'],
 rows:[
  ['Purpose','Discover requirements','Grow into final system'],
  ['After use','Discarded','Refined and delivered'],
  ['Build quality','Quick shortcuts allowed','Production quality'],
  ['Tools','Figma, paper, quick code','Real framework + database'],
  ['Best when','Needs very unclear','Needs partly clear and growing'],
  ['Main risk','Users expect it is finished','Messy structure from changes'],
  ['SIS example','Figma screen mock-ups','Real fee module refined'] ],
 say:['Compare each row, especially what happens after use and the main risk.','Throwaway prototypes are quick and cheap requirements tools. Evolutionary prototypes must be built on solid foundations because they become the real system.'],
 script:[
  'Let us compare the two types row by row. A throwaway prototype is made to discover and validate requirements. After that, it is discarded. An evolutionary prototype is intended to grow into the final system.',
  'For a throwaway model, quick work and shortcuts are acceptable because it will not be delivered. An evolutionary prototype must have production quality from the beginning because the team will keep improving it.',
  'Figma, Balsamiq, paper and quick code can be used for throwaway work. An evolutionary prototype uses the real framework and database.',
  'Throwaway is useful when requirements are very unclear. Evolutionary is useful when requirements are partly clear and are expected to grow.',
  'The main risk is different. Users may think a throwaway model is almost finished. An evolutionary system may develop a messy structure after constant changes.',
  'In our SIS, Figma fee and result mock-ups are throwaway. The real fee module, built in Laravel and improved every two weeks, is evolutionary.',
  'Remember: the main difference is not how the screen looks. It is what the team intends to do with the prototype after learning from it.']},

{type:'scene',title:'“It looks finished. Launch it!”',chap:'2 · Prototype types',cc:'c2',min:1.5,auto:3000,
 actors:{
  principal:{x:260,y:520,color:C.coral,mood:'happy',pose:'point',acc:'tie',label:'Principal'},
  analyst:{x:1120,y:520,color:C.blue,mood:'happy',pose:'hands',acc:'glasses',label:'Analyst'},
  mock:{kind:'emoji',e:'🖥️',x:720,y:470,size:130,label:'Figma mock-up'},
  missing:{kind:'text',e:'No database · no security',x:800,y:70,size:36,color:'#C62828',hidden:true},
  pay:{kind:'text',e:'No payment link',x:800,y:125,size:36,color:'#C62828',hidden:true}},
 beats:[
  {cap:'The principal sees the Figma mock-up.',do:[['show','mock'],['say','principal','This looks finished!']]},
  {cap:'The principal asks to launch it.',do:[['say','principal','Let us launch it now!'],['mood','analyst','worried']]},
  {cap:'The analyst explains what is missing.',do:[['show','missing'],['show','pay'],['say','analyst','It is only a model.']]},
  {cap:'The team must build the real system properly.',do:[['pose','analyst','point'],['mood','principal','confused']]}],
 say:['The SIS team first uses Figma mock-ups of every screen as throwaway prototypes. They are discarded once the specification is signed.','The real fee module is then built in Laravel and improved every two weeks as an evolutionary prototype.','When the principal asks to launch the finished-looking mock-up, the analyst explains that it has no database, security or payment link behind it.'],
 script:[
  'In the SIS project, the team has shown the principal a Figma mock-up. It looks like a complete fee screen, but it is only a throwaway model.',
  'The principal says, “It looks finished. Let us launch it now.” This is a realistic danger: a good-looking prototype can create the wrong expectation.',
  'The analyst explains that the mock-up has no database, no security and no payment link. It shows the idea of the screen, not a working fee system.',
  'The team must first complete the specification, discard the throwaway mock-up, and build the real fee module properly. That real module can then be improved as an evolutionary prototype.']},

{type:'sort',title:'Which prototype type?',chap:'2 · Prototype types',cc:'c2',min:1.5,ask:'LEARN or GROW? 🤔',
 q:'Call out “THROWAWAY” or “EVOLUTIONARY”.',
 bins:[{id:'t',t:'🗑️ Throwaway',c:'#854F0B'},{id:'e',t:'🏗️ Evolutionary',c:'#0F6E56'}],
 items:[
  {t:'Figma screen, then discard',bin:'t',w:'Requirements tool'},
  {t:'Laravel fee module improved',bin:'e',w:'Becomes final system'},
  {t:'Paper sketch for user reaction',bin:'t',w:'Quick learning model'},
  {t:'Real database from the start',bin:'e',w:'Solid foundation'},
  {t:'Fake data and shortcuts',bin:'t',w:'Not for production'},
  {t:'Refine every two weeks',bin:'e',w:'Continues to grow'}],
 say:['Students call out the type before each item is sorted.','Stress the rule: decide which type you are building before you start, and tell users.'],
 script:[
  'We will classify six examples. Ask students to call out “throwaway” or “evolutionary” before each item moves.',
  'A Figma screen that will be discarded is throwaway. A Laravel fee module that is improved into the final system is evolutionary.',
  'A paper sketch used only to get reactions is throwaway. A real database built from the beginning is part of an evolutionary approach.',
  'Fake data and shortcuts point to throwaway. Refining the same system every two weeks points to evolutionary.',
  'The important management rule is to decide which type you are building before you start, and explain that decision to users.']},

{type:'myth',title:'Myth buster',chap:'2 · Prototype types',cc:'c2',min:0.5,
 myth:'Every prototype eventually becomes the final product.',
 fact:'Only an evolutionary prototype does. Throwaway models are discarded.',
 say:['Keeping a throwaway prototype because it “already works” can produce an insecure, unmaintainable system.','The throwaway risk is user expectation; the evolutionary risk is messy code structure.'],
 script:[
  'Not every prototype becomes the final product. Only an evolutionary prototype is intended to do that.',
  'A throwaway prototype is a learning tool and must be discarded. Keeping it because it “already works” can leave the organisation with an insecure and unmaintainable system.',
  'Remember the two main risks: users may expect a throwaway model to be finished, while constant changes may make an evolutionary system messy.']},

{type:'exam',title:'Exam line',chap:'2 · Prototype types',cc:'c2',min:0.5,
 q:'Differentiate throwaway and evolutionary prototyping.',
 a:'A **throwaway (exploratory) prototype** is built quickly, with shortcuts, solely to discover and validate requirements, and is then discarded before the real system is built. An **evolutionary prototype** is built to production quality and refined iteratively into the final system. The type should be **chosen at the start**, because treating a throwaway prototype as the product is a major risk.',
 say:['Students should copy the contrast and the warning about choosing the type up front.'],
 script:['For this comparison question, explain both types clearly. A throwaway prototype is quick, may use shortcuts, helps discover requirements and is then discarded. An evolutionary prototype is built to production quality and improved into the final system. Finish with the important rule: choose the type at the start.']},

/* ================= CONCEPT 3 — SPIRAL MODEL (8 min) ================= */
{type:'reveal',title:'Why do projects use a spiral?',chap:'3 · Spiral model',cc:'c3',min:1,
 q:'Before spending heavily, what should a team ask?',
 items:[{e:'🎯',t:'What is our goal?',s:'Objectives and limits'},{e:'⚠️',t:'What could go wrong?',s:'Identify and reduce risk'},{e:'🧪',t:'Can we test it?',s:'Develop and verify'},{e:'🗓️',t:'Should we continue?',s:'Review and plan next'}],
 punch:'Biggest risk first — before big spending.',
 say:['DEFINITION (word for word): The spiral model, proposed by Barry Boehm (1988), is a risk-driven iterative model. Development proceeds in loops; each loop passes through four quadrants — set objectives, identify and resolve risks, develop and test, plan the next loop — so that the biggest risks are tackled first, before much money is spent.','The one-line summary is: spiral = waterfall’s phases + prototyping’s loops + explicit risk analysis.'],
 script:[
  'The spiral model is a risk-driven iterative model proposed by Barry Boehm in 1988. “Iterative” means development moves through repeated loops. “Risk-driven” means the team chooses work by looking at what could cause the project to fail.',
  'Each loop has four quadrants: set objectives, identify and resolve risks, develop and test, and plan the next loop.',
  'The purpose is to tackle the biggest risks before the project spends a large amount of money. A team may use a prototype or simulation to understand a risk.',
  'A useful memory line is this: the spiral combines waterfall phases, prototyping loops and explicit risk analysis. The risk analysis is what makes it distinctive.']},

{type:'cycle',title:'The four spiral quadrants',chap:'3 · Spiral model',cc:'c3',min:1.5,
 items:[{t:'1 · Objectives',s:'Goals, alternatives, constraints'},{t:'2 · Risk analysis',s:'Identify and resolve risks'},{t:'3 · Develop & test',s:'Build and verify'},{t:'4 · Plan next',s:'Client review and next loop'}],
 center:'Risk-driven<br>iteration',open:false,
 say:['Quadrant 1: determine objectives, alternatives and constraints for this loop.','Quadrant 2: identify and resolve risks, often with a prototype or simulation.','Quadrant 3: develop and verify this loop’s product — it may be a concept, requirements, design or code.','Quadrant 4: review with the client and plan the next loop. Continue only if the risks are acceptable.'],
 script:[
  'Quadrant one sets the objectives for this loop. The team decides what it wants to achieve, what alternatives exist and what constraints must be respected.',
  'Quadrant two is risk analysis. The team asks what could make the work fail and how to reduce that risk. A small prototype or simulation may help.',
  'Quadrant three is development and testing. The team builds and verifies the product for this loop. That product could be a concept, requirements, a design or actual code.',
  'Quadrant four is the client review. The team discusses what it learned and plans the next loop. It continues only when the risks are acceptable.',
  'The four quadrants repeat, but the work in each loop depends on the risks and objectives at that stage.']},

{type:'diagram',title:'A risk check before the build',chap:'3 · Spiral model',cc:'c3',min:1.5,
 nodes:[
  {id:'goal',x:230,y:300,w:220,h:100,t:'Objectives',s:'Goal + limits',c:'#185FA5',shape:'box'},
  {id:'risk',x:560,y:300,w:230,h:100,t:'Risk analysis',s:'Biggest risk first',c:'#993C1D',shape:'box'},
  {id:'build',x:900,y:300,w:230,h:100,t:'Develop & test',s:'Verify this loop',c:'#0F6E56',shape:'box'},
  {id:'review',x:1240,y:300,w:230,h:100,t:'Client review',s:'Plan next loop',c:'#5B3FA0',shape:'box'}],
 edges:[
  {f:'goal',t:'risk',label:'what could fail?',c:'#55606B'},
  {f:'risk',t:'build',label:'reduce the risk',c:'#55606B'},
  {f:'build',t:'review',label:'show the result',c:'#55606B'},
  {f:'review',t:'goal',label:'next loop',curve:-110,c:'#55606B'}],
 steps:[['goal'],['goal>risk','risk'],['risk>build','build'],['build>review','review'],['review>goal']],
 note:'Every loop ends with a review and a decision',
 say:['Use the diagram to show that the work is not simply four stages completed once. The review informs the next loop.','The second quadrant is the defining feature: explicit risk analysis in every loop.','The project can be stopped if risks are too high.'],
 script:[
  'This diagram shows the order. First the team sets a goal and limits for the current loop.',
  'Next it studies the biggest risk. This step is not optional or hidden; risk analysis is an explicit part of every loop.',
  'The team then develops and tests something that helps address the risk or meet the loop objective.',
  'The client reviews the result. The team uses that review to plan the next loop.',
  'The arrow returns to a new set of objectives. This is not simply waterfall repeated several times. The team chooses each loop based on the biggest remaining risk, and it can stop if the risks are too high.']},

{type:'scene',title:'Can the old machines connect?',chap:'3 · Spiral model',cc:'c3',min:1.5,auto:3000,
 actors:{
  principal:{x:250,y:520,color:C.coral,mood:'worried',pose:'think',acc:'tie',label:'Principal'},
  analyst:{x:1120,y:520,color:C.blue,mood:'happy',pose:'point',acc:'glasses',label:'Analyst'},
  machine:{kind:'emoji',e:'🕒',x:720,y:470,size:130,label:'Old attendance machine'},
  risk:{kind:'text',e:'Will all 3 machines connect?',x:800,y:70,size:38,color:'#C62828',hidden:true},
  test:{kind:'text',e:'Test one machine first',x:800,y:125,size:38,color:'#0F6E56',hidden:true}},
 beats:[
  {cap:'The college is considering an SIS project.',do:[['say','principal','Before we spend NPR 28 lakh…']]},
  {cap:'The college has three old biometric machines.',do:[['show','machine'],['show','risk']]},
  {cap:'The first spiral loop tests one machine.',do:[['show','test'],['say','analyst','Let us test one first.']]},
  {cap:'Two machines work. The oldest does not.',do:[['say','analyst','Two work; one does not.'],['mood','principal','shocked']]},
  {cap:'The next loop plans a CSV import.',do:[['say','analyst','Plan CSV import for the oldest.'],['mood','principal','happy']]}],
 say:['Before committing NPR 28 lakh, the college wants to know whether three old biometric attendance machines can feed data into the new SIS.','Spiral loop 1 tests the risk with a small prototype connecting one machine. Two machines work; the oldest does not.','Loop 2 plans a CSV import for the oldest machine. The big risk is resolved for a fraction of the budget.'],
 script:[
  'Imagine Model College is considering an SIS project and may commit NPR 28 lakh. Before spending that amount, the college needs to know whether its three old biometric attendance machines can send data to the new system.',
  'The team does not build the whole SIS first. In the first spiral loop, it tests the risky connection using a small prototype with one machine.',
  'The test shows that two machines work, but the oldest one does not. The team has discovered an important problem early.',
  'In the next loop, the team plans a CSV import for the oldest machine. It has reduced the risk before spending the full project budget.']},

{type:'myth',title:'Myth buster',chap:'3 · Spiral model',cc:'c3',min:0.5,
 myth:'Spiral is just waterfall repeated several times.',
 fact:'Its defining feature is explicit risk analysis in every loop.',
 say:['Each loop attacks the biggest remaining risk, and the project can be stopped if risks are too high.'],
 script:['Spiral is not just waterfall repeated. Its defining feature is explicit risk analysis in every loop. Each loop is chosen to attack the biggest remaining risk. If the risks are too high, the project can be stopped.']},

{type:'exam',title:'Exam line',chap:'3 · Spiral model',cc:'c3',min:0.5,
 q:'Explain the spiral model and its four quadrants.',
 a:'The **spiral model (Boehm, 1988)** is a **risk-driven iterative model**. Each loop has four quadrants: (1) determine objectives, alternatives and constraints; (2) identify and resolve risks, often using prototypes; (3) develop and verify the loop’s product; and (4) review with the client and plan the next loop. It suits **large, complex, high-risk projects**, but requires risk-assessment expertise and adds management overhead.',
 say:['The model answer includes the author, year, four quadrants, suitability and limitation.'],
 script:['For an exam answer, begin with the author and year: Barry Boehm, 1988. Call it a risk-driven iterative model. Then explain the four quadrants in order: objectives and constraints; risk identification and resolution; development and testing; client review and planning the next loop. Finally, state that it suits large, complex, high-risk projects, but needs risk-assessment expertise and adds management overhead.']},

/* ================= CONCEPT 4 — SPIRAL SIS EXAMPLE (6 min) ================= */
{type:'table',title:'The SIS grows loop by loop',chap:'4 · Worked example',cc:'c4',min:2,
 head:['Loop','Main risk / objective','Output'],
 rows:[
  ['1 · Feasibility','Is SIS worth it? Staff change; cost','Concept + feasibility study'],
  ['2 · Payment','eSewa/Khalti integration','Tested payment prototype'],
  ['3 · Requirements','Result rules misunderstood','Requirements + design specs'],
  ['4 · Build','Migration errors; result-day load','Working, migrated, load-tested SIS'],
  ['5 · Later','Will students use mobile app?','Prototype for 100 students'] ],
 say:['Each loop produces something more complete: concept, tested risky piece, requirements and design, then the full system.','Early loops are small and cheap; they buy information. Later loops are larger; they buy finished software.','Cost and completeness grow outward. The project can stop at any review if risk is too high or value too low.','Loop 5 shows that the spiral can continue after release and can stop if uptake is too low.'],
 script:[
  'Let us follow the SIS through its loops. In loop one, the college asks whether an SIS is worth building. The risks include staff refusing change and the cost being too high. The output is a concept and feasibility study, followed by a go decision.',
  'Loop two focuses on online fee payment. The risk is that eSewa or Khalti integration may fail. The team produces a tested payment prototype and reviews it.',
  'Loop three develops full requirements and design. One major risk is misunderstanding the result rules. The output is requirements and design specifications, including screen prototypes.',
  'Loop four builds and deploys the system. The risks include data migration errors and heavy result-day traffic. The output is a working SIS with migrated data and load testing completed.',
  'A later fifth loop may explore a student mobile app. The team tests a prototype with 100 students and then decides whether to continue.',
  'Notice the pattern: early loops are small and cheap and mainly buy information. Later loops become larger and produce more complete software. Each review can approve the next step or stop the project.']},

{type:'cards',title:'Which risk should this loop reduce?',chap:'4 · Worked example',cc:'c4',cols:3,min:1.5,
 cards:[
  {e:'📊',f:'Principal unsure about dashboard',b:'UI prototype + review',s:'Unclear requirements'},
  {e:'🔌',f:'First use of a payment API',b:'Small integration prototype',s:'Unproven technology'},
  {e:'🎓',f:'1,800 students log in on result day',b:'Load test / simulation',s:'Performance'},
  {e:'💰',f:'Budget fixed by committee',b:'Estimate each loop; stop if over',s:'Cost overrun'},
  {e:'📁',f:'Old Excel data has duplicates',b:'Trial migration on one batch',s:'Data quality'},
  {e:'👥',f:'Clerks prefer Excel',b:'Involve clerks in every review',s:'User rejection'}],
 punch:'Reduce risk cheaply before the expensive build.',
 say:['Ask students to guess the risk-reduction action before flipping each card.','The examples cover unclear requirements, unproven technology, performance, cost overrun, user rejection and data quality.','Each risk is reduced with something small and cheap before the expensive build: a prototype, test, trial migration or review.'],
 script:[
  'For each situation, ask the class what small action could reduce the risk before the team commits to the full build.',
  'If the principal is unsure about the dashboard, show a user-interface prototype and review it. If the payment API is new to the team, build a small integration prototype.',
  'If 1,800 students may log in on result day, run a load test or simulation. If the budget is fixed, estimate the cost of each loop and stop if the project goes over the limit.',
  'If clerks prefer Excel, involve them in every loop review. If old Excel data contains duplicates, test migration on one batch first.',
  'The shared idea is to reduce each risk with a small and relatively cheap action before the expensive build.']},

{type:'myth',title:'Myth buster',chap:'4 · Worked example',cc:'c4',min:0.5,
 myth:'A spiral project must have exactly four loops.',
 fact:'The number of loops is not fixed. It depends on the risks.',
 say:['Small, low-risk projects may need one or two loops; large, risky projects may need many more.','The spiral can continue after release, or stop when risk is too high or value too low.'],
 script:[
  'The four quadrants are repeated in each loop, but that does not mean the project has exactly four loops.',
  'The number of loops depends on the risks. A small, low-risk project may need one or two loops. A large, risky project may need many more. The spiral may continue after release, or stop when the risk is too high or the value is too low.']},

{type:'exam',title:'Exam line',chap:'4 · Worked example',cc:'c4',min:0.5,
 q:'How does a spiral project become more complete over time?',
 a:'Early loops are **small and cheap** and resolve major risks such as feasibility, unproven technology and unclear requirements. Later loops build and deploy the full system. Each loop ends with a **client review** and a decision to continue or stop. In the SIS, loops move from concept and feasibility, to payment integration, to requirements and design, and finally to build and deployment.',
 say:['Emphasise the movement from early risk-reduction loops to later full-system loops.'],
 script:['Explain that early loops are small and cheap. They reduce the biggest risks, such as feasibility, new technology or unclear requirements. Later loops build and deploy the full system. Every loop ends with a client review and a go-or-stop decision. Use the SIS sequence: feasibility, payment integration, requirements and design, then build and deployment.']},

/* ================= ACTIVITY (5 min) ================= */
{type:'timer',title:'Pair activity · Paper prototype',chap:'Activity',cc:'c5',min:5,secs:180,label:'3 min sketch + 2 min share',
 task:[
  {e:'✏️',t:'Analyst: sketch a fee-entry screen on paper'},
  {e:'🧾',t:'Accountant: react — what is missing or confusing?'},
  {e:'🔁',t:'Switch roles; list the new requirements'}],
 say:['In pairs, one student is the analyst and one is the accountant. Give them 3 minutes to sketch and react.','Typical discoveries: scholarship or discount, cash/eSewa/Khalti/bank payment method, BS date, partial payments, receipt printing, and late-payment fine.','Use the final 2 minutes for groups to share how many requirements the sketch uncovered. This is throwaway prototyping in miniature.'],
 script:[
  'Now we will try a small prototype activity. Work in pairs. One person is the systems analyst and the other is the accountant. The analyst has three minutes to sketch a fee-entry screen on paper.',
  'The accountant should react out loud. Ask: what is missing? What is confusing? Do not worry about making the drawing beautiful. We want to discover requirements.',
  'After the sketch, switch roles if time allows. The analyst should write down every new requirement discovered.',
  'Typical discoveries include a scholarship or discount field, payment method such as cash, eSewa, Khalti or bank, the BS date, partial payments, receipt printing and a late-payment fine.',
  'Use the final two minutes to hear a few examples. Ask how many requirements a three-minute sketch uncovered. This is throwaway prototyping in miniature.']},

/* ================= QUIZ + DISCUSSION (5 min) ================= */
{type:'poll',title:'Quick check 1',chap:'Quiz',cc:'c5',min:1,
 q:'A Figma mock-up discarded after sign-off is…',
 opts:['Evolutionary','Throwaway','Spiral loop','Increment'],
 ans:1,why:'It was built to learn requirements and is then discarded.',
 say:['Ask students to vote before revealing.','Explain that a throwaway prototype is a requirements tool, not the final product.'],
 script:[
  'Ask students to choose an answer before revealing it. A Figma mock-up that is discarded after the requirements are signed is a throwaway prototype.',
  'Why? It was built to help the team learn and validate requirements. It is then discarded before the real system is built.']},

{type:'poll',title:'Quick check 2',chap:'Quiz',cc:'c5',min:1,
 q:'What defines the spiral model?',
 opts:['No documentation','One pass through phases','Risk analysis in every loop','Daily meetings'],
 ans:2,why:'Each loop identifies and resolves risks before development.',
 say:['Ask students to vote before revealing.','The second quadrant explicitly identifies and resolves risks.'],
 script:[
  'Ask students to vote. The defining feature of the spiral model is explicit risk analysis in every loop.',
  'The second quadrant identifies and resolves risks before the team develops and tests the product. That is what makes the spiral risk-driven.']},

{type:'poll',title:'Quick check 3',chap:'Quiz',cc:'c5',min:1,
 q:'Who proposed the spiral model?',
 opts:['Kent Beck','Barry Boehm','Winston Royce','Ken Schwaber'],
 ans:1,why:'Barry Boehm proposed the spiral model in 1988.',
 say:['Ask students to vote before revealing.','Boehm proposed the spiral model in 1988.'],
 script:[
  'Ask students to select the person who proposed the spiral model. The correct answer is Barry Boehm.',
  'The spiral model was proposed by Barry Boehm in 1988. Remember the name and year together.']},

{type:'big',title:'Discuss',chap:'Quiz',cc:'c5',min:2,emoji:'💬',reveal:true,
 lines:['A prototype looks finished.',{t:'What can go wrong if users think it is ready to launch?',small:true}],
 say:['Let two or three students answer before revealing.','Draw out the risk: users may expect a throwaway model to be the final system; shortcuts may mean no security, real database, payment link or error handling.'],
 script:[
  'Ask the class: “What is the risk of showing users a prototype that looks finished?” Give them time to discuss with a neighbour, then hear two or three answers.',
  'The main risk is that users may believe the throwaway model is ready to launch. But it may contain shortcuts, fake data and no security, error handling, database or payment link. The analyst must explain clearly whether the model is throwaway or evolutionary.']},

/* ================= REAL LIFE + SUMMARY (5 min) ================= */
{type:'big',title:'Why this matters outside class',chap:'Real life',cc:'c5',min:3,emoji:'🏥',reveal:true,
 lines:['Show a sketch in week two.',{t:'Ask “what could kill this project?” before each step.',small:true},
        'Find expensive surprises while they are still cheap.'],
 say:['Showing a sketch in week two is a cheap requirements tool.','Asking what could kill the project before each step helps large Nepali projects — hospital systems, payment integrations and government portals — avoid expensive surprises.'],
 script:[
  'These ideas matter beyond a college project. A sketch shown in week two can be one of the cheapest ways to discover what users really need.',
  'The spiral model adds another useful habit: before each major step, ask what could kill the project. Is the technology unproven? Is the data unreliable? Will users reject the system? Can it handle the expected load?',
  'For large Nepali projects such as hospital systems, payment integrations and government portals, finding these problems early can prevent expensive surprises later.']},

{type:'reveal',title:'Take these three ideas home',chap:'Summary',cc:'c5',min:2,cols:3,
 items:[
  {e:'🧩',t:'Prototype',s:'Build, show, revise'},
  {e:'🗑️',t:'Choose the type',s:'Throwaway or evolutionary'},
  {e:'🌀',t:'Spiral',s:'Objectives → risk → build → plan'}],
 punch:'Next S6: Agile — Scrum, XP, and choosing a model.',
 say:['Recap: prototyping uses a quick model and user feedback to discover requirements.','Throwaway prototypes are discarded learning tools; evolutionary prototypes grow into the product. Decide the type up front.','The spiral model repeats objectives, risk analysis, development and testing, and planning. It tackles the biggest risk first.','Next session: agile methodologies, including Scrum and XP, and how to choose the right model.'],
 script:[
  'Let us finish with three takeaways. First, prototyping means building a quick model, showing it to users and revising it from their feedback.',
  'Second, throwaway prototypes are learning tools that are discarded. Evolutionary prototypes are built carefully and grow into the final product. Decide which type you are making before you start.',
  'Third, the spiral model repeats four activities: set objectives, analyse and resolve risks, develop and test, and plan the next loop. It tackles the biggest risk first.',
  'In our next session, S6, we will study agile methodologies such as Scrum and XP, and how to choose the right development model for a project.']}
]};
"""
path = Path("u1_s5.js")
path.write_text(content, encoding="utf-8")
print(f"Created {path} ({len(content.splitlines())} lines, {path.stat().st_size} bytes)")
