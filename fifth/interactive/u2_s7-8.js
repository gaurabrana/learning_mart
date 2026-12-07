/* IT 242 · Unit 2 · S7 + S8 — Project management, WBS & scheduling (50 min). Source: Unit 2 session material, S7 + S8. */
const C=window.COL||{navy:'#0C2B4A',blue:'#185FA5',teal:'#0F6E56',amber:'#854F0B',coral:'#993C1D',green:'#1E8E3E',purple:'#5B3FA0'};
window.DECK={
  "meta": {
    "id": "it242-u2-s7-8",
    "title": "IT 242 · U2 S7 + S8 — Plan the work. See the path.",
    "short": "IT 242 · Unit 2 · S7 + S8",
    "sub": "Project management, WBS & scheduling · 50 min",
    "min": 50
  },
  "slides": [
    {
      "type": "title",
      "kicker": "IT 242 · S7 + S8",
      "title": "Plan the work.<br>See the path.",
      "sub": "Project management → WBS → schedules",
      "emoji": "🧭",
      "min": 0.29,
      "say": [
        "Today combines the project-management foundations from S7 with the work breakdown and scheduling tools from S8."
      ],
      "script": [
        "Today we connect two questions. First: how do we manage a project so it delivers what was agreed? Second: how do we break that project into work people can estimate, own and schedule? We will use the Model College Student Information System throughout."
      ]
    },
    {
      "type": "scene",
      "title": "“Build the SIS” is not a plan",
      "chap": "Hook",
      "cc": "c4",
      "min": 1.16,
      "auto": 3000,
      "actors": {
        "principal": {
          "x": 260,
          "y": 520,
          "color": "#993C1D",
          "mood": "worried",
          "pose": "point",
          "acc": "tie",
          "label": "Principal"
        },
        "pm": {
          "x": 1120,
          "y": 520,
          "color": "#185FA5",
          "mood": "confused",
          "pose": "think",
          "acc": "glasses",
          "label": "Project manager"
        },
        "cloud": {
          "kind": "text",
          "e": "BUILD THE SIS",
          "x": 800,
          "y": 70,
          "size": 40,
          "color": "#C62828"
        },
        "tasks": {
          "kind": "text",
          "e": "Database · fees · testing · training",
          "x": 800,
          "y": 125,
          "size": 34,
          "color": "#185FA5",
          "hidden": true
        },
        "records": {
          "kind": "emoji",
          "e": "📊",
          "x": 720,
          "y": 470,
          "size": 120,
          "label": "1,800 records"
        }
      },
      "beats": [
        {
          "cap": "The principal gives the team a broad instruction.",
          "do": [
            [
              "say",
              "principal",
              "Build the SIS."
            ]
          ]
        },
        {
          "cap": "The project manager cannot estimate a vague instruction.",
          "do": [
            [
              "say",
              "pm",
              "What work is included?"
            ],
            [
              "mood",
              "pm",
              "confused"
            ]
          ]
        },
        {
          "cap": "The work becomes visible as separate deliverables.",
          "do": [
            [
              "show",
              "tasks"
            ],
            [
              "show",
              "records"
            ],
            [
              "say",
              "pm",
              "Now we can assign work."
            ]
          ]
        },
        {
          "cap": "The broad goal can become a managed plan.",
          "do": [
            [
              "pose",
              "pm",
              "point"
            ],
            [
              "mood",
              "principal",
              "happy"
            ],
            [
              "say",
              "principal",
              "Show me the schedule."
            ]
          ]
        }
      ],
      "say": [
        "Use one hook for the whole merged class. “Build the SIS” is too broad to estimate, assign or track.",
        "Students may call out database, fee screen, testing, training and eSewa. The cloud has no order, owners or dates.",
        "S7 gives the project and management framework. S8 turns the work into a tree, activities and schedule views."
      ],
      "script": [
        "Imagine the principal tells a software company, “Build the SIS.” That sounds like a clear goal, but ask the class: can the project manager estimate that sentence or assign it to one person? Pause for a few answers.",
        "The project manager asks, “What work is included?” The problem is not that the team is unwilling to work. The instruction is too broad to estimate, assign or track.",
        "Students, call out what “Build the SIS” contains. We might hear database, fee screen, testing, training the clerks and eSewa. Importing 1,800 student records is another concrete piece. The cloud has no order, owners or dates yet.",
        "That is our journey today. S7 explains how to manage the project; S8 breaks the work down and draws its timing and dependencies. The project manager can then ask a useful question: “Is work package 4.3 done?” rather than “How is the software going?”"
      ]
    },
    {
      "type": "reveal",
      "title": "Today’s route",
      "chap": "Agenda",
      "cc": "c5",
      "cols": 4,
      "min": 0.29,
      "q": "How do we move from a goal to a controlled schedule?",
      "items": [
        {
          "e": "🎯",
          "t": "Project control",
          "s": "Scope, time, cost, PM"
        },
        {
          "e": "🧭",
          "t": "Four phases",
          "s": "Initiate to close"
        },
        {
          "e": "🌳",
          "t": "Break down work",
          "s": "WBS and packages"
        },
        {
          "e": "📅",
          "t": "Build the schedule",
          "s": "Activities, Gantt, network"
        }
      ],
      "punch": "S7 manages the project; S8 makes its work schedulable.",
      "say": [
        "Introduce the four stops and the connection between sessions."
      ],
      "script": [
        "Here is the route. First, define a project and the triple constraint, then understand the project manager’s role.",
        "Next, we follow the four project-management phases: initiating, planning, executing and closing down.",
        "Then S8 begins: the work breakdown structure turns the whole project into deliverables and work packages.",
        "Finally, activities and dependencies become two schedule views: the Gantt chart and the network diagram.",
        "Keep the connection in mind: S7 tells us how to manage the project; S8 gives us the structure and logic needed to plan its work.",
        "S7 manages the project; S8 makes its work schedulable."
      ]
    },
    {
      "type": "reveal",
      "title": "Project or routine operation?",
      "chap": "1 · Project basics",
      "cc": "c1",
      "min": 0.87,
      "cols": 3,
      "q": "What makes work a project?",
      "items": [
        {
          "e": "⏳",
          "t": "Temporary",
          "s": "Clear start and end"
        },
        {
          "e": "✨",
          "t": "Unique result",
          "s": "Something new is produced"
        },
        {
          "e": "🎯",
          "t": "Clear goal",
          "s": "Related planned activities"
        }
      ],
      "punch": "Repeating work is an operation, not a project.",
      "say": [
        "DEFINITION (word for word): A project is a planned, temporary set of related activities with a clear start, end and goal, done to produce a unique result.",
        "Model College builds the SIS once; daily fee collection after go-live is an operation.",
        "A project needs a sponsor, manager, team, budget and agreed definition of done."
      ],
      "script": [
        "Ask: “Is collecting fees every semester a project, or is building the SIS a project?” Give students a moment to answer. A project is a planned, temporary set of related activities with a clear start, end and goal, done to produce a unique result.",
        "Temporary means it has a finish line. Model College’s SIS is built once; the project begins on 1 Shrawan 2083 and must finish by the end of Chaitra. Daily fee collection after go-live repeats, so it is an operation.",
        "A project creates a unique result. Migrating 1,800 Excel records happens once, while daily database backups are routine operations. A project needs a sponsor, a manager, a team, a budget and an agreed definition of “done”.",
        "Use this test: if work has a finish line and produces something new, it is a project. Routine fee collection, backups and payroll are operations. Treating operations as projects wastes effort re-planning the same work; treating projects as routine means nobody plans their end.",
        "Repeating work is an operation, not a project."
      ]
    },
    {
      "type": "reveal",
      "title": "The triple constraint",
      "chap": "1 · Project basics",
      "cc": "c1",
      "min": 0.87,
      "cols": 3,
      "q": "Which three corners are linked?",
      "items": [
        {
          "e": "📦",
          "t": "Scope",
          "s": "What is delivered"
        },
        {
          "e": "🗓️",
          "t": "Time",
          "s": "When it is delivered"
        },
        {
          "e": "💰",
          "t": "Cost",
          "s": "How much it costs"
        }
      ],
      "punch": "Quality sits in the middle.",
      "say": [
        "DEFINITION: Scope, time and cost are linked — change one and at least one other must move.",
        "SIS baseline: six modules, about 38 weeks and NPR 28 lakh.",
        "If all three corners are squeezed at once, quality silently gives way through skipped testing and bugs.",
        "Every change request is a triangle question: which corner pays for it?"
      ],
      "script": [
        "Ask students: “If the principal adds a module but refuses to change the date or budget, what happens?” Let them predict before revealing the three corners.",
        "Scope means what is delivered. The SIS has a fixed scope of six modules. Time means when it is delivered: about 38 weeks, from Shrawan to Chaitra 2083.",
        "Cost means how much it costs. The SIS baseline is NPR 28 lakh, one-time. These three corners are linked: change one and at least one other must move.",
        "Quality sits in the middle. If scope increases while time and cost stay fixed, the team may silently skip testing and release fee bugs. Every change request is a triangle question: which corner pays for it?",
        "Quality sits in the middle."
      ]
    },
    {
      "type": "exam",
      "title": "Exam line · Project & triple constraint",
      "chap": "1 · Project basics",
      "cc": "c1",
      "min": 0.29,
      "q": "Define a project and project management. Explain the triple constraint.",
      "a": "A **project** is a planned, temporary undertaking of related activities with a defined start, end and goal, producing a unique result. **Project management** is the controlled process of initiating, planning, executing and closing down a project so that it delivers the agreed scope on time and within budget. **Scope, time and cost** form the triple constraint: changing one forces a change in at least one other, or quality suffers.",
      "say": [
        "Ask students to identify the definition, triple constraint and quality consequence."
      ],
      "script": [
        "Exam question: define a project and project management, then explain the triple constraint. Give students a moment to identify the three parts their answer needs.",
        "The model answer defines a project as temporary, planned and unique, with a clear start, end and goal. Project management is the controlled process of initiating, planning, executing and closing down the project so that agreed scope is delivered on time and within budget. Scope, time and cost are linked; changing one forces another to move, or quality suffers."
      ]
    },
    {
      "type": "scene",
      "title": "The project manager coordinates",
      "chap": "2 · Project manager",
      "cc": "c2",
      "min": 0.87,
      "auto": 3000,
      "actors": {
        "pm": {
          "x": 260,
          "y": 520,
          "color": "#185FA5",
          "mood": "worried",
          "pose": "think",
          "acc": "glasses",
          "label": "Project manager"
        },
        "dev": {
          "x": 1120,
          "y": 520,
          "color": "#0F6E56",
          "mood": "neutral",
          "pose": "type",
          "label": "Developer"
        },
        "delay": {
          "kind": "text",
          "e": "eSewa approval · 3 weeks late",
          "x": 800,
          "y": 70,
          "size": 36,
          "color": "#C62828"
        },
        "plan": {
          "kind": "text",
          "e": "Tell principal · move work · log risk",
          "x": 800,
          "y": 125,
          "size": 34,
          "color": "#0F6E56",
          "hidden": true
        },
        "phone": {
          "kind": "emoji",
          "e": "📱",
          "x": 720,
          "y": 470,
          "size": 110,
          "label": "Payment API"
        }
      },
      "beats": [
        {
          "cap": "The PM discovers a delay in merchant approval.",
          "do": [
            [
              "show",
              "phone"
            ],
            [
              "show",
              "delay"
            ],
            [
              "say",
              "pm",
              "Approval is three weeks late."
            ]
          ]
        },
        {
          "cap": "The PM informs the principal early.",
          "do": [
            [
              "say",
              "pm",
              "I will inform the principal."
            ],
            [
              "pose",
              "pm",
              "point"
            ]
          ]
        },
        {
          "cap": "The team is redirected while the risk is logged.",
          "do": [
            [
              "show",
              "plan"
            ],
            [
              "say",
              "dev",
              "I can work on Exam."
            ]
          ]
        },
        {
          "cap": "The PM manages the change, not the code.",
          "do": [
            [
              "mood",
              "pm",
              "happy"
            ],
            [
              "say",
              "pm",
              "Sponsor chooses the trade-off."
            ]
          ]
        }
      ],
      "say": [
        "DEFINITION (word for word): The project manager is the person responsible for initiating, planning, executing and closing down a project. He or she plans the work, gets the resources, keeps the team moving, talks to the customer, and is accountable for delivering the scope on time and within budget.",
        "The PM coordinates the team and is accountable for the outcome, not for writing the code.",
        "Skills include leadership, management, customer relations, technical problem solving, conflict management, team management, risk and change management."
      ],
      "script": [
        "The Model College SIS depends on eSewa merchant approval. The project manager discovers that approval is three weeks late. Ask: should the PM quietly wait, or tell the principal?",
        "The PM informs the principal early. The project manager is responsible for initiating, planning, executing and closing down a project. He or she plans work, gets resources, keeps the team moving, talks to the customer and is accountable for delivering scope on time and within budget.",
        "The PM moves a developer to the Exam module while the approval is pending and logs the risk. The PM does not need to write the payment code to manage the project.",
        "When the principal later asks for SMS alerts, the PM prepares a change request showing “plus two weeks or plus NPR 1.5 lakh” and lets the sponsor choose. The PM is accountable for the outcome, not for writing the code."
      ]
    },
    {
      "type": "exam",
      "title": "Exam line · Project manager",
      "chap": "2 · Project manager",
      "cc": "c2",
      "min": 0.29,
      "q": "Explain the role and skills of a project manager.",
      "a": "A **project manager** is responsible for initiating, planning, executing and closing down a project, and accountable for delivering its scope on time and within budget. The role needs **leadership, resource management, customer relations, technical problem-solving, conflict and team management, and risk and change management** skills. The PM coordinates analysts, developers and users rather than doing all the technical work.",
      "say": [
        "Emphasise accountability, coordination and management skills."
      ],
      "script": [
        "Ask students: “Does the best programmer automatically make the best project manager?” Take one or two answers.",
        "The model answer says the PM is responsible for all four project-management phases and is accountable for scope, time and budget. The PM needs leadership, resource management, customer relations, technical problem-solving, conflict and team management, plus risk and change management. The PM coordinates the specialists rather than doing all their technical work."
      ]
    },
    {
      "type": "cycle",
      "title": "Four phases of project management",
      "chap": "3 · Four phases",
      "cc": "c3",
      "min": 0.87,
      "items": [
        {
          "t": "1 · Initiating",
          "s": "Set up team and customer link"
        },
        {
          "t": "2 · Planning",
          "s": "Scope, WBS, estimates, budget, risks"
        },
        {
          "t": "3 · Executing",
          "s": "Do work; monitor and control"
        },
        {
          "t": "4 · Closing down",
          "s": "Accept, hand over, review"
        }
      ],
      "center": "I Plan<br>Every Closing",
      "open": false,
      "say": [
        "Valacich & George divide project management into four phases: initiating, planning, executing and closing down.",
        "Initiating produces the project charter and initiation plan; planning produces the baseline project plan; executing produces the system and status reports; closing produces signed acceptance, contract closure and post-project review.",
        "Monitoring and control run through executing; they are not a fifth phase."
      ],
      "script": [
        "Here are the four project-management phases. The memory hook is “I Plan Every Closing”: Initiating, Planning, Executing, Closing down.",
        "Initiating sets up the project. For the SIS, the PM and IT coordinator are named, the customer link is established and the kickoff takes place in weeks zero to one. The deliverable is the project charter and initiation plan.",
        "Planning decides what, who, when and how much. The SIS scope, WBS, estimates, schedule, budget and risks become the baseline project plan by week three.",
        "Executing carries out the plan and controls the work. The SIS is designed, built, tested and trained for during weeks three to 38, with status reports and controlled changes.",
        "Closing down finishes the project: acceptance is signed, the contract is closed and a post-project review is held. This happens after go-live.",
        "The moving dot closes the cycle. Monitoring and control run all through executing; they are not a fifth phase at the end."
      ]
    },
    {
      "type": "myth",
      "title": "Myth buster",
      "chap": "3 · Four phases",
      "cc": "c3",
      "min": 0.29,
      "myth": "Planning stops when executing starts.",
      "fact": "Monitoring and re-planning continue throughout executing.",
      "say": [
        "When the Exam module slips, the plan is updated.",
        "Closing is often skipped; then the contract stays open and lessons are not recorded."
      ],
      "script": [
        "Ask: “Once the team starts coding, does planning stop?”",
        "No. Monitoring and re-planning continue through executing. If the Exam module slips, the plan is updated. Closing down can also be skipped; then the contract stays open and nobody records lessons learned."
      ]
    },
    {
      "type": "exam",
      "title": "Exam line · Four phases",
      "chap": "3 · Four phases",
      "cc": "c3",
      "min": 0.29,
      "q": "Explain the four phases of project management.",
      "a": "**Initiating** establishes the project: team, customer relationship, initiation plan, management procedures and project workbook. **Planning** defines scope, divides work into tasks, estimates resources, builds the schedule, budget, risk and communication plans — producing the **baseline project plan**. **Executing** carries out that plan while monitoring progress, managing change and reporting status. **Closing down** ends the project through acceptance, contract closure and a post-project review.",
      "say": [
        "Students should retain the four phases and their main deliverables."
      ],
      "script": [
        "This is the exam question on the four phases. Ask students to name the deliverable of planning before showing the answer.",
        "The answer moves in order: initiating establishes the team and customer relationship; planning defines scope and the work, estimates resources, builds the schedule, budget, risk and communication plans, and produces the baseline project plan. Executing carries out and monitors the plan, manages changes and reports status. Closing down handles acceptance, contract closure and the post-project review."
      ]
    },
    {
      "type": "reveal",
      "title": "Inside the phases: key activities",
      "chap": "4 · PM activities",
      "cc": "c4",
      "min": 0.58,
      "q": "What does a complete project plan include?",
      "items": [
        {
          "e": "🧩",
          "t": "Planning",
          "s": "Scope, WBS, estimates, schedule"
        },
        {
          "e": "📣",
          "t": "Communication",
          "s": "Who hears what, when"
        },
        {
          "e": "⚠️",
          "t": "Risk and budget",
          "s": "Assess risk; estimate cost"
        },
        {
          "e": "📄",
          "t": "SOW + baseline",
          "s": "Agree what, when, cost"
        }
      ],
      "punch": "A Gantt chart is only one planning activity.",
      "say": [
        "Planning includes scope and feasibility, WBS, estimates, schedule, communication plan, standards, risk assessment, preliminary budget, statement of work and baseline plan.",
        "A statement of work (SOW) tells the customer what will be delivered, when and for how much.",
        "Executing includes monitoring progress, managing changes, maintaining the project workbook and reporting status. Closing includes handover, post-project review and contract closure."
      ],
      "script": [
        "Ask: “Is a Gantt chart by itself a complete project plan?” Give students a few seconds to answer.",
        "Planning starts with scope, alternatives and feasibility, then breaks work into a WBS, estimates resources and durations, and develops the schedule.",
        "The plan also includes a communication plan — who hears what and when — plus standards and procedures, risk assessment and a preliminary budget.",
        "The statement of work, or SOW, is a short document telling the customer what will be delivered, when and for how much. The approved baseline project plan brings the planning work together.",
        "So a Gantt chart is only one of about ten planning activities. Executing also means monitoring progress, managing changes, maintaining the project workbook and communicating status. Closing includes handover, post-project review and contract closure.",
        "A Gantt chart is only one planning activity."
      ]
    },
    {
      "type": "timer",
      "label": "Pay for the parent portal",
      "secs": 180,
      "min": 0.58,
      "task": [
        {
          "e": "📦",
          "t": "Scope: move portal to phase 2"
        },
        {
          "e": "🗓️",
          "t": "Time: delay go-live about five weeks"
        },
        {
          "e": "💰",
          "t": "Cost: add a fifth developer, about NPR 3 lakh"
        }
      ],
      "say": [
        "Scenario: it is Poush, week 22. The principal wants a parent portal with marks and fee dues, at the same date and budget.",
        "In pairs, offer three honest options, each moving a different corner of the triple constraint. Name the phase and activity: executing, manage changes.",
        "“Just work harder” hides overtime cost or lower quality."
      ],
      "script": [
        "Give pairs three minutes. The principal wants a full parent portal with marks and fee dues, but insists on the same go-live date and budget. Ask them to create three options, each moving a different corner."
      ]
    },
    {
      "type": "exam",
      "title": "Exam line · Key PM activities",
      "chap": "4 · PM activities",
      "cc": "c4",
      "min": 0.29,
      "q": "List the key activities in each project-management phase.",
      "a": "**Initiating:** establish the initiation team, customer relationship, initiation plan, management procedures and project workbook. **Planning:** describe scope and feasibility, divide the project into tasks (WBS), estimate resources, develop the schedule, communication plan, standards, identify and assess risk, preliminary budget, statement of work and baseline plan. **Executing:** execute the plan, monitor progress, manage changes, maintain the workbook and communicate status. **Closing:** close the project, conduct a post-project review and close the contract.",
      "say": [
        "Ask students to note the activities under each phase."
      ],
      "script": [
        "The exam question asks for activities in each phase. Remember that planning is more than drawing a schedule.",
        "Initiating establishes the team, customer relationship, initiation plan, management procedures and project workbook. Planning covers scope and feasibility, WBS, estimates, schedule, communication, standards, risks, budget, SOW and the baseline plan. Executing means carrying out and monitoring the plan, managing changes, maintaining the workbook and communicating status. Closing means closing the project, reviewing it and closing the customer contract."
      ]
    },
    {
      "type": "big",
      "title": "Now make the work schedulable",
      "chap": "S7 → S8",
      "cc": "c5",
      "min": 0.29,
      "reveal": true,
      "lines": [
        "S7: manage the project.",
        {
          "t": "S8: define the work, then schedule it.",
          "small": true
        }
      ],
      "say": [
        "Bridge: the PM has a project and a baseline plan, but needs a complete breakdown of the work before estimating and scheduling."
      ],
      "script": [
        "We have now seen the project manager’s job and the four phases. Planning produces the baseline project plan, but the team still needs to define the work in enough detail to estimate and assign it.",
        "That is where S8 begins: break the total work into deliverables and work packages, turn those into activities with dependencies, then show timing and order."
      ]
    },
    {
      "type": "reveal",
      "title": "What is a WBS?",
      "chap": "5 · Work breakdown structure",
      "cc": "c1",
      "min": 0.87,
      "cols": 3,
      "q": "How do we turn “Build the SIS” into manageable work?",
      "items": [
        {
          "e": "🌳",
          "t": "Hierarchy",
          "s": "Whole project → smaller parts"
        },
        {
          "e": "📦",
          "t": "Deliverables",
          "s": "Lowest level: work packages"
        },
        {
          "e": "👤",
          "t": "One owner",
          "s": "Estimate, assign and track"
        }
      ],
      "punch": "WBS shows WHAT work exists — not WHEN.",
      "say": [
        "DEFINITION (word for word): A work breakdown structure is a hierarchical decomposition of the total project work into smaller, manageable pieces. The top is the whole project; each level splits a piece further, until the lowest level — the work package — is small enough to estimate, assign to one owner and track.",
        "The 100% rule: children add up to exactly the parent’s work — nothing missing, nothing extra.",
        "Work packages are nouns/deliverables, sized for 1–10 weeks, with one owner. Each gets a code and WBS-dictionary entry."
      ],
      "script": [
        "Ask: “How can we turn ‘Build the SIS’ into work that one person can estimate and finish?” Take two suggestions.",
        "A work breakdown structure is a hierarchical decomposition of the total project work into smaller, manageable pieces. The top is the whole project; each level splits a piece further, until the lowest level — the work package — is small enough to estimate, assign to one owner and track.",
        "The 100% rule says the children add up to exactly the parent’s work: nothing missing and nothing extra. For the SIS, data migration and training must be included; otherwise the breakdown misses work the contract must deliver.",
        "Work packages should be deliverable nouns, such as “Fee module”, not vague verbs such as “coding”. They are sized for one to ten weeks and have one owner. Each gets a code such as 4.1 and a WBS-dictionary entry with deliverable, owner and estimate.",
        "A WBS shows what work exists. It does not show when the work happens or its order. Dependencies and schedule views come next."
      ]
    },
    {
      "type": "reveal",
      "title": "The SIS WBS: seven deliverables",
      "chap": "5 · Work breakdown structure",
      "cc": "c1",
      "min": 0.87,
      "cols": 4,
      "q": "What must the SIS project deliver?",
      "items": [
        {
          "e": "1️⃣",
          "t": "Project management",
          "s": "Charter, status, closing"
        },
        {
          "e": "2️⃣",
          "t": "Requirements",
          "s": "Interviews, registers, sign-off"
        },
        {
          "e": "3️⃣",
          "t": "Design",
          "s": "Database, UI, review"
        },
        {
          "e": "4️⃣",
          "t": "Development",
          "s": "Modules and payment integration"
        },
        {
          "e": "5️⃣",
          "t": "Data migration",
          "s": "Clean, import, verify"
        },
        {
          "e": "6️⃣",
          "t": "Testing",
          "s": "Integration and acceptance"
        },
        {
          "e": "7️⃣",
          "t": "Training & go-live",
          "s": "Train, install, launch"
        }
      ],
      "punch": "Seven deliverables contain 20 work packages.",
      "say": [
        "The SIS WBS root is 0 SIS project: 38 weeks and NPR 28 lakh.",
        "The seven level-1 deliverables are project management, requirements, design, development, data migration, testing, and training & go-live.",
        "There are 20 work packages. Example 4.3 is eSewa/Khalti integration."
      ],
      "script": [
 "Ask: what must the SIS project actually deliver? Take a few answers. Then start from the root: “0 SIS project” — baseline 38 weeks and NPR 28 lakh. Everything the contract pays for must sit under this root.",
 "Deliverable 1 — project management: the charter and baseline plan, status reporting, and closing and review. Managing the project is work too, so it goes in the WBS.",
 "Deliverable 2 — requirements: interview the clerk and the accountant, study the registers and Excel sheets, then get requirements sign-off.",
 "Deliverable 3 — design: database design, the UI and screen prototype, and a design review.",
 "Deliverable 4 — development: Admission, Fees and Notices; Exam, Results and Portal; and eSewa/Khalti integration. Each package has a code — 4.3 is eSewa/Khalti — so the PM can ask “Is 4.3 done?”",
 "Deliverable 5 — data migration: clean the Excel data, import it into MySQL and verify the counts. This is the one students most often forget — and forgetting it breaks the 100% rule.",
 "Deliverable 6 — testing: the integration test and the user acceptance test, where the clerks confirm the system does their job.",
 "Deliverable 7 — training and go-live: train the clerks and teachers, install on the server, and go live with support.",
 "So: seven level-one deliverables containing 20 work packages. Each package has a code, an owner and an estimate — that is what makes it manageable."
]
    },
    {
      "type": "table",
      "title": "Good work packages are manageable",
      "chap": "5 · Work breakdown structure",
      "cc": "c1",
      "min": 0.58,
      "head": [
        "Weak package",
        "Better package",
        "Why"
      ],
      "rows": [
        [
          "Do the software",
          "4.1 Fees · 4.2 Results",
          "Measurable progress"
        ],
        [
          "Work on database",
          "3.1 Database design",
          "Deliverable noun"
        ],
        [
          "Fix bugs",
          "6.1 Integration test",
          "Has an end point"
        ],
        [
          "Fees + Results + Training",
          "Split into 3 packages",
          "One owner each"
        ],
        [
          "Data migration missing",
          "Add deliverable 5",
          "100% rule"
        ],
        [
          "Testing counted twice",
          "One owner per package",
          "No double-counting"
        ]
      ],
      "say": [
        "Bad packages may be too big, phrased as verbs, never-ending, mixed-owner, too small, missing or double-counted.",
        "The WBS dictionary records deliverable, owner and estimate."
      ],
      "script": [
 "A work package must be small enough to estimate, assign and finish. On the left are weak packages from real student WBSs; before each row appears, ask the class what is wrong with it.",
 "“Do the software” is far too large to estimate or track. Split it into deliverables such as 4.1 Fees module and 4.2 Results module — now progress is measurable.",
 "“Work on database” is a verb with no clear deliverable. “3.1 Database design” is a deliverable noun with a clear done test.",
 "“Fix bugs” never ends. “6.1 Integration test”, finished with a signed test report, has an end point.",
 "“Fees + Results + Training” mixes different owners and skills. Split it into three packages so each one has exactly one owner.",
 "If data migration is missing from the WBS, the 100% rule is broken — and that work appears as a surprise in Chaitra. Add it as deliverable 5.",
 "If testing is counted twice, the budget is inflated. Give each package one owner. The WBS dictionary then makes every package a commitment: deliverable, owner and estimate."
]
    },
    {
      "type": "exam",
      "title": "Exam line · WBS",
      "chap": "5 · Work breakdown structure",
      "cc": "c1",
      "min": 0.29,
      "q": "Define WBS and explain its main rule.",
      "a": "A **work breakdown structure (WBS)** is a hierarchical decomposition of the total work of a project into smaller deliverables and, at the lowest level, work packages that can be estimated, assigned to one owner and tracked. It follows the **100% rule** — the lower levels contain all and only the work of the level above. The WBS is the basis for estimating, scheduling, budgeting and assigning responsibility.",
      "say": [
        "Students should retain the hierarchy, work package and 100% rule."
      ],
      "script": [
        "Ask students to state the two essential ideas in a WBS definition: hierarchy and work packages.",
        "The model answer defines WBS as a hierarchical decomposition of total project work into smaller deliverables and work packages. The lowest-level packages can be estimated, assigned to one owner and tracked. The 100% rule means lower levels contain all and only the work above them. This becomes the basis for estimating, scheduling, budgeting and assigning responsibility."
      ]
    },
    {
      "type": "reveal",
      "title": "Activities and dependencies",
      "chap": "6 · Activities & dependencies",
      "cc": "c2",
      "min": 0.87,
      "cols": 4,
      "q": "What does a schedule need for each activity?",
      "items": [
        {
          "e": "🛠️",
          "t": "Activity",
          "s": "Unit of work"
        },
        {
          "e": "⏱️",
          "t": "Duration",
          "s": "How long it takes"
        },
        {
          "e": "⬅️",
          "t": "Predecessor",
          "s": "Must happen before"
        },
        {
          "e": "🔗",
          "t": "Dependency",
          "s": "Controls the order"
        }
      ],
      "punch": "Parallel work makes a project shorter.",
      "say": [
        "DEFINITION: Each work package becomes an activity with a duration and a list of predecessors — the activities that must happen before it.",
        "Finish-to-start (FS): B starts only when A finishes. Start-to-start (SS): B starts once A starts. Finish-to-finish (FF): B finishes only when A finishes. Start-to-finish (SF): B finishes after A starts.",
        "Activities with no dependency between them can run in parallel."
      ],
      "script": [
        "Ask: “What information do we need before we can schedule a work package?”",
        "Each work package becomes an activity with a duration and a list of predecessors — the activities that must happen before it. These dependencies decide the order: some activities must wait, while others can run in parallel.",
        "Finish-to-start, or FS, means B can start only when A finishes. It is the normal case. Start-to-start, SS, means B can start once A starts.",
        "Finish-to-finish, FF, means B can finish only when A finishes. Start-to-finish, SF, means B finishes after A starts; it is rare.",
        "Activities without a dependency between them can run in parallel. That overlap is why total project duration is not necessarily the sum of every activity duration.",
        "Parallel work makes a project shorter."
      ]
    },
    {
      "type": "table",
      "title": "The SIS activity list",
      "chap": "6 · Activities & dependencies",
      "cc": "c2",
      "min": 0.58,
      "head": [
        "ID",
        "Activity",
        "Duration · predecessor"
      ],
      "rows": [
        [
          "A",
          "Initiate & plan",
          "3 wk · —"
        ],
        [
          "B",
          "Requirements",
          "7 wk · A"
        ],
        [
          "C",
          "Database & system design",
          "5 wk · B"
        ],
        [
          "D",
          "UI design & prototype",
          "4 wk · B"
        ],
        [
          "E",
          "Admission, Fees & Notices",
          "15 wk · C, D"
        ],
        [
          "F",
          "Exam, Results & Portal",
          "12 wk · C"
        ],
        [
          "G",
          "Data migration",
          "6 wk · C"
        ],
        [
          "H / I / J",
          "Testing 6 · Training 3 · Go-live 2",
          "E,F · E · G,H,I"
        ]
      ],
      "say": [
        "Students should copy the A–J activity list; it is used throughout Unit 2.",
        "E has two predecessors, C and D, so it waits for both. F and G need only C and can run in parallel with E.",
        "Total work is 63 weeks; the project duration is 38 weeks."
      ],
      "script": [
 "This is the SIS activity list we will use for the rest of Unit 2 — copy the IDs, activities, durations and predecessors into your notebook as each row appears.",
 "A — initiate and plan: three weeks, no predecessor. It is where the project starts.",
 "B — requirements: seven weeks, after A.",
 "C — database and system design: five weeks, after B.",
 "D — UI design and prototype: four weeks, also after B. So C and D can run in parallel.",
 "E — Admission, Fees and Notices development: 15 weeks, and it needs BOTH C and D to finish first.",
 "F — Exam, Results and Portal: 12 weeks, after C only — it does not wait for D.",
 "G — data migration: six weeks, also after C, so it runs in parallel with E and F.",
 "H, I and J close the project: H testing, six weeks, after E and F; I training, three weeks, after E; J go-live, two weeks, after G, H and I. The durations add to 63 weeks, yet the project takes 38 — because work overlaps. That is exactly what the network and CPM will show."
]
    },
    {
      "type": "myth",
      "title": "Myth buster",
      "chap": "6 · Activities & dependencies",
      "cc": "c2",
      "min": 0.29,
      "myth": "Project length = sum of all activity durations.",
      "fact": "Project length follows the longest chain of dependent activities.",
      "say": [
        "Parallel activities overlap, so the sum of durations is not the project duration.",
        "The SIS longest chain is A-B-C-E-H-J: 38 weeks."
      ],
      "script": [
        "Ask whether adding all ten activity durations gives the project’s calendar length.",
        "No. That would be true only if every activity happened one after another. Parallel activities overlap. The project duration is set by the longest dependent chain, called the critical path in S9. For the SIS, A-B-C-E-H-J takes 38 weeks, not 63."
      ]
    },
    {
      "type": "exam",
      "title": "Exam line · Activities & dependencies",
      "chap": "6 · Activities & dependencies",
      "cc": "c2",
      "min": 0.29,
      "q": "Define activity and dependencies. State the four types.",
      "a": "An **activity** is a unit of work with a duration and resources. **Dependencies (precedence relationships)** state which activities must come before others. The four types are **finish-to-start** (the usual), **start-to-start**, **finish-to-finish** and **start-to-finish**. Activities without a dependency can run in parallel, so project duration is set by the longest dependent chain, not the sum of all durations.",
      "say": [
        "Keep the four dependency types and the longest-chain principle together."
      ],
      "script": [
        "This exam answer needs the definition of an activity, the meaning of dependencies and all four dependency types.",
        "An activity is a unit of work with a duration and resources. Dependencies state which activities must come before others. The four types are finish-to-start, start-to-start, finish-to-finish and start-to-finish. Independent activities can run in parallel, so project duration is set by the longest dependent chain, not the sum of all activity durations."
      ]
    },
    {
      "type": "reveal",
      "title": "Gantt chart: when and how long",
      "chap": "7 · Gantt chart",
      "cc": "c3",
      "min": 0.87,
      "cols": 3,
      "q": "What does each bar tell the project manager?",
      "items": [
        {
          "e": "📋",
          "t": "Activity",
          "s": "Listed down the side"
        },
        {
          "e": "📍",
          "t": "Position",
          "s": "When it happens"
        },
        {
          "e": "📏",
          "t": "Length",
          "s": "How long it takes"
        }
      ],
      "punch": "Gantt = calendar view of the schedule.",
      "say": [
        "DEFINITION (word for word): A Gantt chart is a horizontal bar chart of a project schedule: activities are listed down the side, time runs across the top, and each activity is a bar whose position shows when it happens and whose length shows how long it takes.",
        "It shows parallel work, milestones and progress shading. Dependencies can be added as arrows, but they get messy.",
        "It is best for communicating the timeline and tracking progress."
      ],
      "script": [
 "Ask: the principal wants to know what the team is doing in Falgun — which schedule view helps? And what does each bar tell the project manager? Take two or three answers.",
 "A Gantt chart is a horizontal bar chart of the schedule. Activities are listed down the side — one row per activity from our SIS list.",
 "Time runs across the top, so a bar’s POSITION shows when the activity happens. Overlapping bars mean parallel work.",
 "A bar’s LENGTH shows how long it takes. A diamond marks a milestone — SIS go-live is a diamond at week 38, end of Chaitra 2083 — and shading a bar shows progress. Arrows for dependencies can be added, but they get messy.",
 "So a Gantt chart is the calendar view of the schedule: best for showing the timeline to the sponsor and users, and for tracking progress week by week."
]
    },
    {
      "type": "myth",
      "title": "Myth buster",
      "chap": "7 · Gantt chart",
      "cc": "c3",
      "min": 0.29,
      "myth": "A plain Gantt chart shows the critical path.",
      "fact": "Use a network diagram and CPM to find the critical path.",
      "say": [
        "A plain Gantt does not show which activities can slip and which cannot.",
        "Dependencies are hard to follow on a Gantt chart."
      ],
      "script": [
        "Ask: “Can we identify the critical path from a plain Gantt chart alone?”",
        "Not reliably. A plain Gantt shows timing and duration, but it does not clearly show which activities can slip and which cannot. Dependencies are hard to follow. Use a network diagram and CPM, covered in S9, to find the critical path."
      ]
    },
    {
      "type": "exam",
      "title": "Exam line · Gantt chart",
      "chap": "7 · Gantt chart",
      "cc": "c3",
      "min": 0.29,
      "q": "Define a Gantt chart. State its uses and limitation.",
      "a": "A **Gantt chart** is a horizontal bar chart that represents a project schedule: tasks are listed vertically, time runs horizontally, and each task is a bar whose position and length show its start, finish and duration. It clearly shows **timing, parallel tasks, milestones and progress**, making it useful for communicating and tracking schedules, but it shows **dependencies poorly**.",
      "say": [
        "Students should distinguish the time-scale view from the network view."
      ],
      "script": [
        "This is the Gantt chart exam question. Ask students what the bar’s position and length represent.",
        "A Gantt chart is a horizontal bar chart: tasks are listed vertically and time runs horizontally. Each bar’s position and length show its start, finish and duration. It clearly communicates timing, parallel tasks, milestones and progress, but dependencies are shown poorly."
      ]
    },
    {
      "type": "flow",
      "title": "Solved example: place the bars",
      "chap": "8 · Worked example",
      "cc": "c4",
      "min": 0.87,
      "steps": [
        {
          "e": "🧭",
          "t": "A then B",
          "s": "0–3; then 3–10"
        },
        {
          "e": "🌿",
          "t": "C and D",
          "s": "Both start at 10"
        },
        {
          "e": "🔀",
          "t": "E, F and G",
          "s": "Start at 15"
        },
        {
          "e": "🧪",
          "t": "H and I",
          "s": "Start at 30"
        },
        {
          "e": "🚀",
          "t": "J and milestone",
          "s": "36–38; go-live"
        }
      ],
      "hi": 4,
      "note": "Several predecessors? Start after the LATEST finish.",
      "say": [
        "Solved problem: draw the time axis 0–40, list A–J, then place each activity after its predecessors.",
        "E waits for both C and D: max(15,14)=15. H waits for E and F: max(30,27)=30. J waits for G, H and I: max(21,36,33)=36.",
        "Earliest go-live is end of week 38, approximately end of Chaitra 2083."
      ],
      "script": [
        "We are solving the SIS Gantt. First draw a week axis from zero to 40, label the BS months, and list A to J down the left side.",
        "A has no predecessor, so it runs from zero to three. B follows A, so it runs from three to ten.",
        "C and D both follow B, so both start at week ten. C runs to 15 and D to 14. E needs both C and D, so it starts after the later finish: max of 15 and 14 is 15.",
        "F and G need only C, so F runs from 15 to 27 and G from 15 to 21. H needs E and F, so it starts at max of 30 and 27, which is 30. I follows E, from 30 to 33.",
        "J needs G, H and I, so it starts at max of 21, 36 and 33, which is 36. It runs to 38. Put a go-live milestone at week 38: the earliest go-live is the end of week 38, around the end of Chaitra 2083.",
        "The rule to remember is that an activity with several predecessors starts at the latest of their finish times. This is the same forward-pass logic used in CPM in S9.",
        "Several predecessors? Start after the LATEST finish."
      ]
    },
    {
      "type": "reveal",
      "title": "Network diagram: order and paths",
      "chap": "9 · Network diagram",
      "cc": "c5",
      "min": 0.87,
      "cols": 3,
      "q": "What do the boxes and arrows represent?",
      "items": [
        {
          "e": "▢",
          "t": "Node",
          "s": "One activity"
        },
        {
          "e": "➡️",
          "t": "Arrow",
          "s": "A dependency"
        },
        {
          "e": "🌿",
          "t": "Branch",
          "s": "A parallel path"
        }
      ],
      "punch": "Network = ORDER. Gantt = TIME.",
      "say": [
        "DEFINITION (word for word): A network diagram shows a project as boxes (nodes) for activities and arrows for dependencies. In the activity-on-node (AON) style each box is one activity; an arrow from A to B means \"A must finish before B starts\". It shows order and parallel paths clearly.",
        "It is not drawn to a time scale; box size or position says nothing about duration.",
        "The network is the input for CPM in S9."
      ],
      "script": [
 "Ask the class: look at this picture of boxes and arrows — what do you think the boxes are, and what do the arrows mean? Take two or three answers before I reveal.",
 "A NODE is one activity. In activity-on-node style — the one we draw in this course — each box is one activity from our SIS activity list, such as “design screens”.",
 "An ARROW is a dependency. An arrow from A to B means A must finish before B can start. So if D is late, follow D’s arrows: everything after it may move too.",
 "A BRANCH is a parallel path. After B, the diagram splits into C and D — two chains of work that can run at the same time. Read the diagram left to right, path by path. Note: a network is NOT drawn to a time scale — box size and position say nothing about duration.",
 "So remember: the network shows ORDER, the Gantt chart shows TIME. They are two views of the same schedule, and in S9 this network becomes the input for CPM."
]
    },
    {
      "type": "diagram",
      "title": "SIS activity dependencies",
      "chap": "9 · Network diagram",
      "cc": "c5",
      "min": 0.87,
      "nodes": [
        {
          "id": "a",
          "x": 130,
          "y": 300,
          "w": 130,
          "h": 90,
          "t": "A · 3 wk",
          "s": "Initiate",
          "c": "#185FA5",
          "shape": "box"
        },
        {
          "id": "b",
          "x": 320,
          "y": 300,
          "w": 130,
          "h": 90,
          "t": "B · 7 wk",
          "s": "Requirements",
          "c": "#185FA5",
          "shape": "box"
        },
        {
          "id": "c",
          "x": 530,
          "y": 190,
          "w": 140,
          "h": 90,
          "t": "C · 5 wk",
          "s": "Database design",
          "c": "#0F6E56",
          "shape": "box"
        },
        {
          "id": "d",
          "x": 530,
          "y": 420,
          "w": 140,
          "h": 90,
          "t": "D · 4 wk",
          "s": "UI prototype",
          "c": "#0F6E56",
          "shape": "box"
        },
        {
          "id": "e",
          "x": 760,
          "y": 140,
          "w": 150,
          "h": 90,
          "t": "E · 15 wk",
          "s": "Fees & notices",
          "c": "#854F0B",
          "shape": "box"
        },
        {
          "id": "f",
          "x": 760,
          "y": 320,
          "w": 140,
          "h": 90,
          "t": "F · 12 wk",
          "s": "Results & portal",
          "c": "#854F0B",
          "shape": "box"
        },
        {
          "id": "g",
          "x": 760,
          "y": 510,
          "w": 140,
          "h": 90,
          "t": "G · 6 wk",
          "s": "Migration",
          "c": "#854F0B",
          "shape": "box"
        },
        {
          "id": "h",
          "x": 1010,
          "y": 230,
          "w": 130,
          "h": 90,
          "t": "H · 6 wk",
          "s": "Testing",
          "c": "#5B3FA0",
          "shape": "box"
        },
        {
          "id": "i",
          "x": 1010,
          "y": 430,
          "w": 130,
          "h": 90,
          "t": "I · 3 wk",
          "s": "Training",
          "c": "#5B3FA0",
          "shape": "box"
        },
        {
          "id": "j",
          "x": 1270,
          "y": 330,
          "w": 130,
          "h": 90,
          "t": "J · 2 wk",
          "s": "Go-live",
          "c": "#993C1D",
          "shape": "box"
        }
      ],
      "edges": [
        {
          "f": "a",
          "t": "b",
          "label": "FS"
        },
        {
          "f": "b",
          "t": "c",
          "label": "FS"
        },
        {
          "f": "b",
          "t": "d",
          "label": "FS"
        },
        {
          "f": "c",
          "t": "e",
          "label": "FS"
        },
        {
          "f": "d",
          "t": "e",
          "label": "FS"
        },
        {
          "f": "c",
          "t": "f",
          "label": "FS"
        },
        {
          "f": "c",
          "t": "g",
          "label": "FS"
        },
        {
          "f": "e",
          "t": "h",
          "label": "FS"
        },
        {
          "f": "f",
          "t": "h",
          "label": "FS"
        },
        {
          "f": "e",
          "t": "i",
          "label": "FS"
        },
        {
          "f": "g",
          "t": "j",
          "label": "FS"
        },
        {
          "f": "h",
          "t": "j",
          "label": "FS"
        },
        {
          "f": "i",
          "t": "j",
          "label": "FS"
        }
      ],
      "steps": [
        [
          "a"
        ],
        [
          "a>b",
          "b"
        ],
        [
          "b>c",
          "b>d",
          "c",
          "d"
        ],
        [
          "c>e",
          "d>e",
          "c>f",
          "c>g",
          "e",
          "f",
          "g"
        ],
        [
          "e>h",
          "f>h",
          "e>i",
          "h",
          "i"
        ],
        [
          "g>j",
          "h>j",
          "i>j",
          "j"
        ]
      ],
      "note": "E waits for C + D; J waits for G + H + I.",
      "say": [
        "The network is the same A–J SIS data represented as dependencies.",
        "E has two incoming arrows: C and D. J has three: G, H and I.",
        "The six path lengths are 38, 37, 35, 35, 34 and 23 weeks. The longest is A-B-C-E-H-J at 38 weeks."
      ],
      "script": [
        "This first node is A, initiate and plan. Each box is an activity, and each arrow means the predecessor must finish before the next activity starts.",
        "A leads to B, requirements determination. That is the first dependency in the SIS schedule.",
        "After B, the work branches to C, database and system design, and D, UI design and prototype. These activities can run in parallel.",
        "From C, the work branches to E, F and G. E also receives an arrow from D, so E must wait for both C and D. F and G depend only on C.",
        "E and F both lead to H, integration and system testing. E also leads to I, user training. These are separate paths that later meet at go-live.",
        "J, install and go-live, has three incoming dependencies: G, H and I. The six start-to-finish paths have lengths 38, 37, 35, 35, 34 and 23 weeks. The longest is A-B-C-E-H-J at 38 weeks. The diagram shows the logic that CPM will analyse in S9.",
        "E waits for C + D; J waits for G + H + I."
      ]
    },
    {
      "type": "table",
      "title": "Gantt or network?",
      "chap": "9 · Network diagram",
      "cc": "c5",
      "min": 0.58,
      "head": [
        "Question",
        "Use",
        "Reason"
      ],
      "rows": [
        [
          "What happens in Falgun?",
          "Gantt",
          "Calendar view"
        ],
        [
          "If D is late, what moves?",
          "Network",
          "Shows successors"
        ],
        [
          "Track weekly progress",
          "Gantt",
          "Shade completed bars"
        ],
        [
          "Find critical path",
          "Network + CPM",
          "Forward/backward pass"
        ],
        [
          "Show parallel tasks",
          "Both",
          "Bars overlap / branches"
        ],
        [
          "Draw precedence diagram",
          "Network AON",
          "Arrows show dependencies"
        ]
      ],
      "say": [
        "Gantt has a time scale; network does not.",
        "Network is strong for dependencies and critical-path analysis; Gantt is strong for communication and tracking.",
        "AON uses boxes for activities; older AOA puts activities on arrows."
      ],
      "script": [
 "Here is a quick decision table: for each question a project manager asks, which view should you use — Gantt or network? Let us go row by row; guess before I reveal each answer.",
 "“What happens in Falgun?” — use the GANTT chart. It is a calendar view: look down the Falgun column and you see every bar running that month.",
 "“If D is late, what moves?” — use the NETWORK. It shows D’s successors: through E and then H or I, all the way to J.",
 "“Track weekly progress” — use the GANTT. Each week, shade the completed part of each bar and you see at a glance what is behind.",
 "“Find the critical path” — use the NETWORK plus CPM: the forward and backward pass we will do in S9.",
 "“Show parallel tasks” — BOTH can: overlapping bars on the Gantt, separate branches on the network.",
 "“Draw a precedence diagram” — that is an exam phrase: draw an activity-on-NODE network, activities in boxes and arrows for dependencies. The older activity-on-arrow style puts activities on the arrows. Bottom line: Gantt shows WHEN; network shows WHAT DEPENDS ON WHAT."
]
    },
    {
      "type": "exam",
      "title": "Exam line · Network diagram",
      "chap": "9 · Network diagram",
      "cc": "c5",
      "min": 0.29,
      "q": "Define a network diagram and compare it with a Gantt chart.",
      "a": "A **network diagram** represents a project as nodes and arrows. In **activity-on-node (AON)** form each node is an activity and each arrow a dependency (the predecessor must finish before the successor starts). It shows **sequence, parallel paths and interdependencies** clearly and is used to compute the critical path, but it is **not drawn to a time scale**. Gantt charts show timing; network diagrams show logic — two views of the same schedule.",
      "say": [
        "The comparison is an exam-relevant distinction: timing versus logic."
      ],
      "script": [
        "This exam question asks for a definition and comparison. Ask students what a node and arrow mean.",
        "A network diagram represents a project as nodes and arrows. In AON, each node is an activity and each arrow is a dependency: the predecessor must finish before the successor starts. It clearly shows sequence, parallel paths and interdependencies, and it is used to compute the critical path. It is not drawn to a time scale. Gantt charts show timing; network diagrams show logic."
      ]
    },
    {
      "type": "timer",
      "label": "Pair activity: result-day network",
      "secs": 240,
      "min": 0.58,
      "task": [
        {
          "e": "📝",
          "t": "Draw P1 → P2 → {P3, P4}"
        },
        {
          "e": "📲",
          "t": "P4 → P5; then P3 and P5 → P6"
        },
        {
          "e": "🔀",
          "t": "Find parallel work and day 11"
        }
      ],
      "say": [
        "Model College semester results have six activities: P1 collect marks (4 days); P2 verify and moderate (3, after P1); P3 print mark-sheets (3, after P2); P4 upload results to SIS (1, after P2); P5 SMS alert (1, after P4); P6 publish notice and hand out mark-sheets (1, after P3 and P5).",
        "In pairs, draw the AON network and a Gantt chart. P3 runs alongside P4–P5.",
        "Expected Gantt: P1 0–4, P2 4–7, P3 7–10, P4 7–8, P5 8–9, P6 10–11. Results day is day 11.",
        "Keep the drawing for S9. This mini-plan is in days; the SIS schedule is in weeks."
      ],
      "script": [
        "Give pairs four minutes to draw the result-day network and Gantt. Use six activities: P1 collect marks, four days; P2 verify and moderate, three days after P1; P3 print mark-sheets, three days after P2; P4 upload results, one day after P2; P5 send SMS, one day after P4; P6 publish the notice and hand out mark-sheets, one day after P3 and P5. Ask them to identify parallel work and keep their drawing for S9."
      ]
    },
    {
      "type": "poll",
      "title": "Check 1 · Lowest WBS level",
      "chap": "Check for understanding",
      "cc": "c4",
      "min": 0.29,
      "q": "The lowest level of a WBS is the:",
      "opts": [
        "Milestone",
        "Work package",
        "Critical path",
        "Baseline"
      ],
      "ans": 1,
      "why": "A work package is the smallest item estimated, owned and tracked.",
      "say": [
        "Ask students to vote before revealing the answer."
      ],
      "script": [
        "Ask the class to vote: what is the lowest level of a WBS?",
        "The answer is work package. It is the smallest item estimated, assigned to one owner and tracked. A milestone is a point in time; the critical path is a schedule concept; the baseline is the approved plan."
      ]
    },
    {
      "type": "poll",
      "title": "Check 2 · Several predecessors",
      "chap": "Check for understanding",
      "cc": "c4",
      "min": 0.29,
      "q": "C finishes at week 15; D finishes at week 14. When can E start?",
      "opts": [
        "Week 14",
        "Week 15",
        "Week 29",
        "Week 10"
      ],
      "ans": 1,
      "why": "E must wait for ALL predecessors — the latest finish.",
      "say": [
        "Ask students to choose before revealing the answer."
      ],
      "script": [
        "Ask: “E has predecessors C and D. C finishes at week 15 and D at week 14. When can E start?”",
        "The answer is week 15. An activity with several predecessors must wait for all of them, so it starts after the latest finish, not the earliest."
      ]
    },
    {
      "type": "poll",
      "title": "Check 3 · Time-scale chart",
      "chap": "Check for understanding",
      "cc": "c4",
      "min": 0.29,
      "q": "Which chart is drawn to a time scale?",
      "opts": [
        "Network diagram",
        "Gantt chart",
        "WBS",
        "All three"
      ],
      "ans": 1,
      "why": "Only the Gantt places bars on a calendar.",
      "say": [
        "Ask students to vote before revealing the answer."
      ],
      "script": [
        "Ask the class which of these is drawn to a time scale.",
        "The answer is Gantt chart. It places activity bars on a calendar. A network diagram shows order and dependencies; a WBS shows hierarchy."
      ]
    },
    {
      "type": "big",
      "title": "Discuss: 63 weeks of work, 38 weeks of project?",
      "chap": "Discussion",
      "cc": "c5",
      "min": 0.58,
      "emoji": "🤔",
      "lines": [
        "Why do the ten SIS activities add to 63 weeks?",
        {
          "t": "Yet the project finishes in 38 weeks?",
          "small": true
        }
      ],
      "say": [
        "Discussion answer: parallel activities overlap: C with D; E, F and G; H and I.",
        "The longest dependent chain is A-B-C-E-H-J = 38 weeks. This is the critical path, studied in S9."
      ],
      "script": [
        "Ask students to explain the difference to a partner, then take two answers."
      ]
    },
    {
      "type": "big",
      "title": "Why this matters in Nepal",
      "chap": "Real-life application",
      "cc": "c5",
      "min": 0.58,
      "emoji": "🇳🇵",
      "lines": [
        "A tender needs a believable work plan.",
        {
          "t": "WBS + Gantt = clear scope and timing.",
          "small": true
        }
      ],
      "say": [
        "Nepali tenders, donor proposals and software contracts ask for work plans, usually a WBS and Gantt chart.",
        "A clean WBS has nothing missing and one owner per package. A Gantt respects dependencies.",
        "These skills help evaluators see that the bidder has thought through the work."
      ],
      "script": [
        "In Nepal, tender responses, donor proposals and software contracts commonly ask for a work plan, usually including a WBS and Gantt chart. A clean WBS shows that nothing is missing and each package has an owner. A Gantt chart that respects dependencies shows that the timeline is realistic. This is a practical skill for software teams, banks and NGOs."
      ]
    },
    {
      "type": "reveal",
      "title": "Takeaways → next session",
      "chap": "Summary",
      "cc": "c5",
      "min": 29.7,
      "q": "What should you remember from S7 + S8?",
      "items": [
        {
          "e": "🎯",
          "t": "Manage the project",
          "s": "Scope, time, cost; PM; four phases"
        },
        {
          "e": "🌳",
          "t": "Break down the work",
          "s": "WBS, 100% rule, work packages"
        },
        {
          "e": "🔗",
          "t": "Define dependencies",
          "s": "Activities, duration, predecessors"
        },
        {
          "e": "📅",
          "t": "Choose the right view",
          "s": "Gantt = time; network = logic"
        }
      ],
      "punch": "Next: PERT, CPM, slack and the critical path.",
      "say": [
        "S7: a project is temporary, unique and goal-bound; scope, time and cost form the triple constraint around quality.",
        "The PM is accountable for delivery; project management has four phases.",
        "S8: WBS breaks work into deliverables and work packages; activities and predecessors create the schedule.",
        "Gantt shows when and how long; network shows order and paths.",
        "S9 puts numbers on the network: PERT estimates, CPM forward and backward pass, slack and critical path."
      ],
      "script": [
 "Before I show the takeaways: what should you remember from today’s two sessions? Take two or three answers.",
 "First: manage the project. A project is temporary, unique and goal-bound. Scope, time and cost form the triple constraint around quality, and the PM is accountable for delivery through four phases.",
 "Second: break down the work. A WBS decomposes the project into deliverables and work packages, following the 100% rule — the children add up to exactly the whole parent, nothing missing and nothing extra.",
 "Third: define activities, durations and predecessors. Dependencies decide the order, and activities that do not depend on each other can run in parallel.",
 "Fourth: choose the right schedule view. Gantt means when and how long; the network means order and paths.",
 "Next session, S9, puts numbers on the network: PERT estimates, the CPM forward and backward pass, slack and the critical path. Keep your SIS activity list and result-day network — we use them next time."
]
    }
  ]
};
