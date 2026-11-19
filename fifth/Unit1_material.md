# IT 242 — Unit 1: The Systems Development Environment
### Full Lecturer-Ready Session Material (S1–S6)

**Program:** BIM, 5th Semester · **Course:** IT 242 Software Design and Development · **Unit weight:** 6 lecture hours
**Sessions:** S1–S6 (50 min each, one session per lecture hour) · **Local context:** Nepal / South Asia
**Format:** Markdown — source of truth; the built deck is `IT242_Unit1.pptx`, regenerated via `/usr/bin/python3 build_unit1_pptx.py` → `IT242_Unit1.pptx` (imports `deckkit.py`). Diagrams are built by `build_unit1_images.py` into `images/`. Built to **COURSE_MATERIAL_STANDARD.md** — self-contained, PDF-safe, and carrying the **§7A depth tables** (every confusable set → a comparison table; every "X vs not-X" idea → a concrete-example table; every claim → a scaffolding table). Localised to Nepal's IT and organisational landscape.
**Sources:** **Valacich & George**, *Modern Systems Analysis and Design* 9e (lead text — the 4-phase SDLC, the analyst, the "heart" of the process) · **Sommerville**, *Software Engineering* 10e (plan-driven vs agile, prototyping, spiral, XP, Scrum) · **Dennis, Wixom & Tegarden**, *Systems Analysis & Design: An Object-Oriented Approach with UML* 5e · **Dennis, Wixom & Roth**, *Systems Analysis and Design* 7e. Topic-by-topic mapping is in `Unit1_content_outline.md` §0.

> **How to read this file.** This is written to **carry a full 50 minutes on its own.** Each session
> has **minute markers** `[~X min]`, the actual **explanation to deliver** (prose, not just bullets),
> a **worked Nepal example**, a **common misconception + correction**, a **🎯 exam-ready answer**, an
> embedded **§7A depth table**, a **timed in-class activity**, and lecturer cue cards in `> 🎙️` blocks.
> `[SLIDE]` marks slide-ready blocks; `🖼️` marks diagram cues. Pace tags: `[THEORY] [EXAMPLE]
> [ACTIVITY] [QUIZ]`. Total per session: **5 + 35 + 5 + 3 + 2 = 50 min.** The 33 depth tables below
> (including the running-case table) are the SAME ones generated in `build_unit1_pptx.py`, in the same
> order, so this source and the deck stay in sync.

> ⚠️ **Exam-alignment note.** **No IT 242 past paper was available.** Every **🎯 exam-ready answer**
> and the end-of-unit quiz are derived from the **syllabus wording + the prescribed textbooks**
> (Valacich & George as the lead text), not from a real past paper. Treat the framings as strong model
> answers, and replace them with real-paper phrasing if a TU/BIM IT 242 paper surfaces.

> 📌 **Numbering note.** The official IT 242 syllabus has **no Unit 3** — the units run 1, 2, 4, 5, 6,
> 7, 8 and total **48 lecture hours.** This file keeps the official numbers so references match the
> syllabus: Unit 2 = Project Management, Unit 4 = Planning, Unit 5 = Analysis, Unit 6 = Design,
> Unit 7 = Implementation & Maintenance, Unit 8 = Object-Oriented Development (UML).

> 🏫 **Running case — FICTIONAL.** *Model College* and its *Student Information System (SIS)*
> are invented for teaching. The college, its people, its numbers, and its project are fictional;
> real Nepali services named alongside it (eSewa, Khalti, TU, NRB, Moodle, etc.) are used only as
> familiar context.

---

## Unit 1 — Learning Outcomes
By the end of this unit, students will be able to:
1. **Explain** what an information system is, why software must be developed **systematically**, and what a **systems analyst** does (S1).
2. **Describe** the modern approach to systems analysis & design — its **evolution** and **process- vs data-oriented** thinking (S2).
3. **Name** the four **SDLC phases** with their activities and deliverables, and explain the analysis–design **"heart"** (S3).
4. **Explain** the **waterfall** model — its logic, its problems, and when it is still the right choice (S4).
5. **Explain** **prototyping** (throwaway vs evolutionary) and Boehm's risk-driven **spiral** model (S5).
6. **Explain** **agile** (Manifesto, Scrum, XP), **compare** all models, and **choose** a model for a given project (S6).

> Unit 1 is the **map of the whole course.** Units 4–7 walk the SDLC phases one by one (Planning →
> Analysis → Design → Implementation & Maintenance), Unit 2 manages the project, and Unit 8 redoes it
> the object-oriented way with UML.

### Unit 1 — Roadmap
| This unit (S1–S6) | Where the rest of the course picks it up |
|---|---|
| S1 Information systems, software & the systems analyst | Unit 2 — Project management (Gantt, network diagrams) |
| S2 The modern approach to systems analysis & design | Unit 4 — Planning (project selection, feasibility) |
| S3 The SDLC & the heart of the development process | Unit 5 — Analysis (requirements, DFDs, E-R) |
| S4 The waterfall SDLC | Unit 6 — Design (database, forms, interfaces) |
| S5 Prototyping & spiral development | Unit 7 — Implementation & maintenance |
| S6 Agile methodologies (+ choosing a model) | Unit 8 — Object-oriented development (UML) · *(no Unit 3 in the syllabus)* |

### The running case used in every session

[SLIDE] **Our running case — one college, one system, every model**

> **Deliver (≈2 min, at the start of S1 or as pre-reading):** "Throughout this unit we will build the
> same system again and again — once with each development model — so you can compare the models
> fairly. The organisation is Model College in Pokhara. It is fictional, but every problem it
> has is one you will recognise from real Nepali colleges." Walk the table row by row, and stress the
> last one: because the system stays the same, any difference you see between waterfall, prototyping,
> spiral, and agile is a difference in the **model**, not the **project**.

**📊 Depth table — Our running case — Model College SIS (fictional)**

| Item | Detail |
|---|---|
| Organisation | Model College, Pokhara — ~1,800 BIM/BBA/BBS students (fictional) |
| Today | Admission in a register, fees in Excel, marks in separate sheets per department |
| Pain points | Same student typed 3 times; fee dues found only at exam-form time; result day = chaos |
| Goal | One Student Information System (SIS): admission, fees (with eSewa/Khalti), marks, results, notices |
| Users | Students, parents, admission clerk, accountant, exam section, teachers, principal |
| Why it's useful | Every SDLC model in this unit is shown building THIS system — so you can compare them fairly |

*ℹ️ The lab asks you to write an analysis + design report for a real organisation. This case models that report across Units 1–8.*

> 🎙️ Speaker note: The lab asks students to write an analysis + design report for a real organisation;
> this case is the worked model of that report and returns in Units 2–8.

---
---

# S1 — Information Systems, Software & the Systems Analyst
**Lecture hour 1 of 6 (Unit 1) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Nobody planned to fail"**

> **Deliver (≈2 min):** Tell three short stories. "On result day the results website freezes and
> thousands of students refresh for hours. A cooperative's new software loses a month of deposit
> entries. A college pays for an app that nobody in the office uses. **None of these teams planned to
> fail** — they just didn't build the system **systematically.**"
>
> **Run a quick reaction (≈3 min):** "Which failures have *you* personally suffered?" Take answers —
> results sites, exam-form portals, bank apps, ticket booking. Write them on the side of the board;
> you will come back to them in Concept 2 and in the activity. Then ask the question the session
> answers: **"What IS a 'system', and who makes sure it gets built right?"** Land the agenda:
> **information system → why software is hard → systems analysis & design → the systems analyst.**

> 🎙️ Speaker note: Keep the list of student-suffered failures visible. Most of them will turn out to be
> requirements, planning, or capacity problems — not "bad code" — which is the point of the session.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — What Is an Information System? `[THEORY]` `[~8 min]`

[SLIDE] **IS = IT + people + procedures + data. Buying software ≠ having a system.**

> **Deliver:** Give the definition and write it on the board. **An information system (IS) is a set
> of interrelated components — people, procedures, data, software, hardware, and networks — that work
> together to collect, process, store, and distribute information to support an organisation's
> operations and decisions.** Then make four moves:
> - **IT is only part of it.** Information technology means the hardware, software, and network — the
>   things you can buy and plug in.
> - **The *system* adds three human parts:** the **people** who use it, the **procedures** (rules and
>   steps) they follow, and the **data** itself.
> - **It works as a cycle — input → processing → output → feedback.** A fee is paid (input), the ledger
>   is updated (processing), a receipt and a dues report are produced (output), and the dues report
>   tells the accountant whom to remind (feedback).
> - **A perfect app fails if people or procedures are missing.** If the clerks keep using the old
>   register, the new software is just an expensive screen saver.
>
> Close with the sentence students should remember: **"We bought software" is not the same as "we
> have a system."**

> 🖼️ Visual: `s1_is_components.png` — the six-component wheel around "Information System", with the
> three IT components and the three human components visually grouped.

- 🇳🇵 **Local example (walk through it):** Model College buys a shiny SIS app (that is the
  **IT**). Three months later fees are still kept in Excel. Why? The accountant was never trained
  (**people**), nobody decided that the app — not Excel — is the official record (**procedures**), and
  the old student data was never imported (**data**). **The software works; the information system
  doesn't exist yet.**

> ❌ **Common misconception:** *"An information system is just the software / the computer."*
> ✅ **Correction — say it out loud:** "That is **IT.** An information system also includes the
> **people** who use it, the **procedures** they follow, and the **data.** Most failed projects had
> working software and a missing human or procedural part."

> 🎯 **Exam-ready answer:** "An information system is a set of interrelated components — people,
> procedures, data, software, hardware, and networks — that collect, process, store, and distribute
> information to support operations and decision-making. IT (hardware, software, networks) is only the
> technical part; the IS adds people, procedures, and data, so buying software alone does not create
> a working system."

> 🎙️ Speaker note: ~8 min. Walk the wheel using the college SIS. Emphasise that "we bought software" is
> not "we have a system". Key terms: information system · IT vs IS · people · procedures · data ·
> input–process–output–feedback.

**📊 Depth table — The six components — with the college SIS**

| Component | What it is | In the college SIS | If it is missing… |
|---|---|---|---|
| People | Users & operators | Students, clerks, accountant, exam section | Nobody enters data; system sits idle |
| Procedures | Rules & steps to follow | 'Fee must be cleared before exam form' | Same task done 5 different ways |
| Data | Raw facts stored | Student records, marks, fee payments | No information to produce |
| Software | Programs that process data | SIS web app + MySQL database | Everything back to paper/Excel |
| Hardware | Physical machines | Server, office PCs, receipt printer | Nothing to run the software on |
| Network | Connects the parts | Campus LAN, internet, eSewa link | Departments can't share data |

*ℹ️ Notice that only three rows (software, hardware, network) are 'IT'. The other three are why IT projects fail even when the code works.*

**📊 Depth table — Information technology (IT) vs information system (IS)**

| Dimension | Information technology (IT) | Information system (IS) |
|---|---|---|
| Scope | Hardware, software, networks | IT + people + procedures + data |
| Question it answers | What tools do we have? | How does the organisation get work done with them? |
| Example | A laptop with MySQL installed | The fee-collection process running on that laptop |
| Can be bought? | Yes — off the shelf | Only partly — must be fitted to the organisation |
| Success measured by | Speed, uptime, specs | Better decisions, fewer errors, happier users |
| Nepal example | Ncell 4G network, a cloud server | eSewa bill payment end to end |

*ℹ️ IT is what you can buy; an IS is what the organisation actually runs. eSewa's network and servers are IT — the end-to-end bill-payment service, with its users, rules, and records, is the information system.*

#### Concept 2 — Why Software Must Be Developed Systematically `[THEORY]` `[~8 min]`

[SLIDE] **Coding the wrong thing perfectly is still failure. Process first, code second.**

> **Deliver:** Start from the nature of software. **Software is invisible, easy to change, and
> complex** — and those three properties make it dangerously easy to start coding before anyone has
> agreed what to build. You cannot walk around a half-built program the way you walk around a
> half-built house, so problems stay hidden until late. Then define the remedy: **systematic
> development means following a defined process — understand → plan → design → build → test →
> maintain — so that the right system is built, on time and within budget, and keeps working.**
> Make four points:
> - **Most failures are not coding errors.** They come from unclear requirements, poor planning, little
>   user involvement, and no testing.
> - **Software keeps changing after release**, so it must be built to be maintained.
> - **A defined process makes work visible, checkable, and shareable** across a team — each step
>   produces something others can review.
> - **The "software crisis"** (from the 1960s onward): projects were routinely late, over budget, and
>   unreliable. Systems analysis & design exists *because* of that crisis.

- 🇳🇵 **Local example (walk through it):** Before the SIS project, Model College once paid a freelancer to 'make a fee app'. Nobody wrote down how scholarships, back-paper fees, or late fines work, so the freelancer guessed. Within a month the accountant found wrong dues on half the invoices and went back to Excel. A one-week requirements study would have cost far less than the failed app.

> ❌ **Common misconception:** *"Software development = coding; a good programmer is all you need."*
> ✅ **Correction:** "Coding is **one activity late in the process.** Projects mostly fail because of what
> happens **before** coding (requirements, planning, design) and **after** it (testing, training,
> maintenance)."

> 🎯 **Exam-ready answer:** "Software must be developed systematically because it is invisible,
> changeable, and complex, and most failures come from unclear requirements, poor planning, little user
> involvement, and inadequate testing rather than from coding. A defined process — understand, plan,
> design, build, test, maintain — makes work visible and checkable, so the right system is delivered on
> time, within budget, and remains maintainable."

> 🎙️ Speaker note: ~8 min. Use the failure table; let students guess the cause before revealing each
> row. Link back to the failures they named in the hook. Key terms: software crisis · systematic
> development · requirements · estimation · testing · maintainability.

**📊 Depth table — Why projects fail — cause, consequence, and the practice that prevents it**

| Failure cause | What it looks like (Nepal / IT) | Consequence | Prevented by |
|---|---|---|---|
| Unclear requirements | College app has no 're-totaling' request feature | Rework after launch | Proper analysis (Unit 5) |
| Users not involved | Clerks reject a form layout designed by programmers | System bypassed; Excel returns | User participation, prototyping |
| No capacity planning | Results website freezes on result day | Public anger, lost trust | Design for peak load (Unit 6) |
| Poor estimation | '3-month' cooperative software takes 11 months | Budget overrun, cancelled | Project planning (Unit 2/4) |
| No testing | Fee module double-charges eSewa payments | Refunds, complaints | Testing (Unit 7) |
| No documentation | Only one developer understands the code — then leaves | System can't be changed | Documentation (Unit 7) |
| No change control | Principal adds features every week mid-build | Project never finishes | Baseline plan, scope control |
| Ignored feasibility | Hospital buys a system its staff can't operate | Wasted investment | Feasibility study (Unit 4) |

*ℹ️ Every row maps to a later unit of this course. That is the course's promise: each unit removes one common cause of failure.*

#### Concept 3 — Systems Analysis & Design (SAD) `[THEORY]` `[~7 min]`

[SLIDE] **Analysis asks WHAT is needed. Design decides HOW. Programming builds it.**

> **Deliver:** Define it. **Systems analysis and design is the organised process of studying a
> business problem, deciding what an information system must do (analysis), and specifying how it will
> do it (design) — before and while it is built, installed, and maintained.** Then separate the two
> halves crisply, because this distinction returns in every later unit:
> - **Analysis = the WHAT.** Understand the current situation and the requirements. The analyst
>   interviews users, reads documents, and models what happens today and what should happen.
> - **Design = the HOW.** Turn the requirements into specifications — database tables, screens,
>   reports, program logic — precise enough for programmers to build from.
> - **It is a problem-solving method, not a programming method.** Sometimes the best answer is "change
>   the procedure, not the software."
> - **Its outputs are models and documents** — data flow diagrams (DFDs), entity-relationship (E-R)
>   diagrams, UML diagrams, specifications. Programmers build from these.

- 🇳🇵 **Local example (walk through it):** The exam section complains "result processing is slow".
  **Analysis** discovers the real problem: each department sends marks in a different Excel format, so
  the exam section retypes everything. **Design** then specifies one marks-entry screen with fixed
  columns and validation. Only then does **programming** start — and part of the fix is a new
  **procedure** (one format for all departments), not only new code.

> ❌ **Common misconception:** *"Analysis and design are paperwork before the real work."*
> ✅ **Correction:** "They **are** the real work of deciding what to build. Skipping them only moves the
> thinking into coding, where every changed decision is far more expensive — you will see the
> cost-of-change curve in S4."

> 🎯 **Exam-ready answer:** "Systems analysis and design is the organised process of understanding a
> business problem and developing an information system to solve it. Analysis determines what the
> system must do (requirements, models of current and proposed processes and data); design specifies
> how it will do it (database, interfaces, logic, programs). Its outputs are models and specifications
> from which the system is built."

> 🎙️ Speaker note: ~7 min. Keep "what vs how" crisp — it recurs in every later unit. Key terms:
> systems analysis · systems design · requirements · specification · what vs how.

**📊 Depth table — Analysis vs design vs programming**

|   | Analysis | Design | Programming |
|---|---|---|---|
| Key question | WHAT must the system do? | HOW will it do it? | Build it as designed |
| Main activity | Interview users, study documents | Design database, screens, logic | Write & unit-test code |
| Typical output | Requirements, DFDs, E-R model | Table structures, form layouts, specs | Working programs |
| Main skill | Listening, questioning, modelling | Technical judgement, trade-offs | Coding |
| SIS example | 'Dues must block the exam form' | 'exam_form.status checks fee_balance = 0' | The code that does the check |
| Course unit | Unit 5 | Unit 6 | (Lab / Unit 7 testing) |

*ℹ️ Read the SIS row left to right: one business rule ("dues must block the exam form") is first stated as a requirement, then specified as a database check, then coded. Same rule, three levels of detail.*

#### Concept 4 — The Systems Analyst: the Bridge `[THEORY]` `[~7 min]`

[SLIDE] **Analyst = translator: speaks "accountant" AND "developer".**

> **Deliver:** Define the role. **A systems analyst is the professional who studies an organisation's
> problems and needs, and works with users, managers, and programmers to design an information system
> that meets them.** The analyst translates business language into technical specifications — **a
> bridge between two worlds** that otherwise talk past each other. Then list the four skill areas
> Valacich & George name, with one line each:
> - **Analytical** — see the organisation as a system; diagnose root causes, not symptoms.
> - **Technical** — know what technology can and cannot do (databases, networks, web, payment APIs).
> - **Management** — manage time, resources, risk, and change.
> - **Interpersonal** — interview, listen, negotiate, write, and present.
>
> Pause on the last one: many students assume this is a purely technical job. It is not — half the
> work is getting people to agree on what they actually need.

- 🇳🇵 **Local example (walk through it):** In the SIS project the accountant says **"dues"**, the exam
  chief says **"clearance"**, and the developer needs a field called **`fee_balance`**. The analyst
  discovers they all mean the same thing, gets everyone to agree on one rule ("balance must be zero by
  the exam-form deadline"), and writes it into the specification the developer will code. That is the
  bridge in action.

> ❌ **Common misconception:** *"A systems analyst is just a senior programmer."*
> ✅ **Correction:** "The analyst may **never write production code.** The job is understanding the
> business and specifying the system — which is why communication and analytical skills matter as much
> as technical ones."

> 🎯 **Exam-ready answer:** "A systems analyst studies an organisation's problems and needs and,
> working with users, managers, and developers, designs an information system to meet them — acting as
> a bridge that translates business requirements into technical specifications. The role needs
> analytical, technical, management, and interpersonal skills."

> 🎙️ Speaker note: ~7 min. Point out that interpersonal skills are on the list. Key terms: systems
> analyst · stakeholder · sponsor · end user · analytical / technical / management / interpersonal skills.

**📊 Depth table — The analyst's four skill areas — what they look like on the job**

| Skill area | What it means | SIS task that needs it |
|---|---|---|
| Analytical | Systems thinking, problem solving, root causes | Finding WHY results are late (format chaos, not slow PCs) |
| Technical | Understanding of hardware, software, databases, web | Knowing eSewa/Khalti offer merchant APIs for fee payment |
| Management | Resources, schedule, risk, change | Planning data migration over the Dashain break |
| Interpersonal | Interviewing, listening, writing, negotiating | Getting the accountant and exam chief to agree on one 'dues' rule |

*ℹ️ Notice that only one of the four rows is "technical". The other three — diagnosing, planning, and getting agreement — are why the analyst role exists separately from the programmer role.*

**📊 Depth table — Who's who in a development project**

| Role | Main concern | In the SIS project |
|---|---|---|
| Sponsor / owner | Pays for it; wants business value | College principal & management committee |
| End users | Use it daily; want it easy | Clerks, accountant, teachers, students |
| Systems analyst | Right system, well specified | You — the bridge |
| Project manager | On time, within budget | Coordinator from the IT firm |
| Programmers / developers | Build and unit-test the code | Developers at a Pokhara software company |
| Testers / QA | Find defects before users do | QA engineer checking fee calculations |
| Network / DB administrators | Keep it running and secure | Campus IT officer |

*ℹ️ A stakeholder is anyone affected by or influencing the system. The analyst is the one role that must talk to every other row in this table.*

#### 🛠 ACTIVITY — "Diagnose the failure" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Pick a Nepali app or website that failed you — and diagnose it**

> **Run it:** In pairs (2 min), each student recalls a Nepali website or app that failed them (results
> site, exam form, bank app, ticketing). For it, they **name the most likely failure cause** from the
> S1 failure table and **name which IS component was weakest** (people, procedures, data, software,
> hardware, network). Take three answers aloud (3 min) and note how few of them are "bad code".

> 🎙️ Speaker note: Typical answers — results site down = no capacity planning (hardware/network
> design); exam form rejects valid payments = data/procedure mismatch; app nobody uses = users not
> involved. Draw out that most causes sit **before** or **after** coding.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** Which is NOT a component of an information system (beyond IT)?
a) people  b) procedures  c) data  d) ✅ **the company's logo**
*(Why: the six components are people, procedures, data, software, hardware, network.)*

**MCQ 2.** Analysis answers ___, design answers ___.
a) how / what  b) ✅ **what / how**  c) who / when  d) cost / time
*(Why: analysis = WHAT the system must do (requirements); design = HOW it will do it (specifications).)*

**MCQ 3.** The analyst skill used to get two departments to agree on one rule is:
a) technical  b) analytical  c) ✅ **interpersonal**  d) programming
*(Why: negotiating agreement between people is an interpersonal skill — listening, negotiating, writing.)*

**Discussion prompt:** *Is a programmer who never talks to users doing systems analysis? Why not?*

> 🎙️ Speaker note: The discussion should conclude "no" — analysis means discovering what users need,
> which cannot be done without them.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** every organisation you will work for — bank, cooperative, hospital,
college, software house — runs on information systems. Knowing that the system is **more than its
software** is what separates an analyst from a coder. When a project goes wrong in your first job, the
first question to ask is not "whose code is broken?" but "which component — people, procedures, data,
software, hardware, network — did we neglect?"

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **An information system = people + procedures + data + software + hardware + network**; IT is only the last three.
2. **Software must be developed systematically** — most failures come from requirements, planning, and testing, not code.
3. **SAD: analysis = WHAT, design = HOW;** the systems analyst bridges business and technology with four skill sets.

**Next session (S2):** how systems analysis & design itself evolved, and the "modern approach" used today.

---
---

# S2 — The Modern Approach to Systems Analysis & Design
**Lecture hour 2 of 6 (Unit 1) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"One customer list — or ten?"**

> **Deliver (≈2 min):** "In the 1970s a bank wrote every program from scratch, and **each program kept
> its own copy of the customer list.** Today the same bank plugs together a core-banking package, a
> mobile-banking app, and eSewa/Khalti APIs — **all reading ONE customer database.**"
>
> **Run a quick reaction (≈3 min):** "What changed in how systems are built?" Take answers. Students
> usually say "faster computers" or "the internet". Accept both, then push: the bigger change is in
> **how the work is organised** — what developers write versus what they reuse, and where the data
> lives. Land the agenda: **how SAD evolved → process- vs data-oriented thinking → modern practice
> (sources of software, CASE tools).**

> 🎙️ Speaker note: The "one customer list or ten" image is the bridge to Concept 2. Keep it on the board.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — How Systems Development Evolved `[THEORY]` `[~7 min]`

[SLIDE] **From "write every program" to "assemble and integrate services"**

> **Deliver:** State the arc first. **Systems development has moved from hand-coding isolated programs
> to assembling integrated systems from databases, packages, components, and cloud services.** Each era
> changed both the technology and the **focus** of development — from making computers efficient to
> making organisations effective. Walk the eras:
> - **1950s–60s:** automate existing clerical tasks; machine and assembly language, then third-generation
>   languages (3GLs) like COBOL. Focus = efficiency of the expensive computer.
> - **1970s–80s:** structured methods, databases, personal computers, fourth-generation languages
>   (4GLs) and CASE tools; the systems analyst becomes a recognised profession.
> - **1990s:** client/server computing, ERP packages, and the web; the focus shifts to **integrating**
>   systems across departments.
> - **2000s–today:** web, mobile, cloud, APIs, reusable components, and agile teams. **Most systems are
>   now assembled, not written from scratch.**

- 🇳🇵 **Local example (walk through it):** Model College's current setup is a **1980s-style
  mix** — separate desktop spreadsheets in each office. The modern SIS will not be hand-coded end to
  end: it will use a **database server, a web framework, eSewa/Khalti payment APIs, and an SMS
  gateway** — assembled and integrated, with custom code only where the college is genuinely unique.

> ❌ **Common misconception:** *"Modern development means writing everything from scratch in the newest
> language."*
> ✅ **Correction:** "Modern practice is mostly **assembly and integration** — reusing databases,
> frameworks, packages, and APIs — and writing custom code only for what is truly specific."

> 🎯 **Exam-ready answer:** "Systems development evolved from hand-coding isolated programs to automate
> clerical tasks (1950s–60s), through structured methods, databases, PCs, and CASE tools (1970s–80s), to
> integrating client/server and ERP systems (1990s), and today to assembling web, mobile, and cloud
> services with APIs using agile teams. The focus shifted from computer efficiency to organisational
> effectiveness and speed of change."

> 🎙️ Speaker note: ~7 min. Use the table; ask students which era their own college's setup belongs to.
> Key terms: 3GL / 4GL · structured methods · CASE · ERP · client/server · API · integration.

**📊 Depth table — How systems development evolved — era by era**

| Era | Key technology | Focus of development | How systems were built | Nepal echo |
|---|---|---|---|---|
| 1950s–60s | Mainframes, machine code → 3GLs (COBOL) | Automate clerical tasks | Hand-coded, one program per task | Early bank & census batch processing |
| 1970s | Databases, structured languages | Structured, documented methods | Top-down, structured analysis | Government payroll on mainframes |
| 1980s | PCs, 4GLs, CASE tools | End users get computers | Faster tools, more analysis | Desktop accounting in offices |
| 1990s | Client/server, ERP, the web | Integration across departments | Buy packages, integrate them | Core-banking packages in banks |
| 2000s–now | Web, mobile, cloud, APIs, AI | Speed, change, user experience | Agile teams assembling services | eSewa/Khalti APIs, Nagarik App |

*ℹ️ Older eras haven't vanished — many Nepali offices still run 1980s-style desktop systems next to modern cloud apps.*

#### Concept 2 — Process-Oriented vs Data-Oriented Approaches `[THEORY]` `[~8 min]`

[SLIDE] **Process-oriented = each program owns its data. Data-oriented = data owned once, shared by all.**

> **Deliver:** Define both. **A process-oriented approach designs a system around what it DOES (its
> processes), with each program keeping its own data files. A data-oriented approach designs around the
> DATA the organisation needs, stored once in a shared database that many programs use.** Then name the
> key idea: **separating data from the programs that use it is called application independence.**
> Walk the consequences:
> - **Process-oriented:** data files are built for one program, so the same data is copied many times.
> - **Copies drift apart** → redundancy, inconsistency, wasted storage, and painful reporting.
> - **Data-oriented:** model the data first (E-R diagrams, Unit 5), store it once, let every program share it.
> - **Modern SAD uses BOTH views.** We still model processes (DFDs) and we model data (E-R) — they are
>   two views of one system. What changed is that data is no longer *owned* by each program.

> 🖼️ Visual: `s2_files_vs_db.png` — left: three programs each with its own file (student details
> repeated); right: three programs all pointing at one shared database.

- 🇳🇵 **Local example (walk through it):** A student changes her phone number at admission. In the old
  college setup the fee office still has the old number, so dues reminders never reach her and she is
  **blocked at exam-form time.** In the new SIS there is **one STUDENT table**: update it once, and
  admission, fees, and exams all see the new number immediately.

> ❌ **Common misconception:** *"Data-oriented means we stop modelling processes."*
> ✅ **Correction:** "No — modern SAD models **both.** DFDs (processes) and E-R diagrams (data) are two
> views of the same system; the change is that data is **stored once and shared**, not owned by each
> program."

> 🎯 **Exam-ready answer:** "A process-oriented approach builds the system around its processes, with
> each program owning its data files, which causes redundancy and inconsistency. A data-oriented
> approach models the organisation's data first and stores it once in a shared database used by many
> programs — application independence. Modern SAD combines both: process models (DFDs) and data models
> (E-R)."

> 🎙️ Speaker note: ~8 min. The picture does the work; ask "where does the student's new address go?" on
> each side. Key terms: process-oriented · data-oriented · application independence · redundancy ·
> inconsistency · shared database.

**📊 Depth table — Process-oriented vs data-oriented approach**

| Dimension | Process-oriented | Data-oriented |
|---|---|---|
| Starting question | What does the system do? | What data does the organisation need? |
| Data storage | Separate files per program | One shared, integrated database |
| Redundancy | High — same data stored many times | Low — stored once |
| Consistency | Copies drift apart | One version of the truth |
| Adding a new program | Needs its own new files | Reuses existing data |
| Main model | Data flow diagrams (process models) | Entity-relationship (data models) |
| Course link | Unit 5 — DFDs | Unit 5 — E-R; Unit 6 — database design |

*ℹ️ The last two rows show why this course teaches both DFDs and E-R diagrams in Unit 5: they are not rival methods but the process view and the data view of the same system.*

**📊 Depth table — What separate files actually cost — consequences in the college**

| Problem | What happens in a process-oriented college | Consequence | Shared database fixes it by… |
|---|---|---|---|
| Redundancy | Student name & address in admission, fee, exam files | 3× data entry, 3× storage | Storing the student once |
| Inconsistency | Address updated in admission only | Fee reminder SMS goes to old number | One record, one update |
| Hard reporting | 'Students with dues & low marks' needs 2 files merged | Hours of manual Excel work | One query across tables |
| Hard to change | New 'scholarship' rule needs edits in 3 programs | Slow, error-prone changes | Rules/data in one place |
| Security gaps | Each file has its own (weak) password | Leaks harder to control | Central access control |
| Integrity | Fee file allows a roll no. that doesn't exist | Ghost students, wrong totals | Database constraints (Unit 6) |

*ℹ️ These are the same 'file-processing problems' you met in IT 220 (DBMS) Unit 1 — now seen from the analyst's side.*

#### Concept 3 — Modern Practice: Sources of Software & CASE Tools `[THEORY]` `[~7 min]`

[SLIDE] **Build what makes you unique; buy what everyone does the same way.**

> **Deliver:** Start with the decision every modern project faces. **Modern organisations rarely write
> every system themselves. They choose among sources — build in-house, buy a package, rent a cloud
> (SaaS) service, use open source, or outsource — and they use CASE (computer-aided software
> engineering) tools to model, plan, build, and track the work.** Make four points:
> - **Build vs buy:** build only what is unique to you; buy or rent what is standard (payroll,
>   accounting, email).
> - **Packaged and ERP software must be configured to fit** — or the organisation changes its
>   procedures to fit the package.
> - **CASE / modern tools** support every phase: diagramming, project management, version control,
>   issue tracking, testing.
> - **Choosing the source is itself an analysis decision** — you will do it formally as part of the
>   feasibility work in Unit 4.

- 🇳🇵 **Local example (walk through it):** Model College decides: **accounting** stays in its
  existing package (standard process — **buy**); the **learning platform** is open-source **Moodle**
  (free, adequate); and only the **SIS core** — admission, fee-clearance rules, results — is custom-built
  by a Pokhara firm (**outsourced**, because the rules are college-specific). The analyst models it in
  **draw.io** and tracks work in **Trello.**

> ❌ **Common misconception:** *"Buying a package means no analysis is needed."*
> ✅ **Correction:** "You still must **analyse requirements to choose the right package**, check the fit,
> and decide what to configure or which procedures to change. Bad package choices are a classic
> failure."

> 🎯 **Exam-ready answer:** "Modern organisations obtain software from several sources — in-house
> development, packaged (COTS) software, ERP, cloud/SaaS, open source, and outsourcing — choosing by
> uniqueness of the need, cost, skills, and risk. CASE and modern tools (modelling, project management,
> prototyping, version control, issue tracking, testing) support each SDLC phase."

> 🎙️ Speaker note: ~7 min. Map each source to a real Nepali organisation. The tools table previews the
> lab (PM software + drawing tools). Key terms: build vs buy · COTS · ERP · SaaS · open source ·
> outsourcing · CASE tools.

**📊 Depth table — Sources of software — when each fits**

| Source | What it means | Nepal example | Best when… | Main risk |
|---|---|---|---|---|
| In-house development | Own IT team builds it | A large bank's custom mobile features | Need is unique & strategic | Slow, needs skilled staff |
| Packaged (COTS) | Buy ready-made software | Tally/accounting packages in SMEs | Process is standard | Doesn't fit local rules |
| ERP | Integrated package for the whole firm | ERP in a large manufacturer | Many departments to integrate | Costly, long rollout |
| Cloud / SaaS | Rent software over the internet | Google Workspace for a college | Low upfront cost, fast start | Data abroad, internet needed |
| Open source | Free, modifiable code | Moodle LMS in colleges | Budget is tight, skills exist | Support is up to you |
| Outsourcing | Pay another firm to build/run it | A cooperative hiring a Kathmandu software house | No in-house team | Vendor lock-in, quality |

*ℹ️ Read the "Best when…" column as the decision rule and the "Main risk" column as what the analyst must check before recommending that source.*

**📊 Depth table — CASE & modern development tools — and where you'll use them**

| Tool type | What it does | Example tools | SDLC phase / course unit |
|---|---|---|---|
| Diagramming / modelling | Draw DFDs, E-R, UML | draw.io, Lucidchart, StarUML | Analysis & design (Units 5, 6, 8; lab) |
| Project management | Gantt charts, schedules, resources | MS Project, ProjectLibre, GanttProject | Planning (Unit 2; lab) |
| Prototyping / UI design | Mock up screens quickly | Figma, Balsamiq | Analysis & design (S5, Unit 6) |
| Version control | Track code changes, collaborate | Git, GitHub, GitLab | Implementation (Unit 7) |
| Issue / backlog tracking | Track tasks, bugs, sprints | Jira, Trello, GitHub Issues | All phases; agile (S6) |
| Testing & CI | Automate tests and builds | JUnit/PyTest, GitHub Actions | Implementation (Unit 7) |
| Code generators / frameworks | Generate boilerplate from models | Django/Laravel scaffolding, ORM tools | Design → implementation |

*ℹ️ 'CASE' was the 1980s name for these tools. Today they are separate tools linked together — but the idea (computer support for each phase) is the same.*

#### 🛠 ACTIVITY — "Build, buy, or rent?" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Pick a source of software for five college needs**

> **Run it:** In pairs (3 min), pick a source for each need — (a) college payroll, (b) online fee
> payment, (c) attendance by face recognition, (d) email for 1,800 students, (e) the college's unique
> internal-marks rules. **Justify each in one line** (unique? standard? budget? skills?). Share (2 min)
> and compare choices across pairs.

> 🎙️ Speaker note: Reasonable answers — (a) buy a package; (b) integrate the eSewa/Khalti API; (c) buy/
> SaaS or outsource — it is not core; (d) SaaS (Google/Microsoft); (e) build/outsource custom — it is
> unique. Accept other answers with good reasons.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** Storing the same student's address in three program files causes:
a) application independence  b) ✅ **redundancy & inconsistency**  c) faster reports  d) better security
*(Why: three copies mean three entries and copies that drift apart.)*

**MCQ 2.** "Application independence" means:
a) apps run offline  b) ✅ **data is separated from programs and shared by many of them**  c) each app has its own data  d) apps are open source
*(Why: one shared database, many programs — the core of the data-oriented approach.)*

**MCQ 3.** A college rents Google Workspace for email. This source is:
a) in-house  b) ERP  c) ✅ **cloud / SaaS**  d) outsourcing
*(Why: the software is rented and used over the internet, not owned or built.)*

**Discussion prompt:** *Why do most modern systems get assembled rather than written from scratch?*

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** when you join a project in Nepal you will rarely start from an empty
editor. You will integrate packages, APIs, and databases — and the analyst's first decisions (**what
data, which source**) shape everything after. A wrong "build" decision wastes months; a wrong "buy"
decision locks the organisation into software that does not fit its rules.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Development evolved** from hand-coded single programs to assembling integrated web/mobile/cloud services.
2. **Process-oriented** (each program owns its files) → redundancy; **data-oriented** (one shared database) → application independence.
3. **Modern practice** picks a source (build/buy/SaaS/open source/outsource) and uses CASE-style tools for every phase.

**Next session (S3):** the Systems Development Life Cycle — the phases every project goes through, and its "heart".

---
---

# S3 — Developing Information Systems: the SDLC & the Heart of the Process
**Lecture hour 3 of 6 (Unit 1) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"You don't pour concrete before the drawings"**

> **Deliver (≈2 min):** "When you build a house you don't pour concrete before the drawings, or draw
> before you know who will live there and what they can afford. **Software has the same natural
> order:** decide whether to build, work out what's needed, design it, build it — then live with it
> for years. That order has a name — **the SDLC.**"
>
> **Run a quick reaction (≈3 min):** Ask students to put the house steps in order on the board:
> *budget & permission → family's needs → architect's drawings → construction → living in it & repairs.*
> Then, without comment, write the four SDLC phase names beside them. Students see the mapping
> themselves. Land the agenda: **SDLC definition & four phases → deliverables → recognising phases in
> real tasks → the analysis–design heart → SDLC as a family of models.**

> 🎙️ Speaker note: The house analogy is good for order but bad for one thing — houses are rarely
> redesigned once built, while software changes constantly. Flag that; it sets up "cycle, not line".

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — The Systems Development Life Cycle (SDLC) `[THEORY]` `[~8 min]`

[SLIDE] **Planning → Analysis → Design → Implementation & Maintenance → (back to planning)**

> **Deliver:** Give the definition. **The systems development life cycle (SDLC) is the traditional
> methodology used to develop, maintain, and replace information systems.** Valacich & George describe
> **four phases — Planning, Analysis, Design, and Implementation & Maintenance** — each with its own
> activities and deliverables. Walk the four, one sentence each:
> - **Planning** — identify the need, decide whether it is worth doing, and plan the project.
> - **Analysis** — study the current system; determine and model the requirements.
> - **Design** — specify the database, forms, reports, interfaces, and programs.
> - **Implementation & maintenance** — code, test, install, document, and train; then fix and improve
>   the system for the rest of its working life.
>
> Then the word that matters: it is a **CYCLE.** Maintenance needs eventually trigger new planning, and
> the system goes round again. Finally, connect to the course: **Units 4, 5, 6, and 7 are literally
> these four phases.**

> 🖼️ Visual: `s3_sdlc_cycle.png` — the four phases in a ring with an arrow from Implementation &
> Maintenance back to Planning, each phase labelled with its deliverable.

- 🇳🇵 **Local example (walk through it):** Year 1: the college builds the SIS through all four phases.
  Year 3: **TU changes its grading scheme.** That change request starts a small new trip around the
  cycle — plan the change, analyse the new rule, redesign the result calculation, implement and test
  it. **The SDLC never really ends while the system is in use.**

> ❌ **Common misconception:** *"Maintenance is a small final step after the 'real' project."*
> ✅ **Correction:** "Maintenance usually lasts for the system's **whole working life** and consumes
> **most of its lifetime cost.** Systems must be designed and documented with maintenance in mind from
> day one."

> 🎯 **Exam-ready answer:** "The SDLC is the traditional methodology for developing, maintaining, and
> replacing information systems. In Valacich & George's model it has four phases: Planning (identify
> the need, assess feasibility, plan the project), Analysis (determine and model requirements), Design
> (specify database, interfaces, and programs), and Implementation & Maintenance (code, test, install,
> train, then support and improve). Each phase produces a deliverable for the next, and maintenance
> needs restart the cycle."

> 🎙️ Speaker note: ~8 min. Tie each phase to the course unit that teaches it (U4 planning, U5 analysis,
> U6 design, U7 implementation). Key terms: SDLC · planning · analysis · design · implementation ·
> maintenance · deliverable · baseline project plan.

**📊 Depth table — The four SDLC phases — question, activities, deliverable**

| Phase | Key question | Main activities | Deliverable | Course unit |
|---|---|---|---|---|
| Planning | Why build it? Is it worth it? | Identify need, scope, feasibility, schedule | Baseline project plan | Unit 4 (+ Unit 2) |
| Analysis | What must it do? | Study current system, gather & model requirements | Requirements + models (DFD, E-R) | Unit 5 |
| Design | How will it work? | Database, forms, reports, interfaces, program specs | Design specifications | Unit 6 |
| Implementation & maintenance | Does it work — and keep working? | Code, test, install, document, train, fix, improve | Working system + docs; updates | Unit 7 |

*ℹ️ Each phase ends with a deliverable that the next phase uses as its input — that is what makes the process checkable.*

**📊 Depth table — The SDLC applied — building the college SIS**

| Phase | What happens in the SIS project | Deliverable |
|---|---|---|
| Planning | Principal asks for an SIS; analyst checks cost, benefit, feasibility; scope = admission, fee, exam | Baseline project plan (budget NPR, 9 months, team) |
| Analysis | Interview clerks & accountant; study registers and Excel sheets; draw DFDs and E-R diagram | Requirements document + DFDs + E-R model |
| Design | Design tables (STUDENT, FEE, MARKS), fee-payment screen, result report, menus | Design specification |
| Implementation | Code, test with last year's data, install on the server, train staff, go live before admissions | Working SIS + user manual |
| Maintenance | Add Khalti after year 1; fix a rounding bug; new TU grading rule | Change requests → new versions |

*ℹ️ Read the right-hand column top to bottom: plan → requirements → specification → working system → new versions. Each deliverable is the input to the next row — and the last row feeds back into the first.*

#### Concept 2 — Recognising the Phases in Real Tasks `[EXAMPLE]` `[~6 min]`

[SLIDE] **Whether → What → How → Build & run**

> **Deliver:** Explain the skill. **Exam questions and real projects describe tasks, not phase names.**
> The skill is to read a task and place it in the right phase by asking its key question: is this
> deciding **WHETHER** to build (planning), **WHAT** it must do (analysis), **HOW** it will work
> (design), or **BUILDING/RUNNING** it (implementation & maintenance)? Give the clue words:
> - Feasibility, cost–benefit, scope, schedule → **Planning.**
> - Interviews, questionnaires, DFDs, E-R models, requirements → **Analysis.**
> - Table structures, screen layouts, report formats, program specs → **Design.**
> - Coding, testing, installing, training, bug fixes, upgrades → **Implementation & maintenance.**

- 🇳🇵 **Local example (walk through it):** An exam question says: *"The analyst prepared a
  questionnaire for 200 students about the result notice board."* No phase is named — but a
  questionnaire discovers **WHAT** users need, so it is **Analysis.** If the question said *"the analyst
  chose the font and layout of the result notice"*, that is **Design** (HOW it will look).

> ❌ **Common misconception:** *"Drawing any diagram = design."*
> ✅ **Correction:** "DFDs and E-R diagrams drawn to **understand requirements** are **analysis** models.
> Design diagrams **specify the build** (table structures, screen layouts). Ask what the diagram is FOR."

> 🎯 **Exam-ready answer:** "To place a task in an SDLC phase, apply each phase's key question:
> planning decides whether the project is worthwhile (feasibility, scope, schedule); analysis
> determines what the system must do (interviews, questionnaires, DFDs, E-R models); design specifies
> how it will work (database structures, forms, reports, program specs); implementation and
> maintenance build, test, install, train, and later change the system."

> 🎙️ Speaker note: ~6 min. Run the classification table as a live quiz: cover the Phase and Clue
> columns, read each task, and let the class call the phase. Key terms: phase classification ·
> whether / what / how / build · analysis model vs design specification.

**📊 Depth table — Which SDLC phase is this task?**

| Task | Phase | Clue |
|---|---|---|
| Estimating whether the SIS saves more than it costs | Planning | Deciding WHETHER (cost–benefit) |
| Interviewing the accountant about how dues are calculated | Analysis | Discovering WHAT is needed |
| Drawing a data flow diagram of fee collection | Analysis | Modelling requirements |
| Deciding the FEE table has columns roll_no, amount, paid_on | Design | Specifying HOW (database) |
| Sketching the layout of the online result sheet | Design | Specifying HOW (report/form) |
| Writing the PHP code for the eSewa callback | Implementation | Building |
| Running the SIS on last year's marks to catch errors | Implementation | Testing |
| Training exam-section staff before results | Implementation | Installation & training |
| Adding a new grading rule three years later | Maintenance | Changing a working system |

*ℹ️ The "Clue" column is the method: every answer is justified by one of the four questions (whether / what / how / build), never by the phase name alone.*

#### Concept 3 — The Heart of the Systems Development Process `[THEORY]` `[~7 min]`

[SLIDE] **Analysis ↔ design: the heart beats back and forth until requirements and design agree**

> **Deliver:** Correct the picture students now have. The cycle diagram makes the phases look like a
> neat ring, but **in practice the phases are not a straight line.** Valacich & George call analysis
> and design the **"heart"** of systems development: **they iterate continuously, because designing a
> solution exposes missing requirements, and new requirements change the design.** Planning sets the
> scope going in; implementation draws a finished system out — **but the middle loops.** Give the
> evidence:
> - A screen mock-up shown to users reveals a requirement nobody mentioned.
> - A database design question ("can a student have two guardians?") sends you back to analysis.
> - Each loop sharpens **both** the requirements and the design.
> - Modern methods — prototyping, spiral, agile — are ways of **organising this loop deliberately.**

> 🖼️ Visual: `s3_heart.png` — Planning feeding in on the left, Implementation drawing out on the right,
> and Analysis ⇄ Design in the middle as two chambers with arrows in both directions.

- 🇳🇵 **Local example (walk through it):** While designing the SIS database, the analyst asks "can one
  student be enrolled in two programmes?" Nobody had thought about it. Back in analysis, the exam chief
  confirms **BIM students sometimes take a BBA elective.** The design changes from "one programme per
  student" to an **ENROLMENT** table. That back-and-forth **is** the heart of the process.

> ❌ **Common misconception:** *"The SDLC is a strict one-way sequence: finish analysis completely, then
> start design."*
> ✅ **Correction:** "Real projects iterate between analysis and design continuously. **Models differ in
> how they manage that loop, not in whether it happens.**"

> 🎯 **Exam-ready answer:** "The heart of the systems development process is the continuous iteration
> between analysis and design: designing a solution reveals missing or unclear requirements, and refined
> requirements change the design. Planning sets scope at the start and implementation delivers the
> system at the end, but in the middle analysis and design loop until requirements and design agree."

> 🎙️ Speaker note: ~7 min. The heart idea is the bridge to S4: waterfall tries to stop this loop; S5–S6
> models embrace it. Key terms: heart of the process · iteration · analysis ↔ design · requirements discovery.

**📊 Depth table — The heart in action — design exposes analysis, analysis changes design**

| Design step | What it exposed | Back in analysis… | Design changed to… |
|---|---|---|---|
| Designing the STUDENT table | Can a student have two guardians? | Yes — father abroad, mother local | A separate GUARDIAN table |
| Mock-up of fee screen shown to accountant | 'Where do I enter a scholarship?' | Scholarships reduce dues | Discount field + approval step |
| Designing the result report | Does TU want grade or percentage? | Both, on different documents | Two report formats |
| Designing the eSewa payment flow | What if payment succeeds but SIS is down? | Accountant needs a reconciliation list | Daily reconciliation report |
| Designing login | Do parents log in too? | Yes — to see dues & attendance | Parent role with limited access |
| Designing exam-form screen | Back-paper students pay different fees | Separate back-paper fee rule | Fee rule table, not hard-coded |

*ℹ️ Each row is one heartbeat. A process that forbids going back (strict waterfall) would discover these after coding — at many times the cost.*

#### Concept 4 — One Life Cycle, Many Paths: SDLC Models `[THEORY]` `[~5 min]`

[SLIDE] **Same phases, different paths: once in order, model first, risk loops, or small increments**

> **Deliver:** Close the session by widening the view. **All development methods work through the same
> activities — plan, analyse, design, build, test, maintain. What differs is the PATH:** do it once in
> strict order (**waterfall**), build a quick model first (**prototyping**), loop with risk checks
> (**spiral**), or deliver small working pieces every few weeks (**agile**). These paths are called
> **SDLC models** (or process models). Two families:
> - **Plan-driven models:** plan everything first, then follow the plan.
> - **Iterative / incremental models:** repeat the cycle, delivering more each time.
> - **The choice depends on** how stable the requirements are, the size, the risk, and the users'
>   availability.
> - **S4–S6 cover each model;** S6 ends with how to choose.

- 🇳🇵 **Local example (walk through it):** The same college SIS could be built four ways: **waterfall**
  (9 months, delivered at once), **prototyping** (show screens to clerks in week 2), **spiral** (first
  loop just checks whether eSewa integration is feasible), or **agile** (fee module live in month 2,
  exams in month 4). **Same activities — very different experience for the users.**

> ❌ **Common misconception:** *"The SDLC and agile are opposites."*
> ✅ **Correction:** "Agile still plans, analyses, designs, builds, and tests — it just does all of them
> **in small slices every sprint.** 'SDLC' is the set of activities; waterfall and agile are different
> **models** of walking through them."

> 🎯 **Exam-ready answer:** "An SDLC model (process model) is a particular way of organising the SDLC's
> activities. Plan-driven models such as waterfall perform each phase once in sequence; iterative and
> incremental models — prototyping, spiral, and agile — repeat the cycle, delivering and refining the
> system in steps. The right model depends on requirement stability, size, risk, and user involvement."

> 🎙️ Speaker note: ~5 min. Preview only — this table is the roadmap for S4–S6. Key terms: SDLC model ·
> process model · plan-driven · iterative · incremental.

**📊 Depth table — SDLC models — how each walks the same phases**

| Model | Path through the phases | Users see working software… | Session |
|---|---|---|---|
| Waterfall | Each phase once, in order, signed off | Only near the end | S4 |
| Prototyping | Quick model → feedback → refine, then build | Very early (as a prototype) | S5 |
| Spiral | Repeated loops, each starting with risk analysis | After each loop | S5 |
| Agile (Scrum, XP) | Short sprints, each a mini plan-analyse-design-build-test | Every 1–4 weeks | S6 |

*ℹ️ The third column is the one users feel: "only near the end" versus "every 1–4 weeks" is the single biggest practical difference between the models.*

#### 🛠 ACTIVITY — "Phase sort" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Put eight tasks into their SDLC phases**

> **Run it:** Individually (2 min), students place these 8 tasks into phases — **feasibility study,
> user interviews, E-R diagram, screen layout, unit testing, staff training, bug fix after launch,
> schedule estimate.** Pairs compare (1 min) and mark any disagreement. Class review (2 min): settle
> disagreements using the "whether / what / how / build" question.

> 🎙️ Speaker note: Answer — **Planning:** feasibility study, schedule estimate. **Analysis:** user
> interviews, E-R diagram (conceptual). **Design:** screen layout. **Implementation:** unit testing,
> staff training. **Maintenance:** bug fix after launch.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** The deliverable of the planning phase is:
a) working code  b) ✅ **a baseline project plan**  c) design specifications  d) a user manual
*(Why: planning decides whether and how to proceed; its output is the plan — scope, schedule, resources.)*

**MCQ 2.** Designing a screen shows a requirement nobody mentioned. This illustrates:
a) waterfall  b) ✅ **the analysis–design "heart" of the process**  c) maintenance  d) feasibility
*(Why: design exposes requirements, requirements change design — they iterate.)*

**MCQ 3.** Over a system's whole life, most of the cost usually goes to:
a) planning  b) analysis  c) design  d) ✅ **maintenance**
*(Why: maintenance runs for the system's entire working life.)*

**Discussion prompt:** *Why is it called a life CYCLE and not a life LINE?*

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** the SDLC is the backbone of this course: **Units 4, 5, 6, and 7 are
literally its phases.** If you can place a task in its phase, you can organise any project you join —
you will know what must already exist before you start your task, and what your task must hand to
the next person.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **SDLC = Planning → Analysis → Design → Implementation & Maintenance**, each with a deliverable; maintenance restarts the cycle.
2. **Classify any task by its question:** whether (planning), what (analysis), how (design), build & run (implementation).
3. **Analysis ↔ design is the "heart"** — they iterate; SDLC models are different paths through the same phases.

**Next session (S4):** the oldest path through the SDLC — the waterfall model, its logic, its flaws, and where it still wins.

---
---

# S4 — The Waterfall SDLC
**Lecture hour 4 of 6 (Unit 1) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Where is re-totaling?"**

> **Deliver (≈2 min):** "A university exam section asks for a results system. The team writes **80
> pages of requirements**, gets them signed, and codes for **eight months.** On demo day the exam
> controller asks: **'Where is re-totaling? Where is the back-paper result?'** Nobody asked — and now
> every change means re-opening signed documents."
>
> **Run a quick reaction (≈3 min):** "**How did a careful plan produce the wrong system?**" Take
> answers. Students will blame the analyst ("they should have asked"). Hold that thought — by the end
> of Concept 2 you will show that even a good analyst cannot capture everything up front. Land the
> agenda: **what waterfall is → its problems & the cost of change → when waterfall is genuinely right
> → solved problem.**

> 🎙️ Speaker note: This results-system story is used throughout S4 — the problems table and the
> cost-of-change table both refer back to it.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — The Waterfall Model `[THEORY]` `[~7 min]`

[SLIDE] **Waterfall: finish, sign, and freeze each phase — then flow down to the next**

> **Deliver:** Define it. **The waterfall SDLC is a plan-driven model in which the phases are carried
> out one after another — each phase is completed, documented, and signed off before the next begins,
> like water flowing down steps.** Going back upstream is possible but difficult and expensive. Four
> features:
> - **Strict sequence:** planning → analysis → design → implementation → maintenance.
> - **Each phase produces documents** that are reviewed and **"frozen"** (signed off).
> - **Progress is measured** by completed documents and milestones.
> - **Users mostly participate** at the start (requirements) and the end (acceptance testing).
>
> Then defend it briefly, so students don't dismiss it: waterfall is **not stupid** — it is the natural
> way to manage a **contract**, because every step has a clear output someone can approve and pay for.

> 🖼️ Visual: `s4_waterfall.png` — five stepped boxes cascading down-right, each with a "sign-off" tick,
> and a thin, dashed "costly" arrow pointing back upstream.

- 🇳🇵 **Local example (walk through it):** Model College's contract with Fewa Tech pays on milestones: requirements signed (20%), design approved (20%), system delivered (40%), after a 3-month warranty (20%). That payment structure IS waterfall thinking — each phase must be finished and signed before money and work move to the next.

> ❌ **Common misconception:** *"In waterfall you can never go back to an earlier phase."*
> ✅ **Correction:** "You **can** — but it's slow and expensive, because signed documents, designs, and
> the code built on them must all be reopened. The model **discourages** going back; it doesn't forbid it."

> 🎯 **Exam-ready answer:** "The waterfall SDLC is a sequential, plan-driven model in which each phase —
> planning, analysis, design, implementation, maintenance — is completed, documented, and signed off
> before the next begins. Progress is measured by milestones and documents; returning to an earlier
> phase is possible but costly, so requirements are effectively frozen early."

> 🎙️ Speaker note: ~7 min. Set up Concept 3 (when it's right). Key terms: waterfall · sequential ·
> sign-off · milestone · frozen requirements · plan-driven.

**📊 Depth table — Waterfall stage by stage — input, output, sign-off**

| Stage | Input | Output (frozen document) | Signed off by |
|---|---|---|---|
| Planning | Request from management | Project plan & feasibility report | Sponsor / management |
| Analysis | Project plan | Requirements specification | Users & sponsor |
| Design | Requirements spec | Design specification (DB, screens, programs) | Technical lead, users |
| Implementation | Design spec | Tested, installed system + documentation | Users (acceptance test) |
| Maintenance | Working system + change requests | New versions | Change-control board |

*ℹ️ The "Signed off by" column is what makes waterfall predictable — and also what makes it rigid: every signature is a document that must be reopened if the phase is revisited.*

#### Concept 2 — Problems with Waterfall — and the Cost of Change `[THEORY]` `[~8 min]`

[SLIDE] **Change is cheap on paper, expensive in code, very expensive after release**

> **Deliver:** Name the root weakness first. **Waterfall assumes requirements can be fully known and
> frozen at the start.** In reality **users discover what they need by seeing the system** — but in
> waterfall they see it only near the end, when changes are most expensive. Then state the principle
> that makes this serious: **the later an error is found, the more it costs to fix.** Walk the chain:
> - **Requirements are frozen early** → later learning is unwelcome.
> - **Users are passive** between sign-off and delivery → feedback comes too late.
> - **Errors found in testing or after release** cost many times more than errors caught at requirements.
> - **A long gap before any working software** → high risk of building the wrong thing.
>
> Return to the hook: the analyst who "should have asked" about re-totaling was not lazy. The structural
> problem is **late feedback**, not bad analysis.

> 🖼️ Visual: `s4_cost_curve.png` — cost of fixing a requirement error rising steeply across
> Requirements → Design → Coding → Testing → After release. The ratios are illustrative; the **shape**
> is the lesson.

- 🇳🇵 **Local example (walk through it):** In the results-system story, adding "re-totaling" during the
  requirements interview would have been **one sentence.** Found on demo day, it needs a design change,
  new tables, new screens, changes to finished result code, and full retesting — **plus a contract
  amendment.** Same requirement; roughly **a hundred times the cost.**

> ❌ **Common misconception:** *"Waterfall fails because the team didn't write good enough requirements."*
> ✅ **Correction:** "Even excellent analysts can't capture everything up front — **users learn what they
> need by seeing software.** The structural problem is **late feedback**, not lazy analysis."

> 🎯 **Exam-ready answer:** "Waterfall's main problems stem from freezing requirements early: users give
> feedback only near the end; changes ripple through signed documents, design, and code, so late changes
> are very costly; users are passive between sign-off and acceptance; progress is measured in documents
> rather than working software; and everything is delivered at once. Because the cost of fixing an error
> rises steeply the later it is found, waterfall's late feedback is a serious risk when requirements are
> uncertain."

> 🎙️ Speaker note: ~8 min. The cost-curve ratios are illustrative (Boehm-style); the SHAPE is what
> matters. Key terms: cost of change · late feedback · frozen requirements · big-bang delivery ·
> passive users.

**📊 Depth table — Waterfall's problems — why they happen, what they cost**

| Problem | Why it happens | Consequence in the results-system story |
|---|---|---|
| Requirements frozen early | Signed off before users really know what they need | Re-totaling & back-paper results missing |
| Late feedback | Users see working software only at the end | Mistakes found in month 9, not month 1 |
| Costly change | Change ripples through signed docs, design, code | Every fix needs re-approval & rework |
| Passive users | Little involvement between analysis and acceptance | Users feel the system is 'not theirs' |
| Document-heavy | Progress = paperwork, not working software | Project looks 80% done but nothing runs |
| Big-bang delivery | Everything goes live at once | One serious bug blocks the whole system |

*ℹ️ Each problem in the left column traces back to one cause — requirements frozen before users have seen anything. That is why the fixes in S5–S6 all bring feedback forward.*

**📊 Depth table — The same mistake, found at different times**

| When the 'no re-totaling' gap is found | What fixing it takes | Relative cost |
|---|---|---|
| During requirements interviews | Add one line to the requirements document | ×1 |
| During design review | Update the requirements + add one table & screen to the design | ×5 |
| During coding | Redesign + new code + change existing result code | ×10 |
| During testing | All of the above + retest the whole result module | ×25 |
| After release (results already published) | All of the above + correct published results, public complaints, re-train staff | ×100 |
| Never found | Students file paper applications; manual process runs forever | Hidden, ongoing |

*ℹ️ Ratios are illustrative (widely cited figures run ~1:100 from requirements to post-release). The lesson: find requirements errors early — which waterfall makes hard.*

#### Concept 3 — When Waterfall Is the Right Choice `[THEORY]` `[~6 min]`

[SLIDE] **Clear + stable + contractual or safety-critical → waterfall. Unclear or fast-changing → iterate.**

> **Deliver:** Balance the critique. **Waterfall is not obsolete.** It works well when **requirements are
> clear and stable, the technology is well understood, and the work must be fixed by contract,
> regulation, or safety** — situations where predictability and documentation matter more than
> flexibility. Give the four classic fits:
> - **Stable requirements:** a law, a standard, or an existing manual process already defines them.
> - **Fixed-price contracts and government tenders** need signed specifications and milestones.
> - **Safety-critical / regulated systems** need full documentation and approval trails.
> - **Large teams across sites** need a written plan everyone follows.
>
> The rule of thumb: when **little will change**, waterfall's weakness (late feedback) costs little,
> and its strength (predictability) is worth a lot.

- 🇳🇵 **Local example (walk through it):** The college's staff-payroll module must follow fixed government pay scales, provident-fund and income-tax rules, and the auditor wants signed documents. Those requirements are set by law and won't change mid-project, so waterfall fits that module well — even if the student-facing modules are built iteratively.

> ❌ **Common misconception:** *"Waterfall is always wrong; agile is always better."*
> ✅ **Correction:** "Each model fits some projects. Waterfall suits **stable, well-understood,
> contract-bound, or safety-critical** work; it fails when requirements are **uncertain or keep
> changing.**"

> 🎯 **Exam-ready answer:** "Waterfall is appropriate when requirements are clear, complete, and stable;
> the technology is well understood; and predictability and documentation are required — for example
> fixed-price or tendered contracts, regulated or safety-critical systems, and large multi-site teams.
> It is a poor fit for projects with uncertain or rapidly changing requirements, where iterative models
> reduce risk."

> 🎙️ Speaker note: ~6 min. Many Nepali government tenders are effectively waterfall. Key terms: stable
> requirements · fixed-price contract · tender · safety-critical · regulated · predictability.

**📊 Depth table — Does waterfall fit? — Nepal-flavoured projects**

| Project | Waterfall fits? | Reason | Better choice if not |
|---|---|---|---|
| Payroll system following fixed government pay-scale rules | Yes | Rules are stable and fully documented | — |
| Government e-procurement portal via public tender | Yes | Contract needs signed specs & milestones | — |
| Hospital drug-dosage calculator | Yes (with heavy testing) | Safety-critical; full documentation needed | — |
| Migrating a bank to a new core-banking package | Mostly | Well-defined scope; regulator wants plans | Phased waterfall |
| A startup's new food-delivery app | No | Requirements change weekly with users | Agile |
| A college SIS where clerks can't describe what they want | No | Requirements unclear until users see screens | Prototyping |
| First-ever drone medicine-delivery tracking system | No | High technical risk, unknowns | Spiral |
| A fintech wallet adding features every month | No | Constant change, competition | Agile |

*ℹ️ The "Yes" rows share stable, documented, or regulated requirements; the "No" rows share uncertainty — about users, the market, or the technology. The right-hand column previews S5–S6.*

#### ✏️ SOLVED PROBLEM — Should these projects use waterfall? `[EXAMPLE]` `[~5 min]`

[SLIDE] **Apply the waterfall tests to three projects**

**Problem.** Decide whether waterfall suits each project and justify: **(A)** a Nepal Rastra
Bank-mandated monthly report generator for a bank, format fixed by NRB circular; **(B)** a new mobile
app for a trekking agency that "wants something like Airbnb for guides"; **(C)** a college library
system replacing a well-run manual register.

**Steps.**
1. List the test questions: are requirements clear? stable? is the technology familiar? is there a contract/regulation needing sign-off?
2. **(A)** Format is defined by an NRB circular → clear and stable; regulator wants exact output; familiar tech (reports from a database). All tests pass.
3. **(B)** "Something like Airbnb" → requirements vague; the idea will change as guides and tourists react; market risk is high. Tests fail.
4. **(C)** The manual register already defines the process (issue, return, fine); requirements are clear; library systems are well understood. Tests mostly pass.
5. Match each to a model: pass → waterfall; vague/changing → prototyping or agile; high technical risk → spiral.

**Worked answer.** **(A) Waterfall** — fixed, regulated requirements. **(B) NOT waterfall** — use agile
(or prototyping first) because requirements are vague and will change. **(C) Waterfall is acceptable** —
a well-understood process with stable requirements (a quick prototype of the screens is a cheap safety
net).

> 🎙️ Speaker note: ~5 min. Have students answer before revealing the steps. Reward the **test
> questions** in step 1 — they are the reusable method.

#### 🛠 ACTIVITY — "Find the frozen requirement" `[ACTIVITY]` `[~5 min]`

[SLIDE] **What would the clerks only realise they needed after 9 months?**

> **Run it:** In pairs (3 min), imagine the college SIS was built with strict waterfall and delivered
> after 9 months. **List 3 requirements the clerks or students probably would only realise they needed
> when they saw the system.** For each, estimate where it would have been cheapest to catch it. Share
> (2 min).

> 🎙️ Speaker note: Likely answers — scholarship/discount entry, parent login, SMS on dues, back-paper fee
> rules, Nepali-date (BS) support on receipts. All cheapest to catch in analysis — ideally by **showing
> users early screens** (prototyping, S5).

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** Waterfall's biggest weakness is:
a) too much testing  b) ✅ **late user feedback with requirements frozen early**  c) no documentation  d) too many releases
*(Why: users see working software only near the end, when changes cost most.)*

**MCQ 2.** An error is cheapest to fix when found during:
a) testing  b) coding  c) ✅ **requirements**  d) after release
*(Why: at requirements it is one line in a document; later it ripples through design, code, and tests.)*

**MCQ 3.** Waterfall is the BEST fit for:
a) a startup app changing weekly  b) ✅ **a payroll system with fixed government rules**  c) an untested new technology  d) users who can't describe needs
*(Why: clear, stable, documented requirements — waterfall's ideal case.)*

**Discussion prompt:** *Why do government tenders in Nepal tend to force a waterfall approach?*

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** many projects you'll meet in Nepal — tenders, bank compliance, government
systems — are run waterfall-style **by contract.** Knowing its blind spot (late feedback) lets you add
safety nets such as **early prototypes** and requirement walkthroughs, even inside a waterfall contract.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Waterfall:** phases in strict sequence, each documented and signed off before the next; going back is costly.
2. **Its weakness is late feedback on frozen requirements** — and errors cost far more the later they're found.
3. **It still fits** stable, well-understood, contract-bound, regulated, or safety-critical projects.

**Next session (S5):** two models that bring feedback forward — prototyping and Boehm's risk-driven spiral.

---
---

# S5 — Prototyping & Spiral Development
**Lecture hour 5 of 6 (Unit 1) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"People are bad at describing systems and great at reacting to them"**

> **Deliver (≈2 min):** "Ask a shopkeeper to describe the billing screen they want — **they can't.**
> Show them a rough one and they instantly say: **'No, VAT goes here, and I need Nepali dates.'**
> People are bad at describing systems and great at reacting to them."
>
> **Run a quick reaction (≈3 min):** "What if we showed users **something real in week two instead of
> month nine?**" Ask: what would that cost, and what would it save? Connect to S4: the results-system
> team would have discovered re-totaling in week two. Land the agenda: **prototyping → throwaway vs
> evolutionary → the spiral model → a spiral worked for the SIS.**

> 🎙️ Speaker note: If time allows, sketch a three-box billing screen on the board and ask one student to
> "be the shopkeeper" — the room sees requirements appear in seconds.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Prototyping `[THEORY]` `[~7 min]`

[SLIDE] **Users can't describe it, but they can react to it — so show them early**

> **Deliver:** Define it. **Prototyping is an iterative development approach in which a quick, working
> model of the system (or part of it) is built, shown to users, and revised repeatedly based on their
> feedback — so that real requirements are discovered by reacting to something concrete.** Walk the
> cycle:
> - **Start** with basic, partly-known requirements.
> - **Build a prototype fast** — screens and key functions, no polish.
> - **Users try it and give feedback;** the prototype is revised; repeat.
> - **Stop** when users confirm "yes, that's what we need" — then finalise it or rebuild it properly.
>
> Tie back to S3: prototyping deliberately **speeds up the analysis–design heart.** Each prototype is a
> design; each user reaction is analysis.

> 🖼️ Visual: `s5_prototype_cycle.png` — a loop: identify basic requirements → build prototype → users
> review → revise → (back to review), with an exit arrow "users satisfied → finalise / rebuild".

- 🇳🇵 **Local example (walk through it):** In week 2 of the SIS project the analyst shows the accountant
  a clickable **Figma** fee screen. Within ten minutes: **"I need a scholarship field"**, **"receipts must
  show the Nepali (BS) date"**, and **"show eSewa and cash separately."** Three requirements no interview
  had surfaced — **found for the cost of an afternoon.**

> ❌ **Common misconception:** *"A prototype is the first version of the product."*
> ✅ **Correction:** "Often it is a **quick model with shortcuts** — no security, fake data, no error
> handling — meant to discover requirements. Shipping it as-is creates a fragile system, **unless it was
> planned as an evolutionary prototype.**"

> 🎯 **Exam-ready answer:** "Prototyping is an iterative approach in which a quick working model of the
> system is built, shown to users, and repeatedly refined from their feedback. It uncovers real
> requirements early, increases user involvement, and reduces the risk of building the wrong system. It
> is most useful when requirements are unclear and the user interface is important."

> 🎙️ Speaker note: ~7 min. Key terms: prototype · iterative · user feedback · requirements discovery ·
> mock-up.

**📊 Depth table — When prototyping helps — and when it doesn't**

| Situation | Prototype? | Why |
|---|---|---|
| Clerks can't describe the fee-entry screen they want | Yes | Reacting to screens reveals needs fast |
| A new mobile app for farmers with low digital literacy | Yes | Must test usability with real users |
| Online exam-form flow for 1,800 students | Yes | Flow errors are costly at scale; test early |
| Dashboard for the principal ('show me useful numbers') | Yes | Vague need; mock-ups make it concrete |
| Interest calculation set by NRB formula | Less useful | Logic is fixed by rule, not by user taste |
| Nightly database backup job | No | No user interface; requirements are clear |
| Large back-end batch payroll run | No | Correctness, not look-and-feel, is the issue |

*ℹ️ Prototyping shines where requirements are uncertain and the user interface matters. It adds little for stable, rule-defined, back-end logic.*

#### Concept 2 — Throwaway vs Evolutionary Prototyping `[THEORY]` `[~7 min]`

[SLIDE] **Throwaway = sketch you bin. Evolutionary = first floor of the real building.**

> **Deliver:** Distinguish the two kinds. **A throwaway (exploratory) prototype is built only to learn
> requirements and is then discarded; the real system is built properly from the clarified
> specification. An evolutionary prototype is built carefully from the start and is refined step by
> step into the final system.** Then the four rules:
> - **Throwaway:** quick, cheap, shortcuts allowed — it is a **requirements tool.**
> - **Evolutionary:** built on solid foundations — it **IS** the system, growing.
> - **Decide which one you're building BEFORE you start**, and tell the users.
> - **The danger:** a throwaway prototype being kept "because it already works."

- 🇳🇵 **Local example (walk through it):** The SIS team uses **both.** First, **Figma mock-ups** of every
  screen (throwaway — binned once the specification is signed). Then the **fee module built for real in
  Laravel** and improved every two weeks (evolutionary). When the principal says "the mock-up looks
  finished, launch it!", the analyst explains it has **no database, security, or payment link** behind it.

> ❌ **Common misconception:** *"Every prototype eventually becomes the final product."*
> ✅ **Correction:** "Only **evolutionary** prototypes do. Throwaway prototypes are learning tools;
> keeping one because 'it already works' produces an **insecure, unmaintainable** system."

> 🎯 **Exam-ready answer:** "A throwaway (exploratory) prototype is built quickly, with shortcuts, solely
> to discover and validate requirements, and is then discarded before the real system is built. An
> evolutionary prototype is built to production quality and refined iteratively into the final system.
> The type should be chosen at the start, because treating a throwaway prototype as the product is a
> major risk."

> 🎙️ Speaker note: ~7 min. The key risk is mixing them up; stress the "decide up front" rule. Key terms:
> throwaway prototype · exploratory · evolutionary prototype · scope creep.

**📊 Depth table — Throwaway vs evolutionary prototyping**

| Dimension | Throwaway (exploratory) | Evolutionary |
|---|---|---|
| Purpose | Discover & validate requirements | Grow into the final system |
| After use | Discarded | Refined and delivered |
| Build quality | Quick & dirty is fine | Must be production-quality from the start |
| Tools | Figma, Balsamiq, paper, quick code | Real framework & database |
| Best when | Requirements are very unclear | Requirements are partly clear and grow |
| Main risk | Users think it's nearly finished | Messy structure from constant changes |
| SIS example | Figma mock-ups of fee & result screens | Real fee module refined each fortnight |

*ℹ️ The "Main risk" row is the exam favourite: throwaway's risk is about users' expectations; evolutionary's risk is about the code's structure.*

**📊 Depth table — Prototyping — benefits and the matching risks**

| Benefit | Matching risk | How to manage it |
|---|---|---|
| Requirements discovered early | Scope keeps growing ('just one more feature') | Agree a fixed number of review rounds |
| Users involved & committed | Users expect the final system soon | Explain it's a model; label it 'DRAFT' |
| Misunderstandings caught cheaply | Throwaway code gets kept | Decide throwaway vs evolutionary up front |
| Better usability | Non-visible needs (security, performance) ignored | Add non-functional requirements separately |
| Faster feedback than waterfall | Less documentation produced | Record decisions from each review |

*ℹ️ Every benefit of prototyping comes paired with a risk — and every risk has a cheap management practice. A good analyst names all three columns, not just the first.*

#### Concept 3 — The Spiral Model (Boehm) `[THEORY]` `[~7 min]`

[SLIDE] **Each loop: goal → RISK check → build → plan next. Biggest risk first.**

> **Deliver:** Define it with its author and date. **The spiral model, proposed by Barry Boehm (1988),
> is a risk-driven iterative model. Development proceeds in loops; each loop passes through four
> quadrants — set objectives, identify and resolve risks, develop and test, plan the next loop — so
> that the biggest risks are tackled first, before much money is spent.** Walk the quadrants:
> - **Quadrant 1:** determine objectives, alternatives, and constraints for this loop.
> - **Quadrant 2:** identify and resolve risks — often by building a prototype or simulation.
> - **Quadrant 3:** develop and verify this loop's product (concept, requirements, design, or code).
> - **Quadrant 4:** review with the client and plan the next loop; continue only if the risks are acceptable.
>
> One-line summary for students: **spiral = waterfall's phases + prototyping's loops + explicit risk
> analysis.**

> 🖼️ Visual: `s5_spiral.png` — four quadrants with a spiral line growing outward from the centre; the
> radius = cumulative cost, each crossing of the right axis = a client review.

- 🇳🇵 **Local example (walk through it):** Before committing NPR 28 lakh, the college wants to know whether its three old biometric attendance machines can feed data into the new SIS. Spiral loop 1 only tests that risk with a small prototype connecting one machine. Two machines work; the oldest doesn't — so loop 2 plans a CSV import for it. The big risk was resolved for a fraction of the budget.

> ❌ **Common misconception:** *"Spiral is just waterfall repeated several times."*
> ✅ **Correction:** "The defining feature is **explicit RISK ANALYSIS in every loop** — each loop is chosen
> to attack the biggest remaining risk, and the project can be **stopped** if risks are too high."

> 🎯 **Exam-ready answer:** "The spiral model (Boehm, 1988) is a risk-driven iterative model in which
> development proceeds in loops, each passing through four quadrants: determine objectives,
> alternatives, and constraints; identify and resolve risks (often with prototypes); develop and verify
> the product of that loop; and plan the next loop with the client. It suits large, complex, high-risk
> projects but needs risk-assessment expertise and adds management overhead."

> 🎙️ Speaker note: ~7 min. Key terms: spiral model · Boehm · risk-driven · risk analysis · quadrant ·
> iteration.

**📊 Depth table — The four quadrants — question and SIS example**

| Quadrant | Key question | SIS example (loop 2) |
|---|---|---|
| 1  Objectives | What are we trying to achieve this loop, and what limits us? | Online fee payment; budget NPR 3 lakh; must work with eSewa & Khalti |
| 2  Risk analysis | What could make this fail, and how do we reduce it? | Risk: payment succeeds but SIS doesn't record it → build a test integration |
| 3  Develop & test | Build and verify this loop's product | Payment module built and tested in sandbox mode |
| 4  Plan next | Review with client; is it worth continuing? | Principal approves; next loop = exam forms |

*ℹ️ Quadrant 2 is what makes it a spiral rather than a repeated waterfall: in this loop the whole point is to find out early whether payment succeeding without the SIS recording it can happen.*

#### Concept 4 — The Spiral Worked: the SIS Loop by Loop `[EXAMPLE]` `[~5 min]`

[SLIDE] **Small cheap loops to learn → big loops to build**

> **Deliver:** Make the spiral concrete by watching one project move around it. **Each loop produces
> something more complete — a concept, then a tested risky piece, then requirements and design, then
> the full system — and each loop begins by asking what could still go wrong.** Four observations:
> - **Early loops are small and cheap** — they buy **information.**
> - **Later loops are large** — they buy **finished software.**
> - **Cost and completeness grow outward** with each loop.
> - **The project can stop at any review** if the risk is too high or the value too low.

- 🇳🇵 **Local example (walk through it):** In loop 2 the SIS team discovers that **Khalti's test
  environment needs a business registration certificate** the college hasn't uploaded. Because this was
  found in a small risk loop, it costs **two weeks of paperwork** — not a failed launch at admission
  time with **600 students unable to pay.**

> ❌ **Common misconception:** *"Spiral means you must do exactly four loops."*
> ✅ **Correction:** "The number of loops is **not fixed;** it depends on the risks. Small, low-risk
> projects may need one or two loops; large, risky ones many more."

> 🎯 **Exam-ready answer:** "In a spiral project, early loops are small and cheap and are used to resolve
> the biggest risks (feasibility, unproven technology, unclear requirements), while later loops build
> and deploy the full system. Each loop ends with a client review deciding whether to continue. For the
> college SIS, loops progress from concept and feasibility, to a payment-integration prototype, to
> requirements and design, to build and deployment."

> 🎙️ Speaker note: ~5 min. Walk the loop table row by row. Key terms: loop · risk reduction · load test
> · integration prototype · go/no-go review.

**📊 Depth table — The SIS on the spiral — four loops**

| Loop | Objective | Biggest risk addressed | Product of the loop | Decision |
|---|---|---|---|---|
| 1 | Is an SIS worth it? | Staff refuse change; cost too high | Concept + feasibility study | Go |
| 2 | Online fee payment | eSewa/Khalti integration fails | Tested payment prototype | Go |
| 3 | Full requirements & design | Result rules misunderstood | Requirements + design specs, screen prototypes | Go |
| 4 | Build & deploy | Data migration errors; result-day load | Working SIS, migrated data, load-tested | Release |
| 5 (later) | Mobile app for students | Low uptake | Mobile prototype for 100 students | Decide |

*ℹ️ Read the "Decision" column: every loop ends in a go / release / decide review. Loop 5 shows that the spiral can continue after release — and can stop if uptake is too low.*

**📊 Depth table — Typical project risks and how a spiral loop reduces them**

| Risk | Example | Risk-reduction in that loop |
|---|---|---|
| Unclear requirements | Principal unsure what dashboard to want | UI prototype + review |
| Unproven technology | First time using a payment API | Small integration prototype |
| Performance | Result day: 1,800 students log in at once | Load test / simulation |
| Cost overrun | Budget fixed by management committee | Estimate per loop; stop if over |
| User rejection | Clerks prefer Excel | Involve clerks in every loop's review |
| Data quality | Old Excel data full of duplicates | Trial migration on one batch |

*ℹ️ Each risk is reduced by something small and cheap — a prototype, a test, a trial migration, a review — done BEFORE the expensive build. That is the spiral's whole philosophy in one table.*

#### 🛠 ACTIVITY — "Paper prototype" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Sketch the fee-entry screen — and let the "accountant" react**

> **Run it:** In pairs (3 min): one is the analyst, one is the accountant. The analyst **sketches the SIS
> fee-entry screen on paper.** The "accountant" reacts out loud: what's missing? what's confusing?
> Switch: the analyst lists the new requirements discovered. Share (2 min): **how many new requirements
> did a 3-minute sketch uncover?**

> 🎙️ Speaker note: Typical discoveries — scholarship/discount, payment method (cash/eSewa/Khalti/bank),
> BS date, partial payments, receipt printing, fine for late payment. This is **throwaway prototyping in
> miniature.**

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** A Figma mock-up discarded after requirements are signed is a(n):
a) evolutionary prototype  b) ✅ **throwaway prototype**  c) spiral loop  d) increment
*(Why: it was built only to learn requirements and is then binned.)*

**MCQ 2.** The defining feature of the spiral model is:
a) no documentation  b) one pass through phases  c) ✅ **explicit risk analysis in every loop**  d) daily meetings
*(Why: each loop's second quadrant identifies and resolves risks before building.)*

**MCQ 3.** Who proposed the spiral model?
a) Kent Beck  b) ✅ **Barry Boehm**  c) Winston Royce  d) Ken Schwaber
*(Why: Boehm, 1988. Beck created XP; Royce is associated with waterfall; Schwaber co-created Scrum.)*

**Discussion prompt:** *What's the risk of showing users a prototype that looks finished?*

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** showing a sketch in week 2 is the **cheapest requirements tool you'll ever
have**, and asking **"what could kill this project?"** before each step is how large Nepali projects —
hospital systems, payment integrations, government portals — avoid expensive surprises.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Prototyping:** build a quick model, get feedback, refine — users react better than they describe.
2. **Throwaway** prototypes are discarded learning tools; **evolutionary** prototypes grow into the product — decide up front.
3. **Spiral (Boehm):** loops of objectives → risk analysis → develop & test → plan next; attack the biggest risk first.

**Next session (S6):** agile methodologies (Scrum, XP), and how to choose the right model for a project.

---
---

# S6 — Agile Methodologies (+ Choosing a Model)
**Lecture hour 6 of 6 (Unit 1) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"A new feature every few weeks"**

> **Deliver (≈2 min):** "Wallet apps like **Khalti and eSewa** don't ship one giant release a year — new
> features appear **every few weeks**, shaped by what users did with the last one. Many Kathmandu
> software houses build for foreign clients in **two-week sprints with a demo every other Friday.**"
>
> **Run a quick reaction (≈3 min):** "**How do you develop software that expects change instead of
> fearing it?**" Ask whether anyone has worked or interned at a software house that uses sprints, stand-
> ups, or Jira — let them describe it. Land the agenda: **agile values → Scrum → XP → plan-driven vs
> agile → choosing a model (capstone).**

> 🎙️ Speaker note: Students who have interned will supply vocabulary (sprint, stand-up, ticket) — use
> their words and attach the formal names.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Agile Values: the Agile Manifesto `[THEORY]` `[~7 min]`

[SLIDE] **Agile: small working pieces, often, with the customer, ready to change**

> **Deliver:** Define agile and its foundation. **Agile methodologies are iterative, incremental
> approaches that deliver working software in short cycles and welcome changing requirements.** Their
> shared foundation is the **Agile Manifesto (2001)**, which values **individuals and interactions,
> working software, customer collaboration, and responding to change.** In practice that means:
> - **Deliver small working increments frequently** — weeks, not months.
> - **Plan adaptively:** re-plan every cycle from real feedback.
> - **Keep the customer involved continuously**, not just at sign-off.
> - **Valacich & George:** agile is **adaptive** (not predictive), **people-centred**, and **self-adapting.**
>
> Then stress the manifesto's key word, **"over"**: each value says "X **over** Y" — the right-hand items
> (processes, documentation, contracts, plans) **still have value**, just less.

- 🇳🇵 **Local example (walk through it):** Halfway through the SIS build, the government announces a
  **new fee waiver for students from certain districts.** A waterfall contract would need a formal change
  request and price renegotiation. The agile team adds **"district waiver"** to the backlog, the
  coordinator ranks it top, and it **ships in the next sprint two weeks later.**

> ❌ **Common misconception:** *"Agile means no planning and no documentation."*
> ✅ **Correction:** "Agile teams **plan every sprint** and keep the documentation that is useful. The
> manifesto values working software **MORE** than comprehensive documentation — not **instead of** all
> documentation."

> 🎯 **Exam-ready answer:** "Agile methodologies are iterative, incremental approaches that deliver
> working software in short cycles and adapt to changing requirements. The Agile Manifesto (2001) values
> individuals and interactions over processes and tools, working software over comprehensive
> documentation, customer collaboration over contract negotiation, and responding to change over
> following a plan — while still recognising value in the latter."

> 🎙️ Speaker note: ~7 min. Key terms: agile · Agile Manifesto · iterative · incremental · adaptive
> planning · customer collaboration.

**📊 Depth table — The four agile values — what they mean in practice**

| We value… | …over | What it means | Example |
|---|---|---|---|
| Individuals & interactions | Processes & tools | Talking beats ticket ping-pong | Developer walks over to ask the accountant |
| Working software | Comprehensive documentation | Progress = software that runs | Fee module demoed every 2 weeks |
| Customer collaboration | Contract negotiation | Customer is a partner, not an opponent | College coordinator attends every review |
| Responding to change | Following a plan | Re-plan when you learn | New TU rule added to next sprint |

*ℹ️ The manifesto says the items on the right still have value — agile teams still plan and document — but the items on the left matter more.*

#### Concept 2 — Scrum: the Most-Used Agile Framework `[THEORY]` `[~8 min]`

[SLIDE] **Backlog → sprint → working increment → review → re-rank backlog → repeat**

> **Deliver:** Describe the flow first, then the parts. **Scrum organises work into fixed-length sprints
> (1–4 weeks). A Product Owner keeps a ranked product backlog; the team pulls the top items into a
> sprint backlog, builds them, and delivers a working increment, which is reviewed with stakeholders
> before the next sprint.** Then name the three groups of parts:
> - **Roles:** Product Owner (what & priority), Scrum Master (process & obstacles), Developers (build).
> - **Artifacts:** product backlog, sprint backlog, increment.
> - **Events:** sprint planning, daily scrum (15 min), sprint review, sprint retrospective.
> - **Every sprint ends with something that works** and could be released.

> 🖼️ Visual: `s6_scrum.png` — product backlog → sprint planning → sprint backlog → a circular 1–4-week
> sprint with a small daily-scrum loop → increment → review & retrospective → back to the backlog.

- 🇳🇵 **Local example (walk through it):** Sprint 3 of the SIS: the college coordinator (**Product
  Owner**) ranks **"eSewa fee payment"** top. The team commits to it at **sprint planning**, meets for 15
  minutes each day (**daily scrum**), and on Friday of week 2 **demos it** to the accountant (**sprint
  review**), who asks for a printable receipt. That request goes into the **backlog;** the
  **retrospective** notes "get sandbox keys earlier."

> ❌ **Common misconception:** *"The Scrum Master is the team's boss / project manager."*
> ✅ **Correction:** "The Scrum Master is a **coach and obstacle-remover** who protects the process.
> **Priorities belong to the Product Owner**, and **the developers decide how** to do the work."

> 🎯 **Exam-ready answer:** "Scrum is an agile framework that delivers work in fixed-length sprints of
> 1–4 weeks. Its roles are the Product Owner (owns and prioritises the product backlog), the Scrum
> Master (coaches the process and removes obstacles), and the Developers (build the increment). Its
> artifacts are the product backlog, sprint backlog, and increment; its events are sprint planning, the
> daily scrum, the sprint review, and the sprint retrospective."

> 🎙️ Speaker note: ~8 min. Walk the diagram; then the roles/artifacts/events table. Key terms: Scrum ·
> sprint · Product Owner · Scrum Master · product backlog · sprint backlog · increment · daily scrum ·
> review · retrospective.

**📊 Depth table — Scrum's roles, artifacts, and events**

| Type | Name | What it is | In the SIS project |
|---|---|---|---|
| Role | Product Owner | Owns the backlog and its priorities | College IT coordinator |
| Role | Scrum Master | Coaches the process, removes obstacles | Senior dev at the software firm |
| Role | Developers | Cross-functional team that builds the increment | 4 developers + 1 tester |
| Artifact | Product backlog | Ranked list of everything wanted | Fee payment, results, SMS, parent login… |
| Artifact | Sprint backlog | Items chosen for this sprint + plan | 'eSewa payment + receipt' this sprint |
| Artifact | Increment | Working, tested result of the sprint | Fee module students can actually use |
| Event | Sprint planning | Choose sprint items, plan the work | Monday of week 1 |
| Event | Daily scrum | 15-minute daily sync on progress & blockers | 10:00 every morning |
| Event | Sprint review | Demo the increment to stakeholders | Friday demo to accountant & principal |
| Event | Sprint retrospective | Team reflects and improves its process | 'Test eSewa earlier next time' |

*ℹ️ Three roles, three artifacts, four events — ten items in all. The SIS column shows that each one is a real person, document, or meeting, not an abstraction.*

#### Concept 3 — Extreme Programming (XP) `[THEORY]` `[~6 min]`

[SLIDE] **XP: take good engineering practice to the extreme — pair, test first, integrate constantly**

> **Deliver:** Define it with its creator. **Extreme Programming (XP), created by Kent Beck, is an agile
> method focused on engineering practices.** It takes good practices to the "extreme": **if code review
> is good, review constantly (pair programming); if testing is good, write tests first (test-driven
> development); if integration is good, integrate many times a day.** Group the practices:
> - **Short release cycles** and incremental planning with the customer (user stories).
> - **Pair programming, test-first development, continuous integration.**
> - **Simple design** and constant **refactoring** to keep code clean.
> - An **on-site (or always-available) customer** and **collective code ownership.**
>
> Contrast with Scrum in one line: **Scrum organises the work; XP says how to write the code** — teams
> often combine both.

- 🇳🇵 **Local example (walk through it):** An SIS developer must write the **fee-fine rule** (NPR 50/day
  after the deadline, max NPR 1,000). Under TDD she **first writes tests:** 0 days → 0; 3 days → 150;
  30 days → 1,000. Then she writes code until all pass. When the rule changes next year, the tests
  instantly show what broke. Her **pair partner** spots a missing case: payment on a public holiday.

> ❌ **Common misconception:** *"Pair programming halves productivity because two people do one person's
> work."*
> ✅ **Correction:** "Pairs produce **fewer defects and share knowledge**, so less time is lost to
> debugging and to single-person bottlenecks. It is an **investment in quality**, not a waste."

> 🎯 **Exam-ready answer:** "Extreme Programming (XP), developed by Kent Beck, is an agile method that
> emphasises engineering practices taken to the extreme: short release cycles and incremental planning
> with user stories, pair programming, test-driven development, continuous integration, simple design
> and refactoring, an on-site customer, and collective code ownership. It aims for high-quality software
> that can be changed safely and often."

> 🎙️ Speaker note: ~6 min. Key terms: XP · Kent Beck · user story · pair programming · TDD · continuous
> integration · refactoring.

**📊 Depth table — Key XP practices — what and why**

| Practice | What it is | Benefit |
|---|---|---|
| User stories | Requirements as short customer stories | Small, testable units of value |
| Small releases | Release working software often | Fast feedback, lower risk |
| Pair programming | Two developers, one keyboard | Continuous review, shared knowledge |
| Test-driven development | Write the test before the code | Fewer defects, safe changes |
| Continuous integration | Merge & test code many times a day | Integration problems found early |
| Refactoring | Improve code structure without changing behaviour | Code stays easy to change |
| Simple design | Build only what's needed now | No wasted effort on guesses |
| On-site customer | Customer representative available to the team | Questions answered in minutes |
| Collective ownership | Anyone can improve any code | No single-person bottleneck |

*ℹ️ Read the "Benefit" column as one story: XP's practices exist so that code can be changed often without breaking — which is exactly what agile's "responding to change" demands.*

#### Concept 4 — Choosing a Model: Plan-Driven vs Agile `[THEORY]` `[~7 min]`

[SLIDE] **Match the model to the uncertainty: stable → plan; unclear → prototype; risky → spiral; changing → agile**

> **Deliver:** State the principle. **No model is best for every project.** The choice depends on **how
> stable and clear the requirements are, the size and risk of the project, how available the users are,
> contractual or regulatory needs, and the team's experience.** Plan-driven and agile approaches sit at
> **two ends of a spectrum**, and many real projects mix them. The four-line rule:
> - **Stable, regulated, contract-bound** → plan-driven (waterfall).
> - **Unclear UI requirements** → prototyping (often inside another model).
> - **Large, novel, high-risk** → spiral.
> - **Changing requirements, available customer, small team** → agile.

- 🇳🇵 **Local example (walk through it):** Model College's SIS: the fee and result rules are
  partly unclear, clerks can't describe screens, the coordinator is available weekly, and the budget is
  moderate. The analyst proposes **Scrum with throwaway Figma prototypes in the first two sprints**, plus
  a small **spiral-style risk check on payment integration** before committing — a hybrid.

> ❌ **Common misconception:** *"Pick the newest model — agile is modern, so it's always best."*
> ✅ **Correction:** "The right model **fits the project's uncertainty, risk, contract, and people.** A
> fixed-price government tender with stable rules is a poor fit for pure agile; a startup app is a poor
> fit for waterfall."

> 🎯 **Exam-ready answer:** "Choosing an SDLC model depends on requirement stability and clarity, project
> size and risk, user availability, contract and regulatory constraints, and team experience. Waterfall
> suits stable, regulated, contract-bound work; prototyping suits unclear, UI-heavy requirements; spiral
> suits large, high-risk projects; and agile suits changing requirements with an available customer. Real
> projects often combine models."

> 🎙️ Speaker note: ~7 min. Then the capstone solved problems. Key terms: plan-driven vs agile · model
> selection · requirement stability · risk · hybrid approach.

**📊 Depth table — The four models side by side**

| Dimension | Waterfall | Prototyping | Spiral | Agile (Scrum/XP) |
|---|---|---|---|---|
| Core idea | Phases once, in order | Show a model, refine | Risk-driven loops | Short sprints of working software |
| Requirements | Fixed up front | Discovered by users | Refined each loop | Evolve every sprint |
| User involvement | Start & end | High during prototyping | At each loop review | Continuous |
| Working software | At the end | Early (as a model) | After each loop | Every 1–4 weeks |
| Handling change | Costly | Easy before finalising | Planned per loop | Expected & welcomed |
| Documentation | Heavy | Light during prototyping | Moderate–heavy | Just enough |
| Best for | Stable, regulated, contract work | Unclear UI requirements | Large, high-risk projects | Changing needs, available customer |
| Main weakness | Late feedback | Throwaway kept / scope creep | Needs risk expertise; overhead | Hard with fixed-price contracts, large teams |

*ℹ️ This is the unit's master revision table. Learn it by rows ("how does each model treat requirements?") rather than by columns — exam questions compare models on one dimension at a time.*

**📊 Depth table — Plan-driven vs agile**

| Dimension | Plan-driven | Agile |
|---|---|---|
| Planning | Detailed, up front | Continuous, every sprint |
| Requirements | Specified and frozen early | Emerge and change |
| Progress measured by | Milestones & documents | Working software |
| Customer role | Signs off at gates | Collaborates throughout |
| Team size suited | Large, distributed | Small, co-located or well-connected |
| Contract style | Fixed price, fixed scope | Time-and-materials, flexible scope |
| Nepal example | Government tender for a records system | A fintech app adding features monthly |

*ℹ️ The contract row is often decisive in Nepal: a fixed-price, fixed-scope tender pushes a project towards plan-driven work regardless of the team's preference.*

**📊 Depth table — If the project looks like this… → start with this model**

| If… | …then lean towards | Because |
|---|---|---|
| Requirements are fixed by law/regulation and well understood | Waterfall | Predictability & documentation win |
| It's a fixed-price government tender | Waterfall (+ early prototype) | Contract needs signed specs |
| Users can't describe what they want, UI is central | Prototyping | Users react better than they describe |
| It's large and uses unproven technology | Spiral | Resolve the biggest risks cheaply first |
| Requirements change often and the customer is available | Agile (Scrum) | Short cycles absorb change |
| Quality of fast-changing code is critical | Agile with XP practices | TDD & CI make change safe |
| Small team, startup, uncertain market | Agile | Learn from real users quickly |

*ℹ️ Real projects often blend: e.g. waterfall overall with prototypes in analysis, or Scrum sprints using XP practices.*

#### ✏️ SOLVED PROBLEM 1 (Capstone) — Choose and justify a model for four projects `[EXAMPLE]` `[~5 min]`

[SLIDE] **Choose and justify a model — four projects**

**Problem.** Choose an SDLC model for each and justify: **(A)** Inland Revenue's VAT-return module,
rules set by the VAT Act; **(B)** a Pokhara startup's tourist–guide booking app; **(C)** a provincial
hospital's first system linking lab machines to patient records; **(D)** the college SIS (unclear
screens, available coordinator).

**Steps.**
1. For each project ask: requirements clear & stable? technology risky? customer available? contract/regulation?
2. **(A)** Rules fixed by law, auditable, tendered → requirements stable, documentation needed → **waterfall.**
3. **(B)** Market and features uncertain, founders always available, small team → **agile (Scrum)** with small releases.
4. **(C)** Unproven integration with old lab machines, patient safety → resolve technical risk first in small loops → **spiral.**
5. **(D)** Screens unclear but rules partly known, coordinator available → **agile with prototypes early (hybrid).**

**Worked answer.** **(A) Waterfall. (B) Agile/Scrum. (C) Spiral. (D) Agile + prototyping.** Full marks
need the **REASON** (stability, risk, customer availability, contract), not just the model's name.

> 🎙️ Speaker note: ~5 min. Insist on the justification sentence.

#### ✏️ SOLVED PROBLEM 2 — Same system, two models: what changes for the users? `[EXAMPLE]` `[~4 min]`

[SLIDE] **The accountant's experience — waterfall vs Scrum**

**Problem.** Compare what the college accountant experiences if the SIS is built **(i) waterfall over 9
months**, or **(ii) Scrum in 2-week sprints.**

**Steps.**
1. Waterfall month 1: accountant interviewed for requirements; signs the specification.
2. Waterfall months 2–8: sees nothing working; occasional status reports.
3. Waterfall month 9: whole system arrives; acceptance test; missing items become costly change requests.
4. Scrum sprint 1–2: sees fee-screen prototypes; reacts. Sprint 3: uses a working fee module on real data.
5. Scrum later sprints: each Friday demo; new needs (scholarship, BS dates) re-ranked into the backlog.

**Worked answer.** Waterfall gives the accountant **one early say and one late delivery** — low effort,
high risk of a mismatch. Scrum asks for **regular involvement** but delivers usable pieces early and
absorbs changes cheaply. The trade-off is **user time and contract flexibility versus risk of building
the wrong system.**

> 🎙️ Speaker note: ~4 min. If short of time, set this one as reading — it is fully self-contained.

#### 🛠 ACTIVITY — "Run a mini sprint planning" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Rank the backlog, pick a sprint, state the sprint goal**

> **Run it:** Groups of 4 (one is the Product Owner). List **6 SIS backlog items** (e.g. online fee
> payment, result view, SMS alerts, parent login, attendance, library). The **PO ranks them** by value to
> students & college. The team **picks what fits in one 2-week sprint** and states the **sprint goal.**
> Share one sprint goal per group (2 min).

> 🎙️ Speaker note: Good sprints are small and valuable — e.g. "Students can pay fees by eSewa and get a
> receipt." Draw out that **the PO decides priority; the team decides how much fits.**

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** "Working software over comprehensive documentation" means:
a) never document  b) ✅ **working software matters more, but useful docs still have value**  c) docs come first  d) only code comments
*(Why: the manifesto's "over" ranks the values; it does not delete the right-hand side.)*

**MCQ 2.** Who ranks the product backlog in Scrum?
a) Scrum Master  b) ✅ **Product Owner**  c) the tester  d) the CEO
*(Why: the PO owns the backlog and its priorities; the Scrum Master coaches the process.)*

**MCQ 3.** Writing the test before the code is the XP practice called:
a) refactoring  b) pair programming  c) ✅ **test-driven development**  d) continuous integration

**MCQ 4.** A large project with unproven technology suits which model best?
a) waterfall  b) ✅ **spiral**  c) pure throwaway prototyping  d) none
*(Why: spiral resolves the biggest technical risks in small loops before the big spend.)*

**Discussion prompt:** *Could a Nepali government tender be run in an agile way? What would have to change?*

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** most Nepali software houses working for foreign clients run **Scrum**; most
government projects run **waterfall by contract.** Being able to work in — and **justify** — either is a
real employability skill. In an interview, "I'd choose Scrum because the requirements will change and
the client is available weekly" beats "agile is better" every time.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Agile:** short cycles of working software, continuous customer collaboration, change welcomed (Manifesto's 4 values).
2. **Scrum** = PO, Scrum Master, Developers; backlog → sprint → increment → review/retro. **XP** = pairing, TDD, CI, refactoring.
3. **Choose the model** by requirement stability, risk, customer availability, and contract: waterfall · prototyping · spiral · agile.

**Next unit (Unit 2):** **Project Management** — activities, Gantt charts, network diagrams, and scheduling with project-management software.

---
---

# 📄 UNIT 1 — CHEAT SHEET
*One-page revision reference — what to read the night before the exam.*

| Topic | The compressed essentials |
|---|---|
| **Information system (S1)** | IS = people + procedures + data + software + hardware + network (IT = last three). Failures mostly from requirements, planning, testing — not code. Analysis = WHAT, design = HOW. Analyst = bridge; skills: analytical, technical, management, interpersonal. |
| **Modern approach (S2)** | Evolution: hand-coded programs → structured/DB/CASE → ERP/client-server/web → cloud/APIs/agile. Process-oriented (own files → redundancy) vs data-oriented (one shared DB → application independence). Sources: in-house, COTS, ERP, SaaS, open source, outsourcing. |
| **SDLC (S3)** | Planning (baseline project plan) → Analysis (requirements, DFD, E-R) → Design (specs) → Implementation & Maintenance (system, docs, updates). Cycle, not line. HEART = analysis ↔ design iterate. Maintenance = most lifetime cost. |
| **Waterfall (S4)** | Sequential, signed-off phases; documents frozen. Problems: late feedback, frozen requirements, costly change (≈1 : 100 req → after release), passive users, big-bang. Fits: stable, regulated, fixed-price/tender, safety-critical. |
| **Prototyping & spiral (S5)** | Prototype: build → feedback → refine. Throwaway (discard; requirements tool) vs evolutionary (grows into product). Spiral (Boehm 1988): objectives → RISK analysis → develop & test → plan next; risk-driven loops. |
| **Agile (S6)** | Manifesto: individuals & interactions · working software · customer collaboration · responding to change. Scrum: PO, SM, Developers; product/sprint backlog, increment; planning, daily scrum, review, retro. XP (Beck): pairing, TDD, CI, refactoring, small releases. |

---

# 📖 UNIT 1 — GLOSSARY
*Key terms — quick reference.*

| Term | Definition |
|---|---|
| **Information system (IS)** | People, procedures, data, software, hardware & network working together. |
| **Information technology (IT)** | The hardware, software & network part of an IS. |
| **Systems analysis** | Determining WHAT an information system must do. |
| **Systems design** | Specifying HOW the system will do it. |
| **Systems analyst** | Professional who bridges business needs and technical design. |
| **Stakeholder** | Anyone affected by or influencing the system. |
| **Process-oriented approach** | Design around processes; each program owns its data files. |
| **Data-oriented approach** | Design around shared data stored once in a database. |
| **Application independence** | Separating data from the programs that use it. |
| **CASE tools** | Computer-aided software engineering — tool support for each phase. |
| **COTS / packaged software** | Ready-made software bought off the shelf. |
| **SaaS** | Software rented over the internet (cloud). |
| **SDLC** | Systems development life cycle — planning, analysis, design, implementation & maintenance. |
| **Baseline project plan** | The planning phase's deliverable: scope, schedule, resources. |
| **Heart of the process** | The continuous iteration between analysis and design. |
| **Waterfall** | Sequential model; each phase signed off before the next. |
| **Cost of change** | The rising cost of fixing an error the later it is found. |
| **Prototype** | A quick working model used to get user feedback. |
| **Throwaway prototype** | Built to learn requirements, then discarded. |
| **Evolutionary prototype** | Refined step by step into the final system. |
| **Spiral model** | Boehm's risk-driven model of repeated four-quadrant loops. |
| **Agile** | Iterative, incremental development welcoming change. |
| **Sprint** | Fixed 1–4 week Scrum cycle producing an increment. |
| **Product backlog** | Ranked list of all desired features (owned by the PO). |
| **XP** | Extreme Programming — pairing, TDD, CI, refactoring, small releases. |

---

# 📋 UNIT 1 — END-OF-UNIT QUIZ
*Use as a 15–20 min in-class quiz or a take-home review. Answer key at the end.*
*(Note: no IT 242 past paper was available — these are built from the syllabus and textbooks.)*

### Section A — Multiple Choice (1 mark each)
1. Which is part of an information system but NOT of information technology?
   a) hardware  b) software  c) procedures  d) network
2. Systems analysis determines:
   a) WHAT the system must do  b) HOW the system will be coded  c) which server to buy  d) the programming language
3. Storing the same data in many separate program files causes:
   a) application independence  b) faster reporting  c) better security  d) redundancy & inconsistency
4. Separating data from the programs that use it is called:
   a) outsourcing  b) application independence  c) refactoring  d) process orientation
5. The deliverable of the planning phase is:
   a) a baseline project plan  b) a requirements document  c) design specifications  d) a working system
6. The "heart" of the systems development process is:
   a) coding and testing  b) planning and implementation  c) the iteration between analysis and design  d) maintenance
7. Over a system's lifetime, most of the cost usually goes to:
   a) planning  b) analysis  c) design  d) maintenance
8. Waterfall's main weakness is:
   a) too much testing  b) late feedback on requirements frozen early  c) no documentation  d) too many releases
9. A mock-up discarded once the specification is signed is:
   a) a throwaway prototype  b) an evolutionary prototype  c) a sprint increment  d) a spiral loop
10. The defining feature of the spiral model is:
    a) daily stand-up meetings  b) one pass through each phase  c) no documentation  d) explicit risk analysis in every loop
11. The Scrum role that ranks the product backlog is the:
    a) Scrum Master  b) Developer  c) Product Owner  d) Project sponsor
12. Writing tests before writing the code is the XP practice called:
    a) pair programming  b) test-driven development  c) refactoring  d) continuous integration

### Section B — Short Answer (2 marks each)
13. **Define an information system** and list its **six components.**
14. Name the **four skill areas** of a systems analyst.
15. Distinguish **process-oriented** and **data-oriented** approaches.
16. List the **SDLC phases** with **one deliverable each.**
17. Give **three problems** of the waterfall model.
18. State the **four values** of the Agile Manifesto.

### Section C — Applied (3 marks each)
19. Explain **throwaway vs evolutionary prototyping** with an example of each from a college or bank system.
20. **Draw the spiral model** and explain **one loop** for a Nepali project of your choice.
21. **Choose and justify an SDLC model** for: (a) a VAT-return module, (b) a startup delivery app, (c) a hospital lab-integration system.

### Section D — Discussion (open-ended)
22. "**Agile is always better than waterfall.**" Do you agree? Argue using the conditions under which each model fits.

---

### ✅ Answer Key (Section A)
1-c · 2-a · 3-d · 4-b · 5-a · 6-c · 7-d · 8-b · 9-a · 10-d · 11-c · 12-b

> **Sections B–D: grade on key terms.** **Q13** — interrelated components that collect, process, store,
> and distribute information to support operations and decisions + all six: people, procedures, data,
> software, hardware, network. **Q14** — analytical, technical, management, interpersonal. **Q15** —
> process-oriented: built around what the system does, each program owns its files (redundancy,
> inconsistency); data-oriented: built around data stored once in a shared database (application
> independence); credit "modern SAD uses both". **Q16** — Planning → baseline project plan; Analysis →
> requirements + models (DFD, E-R); Design → design specifications; Implementation & Maintenance →
> working system + documentation, then new versions. **Q17** — any three: requirements frozen early,
> late user feedback, costly change, passive users, document-heavy progress, big-bang delivery.
> **Q18** — individuals & interactions over processes & tools; working software over comprehensive
> documentation; customer collaboration over contract negotiation; responding to change over following
> a plan. **Q19** — throwaway = quick, discarded requirements tool (e.g. Figma mock-ups of the fee
> screen); evolutionary = production-quality, grows into the product (e.g. the real fee module refined
> each fortnight); credit "decide up front". **Q20** — four quadrants (objectives → risk analysis →
> develop & test → plan next) with a loop whose objective, risk, product, and go/no-go decision are
> named. **Q21** — (a) waterfall (stable, legal rules, tendered); (b) agile/Scrum (uncertain market,
> available founders); (c) spiral (unproven integration, patient safety) — marks for the **reason**, not
> the name. **Q22** — reward a balanced argument using requirement stability, risk, customer
> availability, and contract type, ideally noting that real projects often blend models.

---

## ✅ Unit 1 complete (full lecturer-ready depth)
The deck is built: **IT242_Unit1.pptx** — self-contained and PDF-safe, carrying all **33 §7A depth
tables** (the running-case table plus comparison, concrete-example, scaffolding, timeline, worked, and
decision-aid tables) across 6 sessions and 24 concepts, **3 solved problems** (S4 waterfall test, S6
capstone model choice, S6 waterfall-vs-Scrum user experience), and **9 diagrams** (IS components wheel,
separate files vs shared database, SDLC cycle, the analysis–design heart, waterfall cascade,
cost-of-change curve, prototyping cycle, spiral quadrants, Scrum sprint cycle). This Markdown source
carries those **same 33 depth tables inline**, in deck order, so the source of truth and the deck stay
in sync. Regenerate with `/usr/bin/python3 build_unit1_pptx.py` → `IT242_Unit1.pptx` (imports
`deckkit.py`); diagrams via `build_unit1_images.py`. Built to **COURSE_MATERIAL_STANDARD.md**,
Nepal-localised throughout; the Model College SIS is fictional. **Next: Unit 2 — Project
Management.**
