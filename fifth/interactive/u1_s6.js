/* IT 242 · Unit 1 · S6 — Agile Methodologies (+ Choosing a Model) (50 min). Source: ../Unit1_material.md (S6). */
const C=window.COL||{navy:'#0C2B4A',blue:'#185FA5',teal:'#0F6E56',amber:'#854F0B',coral:'#993C1D',green:'#1E8E3E',purple:'#5B3FA0'};
window.DECK={
  "meta": {
    "id": "it242-u1-s6",
    "title": "IT 242 · U1 S6 — Build small. Learn fast. Choose wisely.",
    "short": "IT 242 · Unit 1 · S6",
    "sub": "Agile methodologies (+ choosing a model) · 50 min"
  },
  "slides": [
    {
      "type": "title",
      "kicker": "IT 242 · Unit 1 · Session 6",
      "title": "A new feature<br>every few weeks",
      "sub": "Agile methodologies — and choosing the right model",
      "emoji": "🔁",
      "min": 0.57,
      "say": [
        "Welcome to the final lecture of Unit 1. Today we move from models that plan most work up front to approaches designed to learn and adapt as work progresses.",
        "Our running example is Model College’s Student Information System, or SIS."
      ],
      "script": [
        "Welcome to the final lecture of Unit 1. Today we move from models that plan most work up front to approaches designed to learn and adapt as work progresses. Our running example is Model College’s Student Information System, or SIS."
      ]
    },
    {
      "type": "scene",
      "title": "Wallet apps keep changing",
      "chap": "Hook",
      "cc": "c4",
      "min": 1.71,
      "auto": 3000,
      "actors": {
        "a": {
          "x": 250,
          "y": 520,
          "color": "#185FA5",
          "mood": "happy",
          "pose": "hold",
          "hold": "📱",
          "label": "Student",
          "acc": "cap"
        },
        "b": {
          "x": 720,
          "y": 520,
          "color": "#0F6E56",
          "mood": "happy",
          "pose": "point",
          "label": "Developer"
        },
        "w": {
          "kind": "emoji",
          "e": "📲",
          "x": 1250,
          "y": 475,
          "size": 130,
          "label": "Wallet app"
        },
        "n": {
          "kind": "text",
          "e": "✨ New feature",
          "x": 800,
          "y": 70,
          "size": 40,
          "color": "#0F6E56",
          "hidden": true
        }
      },
      "beats": [
        {
          "cap": "A student uses a wallet app.",
          "do": [
            [
              "say",
              "a",
              "I use Khalti and eSewa."
            ]
          ]
        },
        {
          "cap": "Wallet apps do not wait a year for one giant release.",
          "do": [
            [
              "say",
              "b",
              "We release in small steps."
            ],
            [
              "show",
              "n"
            ]
          ]
        },
        {
          "cap": "New features appear every few weeks, shaped by user behaviour.",
          "do": [
            [
              "show",
              "n"
            ],
            [
              "fx",
              "w",
              "pulse"
            ],
            [
              "mood",
              "a",
              "big"
            ]
          ]
        }
      ],
      "script": [
        "A student uses a wallet app.",
        "Wallet apps do not wait a year for one giant release.",
        "New features appear every few weeks, shaped by user behaviour."
      ],
      "say": [
        "Tell the opening as a familiar example: wallet apps such as Khalti and eSewa do not wait to ship one giant release each year.",
        "New features appear every few weeks, shaped by what users did with the previous release."
      ]
    },
    {
      "type": "scene",
      "title": "A software house works in sprints",
      "chap": "Hook",
      "cc": "c4",
      "min": 1.71,
      "auto": 3000,
      "actors": {
        "d": {
          "x": 350,
          "y": 520,
          "color": "#185FA5",
          "mood": "happy",
          "pose": "type",
          "label": "Developer"
        },
        "c": {
          "x": 850,
          "y": 520,
          "color": "#0F6E56",
          "mood": "happy",
          "pose": "hold",
          "hold": "📋",
          "label": "Client"
        },
        "cal": {
          "kind": "emoji",
          "e": "🗓️",
          "x": 1280,
          "y": 475,
          "size": 120,
          "label": "Two-week sprint"
        },
        "demo": {
          "kind": "text",
          "e": "DEMO · EVERY OTHER FRIDAY",
          "x": 800,
          "y": 70,
          "size": 38,
          "color": "#185FA5",
          "hidden": true
        }
      },
      "beats": [
        {
          "cap": "A Kathmandu software house builds for a foreign client.",
          "do": [
            [
              "say",
              "d",
              "Let us build the next feature."
            ]
          ]
        },
        {
          "cap": "The team works in two-week sprints.",
          "do": [
            [
              "show",
              "cal"
            ],
            [
              "say",
              "c",
              "I will review the work."
            ]
          ]
        },
        {
          "cap": "Every other Friday, the team demonstrates progress.",
          "do": [
            [
              "show",
              "demo"
            ],
            [
              "pose",
              "d",
              "point"
            ],
            [
              "mood",
              "c",
              "big"
            ]
          ]
        }
      ],
      "script": [
        "A Kathmandu software house builds for a foreign client.",
        "The team works in two-week sprints.",
        "Every other Friday, the team demonstrates progress."
      ],
      "say": [
        "Many Kathmandu software houses build for foreign clients in two-week sprints.",
        "They demonstrate progress every other Friday; invite students with internship experience to share sprint, stand-up or Jira vocabulary."
      ]
    },
    {
      "type": "tally",
      "title": "How do we develop for change?",
      "chap": "Hook",
      "cc": "c4",
      "min": 1.71,
      "opts": [
        {
          "e": "🗓️",
          "t": "Plan everything first"
        },
        {
          "e": "🔁",
          "t": "Build, learn, adjust"
        },
        {
          "e": "🤝",
          "t": "Keep the customer involved"
        },
        {
          "e": "❓",
          "t": "Not sure yet"
        }
      ],
      "say": [
        "Ask: “How do you develop software that expects change instead of fearing it?” Take a quick show of hands and invite one or two students to explain.",
        "Ask whether anyone has worked or interned at a software house using sprints, stand-ups or Jira. Use their vocabulary, then attach the formal names."
      ],
      "script": [
        "Ask: “How do you develop software that expects change instead of fearing it?” Take a quick show of hands and invite one or two students to explain. Ask whether anyone has worked or interned at a software house using sprints, stand-ups or Jira. Use their vocabulary, then attach the formal names."
      ]
    },
    {
      "type": "reveal",
      "title": "Today’s route",
      "chap": "Agenda",
      "cc": "c5",
      "cols": 4,
      "min": 0.57,
      "items": [
        {
          "e": "💡",
          "t": "Agile values"
        },
        {
          "e": "🏃",
          "t": "Scrum"
        },
        {
          "e": "🧪",
          "t": "Extreme Programming"
        },
        {
          "e": "🧭",
          "t": "Choose a model"
        }
      ],
      "say": [
        "We will cover agile values, Scrum, Extreme Programming or XP, and then compare plan-driven and agile approaches before choosing a model for real projects.",
        "We will move from values to two agile methods, then use the project conditions to choose an SDLC model.",
        "Keep the SIS in mind; we will use it in Scrum, XP and the model-selection examples."
      ],
      "script": [
        "We will cover agile values, Scrum, Extreme Programming or XP, and then compare plan-driven and agile approaches before choosing a model for real projects.",
        "Agile values. We will cover agile values, Scrum, Extreme Programming or XP, and then compare plan-driven and agile approaches before choosing a model for real projects.",
        "Scrum. We will cover agile values, Scrum, Extreme Programming or XP, and then compare plan-driven and agile approaches before choosing a model for real projects.",
        "Extreme Programming. We will cover agile values, Scrum, Extreme Programming or XP, and then compare plan-driven and agile approaches before choosing a model for real projects.",
        "Choose a model. We will cover agile values, Scrum, Extreme Programming or XP, and then compare plan-driven and agile approaches before choosing a model for real projects."
      ]
    },
    {
      "type": "big",
      "emoji": "🔁",
      "chap": "1 · Agile values",
      "cc": "c1",
      "min": 0.91,
      "reveal": true,
      "lines": [
        "Small working pieces. Often.",
        {
          "t": "With the customer — ready to change.",
          "small": true
        }
      ],
      "say": [
        "Agile methodologies are iterative, incremental approaches that deliver working software in short cycles and welcome changing requirements.",
        "Iterative means repeating a cycle and learning from it. Incremental means adding working pieces over time. The aim is to get useful software in front of people and adapt from what happens."
      ],
      "script": [
        "Small working pieces. Often.. Agile methodologies are iterative, incremental approaches that deliver working software in short cycles and welcome changing requirements.",
        "With the customer — ready to change.. Iterative means repeating a cycle and learning from it. Incremental means adding working pieces over time. The aim is to get useful software in front of people and adapt from what happens."
      ]
    },
    {
      "type": "reveal",
      "title": "The Agile Manifesto values…",
      "chap": "1 · Agile values",
      "cc": "c1",
      "cols": 2,
      "min": 1.71,
      "q": "What matters more when the two sides compete?",
      "items": [
        {
          "e": "👥",
          "t": "Individuals and interactions",
          "s": "over processes and tools",
          "c": "#0F6E56"
        },
        {
          "e": "💻",
          "t": "Working software",
          "s": "over comprehensive documentation",
          "c": "#0F6E56"
        },
        {
          "e": "🤝",
          "t": "Customer collaboration",
          "s": "over contract negotiation",
          "c": "#0F6E56"
        },
        {
          "e": "🔄",
          "t": "Responding to change",
          "s": "over following a plan",
          "c": "#0F6E56"
        }
      ],
      "punch": "The word to remember is <b>OVER</b>.",
      "say": [
        "The foundation is the Agile Manifesto (2001). Its four values are individuals and interactions, working software, customer collaboration, and responding to change.",
        "Stress the word “over”. The items on the right still have value; the manifesto says the left-hand items matter more when there is a choice.",
        "Valacich and George describe agile as adaptive rather than predictive, people-centred, and self-adapting.",
        "In practice, talking directly to the accountant beats ticket ping-pong; progress is a fee module that runs; the college coordinator is a partner, not an opponent; and a new TU rule can be added to the next sprint."
      ],
      "script": [
        "Ask the class: What matters more when the two sides compete? Give them a moment to think before revealing anything.",
        "Individuals and interactions — over processes and tools. The foundation is the Agile Manifesto (2001). Its four values are individuals and interactions, working software, customer collaboration, and responding to change.",
        "Working software — over comprehensive documentation. Stress the word “over”. The items on the right still have value; the manifesto says the left-hand items matter more when there is a choice.",
        "Customer collaboration — over contract negotiation. Valacich and George describe agile as adaptive rather than predictive, people-centred, and self-adapting.",
        "Responding to change — over following a plan. In practice, talking directly to the accountant beats ticket ping-pong; progress is a fee module that runs; the college coordinator is a partner, not an opponent; and a new TU rule can be added to the next sprint.",
        "The word to remember is OVER. In practice, talking directly to the accountant beats ticket ping-pong; progress is a fee module that runs; the college coordinator is a partner, not an opponent; and a new TU rule can be added to the next sprint."
      ]
    },
    {
      "type": "scene",
      "title": "A new district fee waiver",
      "chap": "1 · Agile values",
      "cc": "c1",
      "min": 1.71,
      "auto": 3200,
      "actors": {
        "co": {
          "x": 250,
          "y": 520,
          "color": "#185FA5",
          "mood": "happy",
          "pose": "hold",
          "hold": "📋",
          "label": "Coordinator"
        },
        "po": {
          "x": 760,
          "y": 520,
          "color": "#0F6E56",
          "mood": "happy",
          "pose": "point",
          "label": "Product Owner"
        },
        "dev": {
          "x": 1270,
          "y": 520,
          "color": "#5B3FA0",
          "mood": "happy",
          "pose": "type",
          "label": "Agile team"
        },
        "wa": {
          "kind": "text",
          "e": "NEW DISTRICT FEE WAIVER",
          "x": 800,
          "y": 70,
          "size": 40,
          "color": "#0F6E56",
          "hidden": true
        },
        "bl": {
          "kind": "emoji",
          "e": "🗂️",
          "x": 800,
          "y": 475,
          "size": 100,
          "label": "Product backlog",
          "hidden": true
        }
      },
      "beats": [
        {
          "cap": "Halfway through the SIS build, a government fee-waiver rule changes.",
          "do": [
            [
              "say",
              "co",
              "A new district waiver is required."
            ],
            [
              "show",
              "wa"
            ]
          ]
        },
        {
          "cap": "The team adds district waiver to the backlog.",
          "do": [
            [
              "show",
              "bl"
            ],
            [
              "say",
              "po",
              "I will rank it near the top."
            ]
          ]
        },
        {
          "cap": "The coordinator ranks it first; the team builds it in the next sprint.",
          "do": [
            [
              "show",
              "bl"
            ],
            [
              "pose",
              "po",
              "point"
            ],
            [
              "say",
              "dev",
              "We can ship it next sprint."
            ]
          ]
        },
        {
          "cap": "Two weeks later, the change is delivered.",
          "do": [
            [
              "show",
              "wa"
            ],
            [
              "mood",
              "co",
              "big"
            ],
            [
              "mood",
              "dev",
              "happy"
            ]
          ]
        }
      ],
      "script": [
        "Halfway through the SIS build, a government fee-waiver rule changes.",
        "The team adds district waiver to the backlog.",
        "The coordinator ranks it first; the team builds it in the next sprint.",
        "Two weeks later, the change is delivered."
      ],
      "say": [
        "Halfway through the SIS build, the government announces a new fee waiver for students from certain districts.",
        "In a waterfall contract, the change would require a formal change request and price renegotiation.",
        "In agile, the team adds district waiver to the backlog, the coordinator ranks it at the top, and it ships in the next two-week sprint."
      ]
    },
    {
      "type": "myth",
      "title": "Myth buster",
      "chap": "1 · Agile values",
      "cc": "c1",
      "min": 0.91,
      "myth": "Agile means no planning and no documentation.",
      "fact": "Teams plan every sprint and keep useful documentation.",
      "say": [
        "This is a common misconception. Agile teams plan every sprint and keep the documentation that is useful.",
        "The manifesto values working software more than comprehensive documentation, not working software instead of all documentation. The right-hand values still matter."
      ],
      "script": [
        "Put the belief on screen: “Agile means no planning and no documentation.” Ask whether students agree, and wait for a response.",
        "Correct it: Teams plan every sprint and keep useful documentation. This is a common misconception. Agile teams plan every sprint and keep the documentation that is useful. The manifesto values working software more than comprehensive documentation, not working software instead of all documentation. The right-hand values still matter."
      ]
    },
    {
      "type": "exam",
      "title": "Exam line · Agile",
      "chap": "1 · Agile values",
      "cc": "c1",
      "min": 0.8,
      "q": "Define agile methodologies and state the four values.",
      "a": "Agile methodologies are **iterative, incremental** approaches that deliver working software in short cycles and adapt to changing requirements. The **Agile Manifesto (2001)** values individuals and interactions over processes and tools, working software over comprehensive documentation, customer collaboration over contract negotiation, and responding to change over following a plan — while recognising value in the latter.",
      "say": [
        "Read the model answer. Ask students to remember the definition and all four “X over Y” pairs.",
        "The four comparisons must be stated in full and in the correct order.",
        "Explain that “over” expresses priority, not rejection of processes, tools, documentation, contracts or plans."
      ],
      "script": [
        "Ask students to think of a definition: Define agile methodologies and state the four values. Give them a moment before revealing the model answer.",
        "Read and explain the model answer: Agile methodologies are **iterative, incremental** approaches that deliver working software in short cycles and adapt to changing requirements. The **Agile Manifesto (2001)** values individuals and interactions over processes and tools, working software over comprehensive documentation, customer collaboration over contract negotiation, and responding to change over following a plan — while recognising value in the latter. Read the model answer. Ask students to remember the definition and all four “X over Y” pairs."
      ]
    },
    {
      "type": "diagram",
      "title": "Scrum: the work keeps moving",
      "chap": "2 · Scrum",
      "cc": "c2",
      "min": 1.71,
      "nodes": [
        {
          "id": "pb",
          "x": 180,
          "y": 340,
          "w": 220,
          "h": 110,
          "t": "Product backlog",
          "s": "Ranked work",
          "c": "#185FA5",
          "shape": "store"
        },
        {
          "id": "plan",
          "x": 470,
          "y": 340,
          "w": 220,
          "h": 110,
          "t": "Sprint planning",
          "s": "Choose top items",
          "c": "#854F0B"
        },
        {
          "id": "sb",
          "x": 760,
          "y": 340,
          "w": 220,
          "h": 110,
          "t": "Sprint backlog",
          "s": "Chosen work + plan",
          "c": "#185FA5",
          "shape": "store"
        },
        {
          "id": "sp",
          "x": 1050,
          "y": 340,
          "w": 220,
          "h": 150,
          "t": "Sprint",
          "s": "1–4 weeks",
          "c": "#0F6E56",
          "shape": "pill"
        },
        {
          "id": "inc",
          "x": 1360,
          "y": 340,
          "w": 200,
          "h": 110,
          "t": "Increment",
          "s": "Working result",
          "c": "#1E8E3E"
        },
        {
          "id": "rev",
          "x": 1050,
          "y": 570,
          "w": 240,
          "h": 90,
          "t": "Review + retro",
          "s": "Inspect and improve",
          "c": "#5B3FA0"
        }
      ],
      "edges": [
        {
          "f": "pb",
          "t": "plan",
          "label": "ranked priorities"
        },
        {
          "f": "plan",
          "t": "sb",
          "label": "select"
        },
        {
          "f": "sb",
          "t": "sp",
          "label": "build"
        },
        {
          "f": "sp",
          "t": "inc",
          "label": "deliver"
        },
        {
          "f": "inc",
          "t": "rev",
          "label": "inspect"
        },
        {
          "f": "rev",
          "t": "pb",
          "label": "re-rank",
          "curve": 100
        }
      ],
      "steps": [
        [
          "pb"
        ],
        [
          "pb>plan",
          "plan"
        ],
        [
          "plan>sb",
          "sb"
        ],
        [
          "sb>sp",
          "sp"
        ],
        [
          "sp>inc",
          "inc"
        ],
        [
          "inc>rev",
          "rev"
        ]
      ],
      "note": "Review, learn, re-rank — then start the next sprint.",
      "say": [
        "Scrum organises work into fixed-length sprints of 1–4 weeks. A Product Owner keeps a ranked product backlog. The team pulls the top items into a sprint backlog, builds them, and delivers a working increment.",
        "Stakeholders review the increment before the next sprint. The team reflects on its process, re-ranks the backlog and repeats. Every sprint ends with something that works and could be released."
      ],
      "script": [
        "The first part on screen is Product backlog. Scrum organises work into fixed-length sprints of 1–4 weeks. A Product Owner keeps a ranked product backlog. The team pulls the top items into a sprint backlog, builds them, and delivers a working increment.",
        "Now the diagram adds Sprint planning. Stakeholders review the increment before the next sprint. The team reflects on its process, re-ranks the backlog and repeats. Every sprint ends with something that works and could be released.",
        "Now the diagram adds Sprint backlog. Stakeholders review the increment before the next sprint. The team reflects on its process, re-ranks the backlog and repeats. Every sprint ends with something that works and could be released.",
        "Now the diagram adds Sprint. Stakeholders review the increment before the next sprint. The team reflects on its process, re-ranks the backlog and repeats. Every sprint ends with something that works and could be released.",
        "Now the diagram adds Increment. Stakeholders review the increment before the next sprint. The team reflects on its process, re-ranks the backlog and repeats. Every sprint ends with something that works and could be released.",
        "Now the diagram adds Review + retro. Stakeholders review the increment before the next sprint. The team reflects on its process, re-ranks the backlog and repeats. Every sprint ends with something that works and could be released.",
        "Review, learn, re-rank — then start the next sprint. Stakeholders review the increment before the next sprint. The team reflects on its process, re-ranks the backlog and repeats. Every sprint ends with something that works and could be released."
      ]
    },
    {
      "type": "scene",
      "title": "Sprint 3 · eSewa fee payment",
      "chap": "2 · Scrum",
      "cc": "c2",
      "min": 1.71,
      "auto": 3200,
      "actors": {
        "po": {
          "x": 250,
          "y": 520,
          "color": "#185FA5",
          "mood": "happy",
          "pose": "point",
          "acc": "glasses",
          "label": "Coordinator"
        },
        "team": {
          "x": 760,
          "y": 520,
          "color": "#0F6E56",
          "mood": "happy",
          "pose": "type",
          "label": "Developers"
        },
        "ac": {
          "x": 1280,
          "y": 520,
          "color": "#854F0B",
          "mood": "happy",
          "pose": "hold",
          "hold": "🧾",
          "label": "Accountant"
        },
        "key": {
          "kind": "text",
          "e": "eSewa FEE PAYMENT",
          "x": 800,
          "y": 70,
          "size": 40,
          "color": "#185FA5",
          "hidden": true
        },
        "req": {
          "kind": "text",
          "e": "PRINTABLE RECEIPT",
          "x": 1170,
          "y": 125,
          "size": 36,
          "color": "#0F6E56",
          "hidden": true
        }
      },
      "beats": [
        {
          "cap": "The college coordinator ranks eSewa fee payment first.",
          "do": [
            [
              "say",
              "po",
              "This is our top priority."
            ],
            [
              "show",
              "key"
            ]
          ]
        },
        {
          "cap": "At sprint planning, the team commits to the work.",
          "do": [
            [
              "say",
              "team",
              "We will build this increment."
            ],
            [
              "show",
              "key"
            ]
          ]
        },
        {
          "cap": "The team meets for a 15-minute daily scrum.",
          "do": [
            [
              "say",
              "team",
              "Any blockers today?"
            ]
          ]
        },
        {
          "cap": "On Friday of week 2, the team demos it to the accountant.",
          "do": [
            [
              "say",
              "team",
              "Here is the payment demo."
            ],
            [
              "say",
              "ac",
              "Can I print a receipt?"
            ],
            [
              "show",
              "req"
            ]
          ]
        },
        {
          "cap": "The receipt request returns to the backlog.",
          "do": [
            [
              "show",
              "req"
            ],
            [
              "say",
              "po",
              "I will add it to the backlog."
            ]
          ]
        },
        {
          "cap": "The retrospective records: get sandbox keys earlier.",
          "do": [
            [
              "think",
              "team",
              "Get sandbox keys earlier."
            ],
            [
              "mood",
              "team",
              "happy"
            ]
          ]
        }
      ],
      "script": [
        "The college coordinator ranks eSewa fee payment first.",
        "At sprint planning, the team commits to the work.",
        "The team meets for a 15-minute daily scrum.",
        "On Friday of week 2, the team demos it to the accountant.",
        "The receipt request returns to the backlog.",
        "The retrospective records: get sandbox keys earlier."
      ],
      "say": [
        "The college coordinator is the Product Owner and ranks eSewa fee payment first.",
        "The team commits at sprint planning and meets for a 15-minute daily scrum.",
        "On Friday of week 2, the team demos the payment feature to the accountant, who asks for a printable receipt.",
        "The receipt request goes into the backlog; the retrospective records “get sandbox keys earlier.”"
      ]
    },
    {
      "type": "orbit",
      "title": "Scrum has three kinds of parts",
      "chap": "2 · Scrum",
      "cc": "c2",
      "min": 1.37,
      "center": "SCRUM",
      "r": 205,
      "items": [
        {
          "e": "👤",
          "t": "Product Owner",
          "g": "roles"
        },
        {
          "e": "🧭",
          "t": "Scrum Master",
          "g": "roles"
        },
        {
          "e": "🧑‍💻",
          "t": "Developers",
          "g": "roles"
        },
        {
          "e": "📋",
          "t": "Product backlog",
          "g": "art"
        },
        {
          "e": "📝",
          "t": "Sprint backlog",
          "g": "art"
        },
        {
          "e": "📦",
          "t": "Increment",
          "g": "art"
        },
        {
          "e": "🗓️",
          "t": "Planning",
          "g": "events"
        },
        {
          "e": "⏱️",
          "t": "Daily scrum",
          "g": "events"
        },
        {
          "e": "🎤",
          "t": "Sprint review",
          "g": "events"
        },
        {
          "e": "🔄",
          "t": "Retrospective",
          "g": "events"
        }
      ],
      "groups": {
        "roles": {
          "t": "3 roles",
          "c": "#185FA5"
        },
        "art": {
          "t": "3 artifacts",
          "c": "#0F6E56"
        },
        "events": {
          "t": "4 events",
          "c": "#854F0B"
        }
      },
      "final": "3 roles · 3 artifacts · 4 events",
      "say": [
        "There are three roles: Product Owner, Scrum Master and Developers. There are three artifacts: product backlog, sprint backlog and increment. There are four events: sprint planning, daily scrum, sprint review and sprint retrospective.",
        "The Product Owner decides what matters and sets priority. The Scrum Master supports the process and removes obstacles. Developers build the increment.",
        "In the SIS example, the college IT coordinator is Product Owner; a senior developer at the software firm is Scrum Master; four developers and one tester form the Developers team."
      ],
      "script": [
        "The centre is SCRUM. Ask what components students think belong around it.",
        "Product Owner is one part of SCRUM. There are three roles: Product Owner, Scrum Master and Developers. There are three artifacts: product backlog, sprint backlog and increment. There are four events: sprint planning, daily scrum, sprint review and sprint retrospective.",
        "Scrum Master is one part of SCRUM. The Product Owner decides what matters and sets priority. The Scrum Master supports the process and removes obstacles. Developers build the increment.",
        "Developers is one part of SCRUM. In the SIS example, the college IT coordinator is Product Owner; a senior developer at the software firm is Scrum Master; four developers and one tester form the Developers team.",
        "Product backlog is one part of SCRUM. In the SIS example, the college IT coordinator is Product Owner; a senior developer at the software firm is Scrum Master; four developers and one tester form the Developers team.",
        "Sprint backlog is one part of SCRUM. In the SIS example, the college IT coordinator is Product Owner; a senior developer at the software firm is Scrum Master; four developers and one tester form the Developers team.",
        "Increment is one part of SCRUM. In the SIS example, the college IT coordinator is Product Owner; a senior developer at the software firm is Scrum Master; four developers and one tester form the Developers team.",
        "Planning is one part of SCRUM. In the SIS example, the college IT coordinator is Product Owner; a senior developer at the software firm is Scrum Master; four developers and one tester form the Developers team.",
        "Daily scrum is one part of SCRUM. In the SIS example, the college IT coordinator is Product Owner; a senior developer at the software firm is Scrum Master; four developers and one tester form the Developers team.",
        "Sprint review is one part of SCRUM. In the SIS example, the college IT coordinator is Product Owner; a senior developer at the software firm is Scrum Master; four developers and one tester form the Developers team.",
        "Retrospective is one part of SCRUM. In the SIS example, the college IT coordinator is Product Owner; a senior developer at the software firm is Scrum Master; four developers and one tester form the Developers team.",
        "The groups are now highlighted: 3 roles, 3 artifacts, 4 events.",
        "3 roles · 3 artifacts · 4 events. In the SIS example, the college IT coordinator is Product Owner; a senior developer at the software firm is Scrum Master; four developers and one tester form the Developers team."
      ]
    },
    {
      "type": "table",
      "title": "Scrum artifacts · what is produced?",
      "chap": "2 · Scrum",
      "cc": "c2",
      "min": 0.91,
      "head": [
        "Artifact",
        "Meaning",
        "SIS example"
      ],
      "rows": [
        [
          "Product backlog",
          "Ranked list of everything wanted",
          "Payment, results, SMS, parent login"
        ],
        [
          "Sprint backlog",
          "Chosen items + work plan",
          "eSewa payment + receipt"
        ],
        [
          "Increment",
          "Working, tested result",
          "Fee module students can use"
        ]
      ],
      "say": [
        "The product backlog is the ranked list of everything wanted in the product. In the SIS it includes fee payment, results, SMS and parent login.",
        "The sprint backlog is the work selected for the current sprint plus the plan to deliver it. Here that is eSewa payment and a receipt.",
        "The increment is the working, tested result of the sprint: a fee module students can actually use."
      ],
      "script": [
        "Introduce the table headings: Artifact, Meaning, SIS example. Explain that each row will be revealed one at a time.",
        "Product backlog; Ranked list of everything wanted; Payment, results, SMS, parent login. The product backlog is the ranked list of everything wanted in the product. In the SIS it includes fee payment, results, SMS and parent login.",
        "Sprint backlog; Chosen items + work plan; eSewa payment + receipt. The sprint backlog is the work selected for the current sprint plus the plan to deliver it. Here that is eSewa payment and a receipt.",
        "Increment; Working, tested result; Fee module students can use. The increment is the working, tested result of the sprint: a fee module students can actually use."
      ]
    },
    {
      "type": "table",
      "title": "Scrum events · the team rhythm",
      "chap": "2 · Scrum",
      "cc": "c2",
      "min": 0.91,
      "head": [
        "Event",
        "Purpose",
        "SIS example"
      ],
      "rows": [
        [
          "Sprint planning",
          "Choose work + plan",
          "Monday, week 1"
        ],
        [
          "Daily scrum",
          "15-minute sync",
          "10:00 every morning"
        ],
        [
          "Sprint review",
          "Demo to stakeholders",
          "Friday demo"
        ],
        [
          "Sprint retrospective",
          "Reflect + improve",
          "Test eSewa earlier"
        ]
      ],
      "say": [
        "Sprint planning chooses the sprint items and plans the work. In this example it happens Monday of week 1.",
        "The daily scrum is a 15-minute daily sync on progress and blockers; the example team meets at 10:00 every morning.",
        "The sprint review demonstrates the increment to stakeholders, such as the accountant and principal on Friday.",
        "The retrospective is for the team to reflect and improve its process, such as deciding to test eSewa earlier next time."
      ],
      "script": [
        "Introduce the table headings: Event, Purpose, SIS example. Explain that each row will be revealed one at a time.",
        "Sprint planning; Choose work + plan; Monday, week 1. Sprint planning chooses the sprint items and plans the work. In this example it happens Monday of week 1.",
        "Daily scrum; 15-minute sync; 10:00 every morning. The daily scrum is a 15-minute daily sync on progress and blockers; the example team meets at 10:00 every morning.",
        "Sprint review; Demo to stakeholders; Friday demo. The sprint review demonstrates the increment to stakeholders, such as the accountant and principal on Friday.",
        "Sprint retrospective; Reflect + improve; Test eSewa earlier. The retrospective is for the team to reflect and improve its process, such as deciding to test eSewa earlier next time."
      ]
    },
    {
      "type": "myth",
      "title": "Myth buster",
      "chap": "2 · Scrum",
      "cc": "c2",
      "min": 0.8,
      "myth": "The Scrum Master is the team’s boss.",
      "fact": "The Scrum Master coaches; the PO prioritises; developers decide how.",
      "say": [
        "The Scrum Master is a coach and obstacle-remover who protects the process. The Scrum Master is not the team boss or project manager.",
        "Priorities belong to the Product Owner. Developers decide how to do the work."
      ],
      "script": [
        "Put the belief on screen: “The Scrum Master is the team’s boss.” Ask whether students agree, and wait for a response.",
        "Correct it: The Scrum Master coaches; the PO prioritises; developers decide how. The Scrum Master is a coach and obstacle-remover who protects the process. The Scrum Master is not the team boss or project manager. Priorities belong to the Product Owner. Developers decide how to do the work."
      ]
    },
    {
      "type": "exam",
      "title": "Exam line · Scrum",
      "chap": "2 · Scrum",
      "cc": "c2",
      "min": 0.8,
      "q": "Explain Scrum, including its roles, artifacts and events.",
      "a": "Scrum is an agile framework that delivers work in fixed-length sprints of **1–4 weeks**. Its roles are the **Product Owner** (owns and prioritises the product backlog), **Scrum Master** (coaches the process and removes obstacles), and **Developers** (build the increment). Its artifacts are the **product backlog, sprint backlog and increment**; its events are **sprint planning, daily scrum, sprint review and sprint retrospective**.",
      "say": [
        "Read the answer and emphasise the structure: three roles, three artifacts and four events.",
        "Remember the three groups: roles, artifacts and events.",
        "A sprint is fixed length, between one and four weeks, and ends with a working increment."
      ],
      "script": [
        "Ask students to think of a definition: Explain Scrum, including its roles, artifacts and events. Give them a moment before revealing the model answer.",
        "Read and explain the model answer: Scrum is an agile framework that delivers work in fixed-length sprints of **1–4 weeks**. Its roles are the **Product Owner** (owns and prioritises the product backlog), **Scrum Master** (coaches the process and removes obstacles), and **Developers** (build the increment). Its artifacts are the **product backlog, sprint backlog and increment**; its events are **sprint planning, daily scrum, sprint review and sprint retrospective**. Read the answer and emphasise the structure: three roles, three artifacts and four events."
      ]
    },
    {
      "type": "reveal",
      "title": "XP practices · build quality in",
      "chap": "3 · Extreme Programming",
      "cc": "c3",
      "cols": 3,
      "min": 1.37,
      "items": [
        {
          "e": "👥",
          "t": "Pair programming",
          "s": "Two developers, one keyboard"
        },
        {
          "e": "🧪",
          "t": "Test-driven development",
          "s": "Write tests before code"
        },
        {
          "e": "🔗",
          "t": "Continuous integration",
          "s": "Merge and test many times daily"
        },
        {
          "e": "🧹",
          "t": "Refactoring",
          "s": "Improve structure, same behaviour"
        },
        {
          "e": "📐",
          "t": "Simple design",
          "s": "Build only what is needed now"
        },
        {
          "e": "🤝",
          "t": "On-site customer",
          "s": "Customer available to the team"
        }
      ],
      "punch": "Scrum organises the work. XP guides how to code.",
      "say": [
        "Extreme Programming (XP), created by Kent Beck, is an agile method focused on engineering practices. It takes good practices to the extreme: if code review is good, review constantly; if testing is good, write tests first; if integration is good, integrate many times a day.",
        "XP includes short release cycles and incremental planning with the customer using user stories.",
        "Its engineering practices include pair programming, test-first development and continuous integration.",
        "It also uses simple design and constant refactoring to keep code clean, an on-site or always-available customer, and collective code ownership.",
        "Remember the contrast: Scrum organises the work; XP says how to write the code. Teams often combine both."
      ],
      "script": [
        "Extreme Programming (XP), created by Kent Beck, is an agile method focused on engineering practices. It takes good practices to the extreme: if code review is good, review constantly; if testing is good, write tests first; if integration is good, integrate many times a day.",
        "Pair programming — Two developers, one keyboard. Extreme Programming (XP), created by Kent Beck, is an agile method focused on engineering practices. It takes good practices to the extreme: if code review is good, review constantly; if testing is good, write tests first; if integration is good, integrate many times a day.",
        "Test-driven development — Write tests before code. XP includes short release cycles and incremental planning with the customer using user stories.",
        "Continuous integration — Merge and test many times daily. Its engineering practices include pair programming, test-first development and continuous integration.",
        "Refactoring — Improve structure, same behaviour. It also uses simple design and constant refactoring to keep code clean, an on-site or always-available customer, and collective code ownership.",
        "Simple design — Build only what is needed now. Remember the contrast: Scrum organises the work; XP says how to write the code. Teams often combine both.",
        "On-site customer — Customer available to the team. Remember the contrast: Scrum organises the work; XP says how to write the code. Teams often combine both.",
        "Scrum organises the work. XP guides how to code. Remember the contrast: Scrum organises the work; XP says how to write the code. Teams often combine both."
      ]
    },
    {
      "type": "scene",
      "title": "Fee-fine rule · test before code",
      "chap": "3 · Extreme Programming",
      "cc": "c3",
      "min": 1.71,
      "auto": 3200,
      "actors": {
        "dev": {
          "x": 300,
          "y": 520,
          "color": "#185FA5",
          "mood": "happy",
          "pose": "type",
          "label": "Developer"
        },
        "pair": {
          "x": 760,
          "y": 520,
          "color": "#0F6E56",
          "mood": "happy",
          "pose": "think",
          "label": "Pair partner"
        },
        "tests": {
          "kind": "text",
          "e": "0 days → 0 · 3 days → 150 · 30 days → 1,000",
          "x": 800,
          "y": 70,
          "size": 34,
          "color": "#185FA5",
          "hidden": true
        },
        "rule": {
          "kind": "text",
          "e": "NPR 50 / DAY · MAX NPR 1,000",
          "x": 800,
          "y": 125,
          "size": 34,
          "color": "#854F0B",
          "hidden": true
        }
      },
      "beats": [
        {
          "cap": "The SIS needs a fee-fine rule.",
          "do": [
            [
              "say",
              "dev",
              "Let us define the fine rule."
            ],
            [
              "show",
              "rule"
            ]
          ]
        },
        {
          "cap": "The rule is NPR 50 per day after the deadline, maximum NPR 1,000.",
          "do": [
            [
              "show",
              "rule"
            ],
            [
              "say",
              "pair",
              "We need boundary tests too."
            ]
          ]
        },
        {
          "cap": "First, write tests: 0 days gives 0; 3 days gives 150.",
          "do": [
            [
              "show",
              "tests"
            ]
          ]
        },
        {
          "cap": "Thirty days gives 1,000 because the maximum applies.",
          "do": [
            [
              "show",
              "tests"
            ],
            [
              "say",
              "dev",
              "The cap must be tested."
            ]
          ]
        },
        {
          "cap": "Then write code until all tests pass.",
          "do": [
            [
              "pose",
              "dev",
              "type"
            ],
            [
              "mood",
              "pair",
              "happy"
            ]
          ]
        },
        {
          "cap": "The pair partner spots a missing public-holiday payment case.",
          "do": [
            [
              "say",
              "pair",
              "What about a public holiday?"
            ],
            [
              "mood",
              "dev",
              "shocked"
            ]
          ]
        }
      ],
      "script": [
        "The SIS needs a fee-fine rule.",
        "The rule is NPR 50 per day after the deadline, maximum NPR 1,000.",
        "First, write tests: 0 days gives 0; 3 days gives 150.",
        "Thirty days gives 1,000 because the maximum applies.",
        "Then write code until all tests pass.",
        "The pair partner spots a missing public-holiday payment case."
      ],
      "say": [
        "The SIS fee-fine rule is NPR 50 per day after the deadline, with a maximum of NPR 1,000.",
        "Under test-driven development, the developer writes tests first: zero days gives zero, three days gives 150, and thirty days gives 1,000.",
        "The developer writes code until all tests pass. A pair partner spots the missing public-holiday payment case."
      ]
    },
    {
      "type": "cards",
      "title": "XP · match practice to benefit",
      "chap": "3 · Extreme Programming",
      "cc": "c3",
      "cols": 2,
      "min": 0.91,
      "cards": [
        {
          "e": "👥",
          "f": "Pair programming",
          "b": "Continuous review + shared knowledge",
          "s": "Two developers, one keyboard"
        },
        {
          "e": "🧪",
          "f": "Test-driven development",
          "b": "Fewer defects; safer changes",
          "s": "Test before code"
        },
        {
          "e": "🔗",
          "f": "Continuous integration",
          "b": "Find integration problems early",
          "s": "Merge and test many times daily"
        },
        {
          "e": "🧹",
          "f": "Refactoring",
          "b": "Code stays easy to change",
          "s": "Improve structure without changing behaviour"
        }
      ],
      "say": [
        "Pair programming means two developers work together at one keyboard. It provides continuous review and shares knowledge.",
        "Test-driven development means writing tests before code. It helps reduce defects and makes changes safer.",
        "Continuous integration means merging and testing code many times a day, so integration problems are found early.",
        "Refactoring improves code structure without changing behaviour, keeping it easy to change."
      ],
      "script": [
        "All cards are face down. Ask students to guess each answer before you flip it. Pair programming means two developers work together at one keyboard. It provides continuous review and shares knowledge.",
        "Pair programming: Continuous review + shared knowledge. Two developers, one keyboard. Test-driven development means writing tests before code. It helps reduce defects and makes changes safer.",
        "Test-driven development: Fewer defects; safer changes. Test before code. Continuous integration means merging and testing code many times a day, so integration problems are found early.",
        "Continuous integration: Find integration problems early. Merge and test many times daily. Refactoring improves code structure without changing behaviour, keeping it easy to change.",
        "Refactoring: Code stays easy to change. Improve structure without changing behaviour. Refactoring improves code structure without changing behaviour, keeping it easy to change."
      ]
    },
    {
      "type": "myth",
      "title": "Myth buster",
      "chap": "3 · Extreme Programming",
      "cc": "c3",
      "min": 0.68,
      "myth": "Pair programming halves productivity.",
      "fact": "Pairs find fewer defects and share knowledge.",
      "say": [
        "Pairs produce fewer defects and share knowledge. Less time is lost debugging and dealing with single-person bottlenecks.",
        "Pairing is an investment in quality, not a waste of a developer."
      ],
      "script": [
        "Put the belief on screen: “Pair programming halves productivity.” Ask whether students agree, and wait for a response.",
        "Correct it: Pairs find fewer defects and share knowledge. Pairs produce fewer defects and share knowledge. Less time is lost debugging and dealing with single-person bottlenecks. Pairing is an investment in quality, not a waste of a developer."
      ]
    },
    {
      "type": "exam",
      "title": "Exam line · XP",
      "chap": "3 · Extreme Programming",
      "cc": "c3",
      "min": 0.8,
      "q": "What is XP? Describe its major practices.",
      "a": "Extreme Programming (XP), developed by **Kent Beck**, is an agile method emphasising engineering practices taken to the extreme: short release cycles and incremental planning with user stories, **pair programming, test-driven development, continuous integration, simple design and refactoring**, an on-site customer, and collective code ownership. It aims for high-quality software that can be changed safely and often.",
      "say": [
        "Read the model answer. Ask students to name TDD, pair programming, continuous integration and refactoring from memory.",
        "XP focuses on engineering practices rather than only organising the work.",
        "The exam answer should include Kent Beck and the major practices: user stories, pairing, TDD, CI, simple design, refactoring, on-site customer and collective ownership."
      ],
      "script": [
        "Ask students to think of a definition: What is XP? Describe its major practices. Give them a moment before revealing the model answer.",
        "Read and explain the model answer: Extreme Programming (XP), developed by **Kent Beck**, is an agile method emphasising engineering practices taken to the extreme: short release cycles and incremental planning with user stories, **pair programming, test-driven development, continuous integration, simple design and refactoring**, an on-site customer, and collective code ownership. It aims for high-quality software that can be changed safely and often. Read the model answer. Ask students to name TDD, pair programming, continuous integration and refactoring from memory."
      ]
    },
    {
      "type": "big",
      "emoji": "🧭",
      "chap": "4 · Choosing a model",
      "cc": "c4",
      "min": 0.91,
      "reveal": true,
      "lines": [
        "No model is best for every project.",
        {
          "t": "Match the model to uncertainty, risk, people and contract.",
          "small": true
        }
      ],
      "say": [
        "The choice depends on how stable and clear the requirements are, the size and risk of the project, how available users are, contractual or regulatory needs, and the team’s experience.",
        "Plan-driven and agile approaches sit at two ends of a spectrum. Many real projects combine approaches rather than choosing one pure model."
      ],
      "script": [
        "No model is best for every project.. The choice depends on how stable and clear the requirements are, the size and risk of the project, how available users are, contractual or regulatory needs, and the team’s experience.",
        "Match the model to uncertainty, risk, people and contract.. Plan-driven and agile approaches sit at two ends of a spectrum. Many real projects combine approaches rather than choosing one pure model."
      ]
    },
    {
      "type": "reveal",
      "title": "Four-line model selection rule",
      "chap": "4 · Choosing a model",
      "cc": "c4",
      "cols": 2,
      "min": 1.37,
      "items": [
        {
          "e": "📘",
          "t": "Stable + regulated",
          "s": "Plan-driven / waterfall"
        },
        {
          "e": "🖼️",
          "t": "Unclear UI requirements",
          "s": "Prototyping"
        },
        {
          "e": "⚠️",
          "t": "Large + high-risk",
          "s": "Spiral"
        },
        {
          "e": "🔄",
          "t": "Changing + available customer",
          "s": "Agile"
        }
      ],
      "punch": "Start with the project — not the newest trend.",
      "say": [
        "Stable, regulated and contract-bound work leans towards plan-driven waterfall.",
        "When users cannot clearly describe the interface, prototyping helps them react to a model. It is often used inside another model.",
        "Large, novel and high-risk work leans towards spiral.",
        "Changing requirements, an available customer and a small team point towards agile. The right choice fits the project, not the age or popularity of the model."
      ],
      "script": [
        "Stable, regulated and contract-bound work leans towards plan-driven waterfall.",
        "Stable + regulated — Plan-driven / waterfall. Stable, regulated and contract-bound work leans towards plan-driven waterfall.",
        "Unclear UI requirements — Prototyping. When users cannot clearly describe the interface, prototyping helps them react to a model. It is often used inside another model.",
        "Large + high-risk — Spiral. Large, novel and high-risk work leans towards spiral.",
        "Changing + available customer — Agile. Changing requirements, an available customer and a small team point towards agile. The right choice fits the project, not the age or popularity of the model.",
        "Start with the project — not the newest trend. Changing requirements, an available customer and a small team point towards agile. The right choice fits the project, not the age or popularity of the model."
      ]
    },
    {
      "type": "table",
      "title": "Compare how models handle change",
      "chap": "4 · Choosing a model",
      "cc": "c4",
      "min": 1.37,
      "head": [
        "Model",
        "Requirements",
        "Working software"
      ],
      "rows": [
        [
          "Waterfall",
          "Fixed up front",
          "At the end"
        ],
        [
          "Prototyping",
          "Discovered with users",
          "Early model"
        ],
        [
          "Spiral",
          "Refined each loop",
          "After each loop"
        ],
        [
          "Agile",
          "Evolve every sprint",
          "Every 1–4 weeks"
        ]
      ],
      "say": [
        "Waterfall moves through phases once in order. Requirements are fixed up front and working software arrives at the end.",
        "Prototyping uses a model to discover requirements with users; it gives an early model, not necessarily the final system.",
        "Spiral refines requirements through risk-driven loops and delivers working software after each loop.",
        "Agile evolves requirements every sprint and delivers working software every 1–4 weeks. This is why the requirement and feedback pattern matters when selecting a model."
      ],
      "script": [
        "Introduce the table headings: Model, Requirements, Working software. Explain that each row will be revealed one at a time.",
        "Waterfall; Fixed up front; At the end. Waterfall moves through phases once in order. Requirements are fixed up front and working software arrives at the end.",
        "Prototyping; Discovered with users; Early model. Prototyping uses a model to discover requirements with users; it gives an early model, not necessarily the final system.",
        "Spiral; Refined each loop; After each loop. Spiral refines requirements through risk-driven loops and delivers working software after each loop.",
        "Agile; Evolve every sprint; Every 1–4 weeks. Agile evolves requirements every sprint and delivers working software every 1–4 weeks. This is why the requirement and feedback pattern matters when selecting a model."
      ]
    },
    {
      "type": "scene",
      "title": "Model College needs a hybrid",
      "chap": "4 · Choosing a model",
      "cc": "c4",
      "min": 1.37,
      "auto": 3200,
      "actors": {
        "an": {
          "x": 230,
          "y": 520,
          "color": "#185FA5",
          "mood": "happy",
          "pose": "think",
          "acc": "glasses",
          "label": "Analyst"
        },
        "cl": {
          "x": 760,
          "y": 520,
          "color": "#0F6E56",
          "mood": "happy",
          "pose": "hold",
          "hold": "📋",
          "label": "Coordinator"
        },
        "risk": {
          "kind": "emoji",
          "e": "💳",
          "x": 1300,
          "y": 475,
          "size": 120,
          "label": "Payment integration"
        },
        "ui": {
          "kind": "text",
          "e": "SCREENS UNCLEAR",
          "x": 800,
          "y": 70,
          "size": 40,
          "color": "#854F0B",
          "hidden": true
        },
        "hy": {
          "kind": "text",
          "e": "SCRUM + PROTOTYPES + RISK CHECK",
          "x": 800,
          "y": 125,
          "size": 34,
          "color": "#0F6E56",
          "hidden": true
        }
      },
      "beats": [
        {
          "cap": "The SIS fee and result rules are partly unclear.",
          "do": [
            [
              "think",
              "an",
              "What do users need?"
            ],
            [
              "show",
              "ui"
            ]
          ]
        },
        {
          "cap": "Clerks cannot yet describe the screens.",
          "do": [
            [
              "say",
              "cl",
              "We need to see screen ideas."
            ],
            [
              "show",
              "ui"
            ]
          ]
        },
        {
          "cap": "The coordinator is available weekly; the budget is moderate.",
          "do": [
            [
              "say",
              "cl",
              "I can review every week."
            ]
          ]
        },
        {
          "cap": "The analyst proposes Scrum with throwaway Figma prototypes in the first two sprints.",
          "do": [
            [
              "show",
              "hy"
            ],
            [
              "say",
              "an",
              "Let us prototype early."
            ]
          ]
        },
        {
          "cap": "A small spiral-style risk check comes before payment integration.",
          "do": [
            [
              "show",
              "risk"
            ],
            [
              "show",
              "hy"
            ],
            [
              "pose",
              "an",
              "point"
            ]
          ]
        }
      ],
      "script": [
        "The SIS fee and result rules are partly unclear.",
        "Clerks cannot yet describe the screens.",
        "The coordinator is available weekly; the budget is moderate.",
        "The analyst proposes Scrum with throwaway Figma prototypes in the first two sprints.",
        "A small spiral-style risk check comes before payment integration."
      ],
      "say": [
        "The SIS fee and result rules are partly unclear, clerks cannot describe the screens, the coordinator is available weekly, and the budget is moderate.",
        "The analyst proposes Scrum with throwaway Figma prototypes in the first two sprints.",
        "Before committing to payment integration, the team performs a small spiral-style risk check."
      ]
    },
    {
      "type": "myth",
      "title": "Myth buster",
      "chap": "4 · Choosing a model",
      "cc": "c4",
      "min": 0.8,
      "myth": "Agile is modern, so it is always best.",
      "fact": "Choose for uncertainty, risk, contract and people.",
      "say": [
        "A fixed-price government tender with stable rules is a poor fit for pure agile. A startup app is a poor fit for waterfall.",
        "A project’s uncertainty, risk, contract and people determine fit. “Agile is better” is not a justification."
      ],
      "script": [
        "Put the belief on screen: “Agile is modern, so it is always best.” Ask whether students agree, and wait for a response.",
        "Correct it: Choose for uncertainty, risk, contract and people. A fixed-price government tender with stable rules is a poor fit for pure agile. A startup app is a poor fit for waterfall. A project’s uncertainty, risk, contract and people determine fit. “Agile is better” is not a justification."
      ]
    },
    {
      "type": "exam",
      "title": "Exam line · model selection",
      "chap": "4 · Choosing a model",
      "cc": "c4",
      "min": 0.8,
      "q": "What factors determine the choice of an SDLC model?",
      "a": "Choosing an SDLC model depends on **requirement stability and clarity, project size and risk, user availability, contract and regulatory constraints, and team experience**. Waterfall suits stable, regulated, contract-bound work; prototyping suits unclear, UI-heavy requirements; spiral suits large, high-risk projects; and agile suits changing requirements with an available customer. Real projects often combine models.",
      "say": [
        "Read the model answer. The exam needs both the factors and examples of which model fits which conditions.",
        "Do not claim that one model is universally best.",
        "Use the condition in the question to justify the choice; real projects can combine models."
      ],
      "script": [
        "Ask students to think of a definition: What factors determine the choice of an SDLC model? Give them a moment before revealing the model answer.",
        "Read and explain the model answer: Choosing an SDLC model depends on **requirement stability and clarity, project size and risk, user availability, contract and regulatory constraints, and team experience**. Waterfall suits stable, regulated, contract-bound work; prototyping suits unclear, UI-heavy requirements; spiral suits large, high-risk projects; and agile suits changing requirements with an available customer. Real projects often combine models. Read the model answer. The exam needs both the factors and examples of which model fits which conditions."
      ]
    },
    {
      "type": "table",
      "title": "Capstone · choose for four projects",
      "chap": "Capstone",
      "cc": "c5",
      "min": 1.37,
      "head": [
        "Project",
        "Best-fit model",
        "Main reason"
      ],
      "rows": [
        [
          "VAT-return module; rules set by VAT Act",
          "Waterfall",
          "Fixed law, auditable, tendered"
        ],
        [
          "Pokhara tourist–guide startup app",
          "Agile / Scrum",
          "Uncertain market; small team"
        ],
        [
          "Hospital links lab machines to records",
          "Spiral",
          "Unproven integration; patient safety"
        ],
        [
          "College SIS; unclear screens",
          "Agile + prototyping",
          "Coordinator available"
        ]
      ],
      "say": [
        "We will solve four projects by applying the same decision questions: are requirements clear and stable, is the technology risky, is the customer available, and are there contract or regulatory constraints?",
        "A: Inland Revenue’s VAT-return module has rules fixed by law, is auditable and tendered. Stable requirements and documentation needs point to waterfall.",
        "B: The Pokhara startup’s tourist–guide booking app has an uncertain market and features, available founders and a small team. Choose agile/Scrum with small releases.",
        "C: The provincial hospital is linking lab machines to patient records using unproven integration technology, with patient safety at stake. Choose spiral to resolve technical risk in small loops.",
        "D: The SIS screens are unclear, but the coordinator is available. Choose agile with prototypes early. The worked answer is A waterfall, B agile/Scrum, C spiral, D agile plus prototyping. Full marks require the reason, not only the model name."
      ],
      "script": [
        "Introduce the table headings: Project, Best-fit model, Main reason. Explain that each row will be revealed one at a time.",
        "VAT-return module; rules set by VAT Act; Waterfall; Fixed law, auditable, tendered. We will solve four projects by applying the same decision questions: are requirements clear and stable, is the technology risky, is the customer available, and are there contract or regulatory constraints?",
        "Pokhara tourist–guide startup app; Agile / Scrum; Uncertain market; small team. A: Inland Revenue’s VAT-return module has rules fixed by law, is auditable and tendered. Stable requirements and documentation needs point to waterfall.",
        "Hospital links lab machines to records; Spiral; Unproven integration; patient safety. B: The Pokhara startup’s tourist–guide booking app has an uncertain market and features, available founders and a small team. Choose agile/Scrum with small releases.",
        "College SIS; unclear screens; Agile + prototyping; Coordinator available. C: The provincial hospital is linking lab machines to patient records using unproven integration technology, with patient safety at stake. Choose spiral to resolve technical risk in small loops."
      ]
    },
    {
      "type": "big",
      "title": "The reason earns the marks",
      "chap": "Capstone",
      "cc": "c5",
      "min": 0.91,
      "emoji": "🎯",
      "reveal": true,
      "lines": [
        "Do not just name a model.",
        {
          "t": "Justify it with stability, risk, customer and contract.",
          "small": true
        }
      ],
      "say": [
        "For each capstone project, the decision follows four questions: requirement stability, technology risk, customer availability, and contract or regulation.",
        "For the VAT module, law and tender mean stable and auditable: waterfall. For the startup, uncertain features and available founders mean agile. For the hospital, unproven integration and safety mean spiral. For the SIS, unclear screens and an available coordinator mean agile plus prototyping.",
        "Insist on the justification sentence. A model name without a reason is not a complete answer."
      ],
      "script": [
        "Do not just name a model.. For each capstone project, the decision follows four questions: requirement stability, technology risk, customer availability, and contract or regulation.",
        "Justify it with stability, risk, customer and contract.. For the VAT module, law and tender mean stable and auditable: waterfall. For the startup, uncertain features and available founders mean agile. For the hospital, unproven integration and safety mean spiral. For the SIS, unclear screens and an available coordinator mean agile plus prototyping."
      ]
    },
    {
      "type": "table",
      "title": "Same SIS · two user experiences",
      "chap": "Capstone",
      "cc": "c5",
      "min": 1.37,
      "head": [
        "Waterfall · 9 months",
        "Scrum · 2-week sprints"
      ],
      "rows": [
        [
          "Month 1: interview; sign specification",
          "Sprints 1–2: see fee-screen prototypes"
        ],
        [
          "Months 2–8: no working system; status reports",
          "Sprint 3: use working fee module on real data"
        ],
        [
          "Month 9: acceptance test; missing items costly",
          "Later Fridays: demos; re-rank new needs"
        ]
      ],
      "say": [
        "Now compare the accountant’s experience if the same SIS is built in waterfall over 9 months or Scrum in 2-week sprints.",
        "In waterfall month 1, the accountant is interviewed for requirements and signs the specification. During months 2–8, the accountant sees nothing working, only occasional status reports. In month 9 the whole system arrives for acceptance testing; missing items become costly change requests.",
        "With Scrum, the accountant sees fee-screen prototypes in sprints 1–2 and reacts. In sprint 3, the accountant uses a working fee module on real data. In later sprints, Friday demos let new needs such as scholarship and BS dates be re-ranked into the backlog.",
        "Waterfall gives one early say and one late delivery: low effort, but high risk of mismatch. Scrum asks for regular involvement but delivers usable pieces early and absorbs changes cheaply. The trade-off is user time and contract flexibility versus the risk of building the wrong system."
      ],
      "script": [
        "Introduce the table headings: Waterfall · 9 months, Scrum · 2-week sprints. Explain that each row will be revealed one at a time.",
        "Month 1: interview; sign specification; Sprints 1–2: see fee-screen prototypes. Now compare the accountant’s experience if the same SIS is built in waterfall over 9 months or Scrum in 2-week sprints.",
        "Months 2–8: no working system; status reports; Sprint 3: use working fee module on real data. In waterfall month 1, the accountant is interviewed for requirements and signs the specification. During months 2–8, the accountant sees nothing working, only occasional status reports. In month 9 the whole system arrives for acceptance testing; missing items become costly change requests.",
        "Month 9: acceptance test; missing items costly; Later Fridays: demos; re-rank new needs. With Scrum, the accountant sees fee-screen prototypes in sprints 1–2 and reacts. In sprint 3, the accountant uses a working fee module on real data. In later sprints, Friday demos let new needs such as scholarship and BS dates be re-ranked into the backlog."
      ]
    },
    {
      "type": "timer",
      "title": "Activity · mini sprint planning",
      "chap": "Activity",
      "cc": "c5",
      "min": 5.71,
      "secs": 120,
      "label": "2 min group planning · tap to start",
      "task": [
        {
          "e": "📋",
          "t": "Groups of 4; choose one Product Owner"
        },
        {
          "e": "🧾",
          "t": "List 6 SIS backlog items"
        },
        {
          "e": "🔢",
          "t": "PO ranks by value to students and college"
        },
        {
          "e": "🎯",
          "t": "Pick a 2-week sprint; state its goal"
        }
      ],
      "say": [
        "Put students in groups of four. One person acts as Product Owner. Give groups two minutes to list six SIS backlog items, rank them by value to students and the college, choose what fits in one 2-week sprint and state a sprint goal.",
        "Example backlog items include online fee payment, result view, SMS alerts, parent login, attendance and library.",
        "Take one sprint goal from each group; allow about two minutes for sharing. A good goal is small and valuable: “Students can pay fees by eSewa and get a receipt.”",
        "Draw out the division of responsibility: the Product Owner decides priority; the team decides how much fits."
      ],
      "script": [
        "Put students in groups of four. One person acts as Product Owner. Give groups two minutes to list six SIS backlog items, rank them by value to students and the college, choose what fits in one 2-week sprint and state a sprint goal. Example backlog items include online fee payment, result view, SMS alerts, parent login, attendance and library. Take one sprint goal from each group; allow about two minutes for sharing. A good goal is small and valuable: “Students can pay fees by eSewa and get a receipt.” Draw out the division of responsibility: the Product Owner decides priority; the team decides how much fits."
      ]
    },
    {
      "type": "poll",
      "title": "Quick check 1",
      "chap": "Quiz",
      "cc": "c5",
      "min": 1.14,
      "ans": 1,
      "q": "“Working software over comprehensive documentation” means…",
      "opts": [
        "Never document",
        "Working software matters more; useful docs still matter",
        "Documents must come first",
        "Only code comments are needed"
      ],
      "why": "“Over” ranks the values; it does not delete the right-hand side.",
      "say": [
        "Ask students to vote before revealing. The correct answer is B: working software matters more, but useful documentation still has value. “Over” ranks the values; it does not delete the right-hand side.",
        "This is the meaning of the manifesto’s word “over”.",
        "Do not confuse prioritising working software with abandoning documentation."
      ],
      "script": [
        "Ask students to choose an answer: “Working software over comprehensive documentation” means… Give them time to vote.",
        "The correct answer is Working software matters more; useful docs still matter. “Over” ranks the values; it does not delete the right-hand side. Ask students to vote before revealing. The correct answer is B: working software matters more, but useful documentation still has value. “Over” ranks the values; it does not delete the right-hand side."
      ]
    },
    {
      "type": "poll",
      "title": "Quick check 2",
      "chap": "Quiz",
      "cc": "c5",
      "min": 1.14,
      "ans": 1,
      "q": "Who ranks the product backlog in Scrum?",
      "opts": [
        "Scrum Master",
        "Product Owner",
        "Tester",
        "CEO"
      ],
      "why": "The Product Owner owns the backlog and its priorities.",
      "say": [
        "Take a show of hands, then reveal B: Product Owner. The Product Owner owns the backlog and its priorities; the Scrum Master coaches the process.",
        "The Product Owner is responsible for what is wanted and its priority.",
        "The Scrum Master supports the process; the Developers decide how to build."
      ],
      "script": [
        "Ask students to choose an answer: Who ranks the product backlog in Scrum? Give them time to vote.",
        "The correct answer is Product Owner. The Product Owner owns the backlog and its priorities. Take a show of hands, then reveal B: Product Owner. The Product Owner owns the backlog and its priorities; the Scrum Master coaches the process."
      ]
    },
    {
      "type": "poll",
      "title": "Quick check 3",
      "chap": "Quiz",
      "cc": "c5",
      "min": 1.14,
      "ans": 2,
      "q": "Writing the test before the code is called…",
      "opts": [
        "Refactoring",
        "Pair programming",
        "Test-driven development",
        "Continuous integration"
      ],
      "why": "TDD writes the test first, then code until it passes.",
      "say": [
        "Ask for votes, then reveal C: test-driven development. TDD writes the test before the code; the developer then writes code until the test passes.",
        "TDD stands for test-driven development.",
        "It is one of XP’s engineering practices and starts with a test, not production code."
      ],
      "script": [
        "Ask students to choose an answer: Writing the test before the code is called… Give them time to vote.",
        "The correct answer is Test-driven development. TDD writes the test first, then code until it passes. Ask for votes, then reveal C: test-driven development. TDD writes the test before the code; the developer then writes code until the test passes."
      ]
    },
    {
      "type": "big",
      "title": "Discuss · government tender + agile?",
      "chap": "Quiz",
      "cc": "c5",
      "min": 1.14,
      "emoji": "💬",
      "reveal": true,
      "lines": [
        "Could a Nepali government tender run agile?",
        {
          "t": "What would need to change?",
          "small": true
        }
      ],
      "say": [
        "Invite two or three students to argue both sides. The session material notes that a fixed-price, fixed-scope tender pushes a project towards plan-driven work, regardless of the team’s preference.",
        "Ask what would have to change for agile: the contract would need room for flexible scope and ongoing customer collaboration. Do not turn this into “agile is always better”; ask students to justify the fit."
      ],
      "script": [
        "Could a Nepali government tender run agile?. Invite two or three students to argue both sides. The session material notes that a fixed-price, fixed-scope tender pushes a project towards plan-driven work, regardless of the team’s preference.",
        "What would need to change?. Ask what would have to change for agile: the contract would need room for flexible scope and ongoing customer collaboration. Do not turn this into “agile is always better”; ask students to justify the fit."
      ]
    },
    {
      "type": "big",
      "emoji": "💼",
      "min": 1.71,
      "reveal": true,
      "lines": [
        "This is an employability skill.",
        {
          "t": "Work in a model — and justify why it fits.",
          "small": true
        },
        "“Because the requirements change and the client is available weekly.”"
      ],
      "say": [
        "The session material notes that most Nepali software houses working for foreign clients run Scrum, while most government projects run waterfall by contract.",
        "Being able to work in either approach and justify the choice is a real employability skill. In an interview, “I would choose Scrum because requirements will change and the client is available weekly” is stronger than simply saying “agile is better.”"
      ],
      "script": [
        "This is an employability skill.. The session material notes that most Nepali software houses working for foreign clients run Scrum, while most government projects run waterfall by contract.",
        "Work in a model — and justify why it fits.. Being able to work in either approach and justify the choice is a real employability skill. In an interview, “I would choose Scrum because requirements will change and the client is available weekly” is stronger than simply saying “agile is better.”",
        "“Because the requirements change and the client is available weekly.”. Being able to work in either approach and justify the choice is a real employability skill. In an interview, “I would choose Scrum because requirements will change and the client is available weekly” is stronger than simply saying “agile is better.”"
      ]
    },
    {
      "type": "reveal",
      "title": "Three takeaways",
      "chap": "Summary",
      "cc": "c5",
      "min": 1.76,
      "items": [
        {
          "e": "🔁",
          "t": "Agile = short working cycles",
          "s": "Collaborate; welcome change"
        },
        {
          "e": "🏃",
          "t": "Scrum + XP",
          "s": "Scrum organises; XP engineers"
        },
        {
          "e": "🧭",
          "t": "Choose by project fit",
          "s": "Stability · risk · people · contract"
        }
      ],
      "punch": "Next unit: <b>Project Management</b> — Gantt charts, networks and scheduling.",
      "say": [
        "First takeaway: agile delivers working software in short cycles, collaborates continuously with customers and welcomes change. Remember the four values of the Agile Manifesto.",
        "Second: Scrum has Product Owner, Scrum Master and Developers; product backlog, sprint backlog and increment; planning, daily scrum, review and retrospective. XP adds pairing, TDD, continuous integration and refactoring.",
        "Third: choose the model by requirement stability, risk, customer availability and contract. The four options are waterfall, prototyping, spiral and agile; real projects often blend them.",
        "Next unit is Project Management: activities, Gantt charts, network diagrams and scheduling with project-management software."
      ],
      "script": [
        "First takeaway: agile delivers working software in short cycles, collaborates continuously with customers and welcomes change. Remember the four values of the Agile Manifesto.",
        "Agile = short working cycles — Collaborate; welcome change. First takeaway: agile delivers working software in short cycles, collaborates continuously with customers and welcomes change. Remember the four values of the Agile Manifesto.",
        "Scrum + XP — Scrum organises; XP engineers. Second: Scrum has Product Owner, Scrum Master and Developers; product backlog, sprint backlog and increment; planning, daily scrum, review and retrospective. XP adds pairing, TDD, continuous integration and refactoring.",
        "Choose by project fit — Stability · risk · people · contract. Third: choose the model by requirement stability, risk, customer availability and contract. The four options are waterfall, prototyping, spiral and agile; real projects often blend them.",
        "Next unit: Project Management — Gantt charts, networks and scheduling. Next unit is Project Management: activities, Gantt charts, network diagrams and scheduling with project-management software."
      ]
    }
  ]
};
