# IT 242 — Unit 5 (Part A): Analysis — Requirements & Process Modelling
### Full Lecturer-Ready Session Material (S16–S21)

**Program:** BIM, 5th Semester · **Course:** IT 242 Software Design and Development · **Unit weight:** 12 lecture hours, split into two decks — **this file = Part A, 6 lecture hours**
**Sessions:** S16–S21 (50 min each, one session per lecture hour) · **Local context:** Nepal / South Asia
**Format:** Markdown — source of truth; the built deck is `IT242_Unit5.pptx`, regenerated via `/usr/bin/python3 build_unit5_images.py` (diagrams → `images/s16_*.png … s21_*.png`) + `/usr/bin/python3 build_unit5_pptx.py` → `IT242_Unit5.pptx` (imports `deckkit.py`). Built to **COURSE_MATERIAL_STANDARD.md** — self-contained, PDF-safe, and carrying the **§7A depth tables** (every confusable set → a comparison table; every "X vs not-X" idea → a concrete-example table; every claim → a scaffolding table). Localised to Nepal's IT and organisational landscape.
**Part B (not covered here):** S22–S27 — conceptual data modelling, E-R diagrams, supertypes/subtypes, business rules and packaged data models — has its own deck (`build_unit5b_pptx.py` → `IT242_Unit5b.pptx`) and its own material file.
**Sources:** **Valacich & George**, *Modern Systems Analysis and Design* 9e, ch6–ch7 (lead text — requirements determination, the good analyst, JAD, BPR, agile requirements, DFDs, decision tables) · **Dennis, Wixom & Roth**, *Systems Analysis and Design* 7e (functional vs non-functional requirements, questionnaires, DFDs) · **Sommerville**, *Software Engineering* 10e (agile requirements). Topic-by-topic mapping is in `Unit5_content_outline.md` §0.

> **How to read this file.** This is written to **carry a full 50 minutes on its own.** Each session has **minute markers** `[~X min]`, the actual **explanation to deliver** (prose, not just bullets), a **worked Nepal example**, a **common misconception + correction**, a **🎯 exam-ready answer**, the embedded **§7A depth tables**, a **timed in-class activity**, and lecturer cue cards in `> 🎙️` blocks. `[SLIDE]` marks slide-ready blocks; `🖼️` marks diagram cues — and every worked diagram (DFDs and decision tables) is **also described fully in words**, so the file can be used without the PNGs. Pace tags: `[THEORY] [EXAMPLE] [ACTIVITY] [QUIZ]`. Total per session: **5 + 35 + 5 + 3 + 2 = 50 min.** The **38 depth tables** below (including the running-case table) are the SAME ones generated in `build_unit5_pptx.py`, in the same order, so this source and the deck stay in sync. The full and reduced **decision tables** of S21 are drawn as images in the deck; here they are also rendered as markdown tables, checked against `build_unit5_images.py`.

> ⚠️ **Exam-alignment note.** **No IT 242 past paper was available.** Every **🎯 exam-ready answer** and the end-of-unit quiz are derived from the **syllabus wording + the prescribed textbooks** (Valacich & George 9e ch6–ch7 as the lead text), not from a real past paper. Treat the framings as strong model answers, and replace them with real-paper phrasing if a TU/BIM IT 242 paper surfaces.

> 📌 **Numbering note.** The official IT 242 syllabus has **no Unit 3** — the units run 1, 2, 4, 5, 6, 7, 8 and total **48 lecture hours.** Unit 5 (Analysis) is the biggest unit at **12 lecture hours**, so it is taught as two decks: **Part A = S16–S21** (this file: requirements and process modelling) and **Part B = S22–S27** (conceptual data modelling with E-R diagrams).

> 🏫 **Running case — FICTIONAL.** *Model College* (Lakeside Road, Pokhara), its *Student Information System (SIS)*, and the software firm *Fewa Tech* are invented for teaching. The college, its people, its numbers, and its project are fictional; real Nepali services named alongside it (eSewa, Khalti, TU, Nagarik App, etc.) are used only as familiar context.

---

## Unit 5 (Part A) — Learning Outcomes
By the end of these six sessions, students will be able to:
1. **Explain** requirements determination, the traits of a good analyst, and what the step must deliver (S16).
2. **Plan and use** interviews (open & closed questions), questionnaires, observation and document analysis (S17).
3. **Explain** JAD, prototyping, BPR and agile requirements methods, and **choose** a method for a situation (S18).
4. **Explain** process modelling, **draw** DFD symbols in two notations, and **draw** a context diagram (S19).
5. **Decompose** a DFD to level-0 and level-1, **check** balancing, and **find** black holes, miracles and gray holes (S20).
6. **Build** a decision table, **count** its rules correctly (2ⁿ), and **reduce** it with "doesn't matter" entries (S21).

> Unit 4 (Planning) handed over a **Baseline Project Plan.** Analysis now finds out **WHAT** the system must do and draws it. **Part A models processes and logic; Part B (S22–S27) models the data with E-R diagrams. Unit 6 then designs it.**

### Unit 5 — Roadmap
| This deck — Part A (S16–S21) | Where the rest of the course picks it up |
|---|---|
| S16 Performing requirements determination | Unit 5 Part B (next deck) S22–S27: conceptual data modelling, gathering information for it |
| S17 Traditional methods: interviews, questionnaires, observation, documents | Part B: E-R modelling, supertypes/subtypes |
| S18 Contemporary (JAD, prototyping) & radical (BPR) methods | Part B: business rules, packaged data models |
| S19 Process modelling & DFD mechanics (symbols, context diagram) | Unit 6 — Design (normalization, forms, interfaces) |
| S20 DFD decomposition, balancing, guidelines & errors | Unit 7 — Implementation & maintenance |
| S21 Modelling logic with decision tables | Unit 8 — Object-oriented development (UML) |

### The running case used in every session

[SLIDE] **Model College SIS — the facts we analyse in this unit (fictional)**

> **Deliver (≈2 min, at the start of S16 or as pre-reading):** "In Units 1, 2 and 4 we met Model College and decided to build its Student Information System. Now we do the analyst's job on it: find out exactly how fees and exam forms work today, and draw it. Every interview, every DFD and every decision table in these six sessions is built on the facts in this one table — so read it carefully, because the numbers come back." Walk the rows, and stop on the **Fee & exam rules** row: "dues must be zero before an exam form is accepted" and "late fee NPR 50 per day, maximum NPR 1,000" are the two rules we will model three different ways by the end of S21.

**📊 Depth table — Model College SIS — the facts we analyse in this unit (fictional)**

| Item | Detail used in Unit 5 |
|---|---|
| Organisation | Model College, Lakeside Road, Pokhara — TU-affiliated, ~1,800 BIM/BBA/BBS students |
| Today (as-is) | Admission register on paper; fees in Excel; marks in separate sheets; notices on board + Facebook |
| Pain points | Same student typed 3×; dues found only at exam-form time; result-day chaos |
| People to interview | Principal (sponsor), IT coordinator (PO), admission clerk, accountant, exam chief, teachers, students |
| Fee & exam rules | Dues must be zero before an exam form is accepted; late fee NPR 50/day after due date, max NPR 1,000 |
| More rules | Scholarships reduce invoice amounts; back-paper students pay a separate fee; receipts show BS dates |
| Builder | Fewa Tech, Pokhara (fictional) — Scrum; web app + MySQL; payments by cash, eSewa, Khalti |

*ℹ️ Every interview, DFD and decision table in this deck is built on THESE facts — the lab report asks you to do the same for a real organisation.*

> 🎙️ Speaker note: The lab report asks students to do this same analysis for a real organisation. Tell them to keep a one-page "facts table" like this for their own case from day one — every model they draw must trace back to it.

---
---

# S16 — Performing Requirements Determination
**Lecture hour 1 of 12 (Unit 5) · Session 1 of 6 in Part A · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Three people, three requirements"**

> **Deliver (≈2 min):** Read the three quotes slowly. "The accountant at Model College says: **'We just need a faster Excel.'** The exam chief says: **'We need students blocked if they owe fees.'** The principal says: **'I want one screen showing all dues.'** Three people, three different 'requirements' — and **none of them mentioned the 600 back-paper students.**"
>
> **Run a quick reaction (≈3 min):** Ask: **"Whose version is right?"** Take answers. Students usually pick the principal ("she's the boss") or the exam chief ("that's the real rule"). Push back: each person describes their own slice of the work, often as a symptom or a wished-for tool. None is wrong, none is complete — and the back-paper students show that the most important facts may come from nobody at all. Then ask the session's question: **"How does an analyst find out what the system REALLY must do?"** Land the agenda: **what requirements determination is → the analyst's mindset → what it must deliver → kinds of requirement.**

> 🎙️ Speaker note: Write the three quotes on the side of the board. In Concept 2 you will show that "faster Excel" is a constraint to relax and that the exam chief's need is really "prove dues are zero".

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — What Is Requirements Determination? `[THEORY]` `[~8 min]`

[SLIDE] **Find out first, draw second, build last. Ask before you assume.**

> **Deliver:** Give the definition and write it on the board. **Requirements determination is the first part of systems analysis: gathering information about how the current system works and what users need from a new one, from many people and sources, so the team knows WHAT the new system must do before deciding HOW.** Then make four moves:
> - **Analysis has three sub-steps.** Determine requirements → structure them into models → generate and choose alternatives. This session and the next two (S16–S18) are step 1; S19–S21 (and Part B) are step 2.
> - **Requirements come from many sources:** people (interviews, JAD), behaviour (observation), paper (documents), and screens (prototypes). No single source is enough.
> - **It collects facts on processes, data, rules, timing and problems** — about the current system AND the desired one.
> - **It is iterative.** The models drawn in S19–S21 will reveal gaps — a flow with no source, a rule with a missing case — that send you back to ask more questions.
>
> Close with the order of work: **find out first, draw second, build last.**

> 🖼️ Visual: `s16_analysis_phase.png` — three boxes left to right inside the analysis phase: **1 Requirements determination** (gather facts: interviews, questionnaires, observation, documents, JAD, prototypes — S16–S18) → **2 Requirements structuring** (organise facts into models: process models/DFDs in S19–S20, logic/decision tables in S21, data/E-R in Part B S22–S27) → **3 Alternative generation & choice** (sketch candidate solutions — build / buy / outsource — and pick one to carry into design). Above them: "Planning phase (Unit 4) hands over the Baseline Project Plan →".

- 🇳🇵 **Local example (walk through it):** The SIS analyst spends two weeks at Model College: she interviews the accountant and the exam chief, watches the fee counter on deadline day, collects 20 real receipts and the fee-rule notice, and surveys students. Only then does she know that **'dues' include back-paper fees** and that **the late fee is capped at NPR 1,000.** Neither fact was in anybody's first answer.

> ❌ **Common misconception:** *"Requirements determination = asking the users what they want and writing it down."*
> ✅ **Correction — say it out loud:** "Users often describe **symptoms**, **their own part only**, or **today's workaround.** The analyst must combine many sources, check them against each other, and look for what **nobody** mentioned."

> 🎯 **Exam-ready answer:** "Requirements determination is the first part of systems analysis, in which the analyst gathers information on the current system and on what users need from the new one, using interviews, questionnaires, observation, document analysis, JAD and prototyping. It is followed by requirements structuring (modelling processes, logic and data) and by generating and selecting alternative solutions."

> 🎙️ Speaker note: ~8 min. Walk the 3-step picture; stress that the S19–S21 models are built FROM what S16–S18 gathers. Key terms: requirements determination · requirements structuring · alternative generation · as-is · to-be.

**📊 Depth table — The three sub-steps of analysis — with the Model College SIS**

| Sub-step | Question it answers | Main output | SIS example |
|---|---|---|---|
| 1  Requirements determination | What happens today? What is needed? | Interview notes, forms, observations | Accountant explains dues & late-fee rule |
| 2  Requirements structuring | How do we organise these facts? | DFDs, decision tables, E-R diagrams | Level-0 DFD of fees & exam forms |
| 3  Alternative generation & selection | Which solution do we build? | Chosen design strategy | Custom SIS by Fewa Tech vs a packaged SIS |

*ℹ️ Most textbooks (Valacich & George ch6–ch8) treat these three as the analysis phase of the SDLC you met in Unit 1.*

**📊 Depth table — What information to collect — and what goes wrong if you miss it**

| Collect… | SIS example | If you miss it… |
|---|---|---|
| Business objectives | Cut fee leakage; stop result-day chaos | System is fast but solves the wrong problem |
| Information people need | Exam chief needs a list of dues-cleared students | Reports nobody reads; key report missing |
| Data handled | Invoice no., amount, scholarship %, BS date | Fields missing; Excel comes back |
| When & how data moves | Invoices made at semester start; payments any day | Wrong timing — reminders sent after deadline |
| Rules & policies | Dues = 0 before exam form; late fee max NPR 1,000 | Wrong fines; angry students and parents |
| Key events | Admission, payment, exam-form deadline, result day | System crashes on its busiest day |
| Current problems | Same student typed 3 times | New system repeats old pain |

*ℹ️ Read the right-hand column as the price of skipping a question. Every row is a real way a college system disappoints its users even though the code "works".*

#### Concept 2 — Characteristics of a Good Analyst `[THEORY]` `[~7 min]`

[SLIDE] **I-I-R-A-R: Impertinent, Impartial, Relax, Attentive, Reframe.**

> **Deliver:** Valacich & George list **five traits that help an analyst uncover true requirements.** Write the five words down the board and give one line each:
> - **Impertinence — question everything.** Ask "why do we do it this way?" even about long-standing habits — politely, but without accepting "we've always done it" as an answer.
> - **Impartiality — find the best solution for the organisation, not defend a side.** The accountant's view and the exam chief's view get equal weight.
> - **Relaxing constraints — assume anything is possible.** "We've always used Excel" is a habit, not a rule.
> - **Attention to details — every fact must fit with every other.** If the notice says NPR 50 per day and the cap is NPR 1,000, the cap is reached on day 20 — check it.
> - **Reframing — see the organisation in a new way.** The exam-form queue may not be a paper problem at all; it may be a fee problem.
>
> Then ask the class which trait they would find hardest. The usual answer is impertinence — it is uncomfortable to ask a senior person "why?" That discomfort is exactly why the trait is on the list.

- 🇳🇵 **Local example (walk through it):** The exam chief insists exam forms must be signed by the accountant on paper. An **impertinent** analyst asks why; the answer is "to prove dues are cleared". **Reframing** the need — "prove dues are zero" — shows the SIS can check the balance automatically. The signature, the queue and the paper all disappear.

> ❌ **Common misconception:** *"Impertinence means being rude to users."*
> ✅ **Correction:** "It means asking **'why?'** about every rule and habit — **politely and with respect.** A good analyst questions the **PROCESS**, never the person's competence."

> 🎯 **Exam-ready answer:** "A good analyst shows five characteristics during requirements determination: impertinence (questioning everything), impartiality (seeking the best solution for the organisation, not one group), relaxing constraints (assuming anything is possible), attention to details (making sure every fact fits), and reframing (looking at the organisation and its problems in new ways)."

> 🎙️ Speaker note: ~7 min. Use the table; ask students which trait they find hardest (usually impertinence with seniors). Key terms: impertinence · impartiality · relaxing constraints · attention to details · reframing.

**📊 Depth table — The five traits — what they look like at Model College**

| Trait | Meaning | SIS example | Without it… |
|---|---|---|---|
| Impertinence | Question everything, politely | 'Why must students queue to submit exam forms at all?' | Old waste is copied into new software |
| Impartiality | Seek the best solution, not a side | Weighs accountant's and exam chief's dues rules equally | System favours whoever shouts loudest |
| Relax constraints | Assume anything is possible | Drops 'fees only in Excel' as a constraint | Design limited by yesterday's tools |
| Attention to details | Every fact must fit with every other | Notices late fee caps at NPR 1,000 (20 days) | Wrong fines charged to students |
| Reframing | Look at the organisation in a new way | Sees exam forms as a FEE problem, not a paper problem | Fixes symptoms, not the cause |

*ℹ️ The "Without it…" column is the argument for each trait: a missing trait does not make the analyst unpleasant — it makes the system wrong.*

#### Concept 3 — Deliverables of Requirements Determination `[THEORY]` `[~7 min]`

[SLIDE] **Deliverable = evidence you can model from — notes, papers, prototypes.**

> **Deliver:** Define what the step hands over. **The output of requirements determination is the collected evidence the team will model from: records of interviews and observations, existing written documents, and computer-based material such as JAD results and prototypes. Together they must describe the current system and the needs for the new one.** Group them by source:
> - **From people:** interview transcripts and notes, questionnaire results, observation notes, meeting minutes.
> - **From paper:** mission and goals, business forms, receipts, reports, procedure manuals, job descriptions.
> - **From computers:** JAD session output, prototype screens, existing Excel files, CASE repositories.
> - **A warning — analysis paralysis.** Collect enough to model from, not every fact forever. When new interviews stop changing your models, you have enough to move on.

- 🇳🇵 **Local example (walk through it):** After two weeks the SIS analyst's folder holds: 6 interview notes, a summary of 412 student questionnaires, observation notes from deadline day, 20 scanned receipts, the fee-rule notice, the accountant's dues Excel, and the JAD decisions. **Every DFD flow and decision-table rule drawn later can be traced back to one of these.**

> ❌ **Common misconception:** *"The deliverable is a long Word document of everything users said."*
> ✅ **Correction:** "Raw notes are only part of it. Deliverables include **real forms, reports, rules and prototypes** — and they must be **organised** so the team can model from them, not just stored."

> 🎯 **Exam-ready answer:** "The deliverables of requirements determination are the information collected about the current and desired system: from interviews and observation (transcripts, notes, minutes), from existing documents (mission statements, business forms, reports, procedure manuals, job descriptions), and from computer-based sources (JAD results, prototypes, existing files and CASE repositories). They are the raw material for structuring requirements into models."

> 🎙️ Speaker note: ~7 min. Pass round a real receipt or form if you have one — it is a deliverable. Key terms: deliverable · transcript · business form · procedure manual · analysis paralysis.

**📊 Depth table — Deliverables — by source, with SIS examples**

| Source | Deliverable | Model College example |
|---|---|---|
| Interviews | Transcripts, interview notes | Accountant's description of the dues check |
| Questionnaires | Tabulated answers | 412 student replies on fee-payment problems |
| Observation | Observation notes, timings | Fee counter: 9 min per student on deadline day |
| Business forms | Blank and filled forms | Exam-form paper, fee receipt with BS date |
| Reports & files | Existing outputs | Accountant's dues Excel; marks sheets |
| Policies & manuals | Written rules | Fee notice: NPR 50/day late fee, max 1,000 |
| JAD / prototypes | Agreed decisions, screen mock-ups | Signed-off fee screen prototype |

*ℹ️ Each row names a source in the first column and something you could physically put in a project folder in the third. If a deliverable can't be pointed to, it doesn't exist yet.*

#### Concept 4 — Functional vs Non-Functional Requirements `[THEORY]` `[~6 min]`

[SLIDE] **Functional = WHAT it does. Non-functional = HOW WELL it does it.**

> **Deliver:** Define both. **A functional requirement states something the system must DO — a function or behaviour. A non-functional requirement states how WELL it must do it — speed, security, usability, availability or legal constraints.** Both must be found and written as clear, testable statements. Then give one of each on the board:
> - **Functional:** "The SIS shall reject an exam form if the dues balance is not zero."
> - **Non-functional:** "Fee receipts shall be produced within 3 seconds, even on deadline day."
> - **A good requirement** is specific, testable, unambiguous and traceable to a source (an interview, a notice, a JAD decision).
> - **Vague words must become numbers.** "Fast", "easy" and "user-friendly" cannot be tested; "within 3 s for 50 users at once" and "in ≤ 4 clicks" can.

- 🇳🇵 **Local example (walk through it):** In the SIS requirements list, **"calculate the late fee at NPR 50 per day after the due date, maximum NPR 1,000"** is functional; **"the fee screen must work on a 4G phone and load within 3 seconds"** is non-functional. Both came from the accountant's interview — she just never used those words.

> ❌ **Common misconception:** *"Non-functional requirements are optional extras."*
> ✅ **Correction:** "A system that computes fees correctly but **crashes on deadline day**, or lets **any clerk edit invoices**, fails in practice. Non-functional requirements are often the reason users reject a working system."

> 🎯 **Exam-ready answer:** "Functional requirements describe what the system must do — its functions and behaviour, such as calculating a late fee or rejecting an exam form when dues are not zero. Non-functional requirements describe how well it must do them or under what constraints — performance, security, usability, availability, legal rules. Good requirements of both kinds are specific, unambiguous and testable."

> 🎙️ Speaker note: ~6 min. Do the good/bad table as a quick-fire: students fix each bad one before you reveal. Key terms: functional requirement · non-functional requirement · testable · unambiguous · traceable.

**📊 Depth table — Functional vs non-functional requirements**

| Dimension | Functional | Non-functional |
|---|---|---|
| Describes | What the system does | How well / under what limits |
| Typical words | shall calculate, record, reject, send | within 3 s, 99% uptime, only, by law |
| SIS example 1 | Calculate late fee: NPR 50/day, max 1,000 | Handle 1,800 students on deadline day |
| SIS example 2 | Send dues SMS to guardian | Only accountant can edit invoices |
| Modelled with | DFDs, decision tables (this deck) | Quality targets, design choices (Unit 6) |
| Tested by | Does it give the right result? | Load, security and usability tests |

*ℹ️ Note the "Modelled with" row: this deck's DFDs and decision tables model functional requirements; non-functional ones become quality targets and design choices in Unit 6.*

**📊 Depth table — Bad requirement vs good requirement — and the cost of the bad one**

| Bad (vague) | Good (specific, testable) | Cost of leaving it vague |
|---|---|---|
| The system should be fast | Receipt printed within 3 s for 50 users at once | Deadline-day queue grows; no way to test |
| Handle late fees | NPR 50 per day after due date, max NPR 1,000 | Developer guesses; wrong fines |
| Block students with dues | Reject exam form if dues balance ≠ 0 | Unclear: do back-paper fees count? |
| Easy to use | Clerk records a cash payment in ≤ 4 clicks | Endless arguments at acceptance |
| Show dates properly | Receipts show Bikram Sambat (BS) dates | AD dates confuse parents |
| Secure | Only accountant role can edit an invoice | Anyone can change amounts — fraud risk |

*ℹ️ The third row is the subtle one: "block students with dues" sounds specific until someone asks whether back-paper fees count. A good requirement answers that question in its own wording.*

#### 🛠 ACTIVITY — "Be impertinent" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Ask "why?" about three habits — find the need — write the requirement**

> **Run it:** In pairs (3 min), give students three current Model College habits: **(a)** exam forms are signed by the accountant on paper; **(b)** marks come in a different Excel format from each department; **(c)** notices are pinned on a board. For each, they write **the "why?" question an impertinent analyst would ask**, **the real NEED behind the habit**, and **one testable requirement.** Take answers aloud (2 min).

> 🎙️ Speaker note — model answers: **(a)** Why a signature? Need: prove dues are zero → "SIS rejects exam form if dues balance ≠ 0". **(b)** Why different formats? Need: collect marks → "one marks-entry screen with fixed columns". **(c)** Why a board? Need: reach students fast → "SIS sends SMS for each new notice within 5 minutes". Reward answers that state a NUMBER or a clear test.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** Requirements determination is the part of analysis that:
a) writes code  b) ✅ **gathers information on current and needed system behaviour**  c) chooses hardware  d) tests the system
*(Why: it is the fact-gathering first step of analysis; coding, hardware and testing come much later.)*

**MCQ 2.** Asking "why do we do it this way?" about a long-standing rule is:
a) impartiality  b) ✅ **impertinence**  c) reframing  d) attention to details
*(Why: impertinence = questioning everything; reframing = seeing the problem in a new way.)*

**MCQ 3.** "Receipts must print within 3 seconds" is a ___ requirement.
a) functional  b) ✅ **non-functional**  c) business objective  d) deliverable
*(Why: it says how WELL — how fast — the system must work, not what it does.)*

**Discussion prompt:** *Why can't the analyst just ask the principal what the system must do?*

> 🎙️ Speaker note: The discussion should conclude that the principal sees only her slice (a dues screen); the rules live with the accountant and exam chief, the pain with students, and some facts (back-paper fees) with nobody until documents are read.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** in a Nepali software house, **a wrong requirement found after go-live costs
a rewrite and a client's trust. One extra interview at this stage costs an hour.** When you join a
firm like the fictional Fewa Tech, your first analysis task will look exactly like this session:
three stakeholders, three stories, and a rule nobody mentioned. The analyst who asks one more "why?"
saves the developers a month.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Requirements determination** = gather facts on the current and needed system; then structure them; then choose a solution.
2. **A good analyst** is impertinent, impartial, relaxes constraints, attends to details and reframes problems.
3. **Deliverables are evidence** (notes, forms, rules, prototypes); requirements are **functional (what)** or **non-functional (how well).**

**Next session (S17):** the traditional methods — interviewing (open & closed questions), questionnaires, observation and document analysis.

---
---

# S17 — Traditional Methods: Interviews, Questionnaires, Observation & Documents
**Lecture hour 2 of 12 (Unit 5) · Session 2 of 6 in Part A · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Two minutes" — or nine?**

> **Deliver (≈2 min):** "Ask the Model College accountant **'How long does a fee payment take?'** and she says **'two minutes'.** Stand at her counter on deadline day with a stopwatch and it is **nine.** Read her receipts and you find **three different late-fee amounts for the same delay.** Each method shows a different slice of the truth."
>
> **Run a quick reaction (≈3 min):** Ask: **"Which do you trust — what she said, what you saw, or what is written down?"** Let students argue. The honest answer is "all three, for different things": the interview tells you her view and her reasons, the stopwatch tells you what actually happens, and the receipts tell you what was actually done. Land the agenda: **interviewing → open vs closed questions → questionnaires & groups → observation → document analysis → comparing them.**

> 🎙️ Speaker note: The accountant is not lying. People genuinely misjudge their own routine — that is the lesson of Concept 4. Keep the "2 vs 9 minutes" on the board.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Interviewing `[THEORY]` `[~8 min]`

[SLIDE] **Plan → ask → listen → write up within 48 hours.**

> **Deliver:** Define it. **Interviewing is gathering information by asking a person questions face to face.** It is the most used requirements method because the analyst can follow up, ask for examples and read reactions. **It works only if it is planned, neutral and recorded.** Walk the three stages:
> - **Plan:** choose interviewees, book a time, send the topic in advance, prepare a checklist of questions (an interview guide).
> - **During:** be neutral, listen more than you talk, take notes, ask for examples and documents.
> - **After:** write up the notes within 48 hours, and send them to the interviewee to confirm.
>
> Add the fourth rule that students forget: **seek diverse views.** Interview the accountant, the exam chief, the clerk and students — not only the boss. One department's view is not the truth.

- 🇳🇵 **Local example (walk through it):** The SIS analyst books 45 minutes with the accountant, sends the topics in advance, and starts broad: *"Walk me through a fee payment."* She notes that **eSewa payments are typed into Excel by hand at day-end.** Within 48 hours she sends a one-page summary back; the accountant corrects one point: **scholarships are deducted before late fees.** That correction would have been a bug.

> ❌ **Common misconception:** *"A good interview is a quick chat — no preparation needed."*
> ✅ **Correction:** "Unplanned interviews **waste the interviewee's time, miss key topics and lead to guessing.** Planning, neutral questions, notes, and a **confirmed write-up** are what make interview data trustworthy."

> 🎯 **Exam-ready answer:** "Interviewing is a requirements determination method in which the analyst questions users face to face. Good practice: plan the interview (prepare the interviewee, set an appointment, use a checklist of questions); be neutral and avoid leading questions; listen and take careful notes; review and confirm the notes within 48 hours; and seek diverse views from different roles. It gives rich detail but is time-consuming and reaches few people."

> 🎙️ Speaker note: ~8 min. Model a 1-minute mock interview with a student playing the accountant. Key terms: interview · interview guide · leading question · neutrality · 48-hour review.

**📊 Depth table — Interview guidelines — why each one matters**

| Guideline | What to do | SIS example | If ignored… |
|---|---|---|---|
| Plan the interview | Prepare interviewee, book time, checklist | Email accountant topic: 'fees & dues' 2 days ahead | Interview wanders; key rules never asked |
| Be neutral | No leading questions | Ask 'How are late fees set?' not 'You charge 50, right?' | You hear your own assumption back |
| Listen & take notes | Listen more, write key facts | Notes: 'cap = NPR 1,000; waived by principal' | Facts forgotten or mixed up |
| Review notes within 48 h | Write up and confirm | Send summary to accountant to check | Errors reach the DFD and the code |
| Seek diverse views | Interview many roles | Accountant AND exam chief AND students | One department's view becomes 'the' truth |
| Ask for documents | Collect real samples | Ask for 5 real receipts and the fee notice | Rules stay vague |

*ℹ️ Read the last column as a checklist of failure: each ignored guideline lets a wrong or vague fact travel all the way into the DFD and then the code.*

#### Concept 2 — Open-Ended vs Closed-Ended Questions `[THEORY]` `[~7 min]`

[SLIDE] **Open to explore, closed to confirm.**

> **Deliver:** Define both. **An open-ended question has no preset answers — the interviewee explains in their own words** ("How do you handle scholarships?"). **A closed-ended question offers fixed answers — yes/no, a number, or a choice** ("Is the late fee capped? Yes/No"). Interviews mix both: open to explore, closed to confirm. Then the trade-offs:
> - **Open:** discovers things you didn't know to ask about; slower; hard to summarise.
> - **Closed:** quick, precise, easy to compare and count; can miss the unexpected.
> - **Typical order:** open first (explore), closed later (pin down numbers and rules).
> - **Avoid leading questions** — they push the answer you expect. A leading question is not a third type; it is a fault.

- 🇳🇵 **Local example (walk through it):** The analyst opens with *"Tell me how a back-paper student pays"* (open) and learns **back-paper fees are collected at the exam form, not on the semester invoice.** She then pins it down: *"Is the back-paper fee per subject? Yes/No"* and *"Does a scholarship reduce it? Yes/No"* (closed). **Both answers go straight into the S21 decision table.**

> ❌ **Common misconception:** *"Closed questions are better because they are precise."*
> ✅ **Correction:** "Closed questions **only check what you already suspect.** If you start closed, you never discover what you didn't know — like back-paper fees being collected at a different time."

> 🎯 **Exam-ready answer:** "Open-ended questions have no prespecified answers and let the interviewee respond in their own words; they help explore and discover unexpected information but take time and are harder to analyse. Closed-ended questions ask the respondent to choose from fixed answers (yes/no, number, multiple choice, rating); they are quick and easy to analyse but may miss important information. Interviews typically start open and move to closed."

> 🎙️ Speaker note: ~7 min. Then the solved problem: draft the accountant's questions. Key terms: open-ended question · closed-ended question · leading question · probe.

**📊 Depth table — Open-ended vs closed-ended questions**

| Dimension | Open-ended | Closed-ended |
|---|---|---|
| Answer form | Free, in own words | Fixed: yes/no, number, choice, rating |
| Best for | Exploring, discovering problems | Confirming facts, counting, comparing |
| Speed | Slow | Fast |
| Analysis | Hard — must read and interpret | Easy — tabulate and count |
| Risk | Rambling; interview overruns | Misses what you didn't think to ask |
| SIS example | 'What happens when a student pays late?' | 'Is the late fee capped at NPR 1,000? Y/N' |
| Used most in | Interviews, JAD | Questionnaires |

*ℹ️ The last row explains why questionnaires (Concept 3) are mostly closed: hundreds of free-text answers cannot be read and counted, but hundreds of ticks can.*

**📊 Depth table — Open, closed or leading? — question bank for the SIS**

| Question | Type | What it gets you |
|---|---|---|
| Walk me through a cash fee payment, step by step. | Open | The real process, incl. steps nobody wrote down |
| What goes wrong on exam-form deadline day? | Open | Problems and pain points |
| How many receipts do you issue on a busy day? | Closed (number) | Peak load figure for design |
| Is eSewa recorded in the same sheet as cash? (Y/N) | Closed (yes/no) | A precise fact to model |
| Who can waive a late fee: you, principal, or both? | Closed (choice) | A clear business rule |
| You charge NPR 50/day, don't you? | Leading ✗ | Your own assumption — avoid; ask neutrally |

*ℹ️ A leading question is not a third type to use — it is a fault. Rewrite it as open ('How is the late fee calculated?') or neutral-closed.*

#### ✏️ SOLVED PROBLEM — Draft interview questions for the Model College accountant `[EXAMPLE]` `[~6 min]`

[SLIDE] **An interview guide: opening → 4 open → 4 closed → close**

**Problem.** You are interviewing the accountant (45 minutes) to learn the fee and dues process for the
SIS. Draft a short interview guide: an opening, 4 open questions, 4 closed questions and a close.
Label each and say why it is there.

**Steps.**
1. **Opening (1 min):** state purpose — "to understand fees and dues so the SIS fits your work"; ask permission to take notes.
2. **Open Q1:** "Walk me through a cash fee payment from the student's arrival to the receipt." → the real steps.
3. **Open Q2:** "How do you check whether a student's dues are cleared at exam-form time?" → the dues rule.
4. **Open Q3:** "How are scholarships and back-paper fees handled today?" → special cases.
5. **Open Q4:** "What problems take most of your time on deadline day?" → pain points & peak load.
6. **Closed Q5:** "How many receipts on a peak day? (number)" **Q6:** "Is the late fee NPR 50 per day? (Y/N)"
7. **Closed Q7:** "Is there a maximum late fee — how much?" **Q8:** "Are eSewa/Khalti payments in the same sheet as cash? (Y/N)"
8. **Close:** summarise, ask for sample receipts and the fee notice, agree to send notes within 48 hours.

**Worked answer.** Guide = **opening → 4 OPEN questions** (process, dues check, special cases,
problems) **→ 4 CLOSED questions** (peak volume, late-fee rate, cap = NPR 1,000, payment records)
**→ close with documents + 48-hour review.** Open questions come first to explore; closed ones confirm
the exact figures needed for the DFD and the decision table. **No question is leading.**

> 🎙️ Speaker note: ~6 min. Let pairs draft for 3 min before revealing. Check Q6 carefully — "Is the late fee NPR 50 per day?" is a neutral yes/no; "You charge NPR 50/day, don't you?" would be leading.

#### Concept 3 — Questionnaires & Group Interviews `[THEORY]` `[~6 min]`

[SLIDE] **Questionnaire = reach. Group interview = agreement.**

> **Deliver:** Define three things. **A questionnaire is a written set of mostly closed questions sent to many people at once; it reaches large groups cheaply but cannot follow up. A group interview gathers several stakeholders together. The nominal group technique (NGT) has each person list ideas silently, then the group shares and ranks them.** Then the practical points:
> - **Questionnaire:** many respondents, same questions, easy to tabulate — but low response and no follow-up.
> - **Design it carefully:** short, clear wording, mostly closed, and **pilot-test** it on a few people first.
> - **Group interview:** hears several views at once and settles conflicts — but strong voices can dominate.
> - **NGT fixes that:** silent listing → round-robin sharing → discussion → vote, so quiet people are heard.

- 🇳🇵 **Local example (walk through it):** Model College can't interview 1,800 students, so the analyst sends a **10-item Google Form: 412 reply; 63% pay by eSewa or Khalti and 41% say they missed a deadline because they didn't know their dues.** Then she runs **one NGT session with the three department clerks**, who rank **"one marks format"** as their top need.

> ❌ **Common misconception:** *"A questionnaire is a cheap replacement for interviews."*
> ✅ **Correction:** "It only measures **how many people agree with questions you already thought of.** Use it **after** interviews have told you what to ask — and to reach people you can't interview, not instead of interviewing key users."

> 🎯 **Exam-ready answer:** "Questionnaires are written sets of mostly closed questions given to many respondents; they are cheap and easy to tabulate but have low response rates and no chance to follow up, so they must be clearly worded and pilot-tested. Group interviews gather several stakeholders at once to surface agreement and conflict; the nominal group technique uses silent idea listing, round-robin sharing, discussion and ranking so every member contributes."

> 🎙️ Speaker note: ~6 min. Show one bad and one good questionnaire item from the table. Key terms: questionnaire · pilot test · response rate · group interview · nominal group technique (NGT).

**📊 Depth table — Individual interview vs group interview vs questionnaire**

| Dimension | Individual interview | Group interview / NGT | Questionnaire |
|---|---|---|---|
| People reached | One at a time | 5–10 at once | Hundreds at once |
| Depth | Deep; follow-up possible | Medium; conflicts surface | Shallow; no follow-up |
| Cost per person | High | Medium | Very low |
| Main risk | Time; one-sided view | Dominant voices | Low response; misread questions |
| SIS use | Accountant, exam chief | All 3 department clerks together | All 1,800 students on fee payment |

*ℹ️ Each column wins on a different row: the individual interview on depth, the group on settling conflict, the questionnaire on reach and cost. That is why the SIS used all three.*

**📊 Depth table — Questionnaire items — bad vs fixed, for SIS student survey**

| Bad item | Problem | Fixed item |
|---|---|---|
| Do you like paying fees online? | Vague; everyone dislikes paying | Which do you use most: cash / eSewa / Khalti / bank? |
| How fast and easy is the fee counter? | Two questions in one | Usual wait at the counter: <5 / 5–15 / >15 min |
| Don't you agree late fees are unfair? | Leading | Rate the late-fee rule: 1 (unfair) – 5 (fair) |
| How many times did you pay late since 2079? | Hard to recall | Did you pay late in the last semester? Y/N |
| Any comments? | Fine — but put it last | Last item: 'One thing the SIS must do for you?' |
| (no pilot test) | Confusing wording reaches 1,800 people | Pilot the form with 10 students first |

*ℹ️ The faults in the middle column are the classic five: vague, double-barrelled, leading, hard to recall, and untested. The last row is the cheapest fix of all — ten students catch confusing wording before 1,800 see it.*

#### Concept 4 — Directly Observing Users `[THEORY]` `[~6 min]`

[SLIDE] **Watch what they DO, not just what they SAY.**

> **Deliver:** Define it. **Observation means watching people do their real work to see what actually happens, not what they say happens.** It reveals hidden steps, workarounds, timing and interruptions — **but people may behave differently while being watched (the Hawthorne effect), and it shows only the moments you observe.** Four practical points:
> - People often can't describe their own routine accurately, or they describe the official version.
> - Watch at **typical AND peak** times; record times, steps, interruptions and workarounds.
> - Observe long enough (or repeatedly) so people relax back into normal behaviour.
> - Combine with interviews: **observation shows WHAT, interviews explain WHY.**

- 🇳🇵 **Local example (walk through it):** On exam-form deadline day the analyst sits at the fee counter **from 9 to 1.** She times **40 payments (average 9 minutes)**, counts **6 students sent back to fetch old receipts**, and sees the accountant **phone the principal twice to approve fee waivers.** None of this appeared in the interview.

> ❌ **Common misconception:** *"Observation is just watching — anyone can do it in five minutes."*
> ✅ **Correction:** "A five-minute visit shows the **polite, official version** (Hawthorne effect). Useful observation is **planned, repeated, timed and recorded**, and done at both normal and peak times."

> 🎯 **Exam-ready answer:** "Direct observation is a requirements method in which the analyst watches users performing their actual work to learn how the system really operates — steps, timing, workarounds and interruptions — rather than relying on what people say. Its limits are that people may change behaviour when watched and only the observed period is seen, so it is combined with interviews and repeated over time."

> 🎙️ Speaker note: ~6 min. Use the said-vs-saw table as a guessing game: read the left column, let students guess the middle. Key terms: direct observation · Hawthorne effect · workaround · peak time · sampling.

**📊 Depth table — What the staff SAID vs what the analyst SAW — and why it matters**

| They said… | The analyst observed… | Requirement it reveals |
|---|---|---|
| A payment takes 2 minutes | 9 minutes on deadline day; queue out the door | Online payment + faster receipt (≤ 3 s) |
| eSewa payments are recorded | Typed by hand from phone at 5 pm; 2 typos/day | Auto-import of gateway confirmations |
| Late fees follow the notice | Accountant charges what 'feels right' for some | SIS calculates NPR 50/day, max 1,000 |
| Exam forms are checked carefully | Forms stacked; checked days later | Instant dues check at submission |
| Receipts show the date | Hand-converted AD → BS; errors | Receipts generated with BS dates |
| Scholarships are in the system | Kept in a separate notebook | Scholarship field on the invoice |

*ℹ️ Every row is a requirement nobody would have mentioned in an interview.*

#### Concept 5 — Analysing Procedures & Documents `[THEORY]` `[~6 min]`

[SLIDE] **Documents show the formal system; observation shows the informal one.**

> **Deliver:** Define it. **Document analysis means studying an organisation's written material — procedures, forms, reports, notices and job descriptions — to learn its data, rules and processes. It shows the FORMAL system (how work should be done); comparing it with observation exposes the INFORMAL system (how work is really done).** Then what each document type gives you:
> - **Written procedures and notices:** business rules (late fee, dues before exam form).
> - **Business forms and receipts:** the data fields the system must store.
> - **Reports:** the information managers actually use; **job descriptions:** who does what.
> - **Look for gaps:** duplicated data, rules no one follows, steps that are out of date.

- 🇳🇵 **Local example (walk through it):** Reading 20 real receipts, the analyst finds that **three students who paid 10 days late were charged NPR 500, NPR 300 and nothing.** The notice says NPR 50/day (so NPR 500). The informal practice — **waivers by phone** — must either become a proper **"waiver approved by principal"** step in the SIS or stop.

> ❌ **Common misconception:** *"If the procedure manual says so, that's how the system works."*
> ✅ **Correction:** "Documents describe the **formal** system, which may be out of date or ignored. Always compare documents with observation and interviews; **the gap between them is often where the real requirements are.**"

> 🎯 **Exam-ready answer:** "Analysing procedures and documents means studying written materials — procedures, policies, business forms, reports, receipts and job descriptions — to learn the organisation's data, rules and processes. Documents reveal the formal system; comparing them with observation and interviews exposes the informal system, duplicated data, outdated rules and problems the new system must address."

> 🎙️ Speaker note: ~6 min. If possible, show a real blank receipt and ask what fields it implies. Key terms: document analysis · business form · formal system · informal system · business rule.

**📊 Depth table — Documents to collect — and what each reveals**

| Document | What it reveals | Model College example |
|---|---|---|
| Written procedures | Steps and their order | Admission procedure in the office file |
| Notices & policies | Business rules | Fee notice: NPR 50/day late fee, max 1,000 |
| Business forms | Data fields to store | Exam form: roll no., semester, back-paper subjects |
| Receipts & invoices | Data + calculations actually done | Receipt: invoice no., amount, method, BS date |
| Reports | Information managers use | Accountant's monthly dues summary for the principal |
| Job descriptions | Who is responsible for what | Accountant approves invoices; exam chief approves forms |

*ℹ️ The third column is a preview of Part B: every field on the exam form and the receipt (roll no., invoice no., amount, method, BS date) becomes an attribute in the E-R model.*

**📊 Depth table — Formal system vs informal system**

| Dimension | Formal system | Informal system |
|---|---|---|
| Meaning | How work SHOULD be done | How work IS actually done |
| Found in | Procedures, notices, manuals | Observation, honest interviews |
| Late-fee example | NPR 50/day, max 1,000 (notice) | Waived for some after a phone call |
| eSewa example | 'All payments recorded daily' | Typed in at 5 pm from a phone |
| Exam-form example | Checked by accountant | Stacked, checked days later |
| Analyst's job | Learn the rules | Decide which habits the SIS should support or stop |

*ℹ️ The last row is the analyst's real decision. The SIS must either support an informal habit properly (a recorded waiver step) or stop it — it must not silently copy it.*

#### Comparing the four traditional methods `[THEORY]` `[~2 min]`

[SLIDE] **No single method is enough: depth, reach, truth, facts.**

> **Deliver:** Put the four methods side by side. **Interviews give depth and reasons; questionnaires give reach; observation gives the truth about behaviour; documents give the formal rules and the data.** Each has a weakness the others cover. That is why a real requirements study combines them.

**📊 Depth table — Interview vs questionnaire vs observation vs document analysis**

| Dimension | Interview | Questionnaire | Observation | Document analysis |
|---|---|---|---|---|
| Learns | Views, reasons, rules | Opinions & facts from many | Actual behaviour | Formal rules & data |
| Reach | Few people | Many people | Few people, few moments | Many records |
| Depth | Deep, follow-up | Shallow | Deep on behaviour | Medium |
| Main weakness | Time; bias | No follow-up; low replies | Hawthorne effect | May be outdated |
| SIS use | Accountant, exam chief | 1,800 students | Fee counter, deadline day | Receipts, fee notice, exam form |

*ℹ️ Read the "Main weakness" row against the "Learns" row of the next column: each method's weakness is covered by another method's strength.*

> 🖼️ Visual: `s17_methods_map.png` — a depth-vs-reach chart. The vertical axis is "depth & richness of what you learn" (shallow → deep); the horizontal axis is "how many people / records you can cover" (few → many). **Interview** sits top-left (one person, follow-up possible); **group interview / NGT** a little lower and further right (several at once); **observation** mid-left (what people actually DO, not what they say); **document analysis** mid-right (forms, receipts, registers, rules — no people needed); **questionnaire** bottom-right (all 1,800 students, fixed questions). A side note reads: "Real projects COMBINE them: interview the accountant (depth), survey students (reach), watch the fee counter (truth), read the receipts (facts)."

#### 🛠 ACTIVITY — "Pick the method" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Match each information need to the best traditional method — with one reason**

> **Run it:** In pairs (3 min), students choose the best traditional method for each need, with one reason: **(a)** how long students wait at the counter on deadline day; **(b)** which payment method students prefer; **(c)** the exact late-fee and back-paper rules; **(d)** why the exam chief wants paper signatures. Share (2 min).

> 🎙️ Speaker note — model answers: **(a) Observation** — people misjudge their own times. **(b) Questionnaire** — needs many students, closed answer. **(c) Document analysis** (fee notice) + confirm by interview. **(d) Interview with open questions** — you need reasons, not numbers.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** "Walk me through a fee payment" is:
a) closed-ended  b) ✅ **open-ended**  c) leading  d) a questionnaire item
*(Why: it has no preset answers — the accountant explains in her own words.)*

**MCQ 2.** People behave differently because they are being watched. This limits:
a) questionnaires  b) document analysis  c) ✅ **observation**  d) JAD
*(Why: the Hawthorne effect — the observed period may not be normal behaviour.)*

**MCQ 3.** The best method to reach all 1,800 students cheaply:
a) interviews  b) ✅ **questionnaire**  c) observation  d) document analysis
*(Why: a questionnaire reaches hundreds at a very low cost per person.)*

**MCQ 4.** Notices and manuals describe the ___ system.
a) informal  b) ✅ **formal**  c) radical  d) physical
*(Why: documents show how work SHOULD be done; observation shows the informal system.)*

**Discussion prompt:** *When would interview notes and receipts disagree — and which would you trust?*

> 🎙️ Speaker note: The late-fee waivers are the perfect example: the accountant says "we follow the notice", the receipts show NPR 500, 300 and 0. Trust the receipts for WHAT happened, then go back to the interview to learn WHY.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** analysts at Nepali banks and software houses **rarely get perfect
requirements from one meeting.** Knowing which method gives **depth, reach or truth** saves weeks of
rework. In your lab report you will be expected to say *which* methods you used on your organisation
and *why* — "I interviewed the manager" alone will not earn the marks.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Interviews:** plan, stay neutral, listen, write up within 48 h; **open questions explore, closed questions confirm.**
2. **Questionnaires** reach many with closed questions; **group interviews/NGT** build agreement among several people.
3. **Observation** shows what people really do; **documents** show the formal rules — compare them to find the **informal system.**

**Next session (S18):** contemporary methods (JAD, prototyping), the radical method (BPR), and agile requirements.

---
---

# S18 — Contemporary & Radical Methods for Requirements Determination
**Lecture hour 3 of 12 (Unit 5) · Session 3 of 6 in Part A · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"One room — or no queue at all?"**

> **Deliver (≈2 min):** "Interviewing Model College's accountant, exam chief and clerk **one by one took two weeks — and their answers disagreed.** What if all of them sat in **one room for a day** with the analyst drawing models live? And what if, instead of improving the exam-form queue, someone asked: **'Why should there be an exam-form queue at all?'**"
>
> **Run a quick reaction (≈3 min):** Ask two questions and take a show of hands for each. "Who thinks one day in one room would be faster than two weeks of interviews?" (Most hands.) "Who thinks the exam-form queue could simply disappear?" (Few hands.) Tell them the first idea is **JAD** and the second is **BPR** — the contemporary and the radical families. Land the agenda: **JAD → prototyping → BPR (radical) → agile requirements → comparing all families.**

> 🎙️ Speaker note: The second question is the more important one. Come back to it in Concept 3 — the exam-form queue is the session's running BPR example.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Joint Application Design (JAD) `[THEORY]` `[~8 min]`

[SLIDE] **JAD = everyone who owns the rules, one room, one agreement.**

> **Deliver:** Define it. **Joint Application Design (JAD) is a structured, facilitated meeting — often one to several days, away from normal work — where key users, managers, the sponsor and IS staff work together to agree on requirements. A neutral facilitator runs it, a scribe records decisions, and models are drawn live.** Then four points:
> - **Participants:** facilitator, users, managers, sponsor, IS staff, scribe (and silent observers).
> - **Everyone with a stake is in one room,** so conflicts are settled immediately instead of being carried between offices for weeks.
> - **Output:** agreed requirements, models and screens — signed off in days, not weeks.
> - **Risks:** it is costly to gather everyone; it needs a skilled facilitator; and groups can slide into groupthink.

> 🖼️ Visual: `s18_jad_room.png` — a U-shaped table seen from above. At the open end stands the **facilitator** (session leader — neutral, runs agenda, settles conflict), in front of a projector screen where "models are drawn LIVE with a CASE tool". Down the left side sit three **users**: the accountant, the exam chief and the admission clerk. Down the right side sit the **IT coordinator (manager)**, the **principal (sponsor)**, and the **Fewa Tech analyst & developer (IS staff)**. Below the table sit the **scribe** (records decisions) and the **observers** (listen only). Caption: "Everyone who owns a piece of the fee & exam-form rules is in ONE room for 1–2 days — conflicts are settled on the spot."

- 🇳🇵 **Local example (walk through it):** In a one-day JAD at a Lakeside hotel, the accountant says **dues include back-paper fees**; the exam chief disagrees. The facilitator puts both on the screen, **the principal decides ("yes, they count")**, and the scribe records **rule #7.** The fee screen is sketched live. **Two weeks of back-and-forth interviews shrink to one day.**

> ❌ **Common misconception:** *"JAD is just a big meeting."*
> ✅ **Correction:** "A normal meeting has no fixed agenda, no neutral facilitator, no scribe and no models. JAD is **structured:** defined roles, an agenda, live modelling with a CASE tool, and **signed-off decisions** at the end."

> 🎯 **Exam-ready answer:** "Joint Application Design (JAD) is a structured requirements process in which users, managers, the sponsor and systems analysts meet together, often for one or more days away from normal work, led by a neutral facilitator and supported by a scribe. It gathers and agrees requirements, resolves conflicts on the spot and produces models and designs much faster than serial interviews, but it is costly and depends on a skilled facilitator."

> 🎙️ Speaker note: ~8 min. Point to each seat in the picture and name the SIS person who sits there. Key terms: JAD · facilitator · session leader · scribe · sponsor · CASE tool.

**📊 Depth table — JAD participants — role and who plays it in the SIS JAD**

| Participant | Role in the session | Model College SIS |
|---|---|---|
| Facilitator (session leader) | Runs agenda, stays neutral, settles conflict | Trained analyst from Fewa Tech (not a college insider) |
| Users | Explain real work and needs | Accountant, exam chief, admission clerk |
| Managers | Approve rules and priorities | IT coordinator (Product Owner) |
| Sponsor | Commits money; attends key parts | Principal |
| IS staff | Advise on what is technically possible | Fewa Tech senior developer |
| Scribe | Records decisions and models | Fewa Tech junior analyst with a CASE tool |
| Observers | Listen and learn, don't speak | Two developers who will build it |

*ℹ️ Notice the facilitator comes from Fewa Tech, not from the college: a college insider could not stay neutral between the accountant and the exam chief.*

#### Concept 2 — Prototyping for Requirements Determination `[THEORY]` `[~6 min]`

[SLIDE] **People can't describe a screen — but they can criticise one.**

> **Deliver:** Start with a callback. "In Unit 1, S5, you met prototyping as a **development model.** Here it is a **requirements method.**" **The analyst quickly builds a working model of screens or reports, users try it, and their reactions reveal requirements they could not describe in words. The prototype is changed and shown again until users agree.** Then:
> - Users react to something concrete far better than to written specifications.
> - It is most useful when requirements are unclear or when screens and reports are central.
> - **Risks:** users want to keep the prototype; key rules (like the dues check) may be skipped because they are invisible on a screen.
> - It is often combined with JAD: the prototype is shown and changed during the session.

- 🇳🇵 **Local example (walk through it):** Fewa Tech shows the accountant a **clickable Figma fee screen.** Within two minutes she asks **"Where is the scholarship?"** and **"Why is the date in AD?"** — two requirements missed in her interview. The prototype is updated overnight and shown again in the JAD session.

> ❌ **Common misconception:** *"Once users like the prototype, the system is almost done."*
> ✅ **Correction:** "A requirements prototype is usually a **shell: no database, no security, no dues logic.** Treat it as a way to **discover requirements** — the real system still has to be designed and built."

> 🎯 **Exam-ready answer:** "Prototyping as a requirements determination method means quickly building a working version of parts of the system (usually screens and reports), letting users try it, and refining it repeatedly so that their reactions reveal requirements they could not state. It suits unclear requirements and user-interface-heavy systems, but users may mistake it for the finished system, and it can ignore non-visible rules."

> 🎙️ Speaker note: ~6 min. Spaced callback: S5 throwaway vs evolutionary prototypes — a requirements prototype is normally throwaway. Key terms: requirements prototype · mock-up · iterative refinement · user reaction.

**📊 Depth table — When prototyping helps requirements — and when it doesn't**

| SIS situation | Prototype? | Why / consequence |
|---|---|---|
| Fee payment screen for students | ✅ Yes | Students instantly spot confusing steps |
| Accountant's daily dues report | ✅ Yes | She sees missing columns (scholarship, BS date) |
| Parent portal look and feel | ✅ Yes | Parents react better than they describe |
| Late-fee calculation rule | ✗ Not alone | A rule needs a decision table, not a screen |
| Database backup policy | ✗ No | Nothing visible for users to react to |
| Fee rule fixed by TU directive | ✗ Little value | Requirement already written down |

*ℹ️ The pattern: prototype what users can SEE (screens, reports, look and feel); model what they can't see (rules, policies) with other tools — the late-fee rule gets a decision table in S21.*

#### Concept 3 — Radical Method: Business Process Re-engineering (BPR) `[THEORY]` `[~8 min]`

[SLIDE] **Traditional asks "how do we do this faster?" BPR asks "why do we do this at all?"**

> **Deliver:** Define it. **Business process re-engineering (BPR) is the radical redesign of business processes to achieve dramatic improvements in speed, cost and quality. Instead of automating the current way, BPR asks why the process exists, identifies key business processes, and uses disruptive technologies to break old rules.** Then the vocabulary:
> - **Key business processes:** the structured activities that produce the output customers value — for a college: fee collection, exam-form approval, result publication, admission.
> - **Ask "why?" of every step;** assume the current process may be thrown away.
> - **Disruptive technologies** break long-held rules — for example "a form must be submitted in person".
> - **High reward, high risk:** big changes to jobs, power and habits, so expect resistance.

- 🇳🇵 **Local example (walk through it):** Traditional thinking would give the exam section **a faster way to check paper exam forms.** BPR asks **why paper exists.** Answer: to prove dues are zero. With the SIS reading payments from eSewa/Khalti in real time, **the exam form becomes an online button that is approved or rejected instantly** — the queue, the signature and the paper all vanish.

> ❌ **Common misconception:** *"BPR means adding computers to the current process."*
> ✅ **Correction:** "That is **automation.** BPR **redesigns the process itself** — often removing steps, roles or documents — and only then uses technology. **Automating a bad process just makes the bad process faster.**"

> 🎯 **Exam-ready answer:** "Business process re-engineering (BPR) is the search for, and implementation of, radical change in business processes to achieve breakthrough improvements in products and services. Its goals are to reorganise complete flows of data, eliminate unnecessary steps, combine steps and become more responsive. It identifies key business processes and uses disruptive technologies to break long-held business rules."

> 🎙️ Speaker note: ~8 min. The disruptive-technology table is the heart of this concept — read the left column and let students guess the right one. Key terms: BPR · key business process · disruptive technology · radical change · automation vs redesign.

**📊 Depth table — Old rule → disruptive technology → new possibility (VG-style, localised)**

| Long-held rule | Disruptive technology | New way (Nepal / SIS) |
|---|---|---|
| Forms must be submitted in person | Web forms, mobile apps | Exam form submitted online from home |
| Payment means visiting the counter | eSewa, Khalti, mobile banking | Fees paid any time; auto-recorded |
| Information is in one place at a time | Shared database | Accountant and exam chief see the same dues instantly |
| Only experts can decide | Rules engine / decision tables in software | SIS checks dues itself; no signature needed |
| Notices need a board | Bulk SMS, push notifications | Guardian gets dues SMS automatically |
| Identity needs a paper copy | National ID / Nagarik App, OTP | No photocopies for verification |

*ℹ️ Valacich & George present this as a table of "long-held business rules" and the technologies that break them; every row here is a technology Nepali students already use daily.*

**📊 Depth table — Key business processes of Model College — automate or re-engineer?**

| Key process | Customer & value | Incremental fix | BPR (radical) version |
|---|---|---|---|
| Fee collection | Student: pay easily, get receipt | Faster Excel at counter | Online pay; gateway confirms; auto-receipt |
| Exam-form approval | Student: be allowed to sit exam | Quicker paper check | No queue: SIS approves instantly if dues = 0 |
| Result publication | Student/parent: see results | Print sheets faster | Results on SIS + SMS on publish |
| Admission | Applicant: secure a seat | Typed register | Online application; data entered once |

*ℹ️ Compare the two right-hand columns row by row: the incremental fix keeps the old process and speeds it up; the BPR version removes the reason the process was slow.*

#### Concept 4 — Requirements Determination in Agile Methods `[THEORY]` `[~6 min]`

[SLIDE] **Agile requirements = a conversation that never stops.**

> **Deliver:** Callback to Unit 1, S6. **Agile methods gather requirements continuously, not all up front.** Valacich & George name **three techniques:**
> - **Continual user involvement:** a user works with the team every iteration, so requirements are refined every sprint (the Scrum Product Owner from Unit 1, S6).
> - **Agile usage-centred design:** brainstorm user roles → list their tasks → group and prioritise them → design screens.
> - **The Planning Game (from XP):** business writes story cards; developers estimate them; business picks what goes into the release.
>
> These work best when users are available and requirements keep changing.

- 🇳🇵 **Local example (walk through it):** Fewa Tech runs Scrum. In sprint 2's Planning Game the IT coordinator writes the story **"As a guardian, I get an SMS when dues pass the due date".** Developers estimate **3 points.** At the sprint review the accountant asks for **the dues amount in the SMS** — a new requirement, added to the backlog the same day.

> ❌ **Common misconception:** *"Agile teams don't do requirements."*
> ✅ **Correction:** "They do them **all the time, in small slices.** Instead of a 100-page specification, requirements live as **user stories** that are discussed, estimated, built and reviewed every sprint with a user present."

> 🎯 **Exam-ready answer:** "In agile development, requirements determination is continuous. Valacich & George describe three techniques: continual user involvement, where a user representative works with the team each iteration; agile usage-centred design, where users and developers identify user roles and tasks and prioritise them; and the Planning Game from eXtreme Programming, where business writes story cards, developers estimate them and business selects what to build next."

> 🎙️ Speaker note: ~6 min. Spaced callback: Product Owner and backlog from Unit 1 S6. Key terms: continual user involvement · usage-centred design · Planning Game · story card · user story.

**📊 Depth table — Three agile requirements techniques — in the SIS project**

| Technique | How it works | SIS example |
|---|---|---|
| Continual user involvement | User rep works with team each iteration | IT coordinator (PO) reviews the fee module every sprint |
| Agile usage-centred design | List user roles & tasks, prioritise, design | Roles: accountant, student, parent → top tasks on cards |
| Planning Game (XP) | Story cards → estimate → choose release | 'As a student I pay fees by Khalti' — 5 points — sprint 2 |

*ℹ️ All three techniques share one idea: a real user (here the IT coordinator, accountant, students and parents) stays in the conversation for the whole project, not just at the start.*

#### Comparing the families `[THEORY]` `[~4 min]`

[SLIDE] **Traditional to learn, contemporary to agree, radical where a process is broken.**

> **Deliver:** Put the three families side by side. **Traditional methods** (interviews, questionnaires, observation, documents) aim to understand the current system, one source at a time. **Contemporary methods** (JAD, prototyping, agile techniques) bring users and analysts together to agree fast. **Radical methods** (BPR) re-invent the process. Most projects use several families.

**📊 Depth table — Traditional vs contemporary vs radical methods**

| Dimension | Traditional | Contemporary | Radical |
|---|---|---|---|
| Methods | Interviews, questionnaires, observation, documents | JAD, prototyping, agile techniques | BPR |
| Aim | Understand current system | Agree needs fast, together | Re-invent the process |
| User role | Source of facts | Active co-designer | Partner in redesign |
| Speed | Slow (serial) | Fast (group / iterative) | Slow, big project |
| Risk | Missed or conflicting facts | Groupthink; prototype taken as final | Resistance; costly failure |
| SIS example | Interview accountant | 1-day JAD + Figma screens | Online exam form, no queue |

*ℹ️ The "User role" row is the key progression: from source of facts, to co-designer, to partner in redesign.*

> 🖼️ Visual: `s18_spectrum.png` — a left-to-right arrow from "improve the CURRENT way" to "RE-INVENT the process", with three boxes along it. **TRADITIONAL** (interviews · questionnaires · observation · document analysis — "analyst collects facts from users ONE source at a time"); **CONTEMPORARY** (JAD · prototyping, + agile: user in the team — "users & analyst work TOGETHER, react to models / screens fast"); **RADICAL** (Business Process Re-engineering — "question WHY the process exists; use disruptive technology"). Caption: "SIS: interview the accountant (traditional) → JAD + clickable fee screen (contemporary) → 'why have an exam-form queue at all?' (radical)."

**📊 Depth table — JAD vs prototyping vs BPR**

| Dimension | JAD | Prototyping | BPR |
|---|---|---|---|
| What it is | Facilitated group workshop | Quick working model users try | Radical process redesign |
| Main output | Agreed requirements & models | Refined screens & reports | New process design |
| Best when | Many stakeholders disagree | Users can't describe screens | Process is broken or outdated |
| Main risk | Groupthink; costly | Taken as final system | Resistance to change |
| SIS example | Settle 'what counts as dues' | Fee-payment screen | Exam form approved instantly online |

*ℹ️ Use the "Best when" row as the decision rule in the solved problem that follows: conflict → JAD; unclear screens → prototyping; broken process → BPR.*

#### ✏️ SOLVED PROBLEM — Choose a requirements method for each SIS situation `[EXAMPLE]` `[~5 min]`

[SLIDE] **Match the method to the TYPE of problem**

**Problem.** Recommend a method (traditional, contemporary or radical) for each and justify: **(A)** the
accountant and exam chief disagree about what counts as dues; **(B)** parents must use a portal nobody
has seen yet; **(C)** the principal says "result day is always chaos — fix it"; **(D)** you need the
exact late-fee rule.

**Steps.**
1. Ask for each: is the problem **disagreement, unclear screens, a broken process, or a missing fact?**
2. **(A)** Disagreement between stakeholders → bring them together with a neutral facilitator → **JAD.**
3. **(B)** Users can't describe a screen they've never seen → show them one → **prototyping.**
4. **(C)** The process itself is broken; faster printing won't fix it → question why → **BPR** (online results + SMS).
5. **(D)** A precise fact already written somewhere → **document analysis** (fee notice), confirmed by a closed interview question.

**Worked answer.** **(A) JAD. (B) Prototyping. (C) BPR. (D) Document analysis + interview.** Marks come
from **matching the method to the TYPE of problem:** conflict → JAD; unclear UI → prototype; broken
process → BPR; precise rule → documents.

> 🎙️ Speaker note: ~5 min. Insist on the justification; the name of the method alone earns little.

#### 🛠 ACTIVITY — "Break an old rule" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Long-held rule → disruptive technology → new process**

> **Run it:** In groups of 3 (3 min), students pick one Model College process — **admission, notices, or library fines.** They write its **"long-held rule"** (e.g. "notices must be pinned on the board"), name **a disruptive technology** that breaks it, and describe **the new process in one sentence.** Share (2 min).

> 🎙️ Speaker note — model answers: **Admission:** "applicants must come in person" → web form + online payment → apply from home, data typed once. **Notices:** "must be on the board" → SMS/app push → every student informed in minutes. **Library fines:** "paid at the desk" → Khalti → fine paid when the book is returned, via QR.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** The neutral person who runs a JAD session is the:
a) scribe  b) sponsor  c) ✅ **facilitator**  d) observer
*(Why: the facilitator / session leader runs the agenda and settles conflict; the scribe only records.)*

**MCQ 2.** BPR differs from automation because it:
a) uses newer computers  b) ✅ **redesigns the process itself, not just speeds it up**  c) avoids users  d) is always cheap
*(Why: automation makes the current process faster; BPR asks whether the process should exist.)*

**MCQ 3.** "Story cards, developer estimates, business chooses" describes:
a) JAD  b) ✅ **the Planning Game (XP)**  c) NGT  d) document analysis
*(Why: the Planning Game is XP's requirements technique; NGT is a group-interview technique.)*

**Discussion prompt:** *Would BPR of exam forms change anyone's job at Model College? Who might resist?*

> 🎙️ Speaker note: Expect "the accountant loses her signing role" and "the exam section loses the paper check". Draw out that BPR changes power and routine, which is why it carries the highest risk.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** Nepali fintechs (eSewa, Khalti) are **BPR in action:** they broke the rule
**"payment means a queue".** Analysts who can spot such rules design systems people actually want.
When a client asks you to "computerise" a process, your first question should be the BPR question —
*why does this process exist?* — before you automate anything.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **JAD:** facilitated workshop with users, managers, sponsor, IS staff and scribe — fast agreement, live models.
2. **Prototyping** reveals requirements users can't describe; **BPR** radically redesigns key processes with disruptive technology.
3. **Agile** gathers requirements continuously: user involvement, usage-centred design, the Planning Game.

**Next session (S19):** process modelling — DFD symbols in two notations and the context diagram.

---
---

# S19 — Process Modelling & Data Flow Diagramming Mechanics
**Lecture hour 4 of 12 (Unit 5) · Session 4 of 6 in Part A · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Ten pages — or one diagram with four shapes?"**

> **Deliver (≈2 min):** "You now have a folder of interview notes, receipts and JAD decisions about Model College's fees and exam forms. A developer from Fewa Tech asks: **'So where does a payment go after the counter, and who needs it next?'** You could write ten pages — or draw **one diagram with four kinds of shapes.** That diagram is a **data flow diagram.**"
>
> **Run a quick reaction (≈3 min):** Ask a student to explain, in words only, the path of one eSewa payment from the student to the exam section. Time it; count the "and then… and also…" moments. Then sketch it on the board in four shapes (student square → arrow → "Record Payment" box → arrow → "Invoices & Payments" store). The diagram is faster to read and harder to misunderstand. Land the agenda: **process modelling → DFD symbols (two notations) → symbol rules → context diagram → solved problem.**

> 🎙️ Speaker note: Leave the rough four-shape sketch on the board — you will redraw it properly in Concept 2 with the correct notation.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Process Modelling `[THEORY]` `[~7 min]`

[SLIDE] **A DFD follows the DATA, not the clock.**

> **Deliver:** Define it. **Process modelling graphically represents the processes that capture, manipulate, store and distribute data between a system and its environment and among its parts. The main tool in structured analysis is the data flow diagram (DFD), which shows how data MOVES — not the order or timing of steps.** Then four points:
> - We model the **current system (as-is)** to understand it, and the **new system (to-be)** to specify it.
> - **Deliverables:** a context diagram, DFDs decomposed level by level, and descriptions of every part.
> - **Logical DFDs show WHAT happens to data; physical DFDs show HOW** (who does it, which form, which software).
> - **DFDs model processes; E-R diagrams (Part B) model data** — two views of one system.

- 🇳🇵 **Local example (walk through it):** From the accountant's interview the analyst models the **current logical** system: "Receive Payment", "Update Ledger", "Check Dues for Exam Form". She then draws the **new logical** model, adding **"Send Dues Reminders"** (from the BPR idea) and showing exam forms **checked instantly against D2.** Only in Unit 6 does she decide it will be **Laravel pages and MySQL tables** — that is the physical model.

> ❌ **Common misconception:** *"A DFD is a flowchart."*
> ✅ **Correction:** "A flowchart shows **control** — the order of steps, decisions and loops. A DFD shows **data movement** between processes, stores and entities; it has **no decisions, loops or start/stop symbols,** and processes on it may run in parallel."

> 🎯 **Exam-ready answer:** "Process modelling graphically represents the processes that capture, manipulate, store and distribute data between a system and its environment and among system components. The main technique is the data flow diagram. Its deliverables are a context diagram, a set of DFDs decomposed to the needed detail, and descriptions of each component. Logical DFDs show what happens to data; physical DFDs show how and by whom."

> 🎙️ Speaker note: ~7 min. Contrast with a flowchart early — it is the most common confusion. Key terms: process modelling · data flow diagram · logical DFD · physical DFD · as-is / to-be.

**📊 Depth table — Logical vs physical DFD — the same SIS process**

| Dimension | Logical DFD | Physical DFD |
|---|---|---|
| Shows | WHAT happens to data | HOW and by whom it happens |
| Process name | 'Record Payment' | 'Accountant types into Excel' |
| Data store | 'D2 Invoices & Payments' | 'fees_2083.xlsx on office PC' |
| Changes when… | The business changes | Technology or staff change |
| Used for | Understanding needs; designing new system | Implementation planning |
| Stage | Analysis (this unit) | Design (Unit 6) |

*ℹ️ The "Changes when…" row is the test: if a new clerk or a new spreadsheet would change the diagram, you have drawn a physical DFD, not a logical one.*

**📊 Depth table — Deliverables of process modelling — the classic four DFDs**

| DFD | Shows | Model College SIS |
|---|---|---|
| Current physical | Today's system with people, paper, tools | Clerk → paper register; accountant → Excel |
| Current logical | Today's system, technology removed | 'Record Payment', 'Check Dues' — what is done |
| New logical | Needed system, technology-free | Same + 'Send Dues Reminders', instant dues check |
| New physical | Needed system as it will be built | Laravel web pages, MySQL tables, eSewa API |

*ℹ️ Valacich & George 9e focus on the context diagram + decomposed logical DFDs + component descriptions; the four-DFD set is the classic structured-analysis sequence.*

#### Concept 2 — DFD Symbols: Gane & Sarson vs DeMarco & Yourdon `[THEORY]` `[~8 min]`

[SLIDE] **Arrow = moving. Box = working. Open box = resting. Square = outside.**

> **Deliver:** Define the four symbols. **A DFD uses four symbols: data flow (data in motion), process (work that transforms data), data store (data at rest) and external entity (a source or sink outside the system). Two notations draw them differently; the meaning is identical. This course uses Gane & Sarson.** Draw each on the board in both notations as you speak:
> - **Data flow:** an arrow labelled with a noun ("fee receipt") — the same in both notations.
> - **Process:** a **rounded rectangle with an ID band on top** (Gane & Sarson) or a **circle / bubble** (DeMarco & Yourdon); its name is **verb + object** ("Record Payment").
> - **Data store:** an **open-ended box with an ID like D2** (Gane & Sarson) or **two parallel lines** (DeMarco & Yourdon); named with a plural noun.
> - **External entity:** a **square with a shaded edge** (Gane & Sarson) or a **rectangle** (DeMarco & Yourdon); named with a role or organisation.

> 🖼️ Visual: `s19_dfd_symbols.png` — a four-row grid with columns SYMBOL · GANE & SARSON (used in this course) · DeMARCO & YOURDON · SIS example. **Data flow** (data in motion): an arrow labelled "fee receipt" in both notations; examples "payment, exam form, receipt, SMS". **Process** (work that transforms data): "2.0 Record Payment" as a rounded rectangle with the ID on top vs a circle ("bubble"); examples "Record Payment, Process Exam Form". **Data store** (data at rest): "D2 Fee Invoices" as an open-ended box with ID vs two parallel lines; examples "Students, Fee Invoices, Exam Forms". **External entity** (source / sink outside): "STUDENT" as a square with a shaded edge vs a plain rectangle; examples "Student, Guardian, eSewa/Khalti, Exam Section".

- 🇳🇵 **Local example (walk through it):** In the SIS DFD, **"STUDENT"** is a square (entity), **"fee receipt"** is an arrow (flow), **"2.0 Record Payment"** is a rounded box (process) and **"D2 Invoices & Payments"** is an open-ended box (store). If the same DFD were in DeMarco & Yourdon notation, 2.0 would be a circle and D2 two parallel lines — **same model, different shapes.**

> ❌ **Common misconception:** *"The accountant is an external entity because she is a person."*
> ✅ **Correction:** "People who **DO the system's work** are **inside** the system; their work appears as processes (Record Payment). External entities are sources/sinks **outside the boundary** — students, guardians, the payment gateway."

> 🎯 **Exam-ready answer:** "A DFD has four symbols: the data flow (data in motion, a labelled arrow), the process (work that transforms incoming data into outgoing data), the data store (data at rest) and the external entity or source/sink (origin or destination of data outside the system). Gane & Sarson draw processes as rounded rectangles, stores as open-ended rectangles and entities as squares; DeMarco & Yourdon use circles, parallel lines and rectangles."

> 🎙️ Speaker note: ~8 min. Draw each symbol on the board in both notations; students copy. Key terms: data flow · process · data store · external entity · source/sink · Gane & Sarson · DeMarco & Yourdon.

**📊 Depth table — Gane & Sarson vs DeMarco & Yourdon symbols**

| Symbol | Gane & Sarson | DeMarco & Yourdon | Naming rule | SIS example |
|---|---|---|---|---|
| Process | Rounded rectangle, ID band on top | Circle ('bubble') | Verb + object | 2.0 Record Payment |
| Data flow | Labelled arrow | Labelled arrow | Noun phrase | fee receipt |
| Data store | Open-ended box with ID (D1) | Two parallel lines | Plural noun | D2 Invoices & Payments |
| External entity | Square (shaded edge) | Rectangle | Noun (role/org) | STUDENT, GUARDIAN |

*ℹ️ Only two columns change between notations; the naming rules and the meaning stay the same. In the exam, state which notation you are using and stay consistent.*

**📊 Depth table — Which symbol? — classify these SIS things**

| Thing in the SIS | Symbol | Why |
|---|---|---|
| Student | External entity | Outside the system; gives & receives data |
| eSewa / Khalti gateway | External entity | Another organisation's system |
| Calculate late fee | Process | Transforms data (days late → fee) |
| Fee receipt | Data flow | Data moving to the student |
| Exam Forms | Data store | Data kept for later use |
| Accountant typing a payment | Process (logical: Record Payment) | Logical DFD names the work, not the person |

*ℹ️ The last row is the trap: the accountant's work is real, but on a logical DFD it is named by WHAT is done (Record Payment), not WHO does it.*

#### Concept 3 — Rules for Using DFD Symbols `[THEORY]` `[~7 min]`

[SLIDE] **Every arrow touches a process. No process is a dead end or a magic source.**

> **Deliver:** State the core rule first. **Data can only move in certain ways on a DFD. Every flow must start or end at a process, because only a process can move or change data. Processes need both input and output; stores and entities never connect to each other directly.** Then the full list:
> - **No flow** entity → entity, entity → store, store → entity, or store → store; **a process must be between.**
> - **A process must have at least one input AND one output.**
> - **A data store needs at least one flow in and one flow out** (somewhere in the DFD set).
> - **A flow goes one way;** a two-way exchange is drawn as two arrows. **Labels:** flows = nouns; processes = verb phrases.

- 🇳🇵 **Local example (walk through it):** A student draws **"STUDENT → D2 Fees: online payment".** The rule says an entity can't put data straight into a store — something must receive and check it. The fix adds the **payment gateway as an entity** sending **"online payment confirmation"** to **2.0 Record Payment**, which then writes the **payment record** to D2.

> ❌ **Common misconception:** *"If data really goes from the student to the fee file, the arrow should show it directly."*
> ✅ **Correction:** "On a DFD data only moves **THROUGH a process** — something must receive, check and record it. A direct entity→store arrow **hides the process the system must perform.**"

> 🎯 **Exam-ready answer:** "DFD symbol rules: data cannot move directly between external entities, between data stores, or between an entity and a store — a process must be between them. Every process needs at least one input and one output; every data store needs input and output flows somewhere; a data flow goes in one direction; processes are named with verb phrases and flows and stores with nouns."

> 🎙️ Speaker note: ~7 min. The allowed / not-allowed table doubles as the error checklist in S20. Key terms: DFD rules · direction of flow · verb-phrase naming · noun naming · system boundary.

**📊 Depth table — Allowed or not? — SIS flows checked against the rules**

| Flow | Allowed? | Why / fix |
|---|---|---|
| STUDENT → 2.0 Record Payment: cash payment | ✅ Yes | Entity → process is fine |
| 2.0 → D2: payment record | ✅ Yes | Process writes to a store |
| STUDENT → EXAM SECTION: exam form | ✗ No | Entity → entity is outside the system; route via 4.0 |
| STUDENT → D2: payment | ✗ No | Entity can't write a store; add 2.0 Record Payment |
| D2 → D3: dues data | ✗ No | Store → store needs a process (e.g. 4.0 Check Dues) |
| D1 → GUARDIAN: phone number | ✗ No | Store → entity needs a process (3.0 Send Reminders) |
| 2.0 → STUDENT: fee receipt | ✅ Yes | Process → entity is fine |

*ℹ️ Every "✗ No" row is fixed the same way: put the right process in the middle. The fix column names which SIS process that is.*

#### Concept 4 — The Context Diagram `[THEORY]` `[~7 min]`

[SLIDE] **Context = the system as a black box with its neighbours.**

> **Deliver:** Define it. **A context diagram is the highest-level DFD: it shows the whole system as ONE process (numbered 0), all the external entities it exchanges data with, and the main data flows between them. It defines the system's scope and boundary. It has no data stores.** Then:
> - **One process = the entire system,** numbered 0.
> - **Every external entity** that sends or receives data is shown around it.
> - **Only flows crossing the boundary** are shown; internal stores are hidden.
> - **It is the parent of the level-0 DFD** — level-0 must match its flows (balancing, S20).

> 🖼️ Visual: `s19_context_sis.png` — described in full in the solved problem below.

- 🇳🇵 **Local example (walk through it):** The Model College SIS context diagram shows one box **"0 Student Information System"** and **six entities: Student, Teacher, Exam Section, Principal, Guardian and Payment Gateway.** The JAD group immediately notices **Teachers are missing from the first draft** — marks would have had no source. Scope is fixed before any detail is drawn.

> ❌ **Common misconception:** *"The context diagram should show the data stores so we know what is saved."*
> ✅ **Correction:** "Stores are **internal** to the system and **hidden at context level.** Showing them breaks the 'one black box' view; they appear first on the **level-0** DFD."

> 🎯 **Exam-ready answer:** "A context diagram is an overview DFD showing the system's scope: the whole system as a single process numbered 0, all external entities (sources and sinks), and the data flows between the system and those entities. It contains no data stores. It is the first DFD drawn and the parent of the level-0 diagram, which must be balanced with it."

> 🎙️ Speaker note: ~7 min. Then the solved problem walks the drawing step by step. Key terms: context diagram · process 0 · system boundary · scope · source/sink.

**📊 Depth table — Context diagram vs level-0 DFD vs level-1 DFD**

| Dimension | Context diagram | Level-0 DFD | Level-1 DFD |
|---|---|---|---|
| Shows | Whole system as ONE process | Major processes of the system | Sub-processes of ONE level-0 process |
| Process numbers | 0 | 1.0, 2.0, 3.0 … | 4.1, 4.2, 4.3 … |
| Data stores | None | Yes — main stores | Yes — those that process uses |
| External entities | All of them | All of them | Only those linked to that process |
| Purpose | Scope & boundary | Main functions & data | More detail for one function |
| SIS example | SIS + 6 entities | 1.0–4.0 fees & exam forms | 4.1–4.4 inside Process Exam Form |

*ℹ️ Read the table top to bottom as a zoom: each column shows more detail inside fewer processes. The "SIS example" row is exactly the set of diagrams drawn in S19–S20.*

#### ✏️ SOLVED PROBLEM 1 — Draw the context diagram for the Model College SIS `[EXAMPLE]` `[~6 min]`

[SLIDE] **One process, six entities, eleven flows, no stores**

**Problem.** From the S16–S18 findings, draw the context diagram of the SIS. Facts: students apply, pay
fees (cash or eSewa/Khalti), submit exam forms and get receipts, statuses and results; teachers enter
marks; the exam section needs approved exam forms; the principal gets reports; guardians get SMS.

**Steps.**
1. Draw ONE process in the centre: **"0 Student Information System".** Nothing else goes inside.
2. List who is OUTSIDE and exchanges data: **Student, Teacher, Exam Section, Principal, Guardian, Payment Gateway.**
3. Check: is the accountant an entity? **No** — she does the system's work, so her work is inside the process.
4. Add flows IN: **admission details, cash fee payment, exam form application** (Student); **marks** (Teacher); **online payment confirmation** (Gateway).
5. Add flows OUT: **fee receipt, exam-form status, results** (Student); **approved exam-form list** (Exam Section); **reports** (Principal); **SMS** (Guardian).
6. Check: no data stores; every entity has at least one flow; every flow is a labelled noun.

**Worked answer.** **One process (0 SIS), six external entities, 11 data flows (5 in, 6 out; the
Student's six are drawn as two bundled arrows), no data stores.** Typical errors: drawing the
accountant or the database as an entity, adding stores, or leaving the Teacher out (marks would have
no source).

> 🖼️ Worked diagram: `s19_context_sis.png` — **described in words, so it can be drawn without the image.** In the centre, the Gane & Sarson process **"0 · Student Information System (SIS)"**. Six external entities (squares with a shaded edge) surround it, each linked by labelled arrows:
>
> | External entity | Position | Flow(s) INTO process 0 | Flow(s) OUT of process 0 |
> |---|---|---|---|
> | STUDENT | left | admission details · cash fee payment · exam form application (one bundled arrow) | fee receipt · exam-form status · result / marksheet (one bundled arrow) |
> | TEACHER | top-left | internal & final marks | — |
> | EXAM SECTION | top-right | — | approved exam-form list |
> | PRINCIPAL | right | — | management reports |
> | GUARDIAN | bottom-right | — | dues & result SMS |
> | PAYMENT GATEWAY (eSewa/Khalti) | bottom-left | online payment confirmation | — |
>
> Count: **5 flows in** (3 from Student, 1 from Teacher, 1 from the gateway) and **6 flows out** (3 to Student, 1 each to Exam Section, Principal and Guardian) = **11.** Caption on the image: "ONE process (numbered 0) = the whole system · external entities around it · NO data stores on a context diagram." Each arrow crosses the system boundary; everything inside (stores, sub-processes) is hidden until level-0.

> 🎙️ Speaker note: ~6 min. Students draw first, then reveal. The small entity table above is a drawing aid, not a deck table — it simply lists what the image shows.

#### 🛠 ACTIVITY — "Context diagram for the library" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Who is outside the library system? Draw process 0 and six flows.**

> **Run it:** In pairs (3 min), students draw the context diagram for a **Model College LIBRARY system.** Entities might include: student, teacher, librarian?, book supplier, accountant system? They decide who is outside the system, draw process 0, and label at least 6 flows. Share one diagram (2 min).

> 🎙️ Speaker note — model answer: **Process 0 Library System.** Entities: **Student, Teacher** (borrowers), **Book Supplier, SIS/Accounts** (fines). **The librarian does the system's work → inside, not an entity.** Flows: borrow request, returned book details, issue slip, fine notice, purchase order, delivery note, fine amount to accounts.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** In Gane & Sarson notation a process is drawn as a:
a) circle  b) ✅ **rounded rectangle**  c) open-ended box  d) square
*(Why: the circle is DeMarco & Yourdon's process; the open-ended box is a G&S store; the square is a G&S entity.)*

**MCQ 2.** Which flow is NOT allowed?
a) entity → process  b) process → store  c) ✅ **store → store**  d) process → entity
*(Why: data moves between stores only through a process.)*

**MCQ 3.** A context diagram contains:
a) all data stores  b) ✅ **one process numbered 0 and the external entities**  c) processes 1.0–4.0  d) decision rules
*(Why: stores and numbered processes first appear on level-0; decision rules belong to S21.)*

**MCQ 4.** A DFD differs from a flowchart because it shows:
a) decisions and loops  b) ✅ **movement of data, not order of steps**  c) only hardware  d) timing
*(Why: a DFD follows the data, not the clock.)*

**Discussion prompt:** *Is the payment gateway inside or outside the SIS? What would change if Model
College built its own?*

> 🎙️ Speaker note: Outside — it is another organisation's system that sends confirmations. If the college built its own payment handling, that work would move inside the boundary as processes, and the bank (or card network) would become the new external entity.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** DFDs are still **the quickest way to show a Nepali client — a cooperative, a
hospital, a college — what the system will do with their data, without any technical jargon.** A
cooperative manager who has never heard of SQL can look at a context diagram and say "you forgot the
District Cooperative Office" — and that one sentence fixes the scope before any money is spent.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Process modelling** draws how data moves; the **DFD** shows flows, processes, stores and external entities — **not timing.**
2. **Gane & Sarson:** rounded process, open-ended store, square entity; **DeMarco & Yourdon:** bubble, parallel lines, rectangle.
3. **Every flow touches a process;** the **context diagram** shows the whole system as **process 0** with its entities and **no stores.**

**Next session (S20):** decomposing to level-0 and level-1, balancing, guidelines, and the classic DFD errors.

---
---

# S20 — DFD Decomposition, Balancing, Guidelines & Errors
**Lecture hour 5 of 12 (Unit 5) · Session 5 of 6 in Part A · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Open the box without leaking data"**

> **Deliver (≈2 min):** "The SIS context diagram fits on one page — but **a developer can't build 'process 0'.** We must open the box: first into four major processes, then open one of those again. **Each time we open a box, nothing may leak in or out that wasn't on the outside.**"
>
> **Run a quick reaction (≈3 min):** Use a map analogy. "Google Maps shows Nepal; zoom in and you see Pokhara; zoom again and you see Lakeside Road. The roads entering Pokhara on the big map must still be there on the zoomed map. If a new highway appears only when you zoom in, one of the two maps is wrong." Ask the session's question: **"How do you zoom in without breaking the picture?"** Land the agenda: **level-0 → decomposition & numbering → level-1 → balancing → guidelines → black holes, miracles, gray holes.**

> 🎙️ Speaker note: Keep the analogy to "the roads entering the city must match at every zoom level" — that sentence IS balancing, which arrives in Concept 2.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Level-0 DFD & Functional Decomposition `[THEORY]` `[~7 min]`

[SLIDE] **Zoom in one box at a time; the number tells you whose child it is.**

> **Deliver:** Define it. **Functional decomposition is the repeated breaking of a process into smaller, more detailed sub-processes. The level-0 DFD decomposes the context process into the system's major processes (1.0, 2.0 …) and shows the main data stores; a level-1 DFD decomposes ONE level-0 process (e.g. 4.0 into 4.1–4.4).** Then four rules of thumb:
> - **Level-0** shows the major processes + data stores + all the external entities from the context diagram.
> - **Numbering shows parentage:** 4.2 is the 2nd child of 4.0; its children would be 4.2.1, 4.2.2.
> - **Decompose only processes too complex to understand;** stop at primitive processes.
> - **Usually 3–9 processes per diagram** keeps each page readable.
>
> Explain the scope decision honestly: drawing all six SIS modules at level-0 would be unreadable on a projector, so we zoom into **one part — the fee & exam-form subsystem** — and draw it properly.

> 🖼️ Visual: `s20_decomposition.png` — a three-level tree. **CONTEXT:** "0 Fee & Exam-Form Subsystem". **LEVEL-0:** four children — 1.0 Generate Fee Invoices, 2.0 Record Payment, 3.0 Send Dues Reminders, 4.0 Process Exam Form (highlighted). **LEVEL-1:** 4.0's four children — 4.1 Check Dues, 4.2 Compute Exam Fee, 4.3 Record Exam Form, 4.4 Notify Outcome. A side note: "1.0, 2.0, 3.0 are simple enough → leave as primitives (or decompose to 2.1, 2.2 …)". Caption: "Numbering shows the parent: 4.2 is the 2nd sub-process of 4.0; a level-2 child of 4.2 would be 4.2.1. Stop when a process is 'primitive'."

- 🇳🇵 **Local example (walk through it):** The level-0 DFD shows Fewa Tech that the subsystem has **four jobs.** **4.0 Process Exam Form is still complex** (dues check, late & back-paper fees, recording, notifying), so the analyst decomposes it into a level-1 diagram. **1.0, 2.0 and 3.0 are simple enough to leave as they are for now.**

> ❌ **Common misconception:** *"Decompose every process down to the same depth."*
> ✅ **Correction:** "Decompose **only where a process is still too complex** to understand or specify. Some level-0 processes are already primitive; forcing them down creates empty diagrams with one sub-process."

> 🎯 **Exam-ready answer:** "Functional decomposition is an iterative process of breaking the description of a system into finer detail, creating a set of DFDs where each process on one diagram is explained in more detail on a lower-level diagram. The level-0 DFD shows the system's major processes, data stores and flows; a level-n DFD decomposes one process of level n−1, and numbering (4.0 → 4.1, 4.2) shows parentage."

> 🎙️ Speaker note: ~7 min. Then show the subsystem context and the level-0 solved problem. Key terms: functional decomposition · level-0 DFD · level-n DFD · parent / child diagram · numbering.

**The parent: we zoom into ONE part of the SIS — the fee & exam-form subsystem.**

> 🖼️ Visual: `s20_context_fee_exam.png` — the **context diagram of the fee & exam-form subsystem**, described in words. One process, **"0 · Fee & Exam-Form Subsystem (SIS)"**, with four external entities and **7 boundary flows**:
> - **STUDENT → 0:** exam form application · cash payment
> - **0 → STUDENT:** exam-form status · fee receipt
> - **PAYMENT GATEWAY (eSewa/Khalti) → 0:** online payment confirmation
> - **0 → EXAM SECTION:** approved exam-form list
> - **0 → GUARDIAN:** dues reminder SMS
>
> Caption: "7 flows cross the boundary: 3 in from Student/Gateway, 4 out. Every level-0 diagram of this subsystem must show exactly these 7." This subsystem context is the **parent** of the level-0 DFD in the next solved problem.

#### ✏️ SOLVED PROBLEM 2 — Draw the level-0 DFD for the SIS fee & exam-form subsystem `[EXAMPLE]` `[~7 min]`

[SLIDE] **Four processes, three stores, four entities — and the same 7 boundary flows**

**Problem.** Decompose process 0 (fee & exam-form subsystem) into its major processes. Facts: invoices
are generated each semester from student programme & scholarship; payments come by cash or gateway and
get receipts; overdue students' guardians get SMS; exam forms are accepted only if dues are zero and
approved lists go to the exam section.

**Steps.**
1. Find the major processes (verb + object): **1.0 Generate Fee Invoices, 2.0 Record Payment, 3.0 Send Dues Reminders, 4.0 Process Exam Form.**
2. Find the data stores (plural nouns): **D1 Students, D2 Invoices & Payments, D3 Exam Forms.**
3. Copy the external entities and the **7 boundary flows** from the parent context diagram.
4. Attach each boundary flow to the process that uses it (cash payment → 2.0; exam form application → 4.0; dues reminder SMS ← 3.0 …).
5. Connect processes to stores: **1.0 reads D1, writes D2; 2.0 reads/writes D2; 3.0 reads D1 & D2; 4.0 reads D2, writes D3.**
6. Check rules: every process has input AND output; every store has in & out; no entity→entity or store→store flow.

**Worked answer.** **4 processes, 3 stores, 4 entities.** Check against the parent: **exam form
application, cash payment, online payment confirmation IN; exam-form status, fee receipt, approved
list, dues reminder SMS OUT — all 7 present, nothing extra → balanced.**

> 🖼️ Worked diagram: `s20_level0.png` — **Level-0 DFD, SIS fee & exam-form subsystem (Gane & Sarson), described in words.** Layout: STUDENT and PAYMENT GATEWAY on the left; EXAM SECTION top-right and GUARDIAN bottom-right; process 4.0 top-left, 2.0 bottom-left, 1.0 top-right, 3.0 bottom-right; D3 Exam Forms top-centre, D2 Invoices & Payments in the centre, D1 Students centre-right. Every flow on the diagram:
>
> | # | From | To | Data flow | Boundary or internal? |
> |---|---|---|---|---|
> | 1 | STUDENT | 4.0 Process Exam Form | exam form application | boundary (in) |
> | 2 | 4.0 Process Exam Form | STUDENT | exam-form status | boundary (out) |
> | 3 | STUDENT | 2.0 Record Payment | cash payment | boundary (in) |
> | 4 | 2.0 Record Payment | STUDENT | fee receipt | boundary (out) |
> | 5 | PAYMENT GATEWAY | 2.0 Record Payment | online payment confirmation | boundary (in) |
> | 6 | 4.0 Process Exam Form | EXAM SECTION | approved exam-form list | boundary (out) |
> | 7 | 3.0 Send Dues Reminders | GUARDIAN | dues reminder SMS | boundary (out) |
> | 8 | D2 Invoices & Payments | 2.0 Record Payment | invoice details | internal |
> | 9 | 2.0 Record Payment | D2 Invoices & Payments | payment record | internal |
> | 10 | D2 Invoices & Payments | 4.0 Process Exam Form | dues balance | internal |
> | 11 | 4.0 Process Exam Form | D3 Exam Forms | accepted exam form | internal |
> | 12 | D1 Students | 1.0 Generate Fee Invoices | programme & scholarship | internal |
> | 13 | 1.0 Generate Fee Invoices | D2 Invoices & Payments | new invoices | internal |
> | 14 | D1 Students | 3.0 Send Dues Reminders | guardian phone | internal |
> | 15 | D2 Invoices & Payments | 3.0 Send Dues Reminders | outstanding dues | internal |
>
> Rows 1–7 are exactly the 7 flows of the parent context diagram. Scholarship reduces the invoice in 1.0; the dues balance read by 4.0 comes from D2. Notice that 1.0 has no external entity at all — it works entirely from stores, which is allowed because it still has an input (row 12) and an output (row 13).

> 🎙️ Speaker note: ~7 min. The flow list above is a drawing aid that lists what the image shows, not a deck table. Ask students to tick rows 1–7 against the parent before you say "balanced".

**📊 Depth table — Level-0 processes — what each one does with data**

| Process | Inputs | Outputs | Rule it carries |
|---|---|---|---|
| 1.0 Generate Fee Invoices | programme & scholarship (D1) | new invoices (D2) | Scholarships reduce invoice amounts |
| 2.0 Record Payment | cash payment, gateway confirmation, invoice details | payment record (D2), fee receipt | Receipt shows BS date |
| 3.0 Send Dues Reminders | outstanding dues (D2), guardian phone (D1) | dues reminder SMS | Late fee NPR 50/day, max 1,000 |
| 4.0 Process Exam Form | exam form application, dues balance (D2) | status, approved list, accepted form (D3) | Accept only if dues are zero |

*ℹ️ The last column shows where the CASE_BIBLE rules live in the model: each rule belongs to exactly one process. That is how a requirement becomes traceable to the code that implements it.*

#### ✏️ SOLVED PROBLEM 3 — Decompose 4.0 Process Exam Form into a level-1 DFD `[EXAMPLE]` `[~6 min]`

[SLIDE] **Four sub-processes — new flows only inside the box**

**Problem.** Process 4.0 on the level-0 DFD has inputs **"exam form application"** (Student) and **"dues
balance"** (D2), and outputs **"exam-form status"** (Student), **"approved exam-form list"** (Exam
Section) and **"accepted exam form"** (D3). Decompose it into sub-processes using the CASE_BIBLE rules.

**Steps.**
1. List the steps inside 4.0: check dues → if zero, compute exam fee (late fee, back-paper fee) → record form → tell student & exam section.
2. Name and number them: **4.1 Check Dues, 4.2 Compute Exam Fee, 4.3 Record Exam Form, 4.4 Notify Outcome.**
3. Bring in the parent's inputs: application from Student → 4.1; dues balance from D2 → 4.1.
4. Connect sub-processes with internal flows: **cleared application (4.1→4.2), form + exam fee (4.2→4.3), rejection (4.1→4.4), acceptance (4.3→4.4).**
5. Send out the parent's outputs: **accepted exam form (4.3→D3); exam-form status and approved list (4.4→Student, Exam Section).**
6. Check: same 2 inputs and 3 outputs as 4.0 — internal flows are new, boundary flows are not.

**Worked answer.** **Four sub-processes 4.1–4.4.** Internal flows (cleared application, rejection,
form + exam fee, acceptance) are allowed to be new; **every flow crossing the edge matches 4.0 on
level-0 exactly, so the level-1 diagram is balanced.**

> 🖼️ Worked diagram: `s20_level1_exam.png` — **Level-1 DFD for 4.0 Process Exam Form, described in words.** Entities: STUDENT (left) and EXAM SECTION (bottom-right). Processes: 4.1 Check Dues, 4.2 Compute Exam Fee and 4.3 Record Exam Form in a row across the top; 4.4 Notify Outcome below 4.2. Stores: D2 Invoices & Payments (below 4.1) and D3 Exam Forms (above 4.3). The flows:
> - **STUDENT → 4.1:** exam form application *(boundary)*
> - **D2 → 4.1:** dues balance *(boundary)*
> - **4.1 → 4.2:** cleared application *(internal)*
> - **4.1 → 4.4:** rejection (dues not zero) *(internal)*
> - **4.2 → 4.3:** form + exam fee *(internal)*
> - **4.3 → D3:** accepted exam form *(boundary)*
> - **4.3 → 4.4:** acceptance *(internal)*
> - **4.4 → STUDENT:** exam-form status *(boundary)*
> - **4.4 → EXAM SECTION:** approved exam-form list *(boundary)*
>
> Caption: "Same inputs (application, dues balance) and outputs (status, approved list, accepted form) as 4.0 on the level-0 diagram → BALANCED." **4.2 applies the late-fee and back-paper rules — its exact logic is modelled by a decision table in S21.**

> 🎙️ Speaker note: ~6 min. Point out that 4.4 has two inputs (rejection, acceptance) — it reports either outcome, which is why it needs no decision logic of its own.

#### Concept 2 — Balancing DFDs `[THEORY]` `[~6 min]`

[SLIDE] **Zooming in must not add or lose data at the edges.**

> **Deliver:** Define it. **Balancing means the data flows entering and leaving a process on a parent diagram are exactly the same as the flows entering and leaving its child diagram. Decomposing adds detail INSIDE a process; it must never add or lose data at the edge.** Then the four checks:
> - **Context ↔ level-0:** the same external flows must appear on both.
> - **Level-0 process ↔ its level-1 diagram:** same inputs, same outputs.
> - **New flows may appear only BETWEEN sub-processes** (internal flows).
> - **A composite flow may split** into parts on the child, if the parts together make up the parent flow.
>
> Teach the **tick-list method:** write the parent's boundary flows down the board, then tick each one you find on the child's edge. Anything un-ticked is missing; anything on the child's edge that is not on the list is extra.

- 🇳🇵 **Local example (walk through it):** During review, Fewa Tech's developer spots that the level-1 diagram for **2.0 Record Payment** shows a **"bank deposit slip"** flow from the accountant's bank that appears nowhere on level-0 or the context. **Either the bank is a missing external entity (so all levels must be updated), or the flow is wrong.** Balancing catches it before coding.

> ❌ **Common misconception:** *"A child diagram may show extra inputs because it has more detail."*
> ✅ **Correction:** "More detail means more **INTERNAL** processes and flows — **not new data from outside.** A new boundary flow on a child means the parent (and context) diagram is wrong or incomplete."

> 🎯 **Exam-ready answer:** "Balancing is the conservation of inputs and outputs when a process is decomposed: the data flows into and out of a process on a parent DFD must be the same as the flows into and out of its child diagram. New flows may appear only between sub-processes. A composite flow on the parent may be split into component flows on the child, provided together they equal the parent flow."

> 🎙️ Speaker note: ~6 min. Tick-list method: list parent flows, tick each one found on the child. Key terms: balancing · parent / child diagram · boundary flow · internal flow · composite flow.

**📊 Depth table — Balancing check — 4.0 on level-0 vs its level-1 child**

| Boundary flow | Direction | On parent (4.0)? | On child (4.1–4.4)? | Balanced? |
|---|---|---|---|---|
| exam form application | in, from Student | ✅ | ✅ into 4.1 | ✅ |
| dues balance | in, from D2 | ✅ | ✅ into 4.1 | ✅ |
| exam-form status | out, to Student | ✅ | ✅ from 4.4 | ✅ |
| approved exam-form list | out, to Exam Section | ✅ | ✅ from 4.4 | ✅ |
| accepted exam form | out, to D3 | ✅ | ✅ from 4.3 | ✅ |
| cleared application, rejection, acceptance | internal | — | ✅ between 4.1–4.4 | OK (internal) |

*ℹ️ This IS the tick-list method on paper: five boundary flows, all ticked on both diagrams, and the internal flows marked separately so nobody counts them as errors.*

#### ✏️ SOLVED PROBLEM 4 — Balancing check: find the unbalanced flows `[EXAMPLE]` `[~5 min]`

[SLIDE] **A draft level-1 — what is missing, what is extra?**

**Problem.** A student submitted the DRAFT level-1 for 4.0 shown in `s20_unbalanced.png`. Check it
against 4.0 on the level-0 DFD (inputs: exam form application, dues balance; outputs: exam-form status,
approved exam-form list, accepted exam form). Find every unbalanced flow and fix it.

> 🖼️ The draft: `s20_unbalanced.png` — **described in words.** It is the same layout and the same flows as the correct level-1 above (`s20_level1_exam.png`), with **two differences:** (1) there is **no arrow from 4.4 to EXAM SECTION** — the image shows the note "(no flow to Exam Section)"; and (2) there is an **extra arrow "college ID-card copy" from STUDENT into 4.2 Compute Exam Fee.** Caption: "Compare every flow crossing this diagram's edge with the flows of 4.0 on the level-0 diagram."

**Steps.**
1. Write the parent's boundary flows as a tick-list (2 in, 3 out).
2. Scan the child's edges: application → 4.1 ✅; dues balance → 4.1 ✅; status → Student ✅; accepted form → D3 ✅.
3. Approved exam-form list → Exam Section: **NOT on the child ✗ (output lost).**
4. Child has an extra input **"college ID-card copy"** from Student into 4.2 that the parent doesn't have **✗ (input added).**
5. Ignore internal flows (cleared application, rejection, acceptance) — they may be new.

**Worked answer.** **Two errors. (1) Missing output:** "approved exam-form list" must leave 4.4 to the
Exam Section. **(2) Extra input:** "college ID-card copy" appears only on the child — remove it, or, if
it really is needed, **add it to 4.0 on level-0 AND to the context diagram so all levels agree.**

> 🎙️ Speaker note: ~5 min. Show the draft image before revealing steps. Stress the second fix: an extra flow is sometimes a REAL requirement that was missed — then the parents change, not the child.

#### Concept 3 — Guidelines for Drawing DFDs `[THEORY]` `[~6 min]`

[SLIDE] **Complete · Consistent · Timeless · Redrawn · Stops at primitive.**

> **Deliver:** Beyond the symbol rules, **Valacich & George give five guidelines for good DFDs:**
> - **Completeness:** every component appears and is described in the project dictionary.
> - **Consistency:** each level matches the one above (balancing); names are used the same way.
> - **Timing:** a DFD shows a system that runs forever — **no start/stop, no "first, then".**
> - **Iterative development:** redraw several times; the first draft is never right.
> - **Primitive DFDs:** stop decomposing when each process is one simple job.
>
> Give the "when to stop" test in one breath: **stop when each process is a single decision, calculation or operation; each store holds one kind of thing; users don't want more detail; and no flow can be split further.**

- 🇳🇵 **Local example (walk through it):** The **first** SIS level-0 drew arrows **"start → invoices → payments → exam form"** as if steps happened in order — a **timing** error. The **second** draft fixed timing but forgot to define **"dues balance"** — a **completeness** gap. The **third** draft, checked in JAD, was balanced and complete. **Three drafts is normal: that's iterative development.**

> ❌ **Common misconception:** *"A DFD should show the order in which things happen."*
> ✅ **Correction:** "DFDs are **timeless** — processes can run at any time, even in parallel. **Order, conditions and loops belong in other models** (decision tables, flowcharts, sequence diagrams), not in a DFD."

> 🎯 **Exam-ready answer:** "Guidelines for drawing DFDs: completeness — include all necessary components and describe each in the project dictionary; consistency — keep each level consistent with others (balancing); timing — DFDs do not represent time or sequence; iterative development — expect to redraw diagrams many times; primitive DFDs — decompose until each process is a simple, single job, then stop."

> 🎙️ Speaker note: ~6 min. The examples table carries the "when to stop" test. Key terms: completeness · consistency · timing · iterative development · primitive DFD · project dictionary.

**📊 Depth table — The five guidelines — meaning and SIS example**

| Guideline | Meaning | SIS example |
|---|---|---|
| Completeness | All needed components & flows shown and described | Every flow (e.g. 'dues balance') has a definition of its data |
| Consistency | Each level balances with the one above | Level-1 of 4.0 has 4.0's exact inputs/outputs |
| Timing | No start/stop or sequence; system runs continuously | No 'first invoices, then payments' arrows |
| Iterative development | Expect many drafts before it's right | Level-0 redrawn 3 times after JAD feedback |
| Primitive DFDs | Stop when a process is one simple, clear job | 4.1 Check Dues is primitive — stop there |

*ℹ️ The five guidelines map onto the three drafts in the local example: draft 1 broke timing, draft 2 broke completeness, draft 3 passed — and the fact that there were three drafts is the iterative-development guideline itself.*

**📊 Depth table — When to STOP decomposing — primitive or not?**

| Process | Primitive? | Reason |
|---|---|---|
| 4.1 Check Dues | ✅ Yes | One input, one test, one result |
| 4.2 Compute Exam Fee | ✅ Yes (logic in a decision table) | Logic is shown by a decision table, not more DFDs |
| 2.0 Record Payment | ✗ Maybe not | Cash, eSewa and Khalti handled differently |
| 1.0 Generate Fee Invoices | ✅ Yes | One clear calculation per student |
| A process with one input & one output that just renames data | ✅ Stop | Further splitting adds nothing |
| A process with 6 inputs and 5 outputs | ✗ No | Too much hidden inside — decompose |

*ℹ️ Stop when: each process is a single decision/calculation/operation; each store is one entity; users don't want more detail; every flow can't be split further.*

#### Concept 4 — Common DFD Errors: Black Holes, Miracles, Gray Holes `[THEORY]` `[~6 min]`

[SLIDE] **Black hole eats, miracle creates, gray hole can't make enough.**

> **Deliver:** Define the three. **Three classic process errors break the rule that every process transforms inputs into outputs. A black hole has inputs but no outputs; a miracle has outputs but no inputs; a gray hole has inputs that are not enough to produce its outputs.** Then:
> - **Black hole:** data goes in and disappears — nothing is stored or sent.
> - **Miracle:** output appears from nowhere — e.g. a receipt with no payment data in.
> - **Gray hole:** the inputs exist but can't possibly create the output.
> - **Also check:** entity↔entity, entity↔store and store↔store flows, and unlabelled flows (the S19 rules).

> 🖼️ Visual: `s20_dfd_errors.png` — three panels. **BLACK HOLE** ("inputs but NO output"): 4.3 Record Exam Form receives "exam form application" and "dues balance", and a large "?" stands where its output should be — "data goes in and vanishes — nothing is stored or sent". **MIRACLE** ("outputs but NO input"): 2.2 Print Receipt sends out a "fee receipt" with a "?" where its input should be — "a receipt appears from nowhere — no payment data comes in". **GRAY HOLE** ("inputs too weak to produce the output"): 3.0 Send Dues Reminders receives only "student name" yet sends "SMS: 'Pay NPR 7,450' to 98…" — "a name alone can't give the dues amount or the guardian's phone".

- 🇳🇵 **Local example (walk through it):** In a review of the SIS level-0, the developer asks: **"How does 3.0 Send Dues Reminders know the amount and the guardian's phone?"** The draft only fed it the student's name — **a gray hole.** The analyst adds **"outstanding dues" from D2** and **"guardian phone" from D1.** The SMS can now actually be produced.

> ❌ **Common misconception:** *"If a process has at least one input and one output, it's correct."*
> ✅ **Correction:** "That still allows **gray holes:** the inputs must contain **ENOUGH** data to produce the outputs. Ask of every output: **which input field does each piece of this come from?**"

> 🎯 **Exam-ready answer:** "Common DFD process errors: a black hole is a process with inputs but no outputs; a miracle is a process with outputs but no inputs; a gray hole is a process whose inputs are insufficient to produce its outputs. Other common errors are flows directly between external entities, between data stores, or between an entity and a store, and unlabelled flows. Each is fixed by adding the missing flow or inserting a process."

> 🎙️ Speaker note: ~6 min. Then the spot-the-errors solved problem. Key terms: black hole · miracle · gray hole · unlabelled flow · insufficient input.

**📊 Depth table — Black hole vs miracle vs gray hole**

| Error | What you see | Why it's wrong | SIS example | Fix |
|---|---|---|---|---|
| Black hole | Inputs, NO output | Data vanishes; process does nothing visible | 4.3 Record Exam Form with no flow to D3 | Add the output (accepted form → D3) |
| Miracle | Outputs, NO input | Creates data from nothing | 2.2 Print Receipt with no payment in | Add the input (payment record) |
| Gray hole | Inputs too weak for outputs | Can't compute output from input | Send reminder from 'student name' only | Add dues amount & guardian phone |

*ℹ️ The fix column always ADDS a flow: errors of this kind are never fixed by deleting the process, because the process represents work the system really has to do.*

#### ✏️ SOLVED PROBLEM 5 — Spot the DFD errors `[EXAMPLE]` `[~6 min]`

[SLIDE] **Five errors in one diagram — check every arrow, then every process**

**Problem.** A junior analyst drew the SIS DFD in `s20_spot_errors.png`. It contains **5 errors.** Find
each, name the rule it breaks, and give a fix. *(Hint: check every arrow's two ends, then every
process's inputs and outputs.)*

> 🖼️ The flawed diagram: `s20_spot_errors.png` — **described in words.** Entities: STUDENT (left), EXAM SECTION (top-right). Processes: 2.0 Record Payment, 5.0 Archive Old Forms, 6.0 Generate Admit Card. Stores: D2 Fee Invoices, D3 Exam Forms. Its seven flows:
>
> | Flow | From | To |
> |---|---|---|
> | cash payment | STUDENT | 2.0 Record Payment |
> | payment record | 2.0 Record Payment | D2 Fee Invoices |
> | online payment | STUDENT | D2 Fee Invoices |
> | dues data | D2 Fee Invoices | D3 Exam Forms |
> | old forms | D3 Exam Forms | 5.0 Archive Old Forms |
> | admit card | 6.0 Generate Admit Card | STUDENT |
> | exam form | STUDENT | EXAM SECTION |
>
> 5.0 has no flow leaving it; 6.0 has no flow entering it.

**Steps.**
1. Check every arrow: does it touch a process at one end? Flag any that don't.
2. **Student → Exam Section "exam form":** entity → entity ✗ (error 1).
3. **Student → D2 "online payment":** entity → store ✗ (error 2). **D2 → D3 "dues data":** store → store ✗ (error 3).
4. Check every process: **5.0 Archive Old Forms** has input "old forms" but no output → **black hole** ✗ (error 4).
5. **6.0 Generate Admit Card** outputs "admit card" but has no input → **miracle** ✗ (error 5). 2.0 has input and output ✅.

**Worked answer.**
1. **Entity→entity:** route the form through **4.0 Process Exam Form**, which sends the approved list to the Exam Section.
2. **Entity→store:** the gateway confirmation goes to **2.0 Record Payment**, which writes D2.
3. **Store→store:** insert **4.1 Check Dues** (reads D2, writes D3).
4. **Black hole:** give 5.0 an output (**archived forms → D5 Archive**).
5. **Miracle:** give 6.0 an input (**accepted exam form from D3**).

> 🖼️ Answer image: `s20_spot_errors_marked.png` — the same diagram with red numbered tags on each error: **1** on the Student→Exam Section "exam form" arrow, **2** on the Student→D2 "online payment" arrow, **3** on the D2→D3 "dues data" arrow, **4** beside 5.0 (black hole), **5** beside 6.0 (miracle). Caption: "1 entity→entity · 2 entity→store · 3 store→store · 4 black hole (5.0) · 5 miracle (6.0)".

> 🎙️ Speaker note: ~6 min. Show the flawed diagram first; give pairs 3 minutes. The flow list above is a drawing aid, not a deck table.

**📊 Depth table — Error or not? — more SIS cases**

| Diagram fragment | Verdict | Fix / reason |
|---|---|---|
| 3.0 Send Reminders: in = student name; out = SMS with amount | Gray hole | Add 'outstanding dues' (D2) and 'guardian phone' (D1) |
| 1.0: in = programme & scholarship; out = new invoices | ✅ OK | Input is enough to produce output |
| 4.3 Record Exam Form: in = form + fee; no output | Black hole | Add 'accepted exam form' → D3 |
| Report 'dues list' to Principal with no input | Miracle | Add 'outstanding dues' from D2 |
| Flow with no label between 2.0 and D2 | Error | Every flow needs a noun label |
| 2.0 → D2 and D2 → 2.0 as two arrows | ✅ OK | Two directions = two flows |

*ℹ️ Two rows are deliberately "✅ OK": a correct diagram is not one with as few arrows as possible — two arrows between 2.0 and D2 are fine because data moves both ways.*

#### 🛠 ACTIVITY — "Decompose and balance" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Level-1 for 2.0 Record Payment — then swap and check**

> **Run it:** In pairs (3 min), students decompose **2.0 Record Payment** into a level-1 diagram (2–4 sub-processes). Hint: cash and gateway payments are received differently; a late fee may be added; a receipt is printed. They tick off 2.0's level-0 flows: **cash payment, online payment confirmation, invoice details IN; payment record, fee receipt OUT.** Then they swap with another pair: is their diagram balanced? Any black holes or miracles?

> 🎙️ Speaker note — model answer: e.g. **2.1 Receive Cash Payment, 2.2 Receive Online Confirmation, 2.3 Apply Late Fee & Post Payment** (reads invoice details, writes payment record), **2.4 Issue Receipt (BS date).** Balanced if exactly those **3 inputs and 2 outputs** cross the edge.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** A process with inputs but no outputs is a:
a) miracle  b) ✅ **black hole**  c) gray hole  d) primitive
*(Why: data goes in and vanishes; a miracle is the opposite.)*

**MCQ 2.** The child diagram of 4.0 shows a new input from Student. The DFD set is:
a) more detailed — fine  b) ✅ **unbalanced**  c) primitive  d) a context diagram
*(Why: new BOUNDARY flows break balancing; only internal flows may be new.)*

**MCQ 3.** The sub-processes of 4.2 would be numbered:
a) 4.3, 4.4  b) 5.1, 5.2  c) ✅ **4.2.1, 4.2.2**  d) 42.1
*(Why: the child's number starts with the parent's number.)*

**MCQ 4.** "DFDs do not show sequence or start/stop" is the guideline of:
a) completeness  b) consistency  c) ✅ **timing**  d) iterative development
*(Why: DFDs are timeless; sequence belongs to other models.)*

**Discussion prompt:** *How would you convince a classmate their "start → step 1 → step 2" DFD is wrong?*

> 🎙️ Speaker note: Good answers: "start" is not a process, entity, store or flow, so it has no symbol; and arrows carry data, not control — ask them what DATA flows from step 1 to step 2.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** in a lab report or a client review, **a balanced, error-free DFD is what
convinces examiners and clients you actually understood the system.** A black hole in your DFD is a
feature nobody will receive; a miracle is a report nobody can produce; an unbalanced child is a data
source nobody budgeted for. Every one of those becomes a bug or a change request later.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Decompose one process at a time:** context (0) → level-0 (1.0–4.0) → level-1 (4.1–4.4); **stop at primitives.**
2. **Balancing:** a child has exactly the parent's boundary flows; only internal flows are new.
3. **Guidelines:** complete, consistent, timeless, iterative, primitive. **Errors:** black hole, miracle, gray hole, illegal flows.

**Next session (S21):** the logic INSIDE a primitive process — decision tables (late fee, dues, back-paper fee).

---
---

# S21 — Modelling Logic with Decision Tables
**Lecture hour 6 of 12 (Unit 5) · Session 6 of 6 in Part A · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Four questions, sixteen cases — miss one and a student is blocked"**

> **Deliver (≈2 min):** "Process **4.2 Compute Exam Fee** looks simple on the DFD. But inside: **Are dues zero? Is the form late? Is the student a back-paper student? Does a scholarship matter?** Four yes/no questions make **16 combinations** — miss one and some student is wrongly blocked from the exam."
>
> **Run a quick reaction (≈3 min):** Ask the class to list, from memory, every combination of the four answers. Most will stop at 6–8 and many will repeat one. Then ask the session's question: **"How can you be SURE every case is covered?"** Land the agenda: **why model logic → parts of a decision table → counting rules → building → reducing → solved problems.**

> 🎙️ Speaker note: Keep the students' incomplete list on the board; at the end of solved problem 6 you will show the full 16 and let them find which ones they missed.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Why Model Process Logic? `[THEORY]` `[~6 min]`

[SLIDE] **Many conditions combining? Put them in a table so no case escapes.**

> **Deliver:** Start from the DFD's limit. **A DFD shows that a process exists, not the decisions inside it. Logic modelling describes exactly how a primitive process turns inputs into outputs. When the logic has several conditions that combine, a decision table is the clearest tool because it lists every combination systematically.** Then the four ways to write logic:
> - **Narrative English** is ambiguous: "late students with dues pay extra unless…"
> - **Structured English** writes logic as IF/THEN/ELSE in plain words — good for sequences.
> - **Decision tables** show every combination of conditions — nothing can be missed.
> - **Decision trees** draw the same logic as branches — easy to read, harder to check for completeness.

- 🇳🇵 **Local example (walk through it):** The fee notice says: **"Students who submit late pay a late fee and back-paper students pay extra, but students with dues cannot submit."** Does a late back-paper student with dues pay both fees? Is a scholarship holder exempt? **The sentence doesn't say.** Writing it as a decision table forces the accountant to answer every combination.

> ❌ **Common misconception:** *"The DFD already shows the process, so logic modelling is extra work."*
> ✅ **Correction:** "A DFD shows **WHAT goes in and out of 4.2, not HOW the fee is decided.** Developers code the logic; if it isn't modelled, they guess — and **different guesses become different bugs.**"

> 🎯 **Exam-ready answer:** "Process logic modelling describes the internal decision rules of primitive DFD processes. Narrative English is ambiguous; structured English expresses logic with IF/THEN/ELSE; decision tables list all combinations of conditions with the resulting actions and are best when several conditions combine; decision trees show the same logic as branches."

> 🎙️ Speaker note: ~6 min. Read one messy narrative rule aloud; ask students to spot the ambiguity. Key terms: logic modelling · structured English · decision table · decision tree · primitive process.

**📊 Depth table — Ways to describe process logic**

| Technique | Form | Strength | Weakness | Best for |
|---|---|---|---|---|
| Narrative English | Free sentences | Anyone can write it | Ambiguous; cases missed | Rough first notes |
| Structured English | IF/THEN/ELSE, verbs | Precise, shows sequence | Hard with many combined conditions | Step-by-step procedures |
| Decision table | Grid of conditions, actions, rules | Complete; easy to check | Shows no sequence | Many combined conditions |
| Decision tree | Branching diagram | Visual, easy to follow | Grows large; gaps hard to spot | Explaining to users |

*ℹ️ The "Best for" column is the choice rule: the exam-form logic has four combining conditions and no important sequence, so it goes in a decision table.*

#### Concept 2 — Parts of a Decision Table & Counting Rules `[THEORY]` `[~7 min]`

[SLIDE] **Rules = multiply the choices: 2ⁿ for n yes/no questions.**

> **Deliver:** Define it. **A decision table is a matrix with condition stubs (the questions), action stubs (the possible actions), and rules — columns that each combine one value per condition with the actions to take. With n yes/no conditions there are 2ⁿ rules; with multi-valued conditions, multiply the number of values.** Then name the four regions:
> - **Condition stubs** (top-left) and **condition entries** (Y/N or values) in each rule column.
> - **Action stubs** (bottom-left) and **action entries** (X = do this) in each rule column.
> - **Limited entry:** only Y/N. **Extended entry:** values like "0 / 1–19 / ≥20 days".
> - **Rules = product of values per condition:** 2×2×2×2 = 16; 3×2 = 6.

> 🖼️ Visual: `s21_dt_anatomy.png` — "Anatomy of a decision table — 2 conditions → 2 × 2 = 4 rules", with labels pointing at the **condition stubs** (the questions), **action stubs** (what to do), a **rule** (one column: a combination of condition values), **condition entries** (Y / N) and **action entries** (X = do it). The table it draws, rendered here:

**🧮 Anatomy example (from `s21_dt_anatomy.png`) — 2 conditions → 4 rules**

| Conditions / Actions | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **Dues zero?** | Y | Y | N | N |
| **Back-paper student?** | Y | N | Y | N |
| *Accept exam form* | X | X |   |   |
| *Reject + send dues SMS* |   |   | X | X |
| *Add back-paper fee* | X |   |   |   |

*Read rule 1 down its column: IF dues are zero AND the student has a back paper THEN accept the form AND add the back-paper fee.*

- 🇳🇵 **Local example (walk through it):** For 4.2 the analyst lists **4 condition stubs** (dues zero? late? back-paper? scholarship?) and **4 action stubs** (accept form; reject + send dues SMS; add late fee; add back-paper fee). **Four yes/no conditions → 2⁴ = 16 rule columns.** Each column, read top to bottom, is one complete IF…THEN rule.

> ❌ **Common misconception:** *"Four conditions means 4 × 2 = 8 rules."*
> ✅ **Correction:** "Rules are **COMBINATIONS**, so you **multiply the number of values:** 2 × 2 × 2 × 2 = 16. Undercounting is how cases — and students — get missed."

> 🎯 **Exam-ready answer:** "A decision table is a matrix representation of the logic of a decision, specifying the possible conditions and the resulting actions. It has condition stubs, action stubs and rules; each rule is a column combining one value of every condition with the actions to take. For n limited-entry (yes/no) conditions there are 2ⁿ rules; in general the number of rules is the product of the number of values of each condition."

> 🎙️ Speaker note: ~7 min. Do the rule-count table as rapid-fire. Key terms: condition stub · action stub · rule · condition entry · action entry · limited / extended entry · 2ⁿ.

**📊 Depth table — How many rules? — always multiply the number of values**

| Conditions | Values each | Calculation | Rules | SIS example |
|---|---|---|---|---|
| 1 yes/no | 2 | 2¹ | 2 | Dues zero? |
| 2 yes/no | 2, 2 | 2² | 4 | Dues zero? Back-paper? |
| 3 yes/no | 2, 2, 2 | 2³ | 8 | + Late? |
| 4 yes/no | 2, 2, 2, 2 | 2⁴ | 16 | + Scholarship holder? |
| 5 yes/no | 2 × 5 | 2⁵ | 32 | + Guardian SMS opted in? |
| 1 three-valued + 1 yes/no | 3, 2 | 3 × 2 | 6 | Days late (0 / 1–19 / ≥20) × back-paper |

*ℹ️ Common exam mistake: adding (2+2+2+2 = 8) instead of multiplying (2×2×2×2 = 16).*

#### Concept 3 — Building a Decision Table `[THEORY]` `[~6 min]`

[SLIDE] **Conditions → actions → all rules → fill actions → simplify.**

> **Deliver:** Give **Valacich & George's five-step procedure:** **(1)** name the conditions and the values each can take; **(2)** name all possible actions; **(3)** list all possible rules; **(4)** define the actions for each rule; **(5)** simplify the table. Steps 3 and 4 are mechanical once 1 and 2 are right. Then the practical tips:
> - **Steps 1–2:** take conditions and actions from interviews and documents (S17) — the fee notice, the accountant's answers.
> - **Step 3 — the fill pattern:** the first row halves (8 Y, 8 N), the next row quarters (4 Y, 4 N, 4 Y, 4 N), … and the last row alternates (Y, N, Y, N …). This guarantees every combination appears exactly once.
> - **Step 4:** for each column, ask the user **"what do we do in THIS case?"**
> - **Step 5:** reduce — merge rules whose actions are the same (next concept).

- 🇳🇵 **Local example (walk through it):** For 4.2, steps 1 and 2 come straight from S17's deliverables: the four conditions from the fee notice and the accountant's closed answers, the four actions from the exam chief's interview. Step 4 is done with the accountant sitting next to the analyst, column by column: "Dues zero, late, back-paper, scholarship — what do you do?" Sixteen short questions, and no case is left to the developer's guess.

> ❌ **Common misconception:** *"You can write the rule columns in any order, as they come to mind."*
> ✅ **Correction:** "Then you will repeat some combinations and miss others — exactly what happened in the hook. The **halving fill pattern** is what guarantees each of the 2ⁿ combinations appears **once and only once.**"

> 🎯 **Exam-ready answer:** "To build a decision table: (1) identify the conditions and the values each can take; (2) identify all possible actions; (3) list all possible rules — the product of the numbers of condition values, 2ⁿ for n yes/no conditions — using a systematic fill pattern; (4) define the actions for each rule; (5) simplify the table by merging rules with identical actions."

> 🎙️ Speaker note: ~6 min. Then the 16-rule solved problem. Key terms: condition · action · rule · fill pattern · simplify.

#### ✏️ SOLVED PROBLEM 6 — Build the decision table for 4.2 (exam-form rules) `[EXAMPLE]` `[~6 min]`

[SLIDE] **Four yes/no conditions → 2⁴ = 16 rules**

**Problem.** Model College rules (CASE_BIBLE): an exam form is accepted only if dues are zero; if
submitted after the due date, add a late fee (NPR 50/day, max NPR 1,000); back-paper students pay a
separate back-paper fee; scholarships reduce invoice amounts. Build the complete decision table.

**Steps.**
1. **Step 1 — conditions:** C1 Dues zero? C2 Submitted late? C3 Back-paper student? C4 Scholarship holder? (all Y/N).
2. **Step 2 — actions:** A1 Accept form; A2 Reject + send dues SMS; A3 Add late fee (NPR 50/day, max 1,000); A4 Add back-paper fee.
3. **Step 3 — rules:** 4 yes/no conditions → 2⁴ = 16 columns. Fill C1: 8Y 8N; C2: 4Y 4N 4Y 4N; C3: 2Y 2N …; C4: Y N Y N …
4. **Step 4 — rules 1–8 (dues zero):** A1 always; A3 if C2 = Y; A4 if C3 = Y.
5. **Step 4 — rules 9–16 (dues not zero):** A2 only — the form is rejected, so no fees are added.
6. **Check:** scholarship already reduced the invoice (it is inside "dues"), so C4 never changes an action.

**Worked answer.** A 16-rule table (below): **rules 1–8 accept the form**, adding the late fee and/or
back-paper fee as C2/C3 say; **rules 9–16 reject and send a dues SMS.** Notice **C4 has no effect
anywhere** and **C2/C3 have no effect when dues are not zero** — both are signs the table can be
reduced.

**🧮 Worked decision table — the complete 16-rule table for 4.2 Compute Exam Fee** (rendered from `s21_dt_full.png`; X = do this action)

| Conditions / Actions | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **C1  Dues zero (balance = 0)?** | Y | Y | Y | Y | Y | Y | Y | Y | N | N | N | N | N | N | N | N |
| **C2  Submitted late (after due date)?** | Y | Y | Y | Y | N | N | N | N | Y | Y | Y | Y | N | N | N | N |
| **C3  Back-paper student?** | Y | Y | N | N | Y | Y | N | N | Y | Y | N | N | Y | Y | N | N |
| **C4  Scholarship holder?** | Y | N | Y | N | Y | N | Y | N | Y | N | Y | N | Y | N | Y | N |
| *A1  Accept exam form* | X | X | X | X | X | X | X | X |   |   |   |   |   |   |   |   |
| *A2  Reject + send dues SMS* |   |   |   |   |   |   |   |   | X | X | X | X | X | X | X | X |
| *A3  Add late fee (NPR 50/day, max 1,000)* | X | X | X | X |   |   |   |   |   |   |   |   |   |   |   |   |
| *A4  Add back-paper fee* | X | X |   |   | X | X |   |   |   |   |   |   |   |   |   |   |

*Rules 1–8: dues ARE zero. Rules 9–16: dues NOT zero → always reject. Fill pattern: C1 = 8 Y then 8 N · C2 = 4 Y, 4 N … · C3 = 2 Y, 2 N … · C4 alternates Y, N — this guarantees every combination appears exactly once. Read any column top to bottom as one rule, e.g. rule 3: dues zero, late, not back-paper → accept + late fee.*

> 🖼️ Worked answer image: `s21_dt_full.png` — the same 16-column grid as above, titled "STEP 3–4: the complete table — 4 yes/no conditions → 2⁴ = 16 rules", with the labels "rules 1–8: dues ARE zero" and "rules 9–16: dues NOT zero → always reject" under the two halves.

> 🎙️ Speaker note: ~6 min. Go back to the class's incomplete list from the hook and let them find the combinations they missed. Point at pairs of columns (1 & 2, 3 & 4 …): they differ only in C4 and have identical actions — that is the bridge to Concept 4.

#### Concept 4 — Reducing a Decision Table `[THEORY]` `[~6 min]`

[SLIDE] **Same actions + one difference = merge with a dash.**

> **Deliver:** Define it. **Reducing (simplifying) a decision table merges rules that have the same actions and differ in only one condition: that condition is marked "–" (indifferent — it doesn't matter). Repeat until no more merges are possible. The reduced table has the same logic in fewer rules.** Then the four working rules:
> - Find two rules with **IDENTICAL actions** that differ in **exactly ONE condition** → merge, put "–".
> - A condition that **never changes any action** is indifferent everywhere — remove it or "–" it.
> - **Check:** count covered cases — a "–" over a Y/N condition covers 2 original rules.
> - **Never merge rules whose actions differ,** even slightly.

- 🇳🇵 **Local example (walk through it):** Reduction shows Fewa Tech's developer something useful: **the code for 4.2 needs only five branches**, and **scholarship status is irrelevant at exam-form time** because it was already applied in **1.0 Generate Fee Invoices.** The tester also gets **exactly five cases to test, plus the late-fee boundaries 19 and 20 days.**

> ❌ **Common misconception:** *"Reducing a table means deleting the rules that seem unlikely."*
> ✅ **Correction:** "**No rule is ever deleted** — merged rules still cover every case (a '–' stands for all values). If the coverage count after reducing isn't the original total, **the reduction is wrong.**"

> 🎯 **Exam-ready answer:** "Reducing a decision table means merging rules that lead to the same actions and differ in only one condition, replacing that condition's entry with an indifferent mark '–'. Conditions that never affect actions are indifferent throughout. The reduced table expresses exactly the same logic with fewer rules; every original case is still covered, which can be checked by counting."

> 🎙️ Speaker note: ~6 min. Then the reduction solved problem. Key terms: reduce / simplify · indifferent condition · '–' entry · merge rules · coverage check.

#### ✏️ SOLVED PROBLEM 7 — Reduce the 16-rule exam-form table `[EXAMPLE]` `[~6 min]`

[SLIDE] **16 rules → 5 rules, same logic, all 16 cases covered**

**Problem.** Reduce the 16-rule table from solved problem 6 by merging rules with identical actions.
Show each merge and check that the reduced table still covers all 16 cases.

**Steps.**
1. Pair rules that differ only in C4 (scholarship): **1+2, 3+4, 5+6, 7+8, 9+10, 11+12, 13+14, 15+16** — actions are identical in each pair → **C4 = "–".** Now 8 rules.
2. Among the 4 "dues not zero" rules (old 9–16): all have only A2 → **C2 and C3 don't matter either** → merge into ONE rule: **N – – –.**
3. The 4 "dues zero" rules differ in actions (late fee? back-paper fee?) → **they can't be merged further.**
4. Result: **4 + 1 = 5 rules.**
5. **Coverage check:** each of rules 1–4 covers 2 cases (C4 "–") = 8; rule 5 covers 2×2×2 = 8; **total 16 ✅.**

**Worked answer.** Reduced table: **R1 Y Y Y – → accept + late fee + back-paper fee; R2 Y Y N – →
accept + late fee; R3 Y N Y – → accept + back-paper fee; R4 Y N N – → accept; R5 N – – – → reject +
dues SMS.** 16 rules → 5, same logic, all 16 cases covered.

**🧮 Worked decision table — the reduced 5-rule table** (rendered from `s21_dt_reduced.png`; "–" = doesn't matter)

| Conditions / Actions | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **C1  Dues zero (balance = 0)?** | Y | Y | Y | Y | N |
| **C2  Submitted late (after due date)?** | Y | Y | N | N | – |
| **C3  Back-paper student?** | Y | N | Y | N | – |
| **C4  Scholarship holder?** | – | – | – | – | – |
| *A1  Accept exam form* | X | X | X | X |   |
| *A2  Reject + send dues SMS* |   |   |   |   | X |
| *A3  Add late fee (NPR 50/day, max 1,000)* | X | X |   |   |   |
| *A4  Add back-paper fee* | X |   | X |   |   |

*Merged from old rules 1+2 · 3+4 · 5+6 · 7+8 · 9 to 16. C4 (scholarship) never changes an action — it already lowered the invoice, so it is "–" everywhere. If dues are not zero, nothing else matters.*

> 🖼️ Worked answer image: `s21_dt_reduced.png` — the same 5-column grid, titled "STEP 5: the reduced table — 16 rules → 5 rules ( – = 'doesn't matter')", with "from old rules 1+2 · 3+4 · 5+6 · 7+8 · 9 to 16" written under the columns.

> 🎙️ Speaker note: ~6 min. Make students do the coverage check aloud: 2 + 2 + 2 + 2 + 8 = 16. (This markdown rendering was checked rule-by-rule: every one of the 16 original rules matches exactly one reduced rule with the same actions.)

#### ✏️ SOLVED PROBLEM 8 — Extended-entry table: how much late fee? `[EXAMPLE]` `[~4 min]`

[SLIDE] **One condition with three values → three rules**

**Problem.** Rule: late fee NPR 50 per day after the due date, maximum NPR 1,000. Build an
extended-entry decision table with the condition "days late" and compute the fee for 0, 7, 19, 20 and
35 days.

**Steps.**
1. Find where the cap starts: **1,000 ÷ 50 = 20 days.** So the values of "days late" are **0 / 1–19 / 20 or more.**
2. One condition with 3 values → **3 rules** (not 2ⁿ — multiply the values: 3).
3. **Rule 1:** 0 days → no late fee. **Rule 2:** 1–19 days → fee = 50 × days. **Rule 3:** ≥ 20 days → fee = NPR 1,000.
4. **Apply:** 0 → NPR 0; 7 → 50 × 7 = NPR 350; 19 → NPR 950; 20 → NPR 1,000; 35 → NPR 1,000 (capped).
5. Combine with back-paper (Y/N) if needed: **3 × 2 = 6 rules.**

**Worked answer.** Extended-entry table: **days late = 0 → no fee; 1–19 → 50 × days; ≥ 20 → NPR
1,000.** Fees: **0 days NPR 0 · 7 days NPR 350 · 19 days NPR 950 · 20 days NPR 1,000 · 35 days NPR
1,000.** Extended entries keep the table small (3 rules) where yes/no would need awkward extra
conditions.

**🧮 The extended-entry table, as worked in the steps above**

| Conditions / Actions | Rule 1 | Rule 2 | Rule 3 |
|---|---|---|---|
| **Days late** | 0 | 1–19 | ≥ 20 |
| *Late fee* | NPR 0 (no fee) | NPR 50 × days | NPR 1,000 (cap) |

> 🎙️ Speaker note: ~4 min. The two boundary values (19 → NPR 950, 20 → NPR 1,000) are what a tester must try — they are where off-by-one bugs live.

**📊 Depth table — Merge or not? — pairs of rules from SIS tables**

| Rule pair | Actions | Merge? | Why |
|---|---|---|---|
| Y Y Y Y  vs  Y Y Y N | same (accept + both fees) | ✅ → Y Y Y – | Differ only in C4; same actions |
| N Y Y Y  vs  N N N N | same (reject) | ✅ eventually → N – – – | Merge step by step, one condition at a time |
| Y Y N –  vs  Y N N – | different (late fee vs none) | ✗ No | Actions differ |
| Y N Y –  vs  Y N N – | different (back-paper fee) | ✗ No | Actions differ |
| Y Y Y Y  vs  Y N N Y | same? no — fees differ | ✗ No | Differ in 2 conditions AND actions |
| 0 days  vs  1–19 days (extended) | no fee vs 50 × days | ✗ No | Different actions |

*ℹ️ Rows 1–2 merge; rows 3–6 don't. The only test is "identical actions AND exactly one condition different" — and merging always proceeds one condition at a time.*

#### ✏️ CAPSTONE SOLVED PROBLEM — From interview note to DFD to decision table `[EXAMPLE]` `[~6 min]`

[SLIDE] **One interview sentence feeds three models**

**Problem.** Interview note from the accountant: *"If a student pays after the due date I add NPR 50 for
every day late, never more than 1,000, and I print the receipt with the Nepali date. Back-paper
students pay their back-paper fee with the exam form."* Turn this into DFD elements and
decision-table logic.

**Steps.**
1. Find the **PROCESSES** (verbs): record payment, add late fee, print receipt → inside **2.0 Record Payment**; back-paper fee → **4.2 Compute Exam Fee.**
2. Find the **FLOWS** (nouns moving): **cash payment** (in), **payment record** (to D2), **fee receipt with BS date** (out to Student).
3. Find the **STORE:** payments and due dates → **D2 Invoices & Payments.** Entity: **STUDENT.**
4. Find the **CONDITIONS:** paid after due date? days late (0 / 1–19 / ≥20)? back-paper student?
5. Find the **ACTIONS:** add 50 × days; cap at NPR 1,000; add back-paper fee; print receipt (BS date).
6. **Check consistency:** the late-fee rule must be identical in 2.0 and in 4.2's table — one rule, one source (the fee notice).

**Worked answer.** **DFD:** STUDENT → cash payment → **2.0 Record Payment** → payment record → **D2**;
2.0 → fee receipt (BS date) → STUDENT. **Logic:** extended-entry table on days late (0 → 0; 1–19 → 50
× days; ≥20 → NPR 1,000) plus back-paper Y/N in 4.2. **One interview sentence fed three models — that
is requirements structuring.**

> 🎙️ Speaker note: ~6 min. Capstone for Part A — it joins S17 (the interview), S19–S20 (the DFD) and S21 (the table). Ask: "Which S16 deliverable did this sentence come from?" (interview notes).

#### 🛠 ACTIVITY — "Library fine decision table" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Choose the conditions, count the rules, fill and reduce**

> **Run it:** In pairs (3 min), students model the **Model College library rule:** fine NPR 5/day for a late book; teachers pay no fine; a lost book costs its price; a student with unpaid fines can't borrow. They choose conditions (Y/N), count the rules (2ⁿ), list the actions, fill the table and reduce it. Share the reduced rule count (2 min).

> 🎙️ Speaker note — model answer: e.g. **C1 Teacher? C2 Book late? C3 Book lost? → 2³ = 8 rules.** Actions: charge 5/day; charge book price; no fine. **Teacher = Y → no fine regardless** (merge 4 rules → 1 with "– –"). Student rules depend on lost/late. Expect **about 4–5 reduced rules**; "can't borrow" is a separate table/condition.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** A decision table with 5 yes/no conditions has how many rules before reduction?
a) 10  b) 25  c) ✅ **32**  d) 5
*(Why: 2⁵ = 32 — multiply the values, never add them.)*

**MCQ 2.** In a reduced table, "–" means:
a) error  b) ✅ **the condition doesn't affect the actions for this rule**  c) no action  d) rule deleted
*(Why: a dash is the indifferent mark; it covers every value of that condition.)*

**MCQ 3.** A condition "days late" with values 0 / 1–19 / ≥20 makes the table:
a) limited-entry  b) ✅ **extended-entry**  c) a decision tree  d) unbalanced
*(Why: limited entry allows only Y/N; extended entry allows values or ranges.)*

**MCQ 4.** Late fee for 25 days at NPR 50/day, max 1,000:
a) 1,250  b) ✅ **1,000**  c) 50  d) 950
*(Why: 50 × 25 = 1,250, but the cap of NPR 1,000 applies from day 20.)*

**Discussion prompt:** *Why is a decision table better than one long IF sentence for the exam-form rules?*

> 🎙️ Speaker note: Draw out: completeness (every combination is listed), checkability (count the columns), and reduction (the five branches the developer codes and the five cases the tester runs).

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** fee, fine, loan and discount rules in **Nepali banks, cooperatives and
colleges** are exactly this kind of logic. **A decision table is the cheapest way to prove the software
charges every customer correctly.** A cooperative's interest-rate rules (member type × deposit term ×
senior citizen) or a bank's loan-processing-fee rules can be checked by the manager column by column —
before a single customer is overcharged.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **A decision table** models the logic inside a primitive process: **condition stubs, action stubs, rules.**
2. **Number of rules = product of values per condition:** 2ⁿ for n yes/no conditions (4 → 16).
3. **Build:** conditions → actions → all rules → fill actions → **reduce** by merging same-action rules with "–".

**Next (Unit 5 Part B, S22–S27):** conceptual data modelling with E-R diagrams — the STUDENT, FEE_INVOICE and EXAM_FORM data behind these DFDs.

---
---

# 📄 UNIT 5 (PART A) — CHEAT SHEET
*Revision reference — S16–S21. What to read the night before the exam.*

| Topic | The compressed essentials |
|---|---|
| **Requirements determination (S16)** | Analysis = determine → structure → choose alternative. Good analyst: impertinence, impartiality, relax constraints, attention to details, reframing. Deliverables: interview/observation notes, documents (forms, reports, procedures), computer output (JAD, prototypes). Functional = what; non-functional = how well. |
| **Traditional methods (S17)** | Interview: plan, neutral, listen & notes, review within 48 h, diverse views. Open = explore; closed = confirm; never leading. Questionnaire = reach, no follow-up, pilot it. Group interview / NGT. Observation = what they DO (Hawthorne effect). Documents = formal system; compare to find the informal one. |
| **Contemporary & radical (S18)** | JAD: facilitator, users, managers, sponsor, IS staff, scribe, observers — fast agreement. Prototyping: users react to screens. BPR: radical redesign of key business processes with disruptive technology. Agile: continual user involvement, usage-centred design, Planning Game. |
| **DFD mechanics (S19)** | Symbols: flow (arrow), process (G&S rounded box / DeMarco bubble), store (open box / parallel lines), entity (square / rectangle). Every flow touches a process; no entity↔entity, entity↔store, store↔store. Context diagram: process 0, entities, no stores. Logical = what; physical = how. |
| **Decomposition & errors (S20)** | Context → level-0 (1.0…) → level-1 (4.1…) → 4.2.1. Balancing: child's boundary flows = parent's. Guidelines: completeness, consistency, timing (no sequence), iterative, primitive. Errors: black hole (in, no out), miracle (out, no in), gray hole (inputs insufficient). |
| **Decision tables (S21)** | Condition stubs, action stubs, rules. Rules = product of values (2ⁿ). Steps: conditions → actions → all rules → actions per rule → reduce. Merge same-action rules differing in one condition with '–'. SIS: 16 → 5 rules. Late fee: 0 → 0; 1–19 days → 50 × days; ≥20 → NPR 1,000. |

---

# 📖 UNIT 5 (PART A) — GLOSSARY
*Key terms — quick reference.*

| Term | Definition |
|---|---|
| **Requirements determination** | Gathering information on the current and needed system. |
| **Requirements structuring** | Organising gathered facts into process, logic and data models. |
| **Impertinence** | Questioning everything about current practice. |
| **Reframing** | Seeing the organisation and problem in a new way. |
| **Functional requirement** | What the system must do. |
| **Non-functional requirement** | How well / under what constraints it must do it. |
| **Open-ended question** | No preset answers; respondent answers freely. |
| **Closed-ended question** | Respondent chooses from fixed answers. |
| **Nominal group technique** | Silent listing, sharing, discussion and ranking of ideas. |
| **Hawthorne effect** | People behave differently when observed. |
| **Formal / informal system** | How work should be done vs how it is really done. |
| **JAD** | Facilitated multi-day workshop of users, managers and analysts. |
| **BPR** | Radical redesign of business processes for dramatic improvement. |
| **Disruptive technology** | Technology that breaks a long-held business rule. |
| **Planning Game** | XP technique: story cards, estimates, business chooses. |
| **Process modelling** | Graphically representing how data moves and is processed. |
| **Data flow diagram (DFD)** | Model of data flows, processes, stores and external entities. |
| **External entity (source/sink)** | Origin or destination of data outside the system. |
| **Data store** | Data at rest, e.g. D2 Invoices & Payments. |
| **Context diagram** | System as one process (0) with its external entities; no stores. |
| **Level-0 DFD** | The system's major processes, stores and flows. |
| **Functional decomposition** | Breaking a process into more detailed sub-processes. |
| **Balancing** | Child diagram has exactly the parent process's boundary flows. |
| **Primitive DFD** | Lowest level; each process is one simple job. |
| **Black hole / miracle / gray hole** | In-no-out / out-no-in / inputs insufficient for outputs. |
| **Decision table** | Matrix of conditions, actions and rules for a decision. |
| **Rule (decision table)** | A column: one combination of condition values + actions. |
| **Indifferent condition ('–')** | Condition that doesn't affect the actions of a rule. |

---

# 📋 UNIT 5 (PART A) — END-OF-PART QUIZ
*Use as a 15–20 min in-class quiz or a take-home review. Answer key at the end.*
*(Note: no IT 242 past paper was available — these are built from the syllabus and Valacich & George ch6–7.)*

### Section A — Multiple Choice (1 mark each)
1. Questioning every current rule and habit is the analyst trait called:
   a) impartiality  b) impertinence  c) reframing  d) relaxing constraints
2. "Receipts print within 3 seconds" is:
   a) a functional requirement  b) a business objective  c) a deliverable  d) a non-functional requirement
3. "Walk me through a fee payment" is:
   a) an open-ended question  b) a closed-ended question  c) a leading question  d) a questionnaire item
4. The best method to reach 1,800 students cheaply is:
   a) individual interviews  b) observation  c) a questionnaire  d) JAD
5. People act differently when they are watched. This is the:
   a) groupthink problem, which limits JAD  b) Hawthorne effect, which limits observation  c) analysis paralysis, which limits interviews  d) leading-question bias, which limits questionnaires
6. The neutral leader of a JAD session is the:
   a) facilitator  b) scribe  c) sponsor  d) observer
7. Radical redesign of business processes using disruptive technology is:
   a) JAD  b) prototyping  c) the nominal group technique  d) BPR
8. In Gane & Sarson notation a data store is drawn as:
   a) a circle  b) two parallel lines  c) an open-ended rectangle with an ID  d) a square with a shaded edge
9. A context diagram has:
   a) one process (0), external entities, no data stores  b) all processes and all data stores  c) processes 1.0–4.0 and the main stores  d) one process and every data store
10. A child diagram shows a new boundary input that its parent process does not have. The DFD set is:
    a) more detailed, and therefore correct  b) unbalanced  c) primitive  d) a miracle
11. A process with outputs but no inputs is a:
    a) black hole  b) gray hole  c) miracle  d) primitive process
12. A decision table with 4 yes/no conditions has, before reduction:
    a) 8 rules  b) 4 rules  c) 12 rules  d) 2⁴ = 16 rules

### Section B — Short Answer (2 marks each)
13. List the **five characteristics of a good analyst.**
14. Give **four interview guidelines.**
15. Distinguish **open and closed questions** with one example each.
16. **Who takes part** in a JAD session?
17. What is **BPR**? Name **two disruptive technologies.**
18. Define **balancing, black hole, miracle and gray hole.**

### Section C — Applied (3 marks each)
19. Draw the **context diagram and a level-0 DFD** for a Model College library system (Gane & Sarson).
20. **Decompose one level-0 process to level-1** and show that it balances.
21. **Build and reduce a decision table:** hostel fee — NPR 2,000 discount if paid early, 10% scholarship for toppers, NPR 100/day late, max NPR 1,500.

### Section D — Discussion (open-ended)
22. "**Interviews alone are enough to determine requirements.**" Argue for or against using the SIS case.

---

### ✅ Answer Key (Section A)
1-b · 2-d · 3-a · 4-c · 5-b · 6-a · 7-d · 8-c · 9-a · 10-b · 11-c · 12-d

> **Sections B–D: grade on key terms.** Model answers are on the concept slides and the worked solved problems. **Q13** — impertinence, impartiality, relaxing constraints, attention to details, reframing. **Q14** — any four: plan the interview (prepare interviewee, appointment, checklist); be neutral / no leading questions; listen and take notes; review and confirm notes within 48 hours; seek diverse views; ask for documents. **Q15** — open = no preset answers, explores ("Walk me through a cash fee payment"); closed = fixed answers, confirms ("Is the late fee capped at NPR 1,000? Y/N"); credit "open first, closed later". **Q16** — facilitator (session leader), users, managers, sponsor, IS staff, scribe, observers. **Q17** — radical redesign of key business processes for dramatic improvement in speed, cost and quality; any two disruptive technologies, e.g. web forms/mobile apps, eSewa/Khalti mobile payment, shared database, bulk SMS/push notifications, Nagarik App/OTP identity. **Q18** — balancing: a child diagram has exactly the parent process's boundary flows; black hole: inputs, no output; miracle: outputs, no input; gray hole: inputs insufficient for the outputs. **Q19** — one process 0 with entities such as Student, Teacher, Book Supplier, SIS/Accounts (the librarian is inside, not an entity), no stores; level-0 with 3–9 verb-phrase processes, plural-noun stores, and exactly the context's boundary flows. **Q20** — a tick-list showing every parent boundary flow on the child and only internal flows new. **Q21** — credit any consistent table; key marks: rules counted by **multiplying** the number of values (an extended entry for payment timing is sensible); the late-fee cap found as 1,500 ÷ 100 = **15 days**; merges made only between rules with identical actions that differ in one condition; coverage check after reducing. **Q22** — reward a balanced argument: interviews give depth and reasons, but the SIS case shows what they missed — observation (9 minutes, not 2), documents (three different late fees, the back-paper rule), questionnaires (412 students' views), JAD (settling what counts as dues) and prototypes (the missing scholarship field and BS dates).

---

## ✅ Unit 5 Part A complete (full lecturer-ready depth)
The deck is built: **IT242_Unit5.pptx** — self-contained and PDF-safe, carrying all **38 §7A depth
tables** (the running-case table plus comparison, concrete-example, scaffolding and checklist tables)
across 6 sessions and 25 concepts, **11 solved problems** (S17 interview guide, S18 method choice, and
solved problems 1–8 plus the capstone in S19–S21), and **17 diagrams** (analysis sub-steps, methods
depth-vs-reach map, JAD room, method spectrum, DFD symbols in two notations, SIS context diagram,
fee & exam-form subsystem context, level-0 DFD, level-1 DFD for 4.0, the unbalanced draft,
decomposition tree, black hole / miracle / gray hole, spot-the-errors and its marked answer, and three
decision tables — anatomy, full 16-rule and reduced 5-rule). This Markdown source carries those **same
38 depth tables inline**, in deck order, describes every worked DFD in words, and renders the full and
reduced decision tables as markdown. Regenerate with `/usr/bin/python3 build_unit5_images.py` +
`/usr/bin/python3 build_unit5_pptx.py` → `IT242_Unit5.pptx` (imports `deckkit.py`). Built to
**COURSE_MATERIAL_STANDARD.md**, Nepal-localised throughout; the Model College SIS is fictional.
**Next: Unit 5 Part B (S22–S27) — conceptual data modelling & E-R diagrams.**
