# IT 242 — Unit 5 (Part B): Analysis — Conceptual Data Modelling
### Full Lecturer-Ready Session Material (S22–S27)

**Program:** BIM, 5th Semester · **Course:** IT 242 Software Design and Development · **Unit weight:** 12 lecture hours in total (Part A = S16–S21, **this file = Part B, S22–S27, 6 lecture hours**)
**Sessions:** S22–S27 (50 min each, one session per lecture hour) · **Local context:** Nepal / South Asia
**Format:** Markdown — source of truth; the built deck is `IT242_Unit5b.pptx`, regenerated via `/usr/bin/python3 build_unit5b_pptx.py` → `IT242_Unit5b.pptx` (imports `deckkit.py`). Diagrams are built by `/usr/bin/python3 build_unit5b_images.py` into `images/` (`s22_*.png … s27_*.png`). Built to **COURSE_MATERIAL_STANDARD.md** — self-contained, PDF-safe, and carrying the **§7A depth tables** (every confusable set → a comparison table; every "X vs not-X" idea → a concrete-example table; every claim → a scaffolding table). Localised to Nepal's IT and organisational landscape.
**Sources:** **Valacich & George**, *Modern Systems Analysis and Design* 9e, ch 8 "Structuring System Data Requirements" (lead text — conceptual data modelling, gathering information, the E-R model, associative entities, supertypes/subtypes, business rules, packaged data models) · **Dennis, Wixom & Roth**, *Systems Analysis and Design* 7e (data-modelling chapter, document analysis) · our own **IT 220 DBMS** material (Chen notation — used only for the side-by-side equivalence in S24). Topic-by-topic mapping is in `Unit5b_content_outline.md` §0.
**Notation:** **crow's foot in Valacich & George style** throughout. Entity = rectangle with its name in a coloured header and its attributes listed inside; the **identifier is underlined**; `(composite)` parts in parentheses, `{multivalued}` in braces, `[derived]` in square brackets (in the word descriptions of diagrams below, `(id)` after an attribute marks the underlined identifier). At each end of a relationship line the **inner symbol (touching the box) is the MAXIMUM** and the **outer symbol is the MINIMUM**: `||` exactly one · `o|` zero or one · `|<` one or many · `o<` zero or many (written `>o` when the crow's foot points left). An **associative entity** is a teal box with rounded corners. A supertype/subtype hierarchy uses a circle marked **d** (disjoint) or **o** (overlap), and a **double line = total** specialisation.

> **How to read this file.** This is written to **carry a full 50 minutes on its own.** Each session has **minute markers** `[~X
> min]`, the actual **explanation to deliver** (prose, not just bullets), a **worked Nepal example**, a **common misconception +
> correction**, a **🎯 exam-ready answer**, an embedded **§7A depth table**, a **timed in-class activity**, and lecturer cue
> cards in `> 🎙️` blocks. `[SLIDE]` marks slide-ready blocks; `🖼️` marks diagram cues — and because every worked E-R diagram is
> also **described fully in words** (entities, attributes, every relationship with its min/max read both ways), this file can be
> taught without the PNGs. Pace tags: `[THEORY] [EXAMPLE] [ACTIVITY] [QUIZ]`. Total per session: **5 + 35 + 5 + 3 + 2 = 50
> min.** The 41 depth tables below (including the running-case table) are the SAME ones generated in `build_unit5b_pptx.py`, in
> the same order, with identical headers and rows, so this source and the deck stay in sync.

> ⚠️ **Exam-alignment note.** **No IT 242 past paper was available.** Every **🎯 exam-ready answer** and the end-of-unit quiz are
> derived from the **syllabus wording + the prescribed textbooks** (Valacich & George ch 8 as the lead text), not from a real
> past paper. Treat the framings as strong model answers, and replace them with real-paper phrasing if a TU/BIM IT 242 paper
> surfaces.

> 📌 **Numbering note.** The official IT 242 syllabus has **no Unit 3** — the units run 1, 2, 4, 5, 6, 7, 8 and total **48
> lecture hours.** Unit 5 (Analysis) has 12 lecture hours and is split into two decks: **Part A** (S16–S21, its own material
> file and deck: requirements determination, DFDs, decision tables) and **Part B** (this file, S22–S27: conceptual data
> modelling with E-R). Part A is not repeated here; it is only called back where the E-R model must agree with the DFDs.

> 🏫 **Running case — FICTIONAL.** *Model College* (Lakeside Road, Pokhara; ~1,800 BIM/BBA/BBS students) and its *Student
> Information System (SIS)*, built by the software firm *Fewa Tech*, are invented for teaching. The college, its people, its
> numbers and its project are fictional; real Nepali services named alongside it (eSewa, Khalti, TU, Daraz, banks, cooperatives)
> are used only as familiar context.

> 🔒 **Locked data-model decisions (CASE_BIBLE.md)** — Units 6 and 8 must match: new entity **EXAM_TYPE** (exam_type, name,
> weight); **MARKS** = ternary associative entity of STUDENT + COURSE + EXAM_TYPE; TEACHER teaches COURSE (1:M) and coordinates
> PROGRAMME (1:1, optional); PROGRAMME offers COURSE and enrols STUDENT (1:M); STUDENT has GUARDIAN (1:M, ≥1); **ENROLMENT**
> (semester, year) resolves STUDENT–COURSE; prerequisite = unary M:N → PREREQUISITE(min_grade); STUDENT 1:M FEE_INVOICE 1:M
> PAYMENT; STUDENT 1:M EXAM_FORM. The PERSON and PAYMENT hierarchies are teaching illustrations; the base model keeps
> STUDENT/TEACHER plain.

---

## Unit 5 (Part B) — Learning Outcomes
By the end of this deck, students will be able to:
1. **Explain** conceptual data modelling, its place in the SDLC and its deliverables; **gather** data needs top-down and bottom-up (S22).
2. **Tell** entity types from instances and **classify** attributes — identifier, composite, multivalued, derived, optional (S23).
3. **Draw** relationships with the right **degree** and **min/max cardinality** in crow's foot, and **read them both ways** (S24).
4. **Resolve** M:N, unary and ternary relationships with **associative entities**; walk through the SIS academic model (S25).
5. **Model** supertypes/subtypes (total/partial, disjoint/overlap, discriminator) and **write** business rules & domains (S26).
6. **Use** packaged data models and **produce** a complete conceptual E-R diagram of the college SIS (S27).

> Part A drew the **PROCESSES** (DFDs) — what the SIS does. Part B draws the **DATA** (E-R) — what the SIS must remember. **Unit
> 6** turns this E-R diagram into normalised relations and a MySQL database; **Unit 8** turns the same entities into UML
> classes.

### Unit 5 — Roadmap
| This deck (Part B, S22–S27) | Where it sits in the course |
|---|---|
| ✔ S16–S21 Part A (separate deck): requirements determination, DFDs, decision tables | Unit 5 Part A — done before this deck |
| ▶ S22 Conceptual data modelling & gathering information | Unit 6 — Design: database design, normalisation, E-R → relations, forms & interfaces |
| ▶ S23 E-R basics: entities, attributes, identifiers | Unit 7 — Implementation & maintenance |
| ▶ S24 Relationships: degree & cardinality | Unit 8 — Object-oriented development (UML class diagrams reuse these entities) |
| ▶ S25 Associative entities & the SIS walk-through | *(The official syllabus has no Unit 3.)* |
| ▶ S26 Supertypes/subtypes & business rules | |
| ▶ S27 Packaged data models + unit capstone | |

### The running case used in every session

[SLIDE] **Model College SIS — the data we will model in this deck**

> **Deliver (≈2 min, at the start of S22 or as pre-reading):** "In Part A we drew what the SIS *does* — collect fees, accept
> exam forms, publish results. Now we draw what it must *remember*. Model College is fictional, but every piece of data in this
> table is something a real Nepali college keeps." Walk the table row by row: each business **area** (admission, curriculum,
> teaching, registration, fees, exams) produces a list of things the college must remember, and each list points to the **entity
> types** we will discover over the next six sessions. Stress the note: the names are fixed now, because the very same entities
> come back as relations in Unit 6 and as classes in Unit 8.

**📊 Depth table — Model College SIS — the data we will model in this deck**

| Area | What the college must remember | Entity types we will find |
|---|---|---|
| Admission | Who the student is, which programme, who the guardians are | STUDENT, PROGRAMME, GUARDIAN |
| Curriculum | Courses per programme, credits, semester, prerequisites | COURSE (+ prerequisite) |
| Teaching | Which teacher teaches which course; programme coordinator | TEACHER |
| Registration | Which student takes which course in which semester | ENROLMENT |
| Fees | Invoices each semester; payments by cash/eSewa/Khalti/bank | FEE_INVOICE, PAYMENT |
| Exams | Exam forms; marks per course per exam type | EXAM_FORM, MARKS, EXAM_TYPE |

*ℹ️ Fictional case (CASE_BIBLE.md). The same entities return in Unit 6 (relations) and Unit 8 (UML classes), so we keep the names fixed.*

> 🎙️ Speaker note: Leave this table visible (or printed) for the whole unit. Students will "find" these entities in S22–S23 —
> let them discover them rather than reading the right-hand column aloud first.

---
---

# S22 — Conceptual Data Modelling & Gathering Information
**Unit 5 lecture hour 7 of 12 (Part B session 1 of 6) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **Three files, three versions of one student**

> **Deliver (≈2 min):** "At Model College the admission clerk has **'Sita Gurung, 98460-12345'**, the accountant has **'Sita
> Gurung (BIM)'**, and the exam section has **'Sita Grg, 98560-…'**. Three files, three versions of one student — and nobody
> knows which is true." Pause. "Before anyone builds a database, someone must decide **WHAT the college needs to remember** and
> **how those things relate.** That decision is the **conceptual data model.**"
>
> **Run a quick reaction (≈3 min):** Ask the class, **"Which record is right?"** Take answers — someone will say "the admission
> one, it came first", someone "the latest one". Point out that *nobody can know*, because nobody decided where "the student"
> officially lives. Land the agenda: **what a conceptual data model is → the process & deliverables → top-down vs bottom-up
> gathering → the questions to ask users.**

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — What Is Conceptual Data Modelling? `[THEORY]` `[~8 min]`

[SLIDE] **A data model is the college's memory plan — drawn before the cupboards are built.**

> **Deliver:** Give the definition and write it on the board. **Conceptual data modelling is building a picture of the data an
> organisation needs — the things it keeps track of, their facts, and how they relate — independent of any database or software.
> Its output is an E-R diagram plus definitions of every entity and attribute.** Then make four moves:
> - **It answers WHAT data, not HOW it is stored.** No tables, no data types, no MySQL yet. If a student writes `VARCHAR` on a
>   conceptual model, they have jumped two levels ahead.
> - **It complements Part A.** The DFDs showed the **processes**; the E-R model shows the **data those processes use.** Neither
>   is complete without the other.
> - **Each DFD data store should map to entities in the E-R model.** D1 Students, D2 Fees, D3 Marks were closed boxes in Part A;
>   now we open them up.
> - **It is the first of three levels:** conceptual (this unit) → logical (Unit 6) → physical (Unit 6/7). Going down the levels
>   adds technical detail; going up adds business meaning.

> 🖼️ Visual: `s22_modeling_levels.png` — three stacked bands with arrows down. **Top (teal), CONCEPTUAL data model (Analysis —
> Unit 5b):** "WHAT data the college needs and how it relates. E-R diagram: STUDENT —belongs to— PROGRAMME. No tables, no data
> types, no software chosen." **Middle (blue), LOGICAL data model (Design — Unit 6):** "Relations with keys: STUDENT(student_id,
> name, …, programme_code FK). Normalised to 3NF. Still independent of MySQL / Oracle." **Bottom (amber), PHYSICAL data model
> (Design → Implementation):** "Real MySQL tables: student_id INT PRIMARY KEY, name VARCHAR(80), indexes, storage. Tied to one
> DBMS product." Footer: *more technical detail ↓ · more business meaning ↑.*

- 🇳🇵 **Local example (walk through it):** Model College's DFD from Part A has data stores **D1 Students, D2 Fees and D3 Marks.**
  The conceptual model opens each store up. **D2 Fees is really two things:** **FEE_INVOICE** (what is owed each semester) and
  **PAYMENT** (what was paid, by cash, eSewa, Khalti or bank). The E-R diagram then shows that **one invoice can be settled by
  several payments** (instalments) — a fact the single box "D2 Fees" never revealed.

> ❌ **Common misconception:** *"The conceptual data model is the list of database tables."*
> ✅ **Correction — say it out loud:** "Tables, keys, foreign keys and data types belong to the **logical/physical design (Unit
> 6).** The conceptual model only names the **things, their facts and how they relate,** in business language the accountant can
> check."

> 🎯 **Exam-ready answer:** "Conceptual data modelling is the analysis activity of representing an organisation's data — the
> entities it keeps track of, their attributes, and the relationships among them — independent of any DBMS or technology. It is
> drawn as an E-R diagram supported by definitions of each entity and attribute. It complements process models (DFDs), and is
> later transformed into logical (relational) and physical database designs."

> 🎙️ Speaker note: ~8 min. Walk down the three levels with STUDENT at each. Callback to S18–S19 DFD data stores. Key terms:
> conceptual data model · E-R diagram · logical model · physical model · data store · technology-independent.

**📊 Depth table — Conceptual vs logical vs physical data model**

| Dimension | Conceptual | Logical | Physical |
|---|---|---|---|
| Main question | What things & facts must we keep? | How is the data structured? | How is it stored in this DBMS? |
| SDLC phase | Analysis (this deck) | Design (Unit 6) | Design → implementation |
| Notation | E-R diagram (crow's foot) | Relations with PK/FK, 3NF | CREATE TABLE, types, indexes |
| Technology? | None | DBMS type (relational), no product | A specific product (MySQL) |
| Audience | Users + analysts | Analysts + designers | Developers + DBAs |
| SIS example | STUDENT belongs to PROGRAMME | STUDENT(student_id, …, programme_code FK) | student_id INT PRIMARY KEY |

*ℹ️ Read the "SIS example" row down the columns: one business fact ("STUDENT belongs to PROGRAMME") becomes a relation with a foreign key, then a typed MySQL column. Same fact, three levels of detail — and only the first is this unit's job.*

**📊 Depth table — Process model (DFD, part A) vs data model (E-R, part B)**

| Dimension | Process model — DFD | Data model — E-R diagram |
|---|---|---|
| Shows | What the system DOES (processes, flows) | What the system REMEMBERS (entities, relationships) |
| Main symbols | Process, data flow, data store, external entity | Entity, attribute, relationship, cardinality |
| Time | Shows movement of data | Static — a snapshot of structure |
| SIS example | 1.0 Collect fee → D2 Fees | FEE_INVOICE is settled by PAYMENT |
| Changes when… | Procedures change (new approval step) | Business facts change (new kind of fee) |
| Stability | Changes often | More stable over years |
| Link between them | Each data store … | … = one or more entities in the E-R model |

*ℹ️ Data is usually MORE stable than processes: the college may change how it collects fees many times, but it will always need students, invoices and payments.*

#### Concept 2 — The Modelling Process & Its Deliverables `[THEORY]` `[~7 min]`

[SLIDE] **Planning sketches the map; analysis fills in every street name.**

> **Deliver:** Start with the idea that **data modelling is not a one-off event — it runs through the whole SDLC.** In
> **planning**, a high-level **enterprise data model** lists only the main entities. In **analysis**, the **conceptual E-R
> model** adds attributes, identifiers and rules. In **design**, it becomes the logical and physical database. **The analysis
> deliverable is an E-R diagram plus repository entries.** Then make four points:
> - **Planning: the enterprise data model** — just the big entities (STUDENT, FEE, COURSE) and the links between them. No
>   attributes yet.
> - **Analysis: the full conceptual E-R** — every attribute, identifier, cardinality and business rule.
> - **The repository / data dictionary** — a written definition for each entity, attribute and relationship. This is half of the
>   deliverable, not an optional extra.
> - **Check it against the DFDs:** every data store and data flow from Part A must be covered by the E-R model. If D3 Marks has
>   no entity, the model is incomplete.
>
> Stress the key line: **deliverable = diagram + definitions; a diagram alone is not enough.**

- 🇳🇵 **Local example (walk through it):** During **planning**, Fewa Tech's analyst sketched just **five boxes** for the college:
  STUDENT, PROGRAMME, COURSE, FEE, EXAM. In **analysis** that sketch became **11 entity types** with identifiers and
  cardinalities, and a **3-page repository** in which "dues" is defined as *"unpaid invoice balance after scholarship, including
  late fee"*. The **accountant signed it off** — because for the first time the word "dues" meant exactly one thing.

> ❌ **Common misconception:** *"The E-R diagram is the whole deliverable."*
> ✅ **Correction:** "A diagram without definitions is **ambiguous** — 'amount' on an invoice could be before or after
> scholarship. Valacich & George's deliverable is the diagram **PLUS repository entries** for every entity, attribute and
> relationship."

> 🎯 **Exam-ready answer:** "Conceptual data modelling is carried out across the SDLC: an enterprise data model in planning; a
> detailed conceptual E-R model in analysis; logical and physical database designs in design; and changes during maintenance.
> The analysis-phase deliverables are the E-R diagram and repository (data dictionary) entries defining each entity, attribute
> and relationship, checked for consistency with the process models (DFDs)."

> 🎙️ Speaker note: ~7 min. Stress deliverables = diagram + definitions; a diagram alone is not enough. Key terms: enterprise
> data model · repository · data dictionary · deliverable · consistency with DFD.

**📊 Depth table — Data modelling across the SDLC — Model College SIS**

| SDLC phase | Data-modelling activity | Deliverable | SIS example |
|---|---|---|---|
| Planning (Unit 4) | Name the main entities | Enterprise data model | STUDENT, PROGRAMME, FEE, EXAM |
| Analysis (this deck) | Detail entities, attributes, rules | Conceptual E-R + repository | STUDENT has 1..many GUARDIANs |
| Design (Unit 6) | Transform to relations; normalise | Logical model (3NF relations) | GUARDIAN(…, student_id FK) |
| Design (Unit 6) | Choose types, indexes, storage | Physical database design | phone VARCHAR(15) |
| Implementation (Unit 7) | Create & load the database | Working MySQL database | Import 1,800 student rows |
| Maintenance (Unit 7) | Change model as rules change | Updated E-R + migration | Add SCHOLARSHIP entity |

*ℹ️ The model is born in planning and never really "finishes": the last row shows a new entity (SCHOLARSHIP) being added years later during maintenance. Each row's deliverable is the input to the next row.*

**📊 Depth table — What a repository (data dictionary) entry looks like**

| Item | Name | Definition (business language) | Rule / note |
|---|---|---|---|
| Entity | STUDENT | A person admitted to a programme of the college | One row per admitted person |
| Entity | FEE_INVOICE | A bill issued to one student for one semester | Scholarship reduces amount |
| Attribute | student_id | College-issued number identifying a student | Never changes, never empty |
| Attribute | due_date | Last day to pay without a late fee (BS date) | Late fee NPR 50/day after |
| Attribute | method | How a payment was made | cash · eSewa · Khalti · bank |
| Relationship | enrols | A programme enrols students; a student is in one | Student must have a programme |
| Relationship | is settled by | Payments that settle an invoice | Instalments allowed |

*ℹ️ Without definitions, 'student' can mean 'applied', 'admitted' or 'currently studying' — three different counts. The repository settles it.*

#### Concept 3 — Gathering Information: Top-Down vs Bottom-Up `[THEORY]` `[~8 min]`

[SLIDE] **Top-down = ask the principal. Bottom-up = read the receipt.**

> **Deliver:** Data requirements are gathered **in two directions.** **Top-down starts from the business — its mission, rules
> and interviews — to find the general entities and relationships. Bottom-up starts from real documents — forms, receipts,
> reports, screens — to find detailed attributes. Good analysts do both and meet in the middle.** Then:
> - **Top-down** asks: *"What does the college keep track of?"* → STUDENT, PROGRAMME, FEE, EXAM.
> - **Bottom-up** reads the admission form **field by field** → dob, ward, municipality, guardian phone…
> - **Each direction covers the other's blind spot.** Top-down finds the big picture; bottom-up finds the details top-down
>   misses.
> - **Each document you study is a "user view";** the finished model must support every one of them.

> 🖼️ Visual: `s22_topdown_bottomup.png` — two columns meeting in one box. **Left (teal): TOP-DOWN** — "start from the business:
> mission, rules, interviews", arrow down labelled *'What things does the college keep track of?'*, fed by the principal's quote
> *'A student belongs to one programme and pays fees each semester.'* **Right (amber): BOTTOM-UP** — "start from documents:
> forms, receipts, reports", arrow down labelled *'Which fields are on each form?'*, fed by a mini **fee receipt**: *Receipt no
> 2083-0457 · Student ID 10234 · Sem 5 · Amount NPR 32,500 via eSewa · Date 2083-08-12 (BS).* Both arrows land in the navy box
> **CONCEPTUAL E-R MODEL**: "entities · relationships (mostly top-down); attributes · identifiers (mostly bottom-up)."

- 🇳🇵 **Local example (walk through it):** **Top-down**, the principal says *"every student belongs to one programme and pays
  fees each semester"* — that gives **STUDENT, PROGRAMME, FEE_INVOICE** and two relationships. **Bottom-up**, the analyst reads
  a fee receipt: receipt no, student ID, amount, "via eSewa", BS date — that adds **PAYMENT with method and paid_on**, and the
  rule that **dates are in BS.** Neither direction alone produced the whole picture.

> ❌ **Common misconception:** *"Reading the forms is enough — every piece of data is on some form."*
> ✅ **Correction:** "Forms show **today's** data only. New needs — the **eSewa transaction reference**, a **parent-portal
> login** — appear on no current form; only **top-down interviews about the to-be system** reveal them."

> 🎯 **Exam-ready answer:** "Information for conceptual data modelling is gathered top-down — from an understanding of the
> business (mission, rules, interviews, JAD) to identify entities and relationships — and bottom-up — from existing forms,
> reports, screens and documents to identify attributes and identifiers. The two are combined so the model supports every user
> view and the new system's needs."

> 🎙️ Speaker note: ~8 min. Pass around (or show) a real fee receipt; students list the fields. Key terms: top-down · bottom-up ·
> user view · document analysis · JAD · interview.

**📊 Depth table — Top-down vs bottom-up information gathering**

| Dimension | Top-down | Bottom-up |
|---|---|---|
| Starts from | Business understanding: mission, rules, policies | Existing documents: forms, reports, screens |
| Main method | Interviews, JAD sessions, business plans | Document & screen analysis |
| Finds mainly | Entities and relationships | Attributes, identifiers, formats |
| Risk if used alone | Misses detailed fields | Misses data no form shows yet |
| SIS question | 'Can a student be in two programmes?' | 'What fields does the fee receipt print?' |
| Who you talk to | Principal, IT coordinator, section heads | Clerks, accountant — the document users |

*ℹ️ The "Risk if used alone" row is the argument for doing both: top-down alone misses fields, bottom-up alone misses anything no form shows yet. Notice also that the two directions talk to different people — managers vs document users.*

**📊 Depth table — Bottom-up sources at Model College — what each document reveals**

| Document | Fields seen | Reveals for the model | Benefit |
|---|---|---|---|
| Admission form | name, dob, address, guardians, photo | STUDENT, GUARDIAN; composite address | No field forgotten at go-live |
| Fee receipt | receipt no, student, amount, method, date | PAYMENT; method domain | eSewa/Khalti values captured |
| Fee notice (invoice) | semester, amount, due date, scholarship | FEE_INVOICE; late-fee rule | Dues computed correctly |
| Exam form | student, semester, courses, status | EXAM_FORM; dues-clear rule | Blocked forms explained |
| Marksheet | student, course, internal, final marks | MARKS; EXAM_TYPE; ternary | Results by exam type |
| Course catalogue | code, title, credit, semester | COURSE; prerequisite link | Registration checks |
| Teacher roster | name, department, courses taught | TEACHER; teaches relationship | Workload reports |

*ℹ️ Other Nepal examples of bottom-up sources: a cooperative's passbook, a hospital OPD ticket, a Daraz order invoice.*

#### Concept 4 — The Questions to Ask Users `[THEORY]` `[~6 min]`

[SLIDE] **Ask like a journalist: who, what, how many, since when, what must never happen.**

> **Deliver:** Valacich & George give the analyst a **checklist of questions** for building a data model: **what the subjects
> (entities) are, what identifies each, what describes it, what data is sensitive, how data changes over time, how subjects
> relate, and what rules keep the data correct.** Each category of question produces one kind of model element:
> - **Subjects → entities; "unique characteristic" → identifier; "descriptors" → attributes.**
> - **Security** → who may see or change it. **Time** → do we keep history (old addresses, past fees)?
> - **"How many / must it have…" questions → cardinality.**
> - **"What must never happen?" → business rules and integrity constraints.**
>
> The skill is to ask **precise** questions. "What data do you need?" gets a vague answer; "Can one invoice be paid in parts?"
> gets a cardinality.

- 🇳🇵 **Local example (walk through it):** Asked *"Can one invoice be paid in parts?"*, the accountant at Model College answers
  *"yes — many BBS students pay in two instalments."* That single answer changes the model: **FEE_INVOICE to PAYMENT becomes
  one-to-MANY, not one-to-one,** and **balance becomes derived** (invoice amount minus all payments).

> ❌ **Common misconception:** *"Ask users 'what data do you need?' and write down what they say."*
> ✅ **Correction:** "Users answer with **today's habits.** Ask precise **how-many / must / ever / history** questions — they
> expose cardinalities and rules users would never mention unprompted."

> 🎯 **Exam-ready answer:** "To build a conceptual data model the analyst asks questions about: the subjects/objects of the
> business (entities); what uniquely identifies each (identifiers); what describes them (attributes); data security and access;
> how data changes over time (history); how subjects relate and how many of each (relationships and cardinality); and the rules
> that keep data valid (integrity constraints and business rules)."

> 🎙️ Speaker note: ~6 min. Turn each category into a question for the accountant or exam chief. Key terms: requirements
> questions · identifier · descriptor · cardinality · history · integrity rule.

**📊 Depth table — Requirements questions → what they give the model**

| Category | Question to ask (SIS) | Gives the model |
|---|---|---|
| Entities | What things does the exam section keep track of? | Entity types: EXAM_FORM, MARKS |
| Identifier | What single number identifies one invoice? | invoice_no as identifier |
| Attributes | What do you need to know about a guardian? | name, phone, relation |
| Security | Who may change marks after publication? | Access rules (exam chief only) |
| Time / history | Do we keep a student's old addresses? | History attributes or entity |
| Relationships | Can one invoice be paid in parts? | FEE_INVOICE 1:M PAYMENT |
| Cardinality | Can a programme exist with no students? | Minimum 0 on STUDENT side |
| Integrity rules | What must be true before an exam form? | Dues = 0 (triggering rule) |

*ℹ️ Every row turns a plain-language question into a specific piece of the E-R model. Students can reuse this table as an interview script for their own lab report organisation.*

#### 🛠 ACTIVITY — "Read the fee receipt" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Every field on a receipt belongs to some entity — which one?**

> **Run it:** In pairs (3 min), look at the fee receipt on the S22 top-down/bottom-up slide (or your own college receipt).
> **List every field and say: is it about the STUDENT, the INVOICE, or the PAYMENT?** Then **write ONE top-down question** you
> would still ask the accountant. Share (2 min).

> 🎙️ Speaker note: Expected answers — receipt no, amount, method, date → **PAYMENT**; student ID → links to **STUDENT**;
> semester → **FEE_INVOICE**. Good top-down questions: *"Can one invoice be paid in parts?"*, *"Do scholarships change the
> invoice or create a refund?"*

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** A conceptual data model includes:
a) MySQL data types  b) foreign keys  c) ✅ **entities, attributes & relationships**  d) indexes
*(Why: types, FKs and indexes are logical/physical design (Unit 6).)*

**MCQ 2.** Reading the admission form field by field is:
a) top-down  b) ✅ **bottom-up**  c) normalisation  d) prototyping
*(Why: it starts from an existing document and works up to attributes.)*

**MCQ 3.** "Can one invoice be paid in parts?" mainly reveals:
a) an identifier  b) ✅ **a cardinality**  c) a data type  d) a security rule
*(Why: "how many payments per invoice" = the maximum on the PAYMENT side.)*

**Discussion prompt:** *Which is more stable at Model College over 10 years — its processes or its data? Why?*

> 🎙️ Speaker note: The discussion should land on **data** — the college may change how it collects fees many times, but it will
> always need students, invoices and payments (the note under the DFD vs E-R table).

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** every Nepali bank, cooperative and hospital that struggles with "three versions of the customer"
skipped this step. Getting the data model right is **cheaper than any later fix** — a missing entity found in analysis costs a
line on a diagram; found after go-live it costs a data migration, new screens and months of mismatched reports.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **A conceptual data model shows WHAT data the college keeps** (entities, attributes, relationships) — no technology.
2. **Deliverables = E-R diagram + repository definitions,** checked against the DFDs; refined across the SDLC.
3. **Gather top-down** (interviews → entities) **and bottom-up** (documents → attributes) with precise questions.

**Next session (S23):** E-R basics — entity types vs instances, the kinds of attributes, and choosing identifiers.

---
---

# S23 — E-R Basics: Entities, Attributes & Identifiers
**Unit 5 lecture hour 8 of 12 (Part B session 2 of 6) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **Is "eSewa" an entity? Is the fee receipt? Is Model College itself?**

> **Deliver (≈2 min):** Run a quick poll for Model College's SIS. "Hands up if you think each of these is an entity:
> **'eSewa'**? The **'fee receipt'**? **'Model College'** itself? **'Total dues'**?" Count the hands. "Most first-time modellers
> say **yes to all four** — and **every one is wrong.** Today we learn the test that tells a real entity from an attribute, a
> value, a report or a single object."
>
> **Reveal (≈3 min):** Don't explain yet — promise the answers on the "Is it an entity?" table in Concept
> 1. Land the agenda: **entity type vs instance → attributes → identifiers → attribute or entity?**

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Entity Types vs Entity Instances `[THEORY]` `[~8 min]`

[SLIDE] **Type = the cookie cutter; instances = the cookies.**

> **Deliver:** Define it. **An entity is a person, place, object, event or concept the organisation wants to keep data about. An
> entity TYPE is the category (STUDENT), drawn as one box; an entity INSTANCE is one occurrence (Sita Gurung, ID 10234) — one
> row. An E-R diagram shows types, never instances.** Then give the four naming-and-defining rules:
> - **Name the type with a singular noun in capitals:** STUDENT, not STUDENTS or "Student details".
> - **It must have many instances worth storing.** "Model College" itself has only **one** instance in its own SIS, so it is not
>   an entity.
> - **System users and outputs are not entities:** the clerk *using* the SIS is not data about the business, and the printed
>   receipt is a **report** produced from data.
> - **Define each type precisely:** is a STUDENT "applied", "admitted" or "currently enrolled"? Three definitions give three
>   different counts.

> 🖼️ Visual: `s23_entity_instance.png` — on the left, ONE entity box **STUDENT** with attributes student_id (id), name, dob,
> {phone}, address, captioned "ONE entity type = one box in the ERD". An arrow labelled "has many instances" points to a table
> of rows: **10234 Sita Gurung 2061-03-14 Pokhara · 10235 Bikash Thapa 2060-11-02 Syangja · 10236 Anisha Pariyar 2061-07-21
> Lekhnath · 10237 Ramesh K.C. 2060-01-30 Baglung**, captioned "MANY instances = the actual students (about 1,800 rows at Model
> College)". Footer in red: *Name the TYPE in the singular: STUDENT, not STUDENTS.*

- 🇳🇵 **Local example (walk through it):** In the SIS, **STUDENT is one entity type drawn as one box.** Its instances are the
  **1,800 real students**: 10234 Sita Gurung (Pokhara), 10235 Bikash Thapa (Syangja)… When a new batch is admitted in
  **Shrawan**, the diagram **does not change at all** — only the number of instances grows.

> ❌ **Common misconception:** *"Each student is an entity, so draw a box for Sita and a box for Bikash."*
> ✅ **Correction — say it out loud:** "The ERD shows **TYPES only.** One STUDENT box stands for every student, past and future;
> individual students are **instances (rows)**, never boxes."

> 🎯 **Exam-ready answer:** "An entity is a person, place, object, event or concept about which the organisation keeps data. An
> entity type is a collection of entities sharing common properties (drawn as one rectangle in an E-R diagram, e.g. STUDENT); an
> entity instance is a single occurrence of that type (e.g. student 10234). Entity types are named with singular nouns and
> precisely defined; one-of-a-kind objects, system users, outputs and derived totals are not entity types."

> 🎙️ Speaker note: ~8 min. Point at the box, then the rows. Then run the 'Is it an entity?' table as a quick-fire quiz — this is
> where the hook's poll is answered. Key terms: entity · entity type · entity instance · singular naming · event entity.

**📊 Depth table — Entity type vs entity instance**

| Dimension | Entity type | Entity instance |
|---|---|---|
| What it is | A category of things | One particular thing |
| In the ERD | One box | Never drawn |
| In the database (Unit 6) | A table | A row |
| How many | About 10–12 in the SIS | About 1,800 students, 30,000 marks… |
| Changes | Rarely (new kind of thing) | Constantly (admissions, payments) |
| SIS example | STUDENT, PAYMENT | Sita Gurung; payment P-9001 via eSewa |

*ℹ️ The "In the database (Unit 6)" row is a preview only: in this unit we never draw tables, but it helps to know that each box will one day become a table and each instance a row.*

**📊 Depth table — Is it an entity? — candidate nouns from the college**

| Candidate | Entity? | Why | If modelled wrongly… |
|---|---|---|---|
| STUDENT | Yes | Many instances, many facts each | — |
| GUARDIAN | Yes | Many, with own name/phone/relation | — |
| Model College | No | Only one instance in its own SIS | A one-row table nobody needs |
| eSewa | No — a value | A value of PAYMENT.method | Pointless table of 4 names |
| Fee receipt | No — an output | Printed from PAYMENT data | Data stored twice, drifts |
| Total dues | No — derived | Computed from invoices & payments | Stored total goes stale |
| Admission clerk (user) | No — a user | Uses the SIS; not data about the business | Confuses users with data |
| EXAM_FORM | Yes — an event | Many forms, each with status | — |

*ℹ️ Test: does the college need to store MANY of these, each with its own facts? If not, it is probably an attribute, a value, a report or a user.*

#### Concept 2 — Attributes & Their Kinds `[THEORY]` `[~8 min]`

[SLIDE] **( ) parts · { } many · [ ] computed · underline = identifier.**

> **Deliver:** **An attribute is a named property of an entity type that the organisation needs, such as a student's name or
> dob. Attributes differ by kind: required or optional, simple or composite (made of parts), single-valued or multivalued
> (several values), stored or derived (computed from others).** Teach the four "non-default" kinds with their Valacich & George
> notation:
> - **Composite — `address (ward, municipality, district)`.** Keep the parts if we sort or search by them (the college reports
>   students per district).
> - **Multivalued — `{phone}`.** A student may give 2–3 numbers; written in **braces.**
> - **Derived — `[age]` from dob, `[balance]` from invoice − payments;** written in **square brackets.**
> - **Optional vs required** — email may be empty; name may never be empty.
>
> The defaults — simple, single-valued, stored, required — need no special mark.

> 🖼️ Visual: `s23_attribute_kinds.png` — a STUDENT box listing student_id (id), name (first_name, last_name), dob, {phone},
> address (ward, municipality, district), [age], email (optional), with coloured callouts: **underlined = IDENTIFIER (primary
> key)** · **( ) = COMPOSITE — made of parts** · **{ } = MULTIVALUED — several values** · **[ ] = DERIVED — computed from dob**
> · **optional — may be empty for a student.** Notes: "Also simple / single-valued / stored / required — the 'default' kinds"
> and, in bold, *"Conceptual model: NO data types, NO foreign keys — those come in design (Unit 6)."*

- 🇳🇵 **Local example (walk through it):** Model College's admission form asks for "Phone 1" and "Phone 2" and one address line.
  The analyst models **{phone} as multivalued** (some students give three numbers), **address as composite** (ward,
  municipality, district — the college reports students per district), and **[age] as derived from dob** so it never goes stale.

> ❌ **Common misconception:** *"Store age — it's on the form."*
> ✅ **Correction:** "A stored age is **wrong a year later.** Age is derived from dob; **store dob and compute age.** The same
> goes for **[balance]** on an invoice: compute it from amount minus payments instead of keeping a number that drifts."

> 🎯 **Exam-ready answer:** "An attribute is a property of an entity type that is of interest to the organisation. Attributes may
> be required or optional; simple or composite (made of component attributes, e.g. address = ward, municipality, district);
> single-valued or multivalued (several values per instance, e.g. {phone}); and stored or derived (calculated from other
> attributes, e.g. [age] from dob). In VG notation composite parts appear in parentheses, multivalued in braces and derived in
> brackets."

> 🎙️ Speaker note: ~8 min. Use the diagram's callouts; then the comparison table. Key terms: attribute · required / optional ·
> composite · multivalued { } · derived [ ] · stored.

**📊 Depth table — Kinds of attribute — meaning, notation and later treatment**

| Kind | Meaning | VG notation | SIS example | What happens in design (Unit 6) |
|---|---|---|---|---|
| Simple | Cannot be split usefully | name | credit | One column |
| Composite | Made of meaningful parts | address (ward, …) | address (ward, municipality, district) | One column per part |
| Single-valued | One value per instance | dob | dob | One column |
| Multivalued | Several values per instance | {phone} | {phone} | Separate table / entity |
| Stored | Kept as data | dob | paid_on | Column |
| Derived | Computed from other data | [age] | [age], [balance] | Usually computed, not stored |
| Required | Must have a value | name | name | NOT NULL |
| Optional | May be empty | email (optional) | email | NULL allowed |

*ℹ️ The last column is why the kinds matter: each kind is treated differently when the model becomes tables in Unit 6 — composite splits into columns, multivalued becomes its own table, derived is usually computed rather than stored.*

**📊 Depth table — Required vs optional — what goes wrong when we choose badly**

| Attribute | Our choice | Reason | Consequence if wrong |
|---|---|---|---|
| STUDENT.name | Required | Every record must name a person | Ghost students with no name |
| STUDENT.email | Optional | Some rural students have none | Admission blocked for a missing email |
| GUARDIAN.phone | Required | SMS for dues & results | Parents never reached |
| PAYMENT.method | Required | Needed to reconcile eSewa/Khalti | Cash vs online can't be matched |
| FEE_INVOICE.due_date | Required | Late fee depends on it | Late fee can't be computed |
| COURSE.prerequisite | Optional (relationship) | Most courses have none | Every course forced to fake one |
| STUDENT.citizenship_no | Optional | Under-16 students may lack one | Freshers can't be admitted |

*ℹ️ Other Nepal example: a bank making 'PAN number' required for every savings account would block students and minors from opening one.*

#### Concept 3 — Candidate Keys & Choosing the Identifier `[THEORY]` `[~7 min]`

[SLIDE] **A good key is like a citizenship number: permanent, always there, meaningless on its own.**

> **Deliver:** **A candidate key is an attribute, or combination, that uniquely identifies every instance of an entity type. The
> identifier (primary key) is the candidate key chosen to do the job. It is underlined in the diagram. A good identifier never
> changes, is never empty, and carries no hidden meaning.** Then give the four selection rules:
> - **It will not change over the instance's life** — a phone number changes; student_id does not.
> - **It is never null** — every instance has one **from the moment it is created.**
> - **Avoid "intelligent" keys with meaning built in** (BIM-2083-POK-17): when the meaning changes, the key breaks.
> - **Replace a long composite key with a simple surrogate** if it is used a lot.

- 🇳🇵 **Local example (walk through it):** Model College first proposed identifying students as **BIM-2083-017**
  (programme-year-serial). The analyst objected: **when a BBS student shifts to BIM, the "key" would have to change,** breaking
  every invoice and mark linked to it. The SIS uses a **plain student_id (10234) issued at admission;** the programme is a
  separate **relationship.**

> ❌ **Common misconception:** *"Use the TU registration number — it's official and unique."*
> ✅ **Correction:** "It is unique but **arrives months after admission,** so first-semester students would have **no identifier
> (null).** An identifier must exist from the moment the instance is created."

> 🎯 **Exam-ready answer:** "A candidate key is an attribute or combination of attributes that uniquely identifies each instance
> of an entity type. The identifier (primary key) is the candidate key selected and is underlined in the E-R diagram. It should
> not change in value over the instance's life, should never be null, should avoid intelligent (meaning-bearing) codes, and a
> long composite identifier may be replaced by a simple surrogate."

> 🎙️ Speaker note: ~7 min. Run the candidate-key table: students vote keep/reject before each verdict. Key terms: candidate key
> · identifier · primary key · composite identifier · surrogate · intelligent key.

**📊 Depth table — Candidate identifiers for STUDENT — keep or reject?**

| Candidate | Unique? | Stable & never null? | Verdict & consequence |
|---|---|---|---|
| student_id (10234) | Yes | Yes — issued at admission | ✅ Identifier |
| name | No — two 'Sita Gurung's | Can change (marriage) | ✗ Mixed-up records |
| phone | Mostly | Changes often; may be empty | ✗ History lost on new SIM |
| citizenship_no | Yes | Minors may not have one | ✗ Freshers can't be admitted |
| TU registration no | Yes | Issued months after admission | ✗ Null in first semester |
| name + dob | Almost | Name can change | ✗ Long, fragile |
| BIM-2083-017 (coded) | Yes | Breaks if student changes programme | ✗ Intelligent key — avoid |

*ℹ️ Nepal parallel: banks identify customers by a CIF number, not by name or phone, for exactly these reasons.*

**📊 Depth table — Candidate key vs identifier vs composite identifier**

| Term | Meaning | SIS example |
|---|---|---|
| Candidate key | Any attribute(s) that could uniquely identify an instance | student_id; citizenship_no |
| Identifier (primary key) | The candidate key chosen; underlined | student_id |
| Composite identifier | An identifier made of two or more attributes | ENROLMENT: student + course + semester + year |
| Surrogate identifier | A meaningless system number used instead | enrolment_id replacing the 4-part key |
| Intelligent identifier | A key with meaning built in — avoid | BIM-2083-017 |

*ℹ️ Every identifier is a candidate key, but not every candidate key becomes the identifier. The ENROLMENT row previews S25: a four-part composite identifier is correct but clumsy, so a surrogate may replace it.*

#### Concept 4 — Multivalued Attribute — or a Separate Entity? `[THEORY]` `[~5 min]`

[SLIDE] **If the repeating thing has its own details, it deserves its own box.**

> **Deliver:** **A multivalued attribute holds several values for one instance. If those values are simple (just phone numbers),
> keep {phone}. If each value has its own facts — a guardian with a name, phone and relation — it is really a separate entity
> linked by a relationship.** Give students two questions to ask:
> - **Does each repeated value have facts of its own?** Yes → new entity.
> - **Will other entities relate to it, or will we search/report on it?** Yes → new entity.
>
> Then two observations:
> - **Guardian started life as "guardian name 1, 2" on the form;** it became the GUARDIAN entity.
> - **In design (Unit 6) every multivalued attribute becomes its own table anyway** — so the question now is only whether it
>   deserves its own facts and relationships.

- 🇳🇵 **Local example (walk through it):** The old admission register had **"Guardian 1 name/phone"** and **"Guardian 2
  name/phone"** columns. Some students have **three** — father working in **Qatar**, mother, and a local guardian uncle. The
  analyst makes **GUARDIAN its own entity**: a student has **one or more** guardians, each with **name, phone and relation** —
  so the SIS can **SMS every guardian about dues.**

> ❌ **Common misconception:** *"Guardian1, Guardian2, Guardian3 columns solve it."*
> ✅ **Correction:** "Repeating columns **cap the number** (what about a 4th?), **waste space,** and make 'find every guardian
> with this phone' painful. **A multivalued value with its own facts is an entity.**"

> 🎯 **Exam-ready answer:** "A multivalued attribute may take several values for one entity instance (e.g. {phone}). When each
> value has attributes of its own, participates in relationships, or must be searched and reported on, it should be modelled as
> a separate entity type related to the original — e.g. GUARDIAN (name, phone, relation) related to STUDENT — rather than as a
> repeating group."

> 🎙️ Speaker note: ~5 min. Use the decision table; ask students to argue the 'subject' row. (The case bible keeps GUARDIAN as
> STUDENT 1:M GUARDIAN; siblings sharing one guardian is a good discussion point but is not modelled.) Key terms: multivalued
> attribute · repeating group · promote to entity · GUARDIAN.

**📊 Depth table — Keep as an attribute, or promote to an entity?**

| Repeating data | Has its own facts? | Decision | Benefit |
|---|---|---|---|
| Student phones | No — just numbers | {phone} multivalued attribute | Simple model |
| Guardians | Yes — name, phone, relation | GUARDIAN entity | SMS to each guardian |
| Student's previous schools | Yes — school, board, GPA | PREVIOUS_SCHOOL entity | Admission merit lists |
| Course textbooks | Title only (this college) | {textbook} attribute | No extra entity needed |
| Payments of an invoice | Yes — amount, method, date | PAYMENT entity | Instalments tracked |
| Exam marks | Yes — course, exam type, marks | MARKS (associative) | Results by exam type |

*ℹ️ Same question, different answers: textbooks stay an attribute because only a title is stored, while guardians, previous schools, payments and marks each carry facts of their own and so become entities.*

#### ✏️ SOLVED PROBLEM 1 — Classify the attributes `[EXAMPLE]` `[~5 min]`

[SLIDE] **Identifier, composite, multivalued, derived, optional or simple?**

**Problem.** Classify each STUDENT/FEE attribute as identifier, composite, multivalued, derived, optional or simple:
**student_id · name (first, last) · dob · {phone} · address (ward, municipality, district) · [age] · email · invoice_no ·
[balance] · due_date.**

**Steps.**
1. **Find the identifier first:** student_id (unique, permanent, never null) and invoice_no for FEE_INVOICE.
2. **Look for parts:** name splits into first/last; address into ward, municipality, district → **composite.**
3. **Look for several values per student:** phone → **multivalued {phone}.**
4. **Look for values computed from others:** age from dob; balance from amount − payments → **derived [ ].**
5. **Ask "may it be empty?":** email → **optional.** Everything else (dob, due_date) → simple, single-valued, stored, required.

**Worked answer.** **Identifier:** student_id, invoice_no · **Composite:** name, address · **Multivalued:** {phone} ·
**Derived:** [age], [balance] · **Optional:** email · **Simple/stored/required:** dob, due_date. Note that **one attribute can
be two kinds** (address is composite AND required).

> 🎙️ Speaker note: ~5 min. Ask students to classify before showing step 1; the order of the steps (identifier → parts → many →
> computed → empty?) is the reusable method.

#### ✏️ SOLVED PROBLEM 2 — From narrative to a first-cut E-R model `[EXAMPLE]` `[~7 min]`

[SLIDE] **Nouns → entities or attributes; verbs → relationships.**

**Problem.** *"Model College runs programmes (BIM, BBA, BBS), each with a code, name and number of years. Each student (ID,
name, dob, phone numbers, address) is admitted into one programme and lists one or more guardians (ID, name, phone, relation).
Programmes offer courses (code, title, credit, semester). Teachers (ID, name, department) teach courses. Students take courses.
Each semester a student is billed a fee invoice (number, semester, amount, due date), settled by payments (ID, amount, method,
date)."*

**Steps.**
1. **Underline the NOUNS:** programme, student, guardian, course, teacher, invoice, payment, code, name, dob, phone…
2. **Nouns with many instances and their own facts → entities:** PROGRAMME, STUDENT, GUARDIAN, COURSE, TEACHER, FEE_INVOICE, PAYMENT.
3. **Nouns that describe another noun → attributes** (dob describes STUDENT; method describes PAYMENT).
4. **Pick identifiers:** programme_code, student_id, guardian_id, course_code, teacher_id, invoice_no, payment_id.
5. **Circle the VERBS linking entities → relationships:** admits, has, offers, teaches, takes, is billed, settles.
6. **Mark special attributes:** "phone numbers" (plural) → {phone}. **Leave cardinality for S24.**

**Worked answer.** **7 entities, 7 relationships:** PROGRAMME offers COURSE · PROGRAMME admits STUDENT · STUDENT has GUARDIAN ·
TEACHER teaches COURSE · STUDENT takes COURSE · STUDENT is billed FEE_INVOICE · PAYMENT settles FEE_INVOICE. **No foreign keys
are drawn — relationships carry the links.**

> 🖼️ Visual: `s23_narrative_erd.png` — **First-cut E-R model from the college narrative (cardinalities are added in S24).** Top
> row, left to right: **TEACHER** (teacher_id (id), name, department) —*teaches*— **COURSE** (course_code (id), title, credit,
> semester) —*offers*— **PROGRAMME** (programme_code (id), name, years), and on the far right **GUARDIAN** (guardian_id (id),
> name, phone, relation). Bottom row: **PAYMENT** (payment_id (id), amount, method, paid_on) —*settles*— **FEE_INVOICE**
> (invoice_no (id), semester, amount, due_date) —*is billed*— **STUDENT** (student_id (id), name, dob, {phone}, address).
> Vertical and elbow lines: PROGRAMME —*admits*— STUDENT; STUDENT —*has*— GUARDIAN; STUDENT —*takes*— COURSE. **All lines are
> plain** (no end symbols yet). Footer: *Nouns → entities or attributes · verbs → relationships · plain lines = cardinality not
> decided yet.*

> 🎙️ Speaker note: ~7 min. Students do steps 1–2 themselves first. Point out that no box contains programme_code or student_id
> from another box — that is the conceptual-model rule.

#### 🛠 ACTIVITY — "Entity, attribute, value or report?" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Classify seven college nouns — and defend each answer**

> **Run it:** In pairs (3 min) classify: **scholarship · Khalti · semester · notice board post · result sheet (printed) ·
> department · library card.** For each "entity", **name its identifier and two attributes.** Share (2 min).

> 🎙️ Speaker note: Expected answers — **Scholarship:** entity if each has type, amount, sponsor (else an attribute of
> FEE_INVOICE). **Khalti:** a value of method. **Semester:** attribute. **Notice:** entity (NOTICE: id, title, date) if the SIS
> stores them. **Printed result sheet:** report (output). **Department:** attribute now; entity if it has head, phone. **Library
> card:** entity if the library module is in scope. Reward answers that say "it depends on scope" with a reason.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** In VG notation {phone} means phone is:
a) derived  b) composite  c) ✅ **multivalued**  d) the identifier
*(Why: braces = several values per instance; brackets = derived; parentheses = composite.)*

**MCQ 2.** Which is the best identifier for STUDENT?
a) name + dob  b) phone  c) ✅ **college-issued student_id**  d) BIM-2083-017
*(Why: stable, never null, no built-in meaning.)*

**MCQ 3.** "Model College" is not an entity type in its own SIS because:
a) it has no attributes  b) ✅ **it has only one instance**  c) it is a value  d) it is derived
*(Why: an entity type must have many instances worth storing.)*

**MCQ 4.** [age] is shown in brackets because it is:
a) optional  b) ✅ **derived from dob**  c) multivalued  d) composite
*(Why: square brackets mark a value computed from other attributes.)*

**Discussion prompt:** *When should SCHOLARSHIP be an attribute and when an entity?*

> 🎙️ Speaker note: Attribute while it is just an amount on the invoice; entity once each scholarship has its own facts (type,
> sponsor, amount) or relates to many students — which S25's activity turns into the associative entity AWARD.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** wrong identifiers and missing entities are the **most expensive mistakes** in Nepali software projects
— every invoice, mark and SMS hangs off them. A bank that keyed customers by phone number, or a college that keyed students by a
programme code, discovers the mistake only when real life changes the "key" — and then every linked record breaks at once.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Entity TYPE = one box (STUDENT); instances = rows (Sita, Bikash).** Name types with singular nouns; values, reports and users are not entities.
2. **Attributes:** required/optional · simple/composite ( ) · single/multivalued { } · stored/derived [ ].
3. **Identifier = chosen candidate key, underlined:** stable, never null, no hidden meaning; promote repeating groups with own facts to entities.

**Next session (S24):** relationships — degree (unary, binary, ternary) and cardinality in crow's-foot notation.

---
---

# S24 — Relationships: Degree & Cardinality
**Unit 5 lecture hour 9 of 12 (Part B session 3 of 6) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **Three business questions — three small symbols**

> **Deliver (≈2 min):** Ask three questions as a show of hands. "Can a Model College student belong to **two programmes at
> once?** Can a new elective course have **no students yet?** Must every invoice **already have a payment?**" Then the point of
> the session: "Each of these is a **business question** — and each answer becomes **one small symbol on the end of a line.**
> Get the symbol wrong and the SIS will either **reject real cases** or **allow impossible ones.**"
>
> **Hold the answers (≈3 min):** Write the three questions on the side of the board with the class vote next to each. Don't
> resolve them yet — you will return to them on the cardinality slides (Concept 3–4). Land the agenda: **what a relationship is
> → degree → cardinality → from business sentence to symbol.**

> 🎙️ Speaker note: OPENING HOOK [~5 min]. Take the three questions as a show of hands; return to them on the cardinality slides.
> (Answers at Model College: no — exactly one programme; yes — o< at STUDENT; no — an unpaid invoice has zero payments.)

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Relationships — What They Are & How to Name Them `[THEORY]` `[~6 min]`

[SLIDE] **Entities are nouns; relationships are the verbs between them.**

> **Deliver:** **A relationship is a meaningful association between instances of one or more entity types, such as "PROGRAMME
> enrols STUDENT". In crow's foot it is a line between the boxes, labelled with a verb phrase. Like entities, there are
> relationship types (the line) and instances (Sita–BIM).** Then four rules of thumb:
> - **Name it with an active verb phrase that reads in a direction:** "enrols", "is billed", "teaches".
> - **Read it both ways:** PROGRAMME *enrols* STUDENT; STUDENT *belongs to* PROGRAMME. If you cannot say both sentences, the
>   line is not understood yet.
> - **A relationship replaces "foreign key" thinking:** in the conceptual model, links are **lines, not columns.**
> - **Relationships can have attributes of their own** — S25 shows "semester" on *takes*.

- 🇳🇵 **Local example (walk through it):** In the first-cut SIS model, **STUDENT has no programme_code inside it.** Instead a
  line labelled **"enrols"** connects PROGRAMME and STUDENT. Reading left to right: *"PROGRAMME enrols STUDENT"*; right to left:
  *"STUDENT belongs to PROGRAMME"*. **The foreign key appears only in Unit 6,** when the line is transformed into a relation.

> ❌ **Common misconception:** *"Put programme_code inside STUDENT to show the link."*
> ✅ **Correction — say it out loud:** "That is a **logical-design foreign key.** In a conceptual E-R diagram **the link IS the
> relationship line;** drawing both duplicates the fact and hides the cardinality."

> 🎯 **Exam-ready answer:** "A relationship is an association between the instances of one or more entity types that is of
> interest to the organisation. It is drawn as a line between entity boxes and named with a verb phrase (e.g. PROGRAMME enrols
> STUDENT), readable in both directions. A relationship type is the general association; a relationship instance links specific
> entity instances (BIM enrols Sita)."

> 🎙️ Speaker note: ~6 min. Contrast with the habit of drawing programme_code inside STUDENT. Key terms: relationship ·
> relationship type · relationship instance · verb phrase · read both ways.

**📊 Depth table — Entity vs attribute vs relationship — how to tell them apart**

| Construct | Grammar clue | Drawn as | SIS example |
|---|---|---|---|
| Entity type | Noun with many instances & own facts | Box | STUDENT, PAYMENT |
| Attribute | Noun describing another noun | Line inside a box | dob, amount |
| Relationship | Verb linking two nouns | Named line between boxes | STUDENT is billed FEE_INVOICE |
| Relationship attribute | Fact about the link, not either end | On an associative entity (S25) | semester a student took a course |
| Value | A permitted content of an attribute | Not drawn (domain, S26) | 'eSewa' in method |

*ℹ️ Use the "Grammar clue" column as a parsing rule when reading any case narrative: nouns with many instances become boxes, describing nouns become attributes, linking verbs become lines, and permitted contents ('eSewa') are values — not drawn at all.*

#### Concept 2 — Degree: Unary, Binary, Ternary `[THEORY]` `[~7 min]`

[SLIDE] **Degree = how many different boxes the one fact needs.**

> **Deliver:** **The degree of a relationship is the number of entity types that take part in it. Unary (degree 1) relates an
> entity type to itself; binary (degree 2) relates two types — the most common; ternary (degree 3) relates three types at the
> same time in one fact.** One SIS example of each:
> - **Unary:** COURSE *is prerequisite for* COURSE — IT 220 before IT 242.
> - **Binary:** STUDENT *belongs to* PROGRAMME; FEE_INVOICE *is settled by* PAYMENT.
> - **Ternary:** "Sita scored 68 in IT 242 in the board exam" needs **STUDENT, COURSE and EXAM_TYPE together.**
> - **A ternary is NOT the same as three binaries** — S25 shows exactly why.

> 🖼️ Visual: `s24_degree.png` — three panels. **UNARY (degree 1):** one COURSE box with a line leaving its right side and
> looping back into its bottom, `o<` at both ends, labelled *is prerequisite for*; caption "one entity type related to ITSELF —
> IT 220 is prerequisite for IT 242". **BINARY (degree 2):** STUDENT above PROGRAMME, joined by *belongs to* with `o<` at
> STUDENT and `||` at PROGRAMME; caption "two entity types — the most common (about 80–90% of real relationships)". **TERNARY
> (degree 3):** a diamond *records marks* connected to STUDENT, COURSE and EXAM_TYPE; caption "three entity types in ONE fact:
> 'Sita scored 68 in IT 242 in the board exam'".

- 🇳🇵 **Local example (walk through it):** The SIS needs **all three degrees.** **Unary:** the curriculum says **IT 220 (DBMS) is
  a prerequisite for IT 242** — both are COURSEs. **Binary:** every STUDENT belongs to a PROGRAMME. **Ternary:** a mark only
  makes sense with a student, a course **AND** an exam type — *"68 in IT 242"* is incomplete until you know it was the **board
  exam,** not the first internal.

> ❌ **Common misconception:** *"Unary means one-to-one."*
> ✅ **Correction:** "No — unary is about **DEGREE** (how many entity types: one), **not cardinality.** A unary relationship can
> be 1:1, 1:M or M:N; **the prerequisite relationship is unary AND many-to-many.**"

> 🎯 **Exam-ready answer:** "The degree of a relationship is the number of entity types participating in it. A unary (recursive)
> relationship links instances of one entity type (COURSE is prerequisite for COURSE); a binary relationship links two entity
> types and is the most common (PROGRAMME enrols STUDENT); a ternary relationship links three entity types simultaneously
> (STUDENT, COURSE, EXAM_TYPE for marks) and is not equivalent to three binary relationships."

> 🎙️ Speaker note: ~7 min. Use the picture; ask for one more unary from college life (TEACHER supervises TEACHER). Key terms:
> degree · unary / recursive · binary · ternary · n-ary.

**📊 Depth table — Unary vs binary vs ternary relationships**

| Degree | Entity types | Model College example | Other Nepal example |
|---|---|---|---|
| Unary (1) | One, related to itself | COURSE is prerequisite for COURSE | EMPLOYEE supervises EMPLOYEE (bank) |
| Unary (1) | One, related to itself | TEACHER mentors TEACHER (new staff) | MEMBER refers MEMBER (cooperative) |
| Binary (2) | Two | PROGRAMME enrols STUDENT | DOCTOR treats PATIENT |
| Binary (2) | Two | FEE_INVOICE is settled by PAYMENT | CUSTOMER places ORDER (Daraz) |
| Ternary (3) | Three at once | STUDENT–COURSE–EXAM_TYPE → marks | DOCTOR prescribes DRUG to PATIENT |
| Ternary (3) | Three at once | TEACHER–COURSE–ROOM → timetable slot | VENDOR supplies PART to WAREHOUSE |

*ℹ️ Two rows per degree, one from the college and one from elsewhere in Nepal, so students see that the degree depends only on how many different entity types the one fact needs — never on the industry.*

#### Concept 3 — Cardinality: Minimum & Maximum `[THEORY]` `[~8 min]`

[SLIDE] **Inside = most, outside = least. Circle = may, bar = must.**

> **Deliver:** **Cardinality is the number of instances of one entity that can (or must) be associated with each instance of
> another. Each end of a line carries a MINIMUM (0 = optional, 1 = mandatory) and a MAXIMUM (1 or many). In crow's foot the
> inner symbol is the maximum, the outer the minimum.** Then drill the notation:
> - **Symbols:** circle = 0, bar = 1, crow's foot = many. **The four pairs:** `||`, `o|`, `|<`, `o<`.
> - **Read the symbols at the FAR end:** "each STUDENT belongs to **exactly one** (`||`) PROGRAMME" — the `||` sits next to
>   PROGRAMME.
> - **Minimum = participation** (must it have one?); **maximum = "one or many?"**
> - **Chen writes the same** as (min,max) or 1:N with double lines for mandatory — the notation students met in IT 220.

> 🖼️ Visual: `s24_crowsfoot_symbols.png` — four rows, each a line ending at a blue entity edge: `||` **exactly one** (mandatory
> one · min 1 · max 1) → Chen **(1,1)**; `o|` **zero or one** (optional one · min 0 · max 1) → **(0,1)**; `|<` **one or many**
> (mandatory many · min 1 · max N) → **(1,N)**; `o<` **zero or many** (optional many · min 0 · max N) → **(0,N)**. Footer:
> *INNER symbol (touching the entity) = MAXIMUM: bar = 1, crow's foot = many · OUTER symbol (further along the line) = MINIMUM:
> circle = 0, bar = 1.*

- 🇳🇵 **Local example (walk through it):** **PROGRAMME `||——o<` STUDENT.** At the **STUDENT end, `o<`** says a programme enrols
  **ZERO or MANY** students (a newly approved MBA may have none yet). At the **PROGRAMME end, `||`** says a student belongs to
  **EXACTLY ONE** programme (min 1: no student without a programme; max 1: no double programmes at Model College). This answers
  two of the hook's questions.

> ❌ **Common misconception:** *"Read the symbol next to the entity you start from."*
> ✅ **Correction:** "It is the **opposite**: to say how many PROGRAMMEs one STUDENT has, read the symbol at the **PROGRAMME end
> — the far end.** Reading the near end reverses the meaning."

> 🎯 **Exam-ready answer:** "Cardinality is the number of instances of entity B that can or must be associated with each instance
> of entity A. Minimum cardinality (0 optional, 1 mandatory) and maximum cardinality (1 or many) are both shown at each end of
> the relationship line; in crow's-foot notation the symbol next to an entity is the maximum and the outer symbol the minimum
> (circle 0, bar 1, crow's foot many). Chen shows the same as (min,max) or 1:N labels."

> 🎙️ Speaker note: ~8 min. Drill the four symbols until students say them aloud. Key terms: cardinality · minimum
> (optional/mandatory) · maximum (one/many) · crow's foot · (min,max).

**📊 Depth table — Minimum vs maximum cardinality**

| Dimension | Minimum cardinality | Maximum cardinality |
|---|---|---|
| Question it answers | MUST an instance be related? (0 or 1) | HOW MANY can it be related to? (1 or many) |
| Also called | Participation / optionality | Connectivity |
| Crow's-foot position | Outer symbol (further from box) | Inner symbol (touching box) |
| Symbols | Circle = 0; bar = 1 | Bar = 1; crow's foot = many |
| SIS example | Invoice may have 0 payments (unpaid) | Invoice may have MANY payments (instalments) |
| Wrong choice causes | Real cases rejected / impossible ones allowed | Data can't be stored / duplicated |

*ℹ️ The SIS row shows both halves on the same end of one line: the circle (minimum 0) lets an unpaid invoice exist, and the crow's foot (maximum many) lets instalments be recorded.*

**📊 Depth table — Crow's-foot symbols and their Chen equivalents**

| Crow's foot | Reads as | Chen (min,max) | Chen line | SIS example (at this end) |
|---|---|---|---|---|
| \|\| | exactly one | (1,1) | double line + 1 | PROGRAMME end of enrols |
| o\| | zero or one | (0,1) | single line + 1 | PROGRAMME end of coordinates |
| \|< | one or many | (1,N) | double line + N | GUARDIAN end of has |
| o< | zero or many | (0,N) | single line + N | PAYMENT end of is settled by |

*ℹ️ In Chen (IT 220) a double line means total = mandatory participation; crow's foot shows the same with a bar instead of a circle.*

[SLIDE] **The same relationship in crow's foot and in Chen**

> 🖼️ Visual: `s24_chen_vs_crowsfoot.png` — **Top, CROW'S FOOT (Valacich & George — this course):** PROGRAMME (programme_code
> (id), name) —*enrols*— STUDENT (student_id (id), name), with `||` at PROGRAMME and `o<` at STUDENT; "attributes INSIDE the box
> · cardinality as end symbols". **Bottom, CHEN (IT 220 DBMS — same meaning):** rectangle PROGRAMME, diamond ENROLS, rectangle
> STUDENT; attributes as ovals (programme_code and student_id underlined, plus name on each); a single line with **1** on the
> PROGRAMME side and a **double line with N** on the STUDENT side; "attributes = ovals · relationship = diamond · 1 : N labels ·
> double line = total (mandatory) participation". **Same meaning:** a programme enrols 0..many students; each student belongs to
> exactly one programme.

> 🎙️ Speaker note: Students who took IT 220 will recognise the bottom half. Make the point once, then stay in crow's foot for
> the rest of the course.

#### Concept 4 — From a Business Sentence to Cardinality `[EXAMPLE]` `[~6 min]`

[SLIDE] **Four questions, two directions, one confirmation.**

> **Deliver:** **Cardinality comes from business rules, not from guessing. For each relationship ask four questions — two in
> each direction: Can it have none? Can it have more than one? The answers are the min and max at each end. Then read the whole
> line back to a user to confirm it.** The procedure:
> - **Direction A→B:** "Can one A have no B?" (min) · "more than one B?" (max) — write at the **B end.**
> - **Direction B→A:** the same two questions — write at the **A end.**
> - **The overall type** — 1:1, 1:M or M:N — comes from the **two maximums.**
> - **Read it back:** "Each invoice is settled by zero or many payments" — does the accountant agree?

> 🖼️ Visual: `s24_cardinality_read.png` — **Reading one relationship in BOTH directions.** PROGRAMME (programme_code (id), name)
> on the left, STUDENT (student_id (id), name) on the right, joined by *enrols / belongs to* with `||` at PROGRAMME ("min 1, max
> 1") and `o<` at STUDENT ("min 0, max many"). A teal left-to-right arrow: **"Each PROGRAMME enrols ZERO or MANY students (read
> the symbol at STUDENT: o<)."** An amber right-to-left arrow: **"Each STUDENT belongs to EXACTLY ONE programme (read the symbol
> at PROGRAMME: ||)."**

- 🇳🇵 **Local example (walk through it):** The analyst asks Model College's accountant **four questions** about FEE_INVOICE and
  PAYMENT. *"Can an invoice have no payment?"* — yes, until paid (**min 0**). *"More than one?"* — yes, instalments (**max
  many**). *"Can a payment exist without an invoice?"* — never (**min 1**). *"Pay two invoices at once?"* — no, one receipt per
  invoice (**max 1**). Result: **FEE_INVOICE `||——o<` PAYMENT.**

> ❌ **Common misconception:** *"Most relationships are 1:M, so default every line to `||——o<`."*
> ✅ **Correction:** "Defaults **hide real rules:** making GUARDIAN optional (`o<`) lets students be admitted with **no emergency
> contact.** Ask all four questions for every line."

> 🎯 **Exam-ready answer:** "Cardinalities are derived from business rules by asking, in each direction, whether an instance may
> have none (minimum 0 or 1) and whether it may have more than one (maximum 1 or many). The answers are written at the far end
> of the line, the overall type (1:1, 1:M, M:N) follows from the two maximums, and the relationship is read back to users in
> sentences to confirm it."

> 🎙️ Speaker note: ~6 min. Then the six-relationship solved problem. Key terms: 1:1 · 1:M · M:N · business rule · read-back ·
> four questions.

**📊 Depth table — 1:1, 1:M and M:N — examples from the college and beyond**

| Type | Relationship | Why this maximum | Consequence if modelled wrongly |
|---|---|---|---|
| 1:1 | TEACHER coordinates PROGRAMME | One coordinator per programme | Two coordinators sign conflicting notices |
| 1:1 | STUDENT has LIBRARY_CARD | One active card each | Fines charged to wrong card |
| 1:M | PROGRAMME enrols STUDENT | Student is in one programme | Double-counted students in reports |
| 1:M | FEE_INVOICE is settled by PAYMENT | Instalments allowed | 2nd instalment can't be recorded |
| 1:M | STUDENT submits EXAM_FORM | One form per exam per student | Back-paper forms rejected |
| M:N | STUDENT takes COURSE | Many each way | Only one course per student storable |
| M:N | COURSE is prerequisite for COURSE | Many each way | Only one prerequisite storable |
| M:N | CUSTOMER buys PRODUCT (Daraz) | Many each way | Order history lost |

*ℹ️ The last column is the cost of choosing the wrong maximum: in every row a real case (a second instalment, a back-paper form, a second prerequisite) would simply be impossible to store.*

**📊 Depth table — Business sentence → cardinality symbols**

| Business sentence (from users) | Min | Max | Symbol at that end |
|---|---|---|---|
| 'A new programme may have no students yet' | 0 | many | o< at STUDENT |
| 'Every student must be in exactly one programme' | 1 | 1 | \|\| at PROGRAMME |
| 'Every student gives at least one guardian' | 1 | many | \|< at GUARDIAN |
| 'A teacher may coordinate one programme or none' | 0 | 1 | o\| at PROGRAMME |
| 'An unpaid invoice has no payments; some have 2–3' | 0 | many | o< at PAYMENT |
| 'Each payment is for exactly one invoice' | 1 | 1 | \|\| at FEE_INVOICE |

*ℹ️ Each business sentence fixes ONE end of ONE line. A full relationship needs two sentences — one per direction — which is why the table comes in pairs (rows 1–2 are PROGRAMME–STUDENT, rows 5–6 are FEE_INVOICE–PAYMENT).*

#### ✏️ SOLVED PROBLEM — Cardinalities for six college relationships `[EXAMPLE]` `[~8 min]`

[SLIDE] **Min/max at both ends, the symbols and the type — six relationships**

**Problem.** Give min/max at both ends, the crow's-foot symbols and the type (1:1, 1:M, M:N) for: **(a)** PROGRAMME–STUDENT
**(b)** STUDENT–GUARDIAN **(c)** STUDENT–COURSE **(d)** FEE_INVOICE–PAYMENT **(e)** TEACHER–PROGRAMME "coordinates" **(f)**
STUDENT–EXAM_FORM. Use Model College's rules.

**Steps.**
1. **(a)** Programme may have 0 students, many max → `o<` at STUDENT. Student in exactly 1 programme → `||` at PROGRAMME. **1:M.**
2. **(b)** Student lists ≥1 guardian → `|<` at GUARDIAN. Guardian record belongs to exactly 1 student → `||`. **1:M (mandatory both sides).**
3. **(c)** Fresher may have 0 courses yet, many later → `o<` at COURSE; new elective 0 students → `o<` at STUDENT. **M:N.**
4. **(d)** Unpaid invoice 0 payments, instalments many → `o<` at PAYMENT; payment for exactly 1 invoice → `||`. **1:M.**
5. **(e)** Each PROGRAMME has exactly 1 coordinator → `||` at the TEACHER end. A teacher coordinates 0 or 1 programme → `o|` at the PROGRAMME end. **1:1.**
6. **(f)** Student submits 0 forms before the first exam, many later → `o<` at EXAM_FORM; form from exactly 1 student → `||`. **1:M.**

**Worked answer.** (a) PROGRAMME `||——o<` STUDENT, 1:M · (b) STUDENT `||——|<` GUARDIAN, 1:M · (c) STUDENT `>o——o<` COURSE, M:N ·
(d) FEE_INVOICE `||——o<` PAYMENT, 1:M · (e) TEACHER `||——o|` PROGRAMME, 1:1 (each programme exactly one coordinator; a teacher
coordinates zero or one) · (f) STUDENT `||——o<` EXAM_FORM, 1:M.

> 🖼️ Visual: `s24_six_relationships.png` — six mini-diagrams in a 2 × 3 grid, each read at the FAR end: **(a)** PROGRAMME `||`
> —*enrols*— `o<` STUDENT: "a new programme may have 0 students; every student is in exactly 1". **(b)** STUDENT `||` —*has*—
> `|<` GUARDIAN: "every student lists ≥1 guardian; a guardian record belongs to 1 student". **(c)** STUDENT `o<` —*takes*— `o<`
> COURSE: "M:N — a fresher may have 0 courses yet; a new elective 0 students". **(d)** FEE_INVOICE `||` —*is settled by*— `o<`
> PAYMENT: "unpaid invoice = 0 payments; instalments = many; payment → 1 invoice". **(e)** TEACHER `||` —*coordinates*— `o|`
> PROGRAMME: "1:1 — each programme has exactly 1 coordinator; most teachers coordinate none". **(f)** STUDENT `||` —*submits*—
> `o<` EXAM_FORM: "0 forms before the first exam; each form is from exactly 1 student". Slide caption: *e.g. (e) each PROGRAMME
> has exactly one (`||`) coordinating TEACHER; a TEACHER coordinates zero or one (`o|`) PROGRAMME.*

> 🎙️ Speaker note: ~8 min. Make students write the four questions for (e) before revealing — it is the one most people get
> backwards because the `||` sits at the TEACHER end.

#### 🛠 ACTIVITY — "Four questions" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Ask the four cardinality questions for two more relationships**

> **Run it:** In pairs (3 min), ask the four cardinality questions for **TEACHER teaches COURSE** and **COURSE belongs to
> PROGRAMME.** Draw each with crow's-foot symbols and **read it back in two sentences.** Share (2 min).

> 🎙️ Speaker note: Expected answers — **TEACHER `||——o<` COURSE:** a teacher teaches 0..many courses (a new teacher may have
> none); each course has exactly 1 course teacher (college rule). **PROGRAMME `||——|<` COURSE:** a programme offers 1..many
> courses; each course belongs to exactly 1 programme. Accept **M:N for teaches** if students argue that several teachers share
> a course — then it needs ENROLMENT-style resolution (S25).

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** In crow's foot, the symbol touching the entity box shows the:
a) minimum  b) ✅ **maximum**  c) degree  d) identifier
*(Why: inner = maximum, outer = minimum.)*

**MCQ 2.** `o<` at the PAYMENT end of FEE_INVOICE–PAYMENT means each invoice has:
a) exactly one payment  b) one or many  c) ✅ **zero or many payments**  d) zero or one
*(Why: circle = minimum 0 (unpaid); crow's foot = maximum many (instalments).)*

**MCQ 3.** COURSE is prerequisite for COURSE is:
a) binary 1:1  b) ✅ **unary M:N**  c) ternary  d) unary 1:1
*(Why: one entity type (unary); a course can have many prerequisites and be one for many.)*

**MCQ 4.** Chen's (1,N) equals which crow's-foot pair?
a) `o<`  b) `||`  c) ✅ **`|<`**  d) `o|`
*(Why: minimum 1 = bar, maximum N = crow's foot.)*

**Discussion prompt:** *Should STUDENT–GUARDIAN be `o<` or `|<` at the guardian end? Who decides?*

> 🎙️ Speaker note: The business decides, not the analyst. Model College's rule is "every student gives at least one guardian" →
> `|<`. A university for adult learners might choose `o<`.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** cardinality becomes **NOT NULL, foreign keys and validation** in the real SIS. **One wrong circle**
lets a student enrol with no programme — or blocks a real instalment payment. In a Nepali bank the same symbol decides whether
an account can exist without a customer, or whether a customer may hold many accounts.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **A relationship is a named verb line between entity types;** read it in both directions.
2. **Degree = number of entity types:** unary (COURSE–COURSE), binary (PROGRAMME–STUDENT), ternary (STUDENT–COURSE–EXAM_TYPE).
3. **Cardinality = min (circle 0 / bar 1, outer) + max (bar 1 / crow's foot many, inner),** read at the FAR end; from four business questions.

**Next session (S25):** associative entities — resolving M:N, attributes on relationships, unary and ternary in practice, and the SIS walk-through.

---
---

# S25 — Associative Entities & the SIS Walk-through
**Unit 5 lecture hour 10 of 12 (Part B session 4 of 6) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **Where do "semester" and "year" live?**

> **Deliver (≈2 min):** "Sita took **IT 242 in the 5th semester of 2083** — and failed, so she takes it **again in 2084.** Where
> do 'semester' and 'year' live? **Not in STUDENT** — she has many. **Not in COURSE** — it has many students. They belong to the
> **RELATIONSHIP itself.** Today that relationship grows into an entity of its own: **ENROLMENT.**"
>
> **Let them try first (≈3 min):** Before revealing, ask pairs to place "semester" and "year" on yesterday's STUDENT `>o——o<`
> COURSE line. Most will put them in STUDENT; ask, "then where does her *second* attempt go?" Land the agenda: **associative
> entities → how cardinalities move → unary and ternary in practice → three solved problems → the SIS walk-through.**

> 🎙️ Speaker note: OPENING HOOK [~5 min]. Let students try to place 'semester' before revealing.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Associative Entities `[THEORY]` `[~9 min]`

[SLIDE] **Facts about the pairing live in the pairing.**

> **Deliver:** **An associative entity (gerund) is a relationship that the modeller turns into an entity type because it has
> attributes of its own or takes part in other relationships. It links the original entities through two (or three) 1:M
> relationships. ENROLMENT is the associative entity for STUDENT takes COURSE.** Then four points:
> - **Attributes that describe the LINK** (semester, year, grade) **can't sit in either end entity.**
> - **Drawn as a box (VG: rounded corners) with crow's feet pointing AT it from both sides.**
> - **Its identifier** is usually the parents' identifiers plus any extras, or a surrogate (enrolment_id).
> - **Unit 6 preview:** every M:N relationship becomes a separate table anyway — the associative entity just makes that visible
>   now, with its facts.

> 🖼️ Visual: `s25_mn_resolve.png` — **BEFORE (red heading): M:N relationship — where would 'semester' and 'year' live?** STUDENT
> (student_id (id), name) and COURSE (course_code (id), title) joined by one line *takes (semester? year?)* with `o<` at both
> ends. A grey arrow: *resolve with an ASSOCIATIVE ENTITY.* **AFTER (teal heading): two 1:M relationships; the 'many' ends point
> AT the associative entity.** STUDENT —*has*— **ENROLMENT** (teal rounded box: semester, year, grade (optional)) —*is for*—
> COURSE, with `||` at STUDENT, `o<` at ENROLMENT on both lines, and `||` at COURSE. Footer: *identifier = student + course +
> semester + year.*

- 🇳🇵 **Local example (walk through it):** In the SIS, **STUDENT `>o——o<` COURSE becomes STUDENT `||——o<` ENROLMENT `>o——||`
  COURSE.** Each ENROLMENT row is one student in one course in one semester-year: **10234 · IT 242 · 5 · 2083 · grade F,** then
  **10234 · IT 242 · 5 · 2084 · grade B.** Both attempts are kept — **impossible with a plain M:N line.**

> ❌ **Common misconception:** *"Just add semester to STUDENT."*
> ✅ **Correction — say it out loud:** "A student takes many courses over many semesters, so STUDENT would need semester1,
> semester2… — a **repeating group.** The fact describes the **pairing,** so it belongs on the **associative entity.**"

> 🎯 **Exam-ready answer:** "An associative entity (gerund) is an entity type that associates the instances of one or more entity
> types and contains attributes peculiar to that association. A many-to-many relationship is converted into one when it has its
> own attributes, its own meaning to users, or participates in other relationships. The M:N becomes two 1:M relationships with
> the 'many' ends at the associative entity, e.g. STUDENT ||——o< ENROLMENT >o——|| COURSE."

> 🎙️ Speaker note: ~9 min. Build the 'after' picture live from the 'before'. Key terms: associative entity · gerund · M:N
> resolution · relationship attribute · composite identifier.

**📊 Depth table — M:N relationship vs associative entity**

| Dimension | Plain M:N relationship | Associative entity |
|---|---|---|
| Drawn as | One line, crow's feet at both ends | Box with two 1:M lines pointing at it |
| Can hold attributes? | Not in VG crow's foot | Yes (semester, year, grade) |
| Can relate to others? | No | Yes (e.g. MARKS could link to ENROLMENT) |
| Cardinality | many — many | each parent 1 — many associative |
| When enough | No facts about the pairing | Facts about the pairing exist |
| SIS example | COURSE is prerequisite for COURSE | ENROLMENT (student, course, semester, year) |

*ℹ️ The decisive rows are "Can hold attributes?" and "Can relate to others?" — a plain M:N line can do neither in VG crow's foot, which is why a pairing with facts must become a box.*

**📊 Depth table — When to convert a relationship to an associative entity (VG's four tests)**

| Test | Question | ENROLMENT | PREREQUISITE (no min grade) |
|---|---|---|---|
| 1 Many–many | Are the relationship's ends all 'many'? | Yes | Yes |
| 2 Own meaning | Do users talk about it as a thing? | Yes — 'my enrolment' | Not really |
| 3 Own attributes | Does it have attributes besides the link? | Yes — semester, year | No |
| 4 Own relationships | Does it relate to other entities? | Could (marks, attendance) | No |
| Decision |  | ➜ Associative entity | ➜ Keep as relationship |

*ℹ️ One 'yes' to tests 3 or 4 is usually enough to convert. If later the college adds 'minimum grade required', PREREQUISITE becomes an associative entity too.*

**📊 Depth table — Associative entities in the college and beyond**

| Pairing (M:N) | Associative entity | Its own attributes | Benefit |
|---|---|---|---|
| STUDENT – COURSE | ENROLMENT | semester, year, grade | Repeat attempts tracked |
| COURSE – COURSE | PREREQUISITE | min_grade | Registration blocks unready students |
| TEACHER – COURSE (if shared) | TEACHING_ASSIGNMENT | semester, section, hours | Workload per semester |
| STUDENT – SCHOLARSHIP | AWARD | amount, year, approved_by | Who got how much, when |
| CUSTOMER – PRODUCT (Daraz) | ORDER_LINE | quantity, price | Correct invoices |
| PATIENT – DOCTOR (hospital) | APPOINTMENT | date, time, fee | No double bookings |
| MEMBER – LOAN SCHEME (cooperative) | LOAN_ACCOUNT | principal, rate, start | Interest computed per loan |

*ℹ️ Every row has the same shape — two "many" sides plus facts that belong to the pairing. Appointments, order lines and loan accounts are associative entities students already use in daily life.*

#### Concept 2 — How Cardinalities Move When You Resolve M:N `[EXAMPLE]` `[~5 min]`

[SLIDE] **Crow's feet point INTO the associative entity; bars stay on the parents.**

> **Deliver:** **When an M:N line becomes an associative entity, the "many" ends move to point at the new entity, and each
> parent end becomes exactly-one (`||`): each enrolment belongs to one student and one course. The old minimums stay on the
> associative side: a student may still have zero enrolments.** Walk it on the board in four lines:
> - **Before:** STUDENT `>o——o<` COURSE (each side 0..many).
> - **After, STUDENT side:** STUDENT `||——o<` ENROLMENT (a student has 0..many enrolments).
> - **After, COURSE side:** ENROLMENT `>o——||` COURSE (each enrolment is for exactly one course).
> - **Check:** every instance of the associative entity needs **ALL its parents** — mandatory one on each.

- 🇳🇵 **Local example (walk through it):** **Bikash (10235)** has registered for nothing yet in his first week, so he has **zero
  ENROLMENT rows** — the `o<` minimum survives on the associative side. But an ENROLMENT row like **"10235 · IT 105 · 1 ·
  2083"** can never exist without **both Bikash and IT 105** — hence `||` at both parents.

> ❌ **Common misconception:** *"Keep the circles at the parent ends after resolving."*
> ✅ **Correction:** "An enrolment for no student, or for no course, is meaningless. **The parent ends of an associative entity
> are always mandatory-one (`||`);** optionality moves to the crow's-foot ends."

> 🎯 **Exam-ready answer:** "To resolve an M:N relationship, the relationship becomes an associative entity linked to each
> original entity by a one-to-many relationship. The maximum 'many' and the original minimum (0 or 1) are placed at the
> associative-entity end of each new line, while each original entity end becomes mandatory one (||), because every associative
> instance must relate to exactly one instance of each parent."

> 🎙️ Speaker note: ~5 min. Do the before/after table on the board. Key terms: resolve M:N · associative entity · mandatory one ·
> cardinality transfer.

**📊 Depth table — Before and after resolving STUDENT takes COURSE**

| End | Before (M:N) | After (via ENROLMENT) | Reads as |
|---|---|---|---|
| At COURSE (from STUDENT) | o< courses | o< enrolments at ENROLMENT | A student has 0..many enrolments |
| At STUDENT (from COURSE) | o< students | o< enrolments at ENROLMENT | A course has 0..many enrolments |
| At STUDENT (from ENROLMENT) | — | \|\| at STUDENT | Each enrolment is for exactly 1 student |
| At COURSE (from ENROLMENT) | — | \|\| at COURSE | Each enrolment is for exactly 1 course |

*ℹ️ Read the table top to bottom: the two old "o< courses / o< students" ends both become "o< enrolments" at ENROLMENT, and two brand-new ends appear — "||" at STUDENT and "||" at COURSE — that did not exist before.*

#### Concept 3 — Unary and Ternary Relationships in Practice `[THEORY]` `[~8 min]`

[SLIDE] **One fact, three parents → one associative entity.**

> **Deliver:** **A unary relationship links an entity type to itself; draw the line looping back to the same box. A ternary
> relationship records one fact that needs three entity types at once; draw it as an associative entity with three 1:M lines. A
> ternary cannot be replaced by three binaries without losing meaning.** Examples:
> - **Unary 1:M:** TEACHER *mentors* TEACHER (one senior mentors many juniors).
> - **Unary M:N:** COURSE *is prerequisite for* COURSE — becomes **PREREQUISITE** if it gains min_grade.
> - **Ternary:** **MARKS = (student, course, exam_type, marks)** — exactly the case-bible MARKS.
> - **Three binaries** (student–course, course–exam, student–exam) **can't say WHICH mark belongs to which combination.**

> 🖼️ Visual: `s25_ternary_marks.png` — two panels. **(a) ternary relationship:** STUDENT, COURSE and EXAM_TYPE boxes all joined
> to one diamond *records marks*, with the attribute *marks* beside it; caption "one fact needs all THREE at once". **(b) as
> associative entity MARKS:** STUDENT (student_id (id)), COURSE (course_code (id)) and EXAM_TYPE (exam_type (id), weight), each
> joined to the teal rounded box **MARKS** (marks) with `||` at the parent and `o<` at MARKS; footer "identifier = student +
> course + exam_type (matches MARKS in the case bible)".

- 🇳🇵 **Local example (walk through it):** Model College records marks for each course in **1st internal, 2nd internal, pre-board
  and board** exams. **"Sita · IT 242 · board · 68" is ONE fact needing all three.** Modelled as three binaries, the SIS would
  know Sita took IT 242 and Sita sat the board exam — but **not that 68 was her board mark in IT 242** rather than in IT 230.

> ❌ **Common misconception:** *"A ternary is just three binary relationships drawn together."*
> ✅ **Correction:** "Splitting it **loses which combination a value belongs to.** Use a ternary (associative entity with three
> parents) whenever **one attribute (marks) depends on all three entities at once.**"

> 🎯 **Exam-ready answer:** "A unary relationship associates instances of a single entity type (e.g. COURSE is prerequisite for
> COURSE) and may be 1:1, 1:M or M:N. A ternary relationship is a simultaneous association among instances of three entity types
> (STUDENT, COURSE, EXAM_TYPE for marks); it is best drawn as an associative entity with three one-to-many relationships, and it
> is not equivalent to three binary relationships, which would lose information."

> 🎙️ Speaker note: ~8 min. Show the three-binary failure with the table. Key terms: unary · recursive · ternary · associative
> entity · information loss.

**📊 Depth table — Ternary relationship vs three binary relationships**

| Question | Ternary MARKS (student, course, exam_type) | Three separate binaries |
|---|---|---|
| Can we store 'Sita, IT 242, board, 68'? | Yes — one row | Only as three disconnected pairs |
| Which exam was 68 for? | Known | Lost — Sita took IT 242 in 3 exams |
| Which course was 68 in? | Known | Lost — board exam has 6 courses |
| Can we list all board-exam marks of a course? | Yes | Only by guessing |
| Identifier | student + course + exam_type | No single row holds the fact |
| Verdict | ✅ Correct | ✗ Information loss |

*ℹ️ Every "Lost" cell is a question the exam section asks on result day. Only the ternary keeps the three facts together in one row, so only the ternary can answer them.*

#### ✏️ SOLVED PROBLEM 1 — Resolve STUDENT–COURSE with ENROLMENT `[EXAMPLE]` `[~5 min]`

[SLIDE] **Repeat attempts, semester and year — model STUDENT takes COURSE correctly**

**Problem.** Model College needs to record which **semester and year** each student took each course, **including repeats after
failing,** and later the **grade.** Model STUDENT takes COURSE correctly.

**Steps.**
1. **Check the maximums:** a student takes many courses; a course has many students → **M:N.**
2. **Ask where "semester", "year", "grade" belong:** not STUDENT, not COURSE → **the relationship.**
3. **Apply VG's tests:** own attributes (yes), own meaning ("my enrolment", yes) → **associative entity ENROLMENT.**
4. **Draw STUDENT `||——o<` ENROLMENT `>o——||` COURSE;** parent ends mandatory one.
5. **Identifier:** student + course + semester + year (repeats differ by year), or surrogate enrolment_id.

**Worked answer.** **ENROLMENT (semester, year, grade-optional),** identified by **student_id + course_code + semester + year.**
STUDENT `||——o<` ENROLMENT: a student has 0..many enrolments. ENROLMENT `>o——||` COURSE: a course has 0..many enrolments; each
enrolment is for exactly one course. **Sita's two IT 242 attempts are two rows.** (Diagram: `s25_mn_resolve.png`, described in
Concept 1.)

> 🎙️ Speaker note: ~5 min. Ask why "year" must be in the identifier — without it, Sita's 2084 repeat would collide with her 2083
> attempt.

#### ✏️ SOLVED PROBLEM 2 — A unary relationship: course prerequisites `[EXAMPLE]` `[~4 min]`

[SLIDE] **One entity type, many-to-many, then an attribute arrives**

**Problem.** The BIM curriculum says some courses need others first, e.g. **IT 220 DBMS before IT 242** (illustrative). A course
may need several earlier courses, and one course may be needed by several later ones. Later the college wants a **minimum grade
(e.g. C).** Model it.

**Steps.**
1. **Only one entity type is involved (COURSE) → unary.**
2. A course can have many prerequisites, and be a prerequisite for many → **M:N,** both minimums 0 (most courses have none).
3. **Draw COURSE `>o——o<` COURSE as a loop** labelled "is prerequisite for".
4. **When min_grade is added it is a fact about the PAIR → convert to associative entity PREREQUISITE.**
5. **PREREQUISITE has two 1:M lines to COURSE:** "requires" and "is required by"; identifier = course + required course.

**Worked answer.** **Without attributes:** unary M:N loop on COURSE (`o<` both ends). **With min_grade:**
PREREQUISITE(min_grade) linked twice to COURSE — COURSE `||——o<` PREREQUISITE (*requires*) and COURSE `||——o<` PREREQUISITE (*is
required by*). Row: **IT 242 requires IT 220, min_grade C.**

> 🖼️ Visual: `s25_unary_prereq.png` — **(a) unary M:N as a relationship:** one COURSE box (course_code (id), title, credit) with
> a line looping from its right side back into its bottom, `o<` at both ends, labelled *is prerequisite for*; caption "no
> attributes of its own → may stay a relationship". **(b) same, as an associative entity:** COURSE (course_code (id), title,
> credit) joined TWICE to the teal rounded box **PREREQUISITE** (min_grade (e.g. C)) — once by *is required by* and once by
> *requires* — each line with `||` at COURSE and `o<` at PREREQUISITE; caption "gets an attribute (min_grade) → becomes an
> associative entity · row: IT 242 requires IT 220 with min_grade C". Slide caption: *Left: enough while there are no facts
> about the pair. Right: needed once min_grade is recorded.*

> 🎙️ Speaker note: ~4 min. The capstone (S27) keeps the plain loop because Model College does not yet record min_grade — the
> right-hand version is ready for when it does.

#### ✏️ SOLVED PROBLEM 3 — A ternary relationship: MARKS `[EXAMPLE]` `[~5 min]`

[SLIDE] **Store "Sita scored 68 in IT 242 in the board exam" once and unambiguously**

**Problem.** Model College keeps marks for **every student, in every course, in every exam type** (internal 1, internal 2,
pre-board, board). Exam types have a **name and a weight.** Model it so *"Sita scored 68 in IT 242 in the board exam"* is stored
**once and unambiguously.**

**Steps.**
1. **Find the entity types the fact needs:** STUDENT, COURSE and the kind of exam → add **EXAM_TYPE** (exam_type, name, weight).
2. **The mark depends on all three at once → ternary, degree 3.**
3. **Test with three binaries:** they lose which course/exam a mark belongs to → **reject.**
4. **Draw MARKS as an associative entity** with attribute marks and three 1:M lines; each parent end `||`, MARKS end `o<`.
5. **Identifier = student + course + exam_type** (matches MARKS in the case bible).

**Worked answer.** **MARKS (marks)** associates STUDENT, COURSE and EXAM_TYPE: STUDENT `||——o<` MARKS, COURSE `||——o<` MARKS,
EXAM_TYPE `||——o<` MARKS. Identifier **student_id + course_code + exam_type.** **Business rule (S26) still needed:** a mark is
accepted only if the student is enrolled in that course.

> 🖼️ Visual: `s25_ternary_marks.png` (described in Concept 3). Slide caption: *Crow's foot normally draws a ternary as an
> associative entity (right); the diamond (left) is the general E-R idea.*

> 🎙️ Speaker note: ~5 min. EXAM_TYPE is the one entity this unit adds to the case bible — make sure students note it; Units 6
> and 8 use it.

#### 🗺️ SIS WALK-THROUGH — the academic side `[EXAMPLE]`

[SLIDE] **SIS walk-through (1/2) — the academic side**

> 🖼️ Visual: `s25_sis_academic.png` — **SIS walk-through — the academic side (crow's foot, all cardinalities).** Entities and
> attributes: **TEACHER** (teacher_id (id), name, department) · **PROGRAMME** (programme_code (id), name, years) · **GUARDIAN**
> (guardian_id (id), name, phone, relation) · **COURSE** (course_code (id), title, credit, semester) · **ENROLMENT** (teal,
> associative: semester, year) · **STUDENT** (student_id (id), name, dob, {phone}, address). Lines, each read both ways:
> - **TEACHER `||——o|` PROGRAMME, *coordinates*:** a teacher coordinates zero or one programme; a programme has exactly one
>   coordinating teacher (1:1).
> - **TEACHER `||——o<` COURSE, *teaches*:** a teacher teaches zero or many courses; a course is taught by exactly one teacher
>   (1:M).
> - **PROGRAMME `||——|<` COURSE, *offers*:** a programme offers one or many courses; a course belongs to exactly one programme
>   (1:M).
> - **PROGRAMME `||——o<` STUDENT, *enrols*:** a programme enrols zero or many students; a student is in exactly one programme
>   (1:M).
> - **STUDENT `||——|<` GUARDIAN, *has*:** a student has one or many guardians; a guardian record is for exactly one student
>   (1:M).
> - **COURSE `||——o<` ENROLMENT `>o——||` STUDENT:** a course has zero or many enrolments, a student has zero or many enrolments;
>   each enrolment is for exactly one course and one student (M:N resolved).
> - **COURSE `>o——o<` COURSE, *is prerequisite for*:** a loop on COURSE — a course requires zero or many courses and is required
>   by zero or many (unary M:N).
>
> Slide caption: *TEACHER coordinates PROGRAMME (1:1) and teaches COURSE (1:M); PROGRAMME offers COURSE and enrols STUDENT;
> STUDENT has GUARDIAN; ENROLMENT resolves STUDENT–COURSE; COURSE prerequisite loop.*

> **Deliver:** Read the diagram aloud, line by line, **both ways** — exactly as the table below does. This is the habit the
> analyst uses in a review meeting with the IT coordinator: every line must produce two sentences that a non-technical person
> can agree or disagree with.

**📊 Depth table — Reading the academic model aloud — every line, both ways**

| Relationship | Forward reading | Backward reading |
|---|---|---|
| TEACHER coordinates PROGRAMME | A teacher coordinates 0 or 1 programme | A programme has exactly 1 coordinator |
| TEACHER teaches COURSE | A teacher teaches 0..many courses | A course is taught by exactly 1 teacher |
| PROGRAMME offers COURSE | A programme offers 1..many courses | A course belongs to exactly 1 programme |
| PROGRAMME enrols STUDENT | A programme enrols 0..many students | A student is in exactly 1 programme |
| STUDENT has GUARDIAN | A student has 1..many guardians | A guardian record is for exactly 1 student |
| STUDENT–ENROLMENT–COURSE | A student has 0..many enrolments | A course has 0..many enrolments |
| COURSE prerequisite COURSE | A course requires 0..many courses | A course is required by 0..many |

*ℹ️ Seven lines, fourteen sentences. If any sentence sounds wrong to the IT coordinator, the symbol at that end of the line is wrong — fix the diagram, not the sentence.*

#### 🛠 ACTIVITY — "Find the hidden associative entity" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Scholarships: M:N? Which facts belong to the pairing?**

> **Run it:** In pairs (3 min): *a student can receive several scholarships (merit, Dalit, sports) over the years; each
> scholarship type is given to many students; the college records amount and year of each award.* **Is it M:N? Which attributes
> belong to the pairing? Draw the associative entity with cardinalities.** Share (2 min).

> 🎙️ Speaker note: Expected answer — STUDENT `>o——o<` SCHOLARSHIP is M:N with attributes amount and year on the pairing →
> **associative entity AWARD:** STUDENT `||——o<` AWARD `>o——||` SCHOLARSHIP. Identifier: student + scholarship + year (or
> award_id).

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** "semester" and "year" in STUDENT takes COURSE belong to:
a) STUDENT  b) COURSE  c) ✅ **the associative entity ENROLMENT**  d) PROGRAMME
*(Why: they describe the pairing, not either end.)*

**MCQ 2.** After resolving M:N, the parent ends of the new lines are:
a) `o<`  b) ✅ **`||` (exactly one)**  c) `o|`  d) `|<`
*(Why: every enrolment needs exactly one student and exactly one course.)*

**MCQ 3.** Why can't three binaries replace the ternary MARKS?
a) too many lines  b) ✅ **they lose which student-course-exam combination a mark belongs to**  c) Chen forbids it  d) they can
*(Why: the mark depends on all three at once; split pairs cannot reunite them.)*

**Discussion prompt:** *Should MARKS link to ENROLMENT instead of directly to STUDENT and COURSE? What would that guarantee?*

> 🎙️ Speaker note: Linking MARKS to ENROLMENT would guarantee structurally that marks exist only for enrolled courses — the same
> rule S26 writes as a triggering operation. The case-bible model keeps the three direct parents and enforces the rule beside
> the diagram.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** every Nepali system that tracks **"who did what, when"** — hospital appointments, Daraz order lines,
cooperative loan accounts, college enrolments — is built on **associative entities.** When you see a screen with two dropdowns
(patient + doctor, student + course) plus a date, you are looking at one.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **An associative entity turns a relationship with its own facts into a box;** crow's feet point at it, parents get `||`.
2. **Convert when the relationship has attributes, its own meaning, or its own relationships** (ENROLMENT yes, bare prerequisite no).
3. **Unary = loop on one box; ternary = one fact needing three parents (MARKS)** — never three binaries.

**Next session (S26):** supertypes and subtypes, and business rules — integrity, domains and triggering operations.

---
---

# S26 — Supertypes, Subtypes & Business Rules
**Unit 5 lecture hour 11 of 12 (Part B session 5 of 6) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **Three kinds of payment, one box — and a payment for an invoice that doesn't exist**

> **Deliver (≈2 min):** "Model College's payments come in **three kinds**: **cash** (receipt book number, who received it),
> **eSewa/Khalti** (wallet transaction reference), and **bank deposit** (bank, voucher number). One PAYMENT box with every
> column leaves **two-thirds empty on every row.** And what stops someone entering a payment for invoice **INV-999** that **does
> not exist?**"
>
> **Quick reaction (≈3 min):** Ask, "Which columns would be empty on a cash payment?" (wallet, txn_ref, bank_name, voucher_no).
> Then: "Who should stop INV-999 — the clerk, the screen, or the database?" Land the agenda: **supertype/subtype → completeness
> & disjointness → business rules → integrity, domains, triggers.**

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Supertypes & Subtypes `[THEORY]` `[~8 min]`

[SLIDE] **Common stuff goes up; special stuff goes down.**

> **Deliver:** **A subtype is a subgroup of an entity type that has attributes or relationships of its own; the general entity
> type is the supertype. Shared attributes stay in the supertype; each subtype holds only what is unique to it, and inherits
> everything from the supertype.** Then:
> - **Use subtypes when some instances have extra attributes or relationships others don't.**
> - **PAYMENT (amount, paid_on, method) → CASH_PAYMENT, ONLINE_PAYMENT, BANK_DEPOSIT.**
> - **Generalisation** = spot common features and create the supertype (**bottom-up**).
> - **Specialisation** = split a supertype into subtypes (**top-down**).
>
> Both arrive at the same picture; they differ only in which direction the analyst was travelling.

> 🖼️ Visual: `s26_payment_subtypes.png` — **Supertype / subtypes — PAYMENT (total, disjoint).** At the top, **PAYMENT**
> (payment_id (id), amount, paid_on, method). A **double line** runs down to a circle marked **d**, labelled *discriminator:
> method*. From the circle, lines go to three subtypes, each labelled with its discriminator value: **CASH_PAYMENT**
> (receipt_book_no, received_by) ← *"cash"* · **ONLINE_PAYMENT** (wallet (eSewa/Khalti), txn_ref) ← *"eSewa" | "Khalti"* ·
> **BANK_DEPOSIT** (bank_name, voucher_no) ← *"bank"*. Footer: *shared attributes stay in the SUPERTYPE; each subtype holds only
> what is unique to it · double line = TOTAL (every payment is one of these) · d = DISJOINT (only one of them).*

- 🇳🇵 **Local example (walk through it):** The SIS stores every payment in **PAYMENT (payment_id, amount, paid_on, method).** A
  **cash** payment also has **receipt_book_no and received_by**; an **eSewa or Khalti** payment has **wallet and txn_ref**; a
  **bank deposit** has **bank_name and voucher_no.** These go into **CASH_PAYMENT, ONLINE_PAYMENT and BANK_DEPOSIT,** each
  **inheriting** payment_id and amount.

> ❌ **Common misconception:** *"Make a subtype for every category value."*
> ✅ **Correction — say it out loud:** "Subtypes are only worth it when the groups have **DIFFERENT attributes or
> relationships.** BIM/BBA/BBS are **instances** of PROGRAMME, and male/female is just an **attribute value.**"

> 🎯 **Exam-ready answer:** "A supertype is a generic entity type that has a relationship with one or more subtypes; a subtype is
> a subgrouping of the entities in an entity type that is meaningful to the organisation and has attributes or relationships
> distinct from other subgroups. Subtypes inherit all attributes and relationships of the supertype. Generalisation creates a
> supertype from similar entity types; specialisation creates subtypes from a supertype."

> 🎙️ Speaker note: ~8 min. Ask: what attribute would be empty on a cash payment in one big table? Key terms: supertype · subtype
> · inheritance · generalisation · specialisation.

**📊 Depth table — Generalisation vs specialisation**

| Dimension | Generalisation | Specialisation |
|---|---|---|
| Direction | Bottom-up: many types → one supertype | Top-down: one type → subtypes |
| Trigger | Several entity types share attributes | Some instances have unique attributes |
| SIS example | STUDENT, TEACHER, STAFF all have name, dob, phone → PERSON | PAYMENT → CASH / ONLINE / BANK_DEPOSIT |
| Other Nepal example | SAVINGS, FIXED accounts → ACCOUNT | VEHICLE → BUS / TRUCK / BIKE (DoTM) |
| Result | Supertype with shared attributes | Subtypes with unique attributes |

*ℹ️ Generalisation and specialisation are two routes to the same supertype/subtype picture. The question is only where you started: from several similar boxes (generalise up) or from one box with uneven instances (specialise down).*

**📊 Depth table — When is a subtype worth drawing?**

| Candidate | Unique attributes or relationships? | Decision | Benefit / cost avoided |
|---|---|---|---|
| PAYMENT → CASH / ONLINE / BANK | Yes: receipt book vs txn_ref vs voucher | Subtypes | No empty columns; right checks |
| PERSON → STUDENT / TEACHER / STAFF | Yes: programme vs department vs post | Subtypes | Shared contact data once |
| COURSE → LAB / THEORY | Lab: lab room, practical marks | Subtypes | Lab scheduling possible |
| STUDENT → MALE / FEMALE | No unique attributes | ✗ Just an attribute (gender) | Avoid pointless boxes |
| FEE_INVOICE → REGULAR / BACK-PAPER | Back-paper: course list, separate fee | Subtypes | Back-paper fee rule enforced |
| PROGRAMME → BIM / BBA / BBS | No unique attributes | ✗ Just instances | Avoid confusing types with rows |

*ℹ️ The test is in the second column: unique attributes or relationships → subtypes; none → it is just an attribute value (gender) or just instances (BIM/BBA/BBS). Drawing pointless boxes costs screens and confusion.*

#### Concept 2 — Completeness, Disjointness & the Discriminator `[THEORY]` `[~8 min]`

[SLIDE] **Double line = everyone must belong; d = only one; o = may be several.**

> **Deliver:** **Two constraints describe a supertype/subtype hierarchy. Completeness: must every supertype instance be in some
> subtype (total — double line) or not (partial — single line)? Disjointness: can an instance be in only one subtype (disjoint —
> d) or several (overlap — o)? A subtype discriminator attribute says which.** One example of each:
> - **Total:** every PAYMENT is cash, online or bank. **Partial:** a peon is STAFF but neither ACCOUNTANT nor LIBRARIAN.
> - **Disjoint:** a payment can't be cash AND online. **Overlap:** the accountant can also be a STUDENT.
> - **Disjoint discriminator:** one attribute with one value (method = "cash").
> - **Overlap discriminator:** a set of yes/no flags (is_student, is_teacher, is_staff).

> 🖼️ Visual: `s26_constraint_grid.png` — a 2 × 2 grid, each quadrant a supertype with two subtypes: **TOTAL + DISJOINT** —
> PAYMENT → CASH_PAYMENT / ONLINE_PAYMENT, double line, **d**: "every payment is exactly ONE kind". **PARTIAL + DISJOINT** —
> STAFF → ACCOUNTANT / LIBRARIAN, single line, **d**: "a peon or guard is neither — and none is both". **TOTAL + OVERLAP** —
> PERSON → STUDENT / TEACHER, double line, **o**: "everyone is ≥1 kind; a teacher may also study". **PARTIAL + OVERLAP** —
> COURSE → LAB_COURSE / ONLINE_COURSE, single line, **o**: "many courses are neither; some are both".

- 🇳🇵 **Local example (walk through it):** For PAYMENT the accountant confirms: every payment is cash, online (eSewa/Khalti) or
  bank (**TOTAL — double line**), and never two at once (**DISJOINT — d**). The **discriminator is method:** "cash" →
  CASH_PAYMENT, "eSewa" or "Khalti" → ONLINE_PAYMENT, "bank" → BANK_DEPOSIT. **A new value "cheque" would be rejected until the
  model changes.**

> ❌ **Common misconception:** *"Total means disjoint" (or "partial means overlap").*
> ✅ **Correction:** "They are **independent:** completeness asks *'must it belong to a subtype?'*, disjointness asks *'may it
> belong to more than one?'*. **All four combinations occur** (see the grid)."

> 🎯 **Exam-ready answer:** "The completeness constraint states whether a supertype instance must also be an instance of at least
> one subtype (total specialisation, double line) or need not be (partial specialisation, single line). The disjointness
> constraint states whether an instance may be in only one subtype (disjoint rule, d) or in more than one (overlap rule, o). A
> subtype discriminator is an attribute of the supertype whose values determine the subtype(s): a single attribute for disjoint,
> a composite of flags for overlap."

> 🎙️ Speaker note: ~8 min. Walk all four quadrants of the grid. Key terms: completeness · total / partial specialisation ·
> disjointness · disjoint / overlap · subtype discriminator.

**📊 Depth table — Total vs partial specialisation**

| Dimension | Total specialisation | Partial specialisation |
|---|---|---|
| Rule | Every supertype instance is in ≥1 subtype | Some instances belong to no subtype |
| Notation (VG) | Double line from supertype to circle | Single line |
| SIS example | PAYMENT → cash / online / bank | STAFF → ACCOUNTANT / LIBRARIAN (peon: neither) |
| Other example | VEHICLE → private / public (DoTM) | CUSTOMER → VIP (most are not VIP) |
| If wrongly total | — | Peon can't be stored as staff |
| If wrongly partial | Payments with no kind slip in | — |

*ℹ️ The two "If wrongly…" rows show the cost of a wrong choice in each direction: wrongly total blocks a real case (the peon), wrongly partial lets in an impossible one (a payment of no kind).*

**📊 Depth table — Disjoint vs overlap**

| Dimension | Disjoint (d) | Overlap (o) |
|---|---|---|
| Rule | An instance is in at most ONE subtype | An instance may be in SEVERAL subtypes |
| Discriminator | Single attribute, one value | Composite of yes/no flags |
| SIS example | PAYMENT: method = cash \| eSewa/Khalti \| bank | PERSON: is_student, is_teacher, is_staff |
| Real case | One receipt is either cash or online | Accountant who studies evening BBS |
| If wrongly disjoint | — | Staff-student must be entered twice |
| If wrongly overlap | Payment counted as both cash and eSewa | — |

*ℹ️ Notice the discriminator row: disjoint needs one attribute with one value; overlap needs a flag per subtype, because one person can be "Y" on several flags at once.*

**📊 Depth table — The four combinations — with consequences**

| Supertype → subtypes | Completeness | Disjointness | Why / consequence |
|---|---|---|---|
| PAYMENT → CASH / ONLINE / BANK | Total | Disjoint | Every payment exactly one kind — reconciliation works |
| PERSON → STUDENT / TEACHER / STAFF | Total | Overlap | Teacher doing MBA stored once |
| STAFF → ACCOUNTANT / LIBRARIAN | Partial | Disjoint | Peon, guard: neither — still staff |
| COURSE → LAB_COURSE / ONLINE_COURSE | Partial | Overlap | Some courses both, many neither |
| FEE_INVOICE → REGULAR / BACK_PAPER | Total | Disjoint | Back-paper fee rule applies cleanly |
| ACCOUNT → SAVINGS / CURRENT (bank) | Total | Disjoint | Interest rules by account type |
| PATIENT → INPATIENT / OUTPATIENT | Total | Overlap | OPD patient later admitted |

*ℹ️ All four combinations appear at least once (PAYMENT total-disjoint, PERSON total-overlap, STAFF partial-disjoint, COURSE partial-overlap) — proof that completeness and disjointness are independent choices.*

#### ✏️ SOLVED PROBLEM 1 — PERSON → STUDENT / TEACHER / STAFF `[EXAMPLE]` `[~6 min]`

[SLIDE] **Draw the hierarchy with constraints and discriminator**

**Problem.** The SIS stores students, teachers and non-teaching staff. All have **name, dob, phone, address.** Students have a
**programme and TU registration**; teachers a **department and qualification**; staff a **post and section.** The **accountant
studies evening BBS;** two teachers do an **MBA at the college.** Guardians are kept in their own GUARDIAN entity. Draw the
hierarchy with constraints and discriminator.

**Steps.**
1. **Shared attributes** (name, dob, phone, address) → **supertype PERSON** with identifier person_id.
2. **Unique attributes → subtypes** STUDENT (programme via relationship, TU reg.), TEACHER (department, qualification), STAFF (post, section).
3. **Completeness:** is every PERSON stored at least one of the three? Guardians live in GUARDIAN, so yes → **TOTAL (double line).**
4. **Disjointness:** the accountant is STAFF and STUDENT; MBA teachers are TEACHER and STUDENT → **OVERLAP (o).**
5. **Overlap needs a composite discriminator:** is_student, is_teacher, is_staff (Y/N each).

**Worked answer.** **PERSON (person_id, name, dob, phone, address) → STUDENT, TEACHER, STAFF** with **total specialisation
(double line)** and **overlap rule (o).** Discriminator: flags **is_student, is_teacher, is_staff.** Contact details are stored
**once** even for the staff-student. (The capstone keeps STUDENT and TEACHER as plain entities to match the case bible — this
hierarchy is the refinement.)

> 🖼️ Visual: `s26_person_hierarchy.png` — **PERSON supertype in the college SIS (total specialisation, OVERLAP rule).** At the
> top **PERSON** (person_id (id), name, dob, phone, address); a **double line** down to a circle marked **o**; three subtypes,
> each line labelled with its flag: **STUDENT** (student_id (TU reg.), programme (via rel.)) ← *is_student = Y* · **TEACHER**
> (department, qualification) ← *is_teacher = Y* · **STAFF** (post, section) ← *is_staff = Y*. A red label: *discriminator
> (multivalued flags): is_student · is_teacher · is_staff.* Footer: *o = OVERLAP: the accountant (STAFF) who studies evening BBS
> is ALSO a STUDENT. Double line = TOTAL: every PERSON stored is at least one subtype.*

> 🎙️ Speaker note: ~6 min. Ask: "What changes if guardians were stored as PERSONs too?" — completeness would become partial,
> because a guardian is none of the three subtypes.

#### Concept 3 — Business Rules `[THEORY]` `[~6 min]`

[SLIDE] **The ERD draws the skeleton; business rules are the laws it must obey.**

> **Deliver:** **A business rule is a statement that defines or constrains some aspect of the business — how data may be
> created, changed or related. Many rules are drawn in the E-R diagram (cardinality, identifiers); the rest are written beside
> it so the database and programs can enforce them.** Then:
> - **Rules come from policies, laws, procedures and the people who run them** (accountant, exam chief).
> - **Good rules are:** declarative, precise, atomic, consistent, expressible, distinct, in business words.
> - **Cardinality IS a rule:** "every student is in exactly one programme".
> - **Rules the ERD can't draw:** "dues = 0 before an exam form"; "late fee NPR 50/day, max 1,000".

- 🇳🇵 **Local example (walk through it):** The exam chief says *"we check fees before exams."* The analyst rewrites it as **two
  atomic, declarative rules:** (1) *"Dues = total of unpaid invoice balances, including late fees"*; (2) *"An EXAM_FORM may be
  accepted only if the student's dues = 0."* Now Fewa Tech's developers can enforce rule 2 exactly — **no more result-day
  arguments.**

> ❌ **Common misconception:** *"Business rules are the programmer's job."*
> ✅ **Correction:** "Rules are **owned by the business and captured in analysis.** If the analyst leaves them vague, each
> developer guesses differently, and the same student is blocked in one screen and accepted in another."

> 🎯 **Exam-ready answer:** "A business rule is a statement that defines or constrains some aspect of the business, intended to
> assert business structure or control its behaviour. Many rules are expressed in the E-R diagram (identifiers, cardinalities,
> subtype constraints); others are documented alongside it. Good rules are declarative, precise, atomic, consistent,
> expressible, distinct and business-oriented."

> 🎙️ Speaker note: ~6 min. Rewrite one vague rule into a good one with the class. Key terms: business rule · declarative ·
> atomic · precise · constraint · policy.

**📊 Depth table — Bad vs good business rules — Model College**

| Weak rule (as users say it) | Problem | Good rule (declarative, precise, atomic) |
|---|---|---|
| 'Fees should be paid on time' | Vague | An invoice is overdue the day after its due_date |
| 'Charge a late fee' | Not precise | Late fee = NPR 50 per overdue day, maximum NPR 1,000 |
| 'Check dues and marks before exams' | Not atomic (2 rules) | An exam form is accepted only if dues = 0 |
| 'The system loops through invoices…' | Procedural, not declarative | Dues = sum of unpaid invoice balances |
| 'Scholarships are handled' | Not expressible | A scholarship reduces the invoice amount |
| 'Back-paper students pay more' | Not precise | A back-paper invoice has a separate per-course fee |

*ℹ️ The middle column names which quality of a good rule each user sentence fails. Fixing it usually means splitting (atomic), adding a number (precise), or stating WHAT must be true instead of HOW to check it (declarative).*

#### Concept 4 — Integrity Rules: Entity, Referential, Domains & Triggers `[THEORY]` `[~8 min]`

[SLIDE] **Key present · link real · value allowed · event checked.**

> **Deliver:** **Valacich & George name four kinds of rule a data model must enforce: entity integrity (a unique, non-null
> identifier), referential integrity (a link must point to an instance that exists), domains (allowed values of an attribute)
> and triggering operations (rules fired by an insert, update or delete).** One SIS example each:
> - **Entity integrity:** no FEE_INVOICE without an invoice_no; no two with the same one.
> - **Referential integrity:** a PAYMENT for INV-999 is rejected if INV-999 does not exist.
> - **Domain:** method ∈ {cash, eSewa, Khalti, bank}; amount > 0; due_date is a valid BS date.
> - **Triggering operation:** on insert EXAM_FORM, if dues > 0 then reject the form.
>
> A triggering operation has **five parts**: the **user rule**, the **event** (insert/update/delete), the **entity**, the
> **condition**, and the **action** — the columns of the trigger table below.

> 🖼️ Visual: `s26_integrity.png` — **Business rules the database must enforce — FEE_INVOICE and PAYMENT.** Left, a FEE_INVOICE
> sample (invoice_no, student, semester, amount, due_date): INV-501 · 10234 · 5 · 32,500 · 2083-08-15; INV-502 · 10235 · …;
> **(blank)** · 10236 · … (red); INV-504 · 10237 · 5 · **-500** (red). Right, a PAYMENT sample (payment_id, invoice_no, amount,
> method): P-9001 · INV-501 · 32,500 · eSewa; P-9002 · INV-502 · 15,000 · cash; P-9003 · **INV-999** · 20,000 · Khalti (red);
> P-9004 · INV-502 · 17,500 · **cheque** (red). Red messages: *✗ ENTITY INTEGRITY — identifier invoice_no can never be null · ✗
> DOMAIN — amount must be a positive number (NPR) · ✗ REFERENTIAL INTEGRITY — INV-999 does not exist · ✗ DOMAIN — method ∈
> {cash, eSewa, Khalti, bank}.* Green footer: *✓ TRIGGERING OPERATION — when an EXAM_FORM is inserted: IF the student's unpaid
> invoice balance > 0 THEN reject the form.*

- 🇳🇵 **Local example (walk through it):** A clerk keys a **Khalti payment for INV-999** — **referential integrity** rejects it
  because no such invoice exists. Another types **−500** as an amount — the **domain** rejects it. In **Mangsir**, Sita submits
  her exam form with **NPR 8,000 still due** — the **triggering operation on EXAM_FORM insert** checks her dues and refuses the
  form, showing the amount.

> ❌ **Common misconception:** *"Validation is something we add in the screens later."*
> ✅ **Correction:** "If a rule lives only in one screen, **the mobile app, an import script or a second screen can bypass it.**
> Rules captured in the data model are **enforced by the database for every route in.**"

> 🎯 **Exam-ready answer:** "Business rules in data modelling include: entity integrity — each instance has a unique, non-null
> identifier; referential integrity — a relationship instance must refer to an existing instance of the related entity; domains
> — the set of data types and values an attribute may take; and triggering operations — assertions that fire on an insert,
> update or delete, specified by user rule, event, entity, condition and action."

> 🎙️ Speaker note: ~8 min. Point at each red cell in the picture and name the rule it breaks. Key terms: entity integrity ·
> referential integrity · domain · triggering operation · event · condition · action.

**📊 Depth table — The four kinds of integrity rule**

| Rule type | Protects | SIS example | Violation looks like |
|---|---|---|---|
| Entity integrity | Every instance identifiable | invoice_no unique, never null | Invoice with blank number |
| Referential integrity | Links point to real instances | PAYMENT's invoice must exist | Payment for INV-999 (no such invoice) |
| Domain | Attribute values are valid | amount > 0; method in list | Amount −500; method 'cheque' |
| Triggering operation | Event-driven business logic | Insert EXAM_FORM → check dues | Form accepted with NPR 8,000 due |

*ℹ️ Each row's last column matches a red cell in `s26_integrity.png` (blank invoice_no, INV-999, −500 and 'cheque') or the exam-form trigger — so students can point at the violation, not just name it.*

**📊 Depth table — Domain definitions for FEE_INVOICE and PAYMENT**

| Attribute | Data type (business) | Allowed values / format | Required? | Example |
|---|---|---|---|---|
| invoice_no | Text code | 'INV-' + number, unique | Yes | INV-501 |
| semester | Whole number | 1–8 | Yes | 5 |
| amount (invoice) | Money, NPR | > 0, after scholarship | Yes | 32,500 |
| due_date | Date (BS) | Valid BS date within semester | Yes | 2083-08-15 |
| payment_id | Text code | 'P-' + number, unique | Yes | P-9001 |
| amount (payment) | Money, NPR | > 0 and ≤ invoice balance | Yes | 15,000 |
| method | Category | cash · eSewa · Khalti · bank | Yes | eSewa |
| paid_on | Date (BS) | Valid BS date, not in future | Yes | 2083-08-12 |

*ℹ️ A domain is more than a data type: it adds the allowed range or list ("1–8", "> 0 and ≤ invoice balance", the four payment methods) and the format (BS dates, 'INV-' codes). This is the repository entry for each attribute.*

**📊 Depth table — Triggering operations for fees and exams (VG's five parts)**

| User rule | Event | Entity | Condition | Action |
|---|---|---|---|---|
| Dues must be zero before exam form | Insert | EXAM_FORM | Student's dues > 0 | Reject form; show dues |
| Late fee NPR 50/day, max 1,000 | Update (daily) | FEE_INVOICE | Today > due_date and unpaid | Add 50, cap at 1,000 |
| Payment can't exceed balance | Insert | PAYMENT | amount > invoice balance | Reject payment |
| Scholarship reduces invoice | Insert | AWARD / invoice | Scholarship approved | Reduce invoice amount |
| Marks only for enrolled courses | Insert | MARKS | No ENROLMENT for that pair | Reject the mark |
| Receipt after every payment | Insert | PAYMENT | Always | Print receipt with BS date |

*ℹ️ Read each row as one sentence: "WHEN [event] on [entity], IF [condition], THEN [action]". The left column keeps the user's own words so the accountant can sign it off.*

#### ✏️ SOLVED PROBLEM 2 — Business rules and domains for FEE_INVOICE and PAYMENT `[EXAMPLE]` `[~6 min]`

[SLIDE] **Turn the case-bible rules into integrity rules, domains and triggers**

**Problem.** From the case bible: **dues must be zero before an exam form is accepted; scholarships reduce invoice amounts;
back-paper students pay a separate fee; late fee NPR 50/day after due date, max NPR 1,000; receipts show BS dates; payment
methods are cash, eSewa, Khalti, bank.** Write the integrity rules, domains and triggering operations.

**Steps.**
1. **Entity integrity:** invoice_no and payment_id unique and never null.
2. **Referential integrity:** every PAYMENT refers to an existing FEE_INVOICE; every FEE_INVOICE to an existing STUDENT.
3. **Domains:** amount > 0 (NPR); method ∈ {cash, eSewa, Khalti, bank}; due_date, paid_on valid BS dates; semester 1–8.
4. **Derived:** balance = invoice amount − scholarship − payments + late fee; late fee = min(50 × overdue days, 1,000).
5. **Triggers:** on EXAM_FORM insert, reject if dues > 0; on PAYMENT insert, reject if amount > balance; daily, apply late fee.
6. **Structure:** back-paper as subtype BACK_PAPER_INVOICE (or invoice type) with its own fee rule.

**Worked answer.** **2 entity-integrity rules, 2 referential rules, 5 domains, 1 derived formula, 3 triggering operations and 1
subtype decision** — all in the domain and trigger tables on the previous slides. Example: **30 days late → min(50 × 30, 1,000)
= NPR 1,000; 12 days late → NPR 600.**

> 🎙️ Speaker note: ~6 min. Do the two late-fee calculations on the board; then ask for 25 days (NPR 1,000 — the cap) and 5 days
> (NPR 250).

#### 🛠 ACTIVITY — "Break the rule" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Invent one bad entry for each rule type — then classify STAFF**

> **Run it:** In pairs (3 min): **invent one bad data entry that each rule type would stop** — entity integrity, referential
> integrity, domain, trigger — using **GUARDIAN or EXAM_FORM.** Then decide: **STAFF → ACCOUNTANT / LIBRARIAN / PEON — total or
> partial? disjoint or overlap?** Share (2 min).

> 🎙️ Speaker note: Expected answers — guardian with no guardian_id (**entity**); guardian for student 99999 (**referential**);
> phone "abc" (**domain**); exam form with dues (**trigger**). If PEON is added and every staff member fits one of the three →
> **total;** nobody holds two posts → **disjoint.**

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** A double line from supertype to the circle means:
a) overlap  b) ✅ **total specialisation**  c) disjoint  d) mandatory attribute
*(Why: double line = every supertype instance must be in at least one subtype.)*

**MCQ 2.** The accountant who studies evening BBS shows that PERSON's subtypes are:
a) disjoint  b) ✅ **overlapping**  c) partial  d) derived
*(Why: one person is in two subtypes at once — STAFF and STUDENT.)*

**MCQ 3.** A payment for invoice INV-999 that doesn't exist breaks:
a) entity integrity  b) a domain  c) ✅ **referential integrity**  d) disjointness
*(Why: the link points to an instance that does not exist.)*

**MCQ 4.** "method ∈ {cash, eSewa, Khalti, bank}" is a:
a) trigger  b) ✅ **domain**  c) subtype  d) identifier
*(Why: it lists the allowed values of an attribute.)*

**Discussion prompt:** *Should "dues = 0 before exam form" live in the database or only in the exam-form screen?*

> 🎙️ Speaker note: The database — otherwise the mobile app or an import script bypasses it (Concept 4's misconception).

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** result-day chaos at many Nepali colleges comes from **rules enforced in some places and not others** —
a form blocked at the counter but accepted online. **Rules written into the model are enforced everywhere.** The same holds in a
bank or cooperative: a withdrawal limit checked at the teller screen but not in the mobile app is not really a limit.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Supertype holds shared attributes; subtypes hold unique ones and inherit the rest** (PAYMENT → CASH / ONLINE / BANK).
2. **Completeness:** total (double line) vs partial. **Disjointness:** d vs o. **Discriminator:** one value (disjoint) or flags (overlap).
3. **Business rules:** entity & referential integrity, domains, triggering operations (rule · event · entity · condition · action).

**Next session (S27):** packaged conceptual data models, and the capstone — the complete Model College SIS E-R diagram.

---
---

# S27 — Packaged Conceptual Data Models + Unit Capstone
**Unit 5 lecture hour 12 of 12 (Part B session 6 of 6) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **Why start from a blank page?**

> **Deliver (≈2 min):** "**Thousands of colleges worldwide** store students, programmes, courses, enrolments and fees. Why
> should Fewa Tech's analyst start Model College's data model **from a blank page?** **Packaged data models** give you a tested
> starting point — **if you know how to adapt them.** Then we put the **whole SIS model** together."
>
> **Quick reaction (≈3 min):** Ask, "What would a model built for an American university get wrong at a TU-affiliated college?"
> Collect answers (Gregorian dates, credit-hour billing, card payments, no guardians, no back-paper). Keep the list — it becomes
> the "extend" step in Concept 2. Land the agenda: **packaged models → adapting them → ERD quality check → capstone.**

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Packaged Conceptual Data Models `[THEORY]` `[~8 min]`

[SLIDE] **Don't reinvent the wheel — but do resize it for your cart.**

> **Deliver:** **A packaged data model is a generic, pre-built conceptual data model bought or reused as a starting point.
> Universal models cover patterns every organisation has (party, role, product, agreement, invoice). Industry-specific models
> cover one sector (higher education, banking, health).** Then:
> - **Universal:** a PARTY (person or organisation) plays PARTY_ROLEs (student, employee, supplier).
> - **Industry (higher-ed):** LEARNER, ACADEMIC_PROGRAM, COURSE_OFFERING, ENROLLMENT, STUDENT_ACCOUNT.
> - **They come with entities, attributes, relationships and definitions already worked out** — the repository, not just the
>   diagram.
> - **They are often shipped inside packages/ERPs** (e.g. a campus-management system).
>
> Connect it back: **PARTY/ROLE is the same idea as S26's PERSON hierarchy** — a general supertype with roles as overlapping
> subtypes.

> 🖼️ Visual: `s27_packaged_flow.png` — **Packaged data models — start from a template, then adapt it to the college.** Three
> columns joined by amber arrows. **UNIVERSAL model (any organisation):** PARTY, PARTY_ROLE, AGREEMENT, PRODUCT, INVOICE,
> PAYMENT. → *specialise* → **INDUSTRY model (higher education):** PERSON, LEARNER / INSTRUCTOR, ACADEMIC_PROGRAM,
> COURSE_OFFERING, ENROLLMENT, STUDENT_ACCOUNT. → *rename · prune · extend* → **Model College SIS (adapted):** PERSON, STUDENT /
> TEACHER, PROGRAMME, COURSE, ENROLMENT, FEE_INVOICE.

- 🇳🇵 **Local example (walk through it):** Fewa Tech starts from a **higher-education model:** LEARNER, ACADEMIC_PROGRAM,
  COURSE_OFFERING, ENROLLMENT, STUDENT_ACCOUNT. **In two days the analyst has 80% of the academic side;** the remaining work is
  **local** — eSewa/Khalti payment methods, BS dates, TU back-paper rules and the "dues before exam form" trigger.

> ❌ **Common misconception:** *"A packaged model means no analysis is needed."*
> ✅ **Correction — say it out loud:** "It **saves drawing, not thinking.** Every entity, attribute and rule must still be
> **checked with users:** a foreign model may assume credit-hour billing, semesters in Gregorian dates, or card payments Model
> College doesn't use."

> 🎯 **Exam-ready answer:** "A packaged conceptual data model is a generic, pre-built data model purchased or reused as the
> starting point for an organisation's model. Universal data models capture patterns common to most organisations (party, role,
> product, agreement, transaction); industry-specific models capture the data of a particular sector. They speed up modelling
> and improve quality but must be adapted — renamed, pruned and extended — and validated with users."

> 🎙️ Speaker note: ~8 min. Map PARTY/ROLE to the S26 PERSON hierarchy — it is the same idea. Key terms: packaged data model ·
> universal data model · industry-specific model · party / role · adaptation.

**📊 Depth table — Universal vs industry-specific packaged models**

| Dimension | Universal data model | Industry-specific data model |
|---|---|---|
| Scope | Patterns common to all organisations | One industry's typical data |
| Example entities | PARTY, ROLE, PRODUCT, AGREEMENT | LEARNER, COURSE_OFFERING, ENROLLMENT |
| Fit out of the box | Low — very generic | Higher — speaks the sector's language |
| Customisation needed | A lot (rename, specialise) | Less (rename, prune, extend) |
| College use | Base for PERSON / FEE / PAYMENT | Base for the academic side of the SIS |
| Nepal example | Accounting package's party/ledger model | Core-banking model in a bank's CBS |

*ℹ️ The further a model is from your industry, the more you must adapt it: universal models fit anyone but need a lot of renaming and specialising; industry models speak the sector's language and need less.*

**📊 Depth table — Starting from scratch vs starting from a packaged model**

| Dimension | From scratch | Packaged model |
|---|---|---|
| Time to first model | Weeks of interviews | Days — then adapt |
| Completeness | Risk of forgotten entities | Proven coverage of the domain |
| Quality of definitions | Written by us | Tested across many organisations |
| Fit to local rules | Exact | Must be adapted (BS dates, eSewa, TU rules) |
| Cost | Analyst time | Licence + adaptation time |
| Main risk | Gaps and inconsistencies | Forcing the college into a foreign model |

*ℹ️ The "Main risk" row is the real trade-off: from scratch you risk gaps; from a package you risk forcing the college into someone else's rules. Either way the model must be validated with users.*

#### Concept 2 — Adapting a Packaged Model `[EXAMPLE]` `[~6 min]`

[SLIDE] **Map · rename · prune · extend · validate.**

> **Deliver:** **Using a packaged model is a mapping job: match its entities to the organisation's, rename to local terms,
> delete what is out of scope, add what is missing, and adjust cardinalities and rules. The result must still pass the same user
> review as a model built from scratch.** The five verbs:
> - **Map:** PARTY → PERSON; PARTY_ROLE → STUDENT / TEACHER / STAFF subtypes.
> - **Rename to users' words:** ACADEMIC_PROGRAM → PROGRAMME, STUDENT_ACCOUNT → FEE_INVOICE.
> - **Prune:** housing, alumni donations, research grants — out of scope for Model College.
> - **Extend:** GUARDIAN, EXAM_FORM, EXAM_TYPE, the eSewa/Khalti method domain, BS dates, the late-fee trigger.
> - **Validate:** read the adapted model aloud to the users, exactly as for a model built from scratch.

- 🇳🇵 **Local example (walk through it):** The packaged **STUDENT_ACCOUNT treats fees as one running balance.** Model College
  needs **semester invoices, scholarships that reduce them, instalments and a late fee** — so the analyst **splits it into
  FEE_INVOICE and PAYMENT** with the triggers from S26. The packaged model had **no guardians at all** (adult learners);
  **GUARDIAN is added** because parents receive the dues SMS.

> ❌ **Common misconception:** *"Keep every packaged entity — we might need it someday."*
> ✅ **Correction:** "Unused entities add **screens, tests and confusion.** **Prune** what is out of scope now; the model can be
> extended later when a hostel or alumni module is approved."

> 🎯 **Exam-ready answer:** "Adapting a packaged data model involves mapping its entities to the organisation's, renaming them to
> business terms, removing out-of-scope parts, adding missing entities, attributes and rules, and adjusting cardinalities — then
> validating the adapted model with users exactly as for a model built from scratch."

> 🎙️ Speaker note: ~6 min. Use the mapping table. Key terms: map · rename · prune · extend · validate.

**📊 Depth table — Mapping the packaged higher-education model to the SIS**

| Packaged entity | Action | Model College SIS entity | Reason |
|---|---|---|---|
| PARTY / PERSON | Keep + specialise | PERSON → STUDENT / TEACHER / STAFF | Shared contact data |
| ACADEMIC_PROGRAM | Rename | PROGRAMME | College's own word |
| COURSE_OFFERING | Simplify | COURSE (+ ENROLMENT semester/year) | One offering per semester |
| ENROLLMENT | Rename (spelling) | ENROLMENT | British/Nepal spelling |
| STUDENT_ACCOUNT | Split | FEE_INVOICE + PAYMENT | Instalments & methods |
| HOUSING_ASSIGNMENT | Prune | — | No hostel module |
| (none) | Extend | GUARDIAN, EXAM_FORM, EXAM_TYPE, MARKS | Local needs |

*ℹ️ Each row uses one of the adaptation verbs. The last row — "(none) → Extend" — is where the hook's list of local needs ends up: things no foreign package could have known about Model College.*

#### Concept 3 — Quality-Checking an E-R Diagram `[EXAMPLE]` `[~5 min]`

[SLIDE] **If you can't read it aloud to the accountant, it isn't finished.**

> **Deliver:** **Before an E-R model goes to design, the analyst reviews it against a checklist: every entity is a real type
> with an identifier; every attribute is in the right place; every relationship is named and has min/max at both ends; M:N with
> facts are resolved; rules not drawable are written down.** Four habits make the review real:
> - **Every DFD data store (Part A) maps to at least one entity.**
> - **No foreign keys, no data types, no derived values stored without reason.**
> - **Read every line aloud both ways and get a user to agree.**
> - **Check against real cases:** repeat attempts, instalments, staff-students, siblings.

- 🇳🇵 **Local example (walk through it):** Before handing the model to design, Fewa Tech's analyst runs the checklist on the SIS
  draft and finds two faults: **'semester' had been written inside STUDENT** (a repeating group — it belongs on ENROLMENT), and
  **D3 Marks from the Part A DFD had no entity at all** until MARKS and EXAM_TYPE were added. Both were cheap to fix on paper;
  both would have been expensive after the database was built.

> ❌ **Common misconception:** *"If the diagram looks complete, it is complete."*
> ✅ **Correction:** "A tidy diagram can still have **one symbol per end, an unlabelled line, or a data store with no entity.**
> Only a **checklist plus a read-aloud with a user** proves it is finished."

> 🎯 **Exam-ready answer:** "Before an E-R model is passed to design it is reviewed against a checklist: every entity is a
> singular, defined type with many instances and an underlined, stable, non-null identifier; every attribute is in the right
> entity with its kind marked; no foreign keys or data types are drawn; every relationship is named with a verb, has minimum and
> maximum cardinality at both ends and is read back to users; M:N relationships with their own facts are resolved into
> associative entities; integrity rules, domains and triggers are written beside the diagram; and every DFD data store is
> covered."

> 🎙️ Speaker note: ~5 min. Then the capstone. (The exam answer here is the checklist table turned into prose.)

**📊 Depth table — ERD review checklist — with the mistake each check catches**

| Check | Question | Mistake it catches (SIS) |
|---|---|---|
| Entities | Singular noun, many instances, defined? | 'Fee receipt' drawn as an entity |
| Identifiers | Underlined, stable, never null? | Student identified by phone |
| Attributes | In the right box? Kinds marked? | 'semester' put inside STUDENT |
| No design detail | FKs or data types drawn? | programme_code inside STUDENT |
| Relationships | Named verb, read both ways? | Unlabelled line STUDENT–FEE |
| Cardinality | Min and max at BOTH ends? | Missing circle lets guardian-less students in |
| M:N | Facts on the pairing → associative? | Repeat attempts impossible |
| Rules | Integrity, domains, triggers written? | Exam form accepted with dues |
| Coverage | Every DFD data store covered? | D3 Marks has no entity |

*ℹ️ Use this checklist in the activity: each row names the mistake it catches in the SIS, so a reviewer can mark the exact failed check on a classmate's diagram.*

#### ✏️ CAPSTONE SOLVED PROBLEM — The complete Model College SIS conceptual E-R diagram `[EXAMPLE]` `[~12 min]`

[SLIDE] **Every case-bible entity, every relationship, every cardinality — plus the rules beside it**

**Problem.** Using every case-bible entity — **STUDENT, PROGRAMME, COURSE, ENROLMENT, GUARDIAN, TEACHER, FEE_INVOICE, PAYMENT,
EXAM_FORM, MARKS** — draw the full conceptual E-R diagram in crow's foot with identifiers, relationship names, cardinalities,
associative entities and the rules the diagram cannot show.

**Steps.**
1. **Entities & identifiers:** student_id, programme_code, course_code, guardian_id, teacher_id, invoice_no, payment_id, form_id; **add EXAM_TYPE (exam_type)** for marks.
2. **Academic side:** PROGRAMME `||—o<` STUDENT (*enrols*); PROGRAMME `||—|<` COURSE (*offers*); STUDENT `||—|<` GUARDIAN (*has*).
3. **Teaching:** TEACHER `||—o<` COURSE (*teaches*); TEACHER *coordinates* PROGRAMME (1:1) — `||` at TEACHER (each programme has exactly one coordinator), `o|` at PROGRAMME (a teacher coordinates zero or one).
4. **M:N resolved:** STUDENT `||—o<` ENROLMENT `>o—||` COURSE; unary COURSE `>o—o<` COURSE (*is prerequisite for*).
5. **Money:** STUDENT `||—o<` FEE_INVOICE (*is billed*); FEE_INVOICE `||—o<` PAYMENT (*settles*).
6. **Exams:** STUDENT `||—o<` EXAM_FORM (*submits*); ternary MARKS with STUDENT, COURSE, EXAM_TYPE, each `||—o<` MARKS.
7. **Rules beside the diagram:** dues = 0 before exam form; late fee 50/day max 1,000; marks only for enrolled courses; method domain; BS dates.
8. **Review with the S27 checklist;** read every line aloud to the coordinator.

**Worked answer.** **11 entity types** (9 regular + ENROLMENT and MARKS associative), **11 relationships** (incl. 1 unary and 1
ternary) **drawn as 14 lines,** every end with min/max — see the two diagrams below. **Foreign keys are NOT drawn;** Unit 6 will
derive them from these lines when transforming the diagram into relations.

> 🖼️ Visual (1/2): `s27_sis_erd_overview.png` — **Capstone: Model College SIS — full conceptual E-R diagram (identifiers
> only).** Eleven boxes in three rows. **Top row:** TEACHER (teacher_id (id)) · PROGRAMME (programme_code (id)) · GUARDIAN
> (guardian_id (id)). **Middle row:** COURSE (course_code (id)) · ENROLMENT (teal associative: semester, year) · STUDENT
> (student_id (id)) · FEE_INVOICE (invoice_no (id)). **Bottom row:** EXAM_TYPE (exam_type (id)) · MARKS (teal associative:
> marks) · EXAM_FORM (form_id (id)) · PAYMENT (payment_id (id)). The 14 lines, each read both ways:
> 1. TEACHER `||——o|` PROGRAMME, *coordinates* — a teacher coordinates 0 or 1 programme; a programme has exactly 1 coordinator.
> 2. TEACHER `||——o<` COURSE, *teaches* — a teacher teaches 0..many courses; a course is taught by exactly 1 teacher.
> 3. PROGRAMME `||——|<` COURSE, *offers* — a programme offers 1..many courses; a course belongs to exactly 1 programme.
> 4. PROGRAMME `||——o<` STUDENT, *enrols* — a programme enrols 0..many students; a student is in exactly 1 programme.
> 5. STUDENT `||——|<` GUARDIAN, *has* — a student has 1..many guardians; a guardian record is for exactly 1 student.
> 6. STUDENT `||——o<` FEE_INVOICE, *is billed* — a student has 0..many invoices; an invoice is for exactly 1 student.
> 7. FEE_INVOICE `||——o<` PAYMENT, *settles* — an invoice has 0..many payments; a payment is for exactly 1 invoice.
> 8. STUDENT `||——o<` EXAM_FORM, *submits* — a student submits 0..many forms; a form is from exactly 1 student.
> 9. COURSE `||——o<` ENROLMENT — a course has 0..many enrolments; each enrolment is for exactly 1 course.
> 10. STUDENT `||——o<` ENROLMENT — a student has 0..many enrolments; each enrolment is for exactly 1 student.
> 11. STUDENT `||——o<` MARKS — a student has 0..many marks; each mark is for exactly 1 student.
> 12. COURSE `||——o<` MARKS — a course has 0..many marks; each mark is for exactly 1 course.
> 13. EXAM_TYPE `||——o<` MARKS — an exam type has 0..many marks; each mark is for exactly 1 exam type.
> 14. COURSE `>o——o<` COURSE, *is prerequisite for* — a loop: a course requires 0..many and is required by 0..many.
>
> Footer: *blue = entity · teal rounded = associative entity (ENROLMENT resolves STUDENT–COURSE M:N; MARKS is the
> STUDENT–COURSE–EXAM_TYPE ternary).* Slide caption: *Read every line both ways.*

> 🖼️ Visual (2/2): `s27_sis_erd_finance.png` — **SIS walk-through — fees, exam forms and marks (with attributes).** **Top row:**
> COURSE (course_code (id), title, credit, semester) `||——o<` **MARKS** (teal: marks) `>o——||` EXAM_TYPE (exam_type (id), name,
> weight). **Bottom row:** EXAM_FORM (form_id (id), semester, status) —*submits*— **STUDENT** (student_id (id), name, dob,
> {phone}, address) —*is billed*— FEE_INVOICE (invoice_no (id), semester, amount, due_date) —*settles*— PAYMENT (payment_id
> (id), amount, method, paid_on); each of these three lines has `||` at the left-hand parent and `o<` at the right-hand child —
> STUDENT `||——o<` EXAM_FORM, STUDENT `||——o<` FEE_INVOICE, FEE_INVOICE `||——o<` PAYMENT. STUDENT is also joined upward to MARKS
> (`||` at STUDENT, `o<` at MARKS). An amber note box: **"Rules the ERD can't draw: • dues = 0 before an exam form is accepted •
> late fee NPR 50/day, max NPR 1,000 • marks only for enrolled courses."** Slide caption: *The academic half with attributes is
> the S25 walk-through diagram. Rules beside the diagram are part of the deliverable.*

> 🎙️ Speaker note: ~12 min. Groups draw first, then compare with the diagrams. The answer-key table below is the fastest way to
> mark a group's drawing: one row per relationship, both readings.

**📊 Depth table — Capstone answer key — every relationship with its cardinality**

| Relationship | Type | One side reads | Other side reads |
|---|---|---|---|
| TEACHER coordinates PROGRAMME | 1:1 | Teacher: 0 or 1 programme | Programme: exactly 1 teacher |
| TEACHER teaches COURSE | 1:M | Teacher: 0..many courses | Course: exactly 1 teacher |
| PROGRAMME offers COURSE | 1:M | Programme: 1..many courses | Course: exactly 1 programme |
| PROGRAMME enrols STUDENT | 1:M | Programme: 0..many students | Student: exactly 1 programme |
| STUDENT has GUARDIAN | 1:M | Student: 1..many guardians | Guardian: exactly 1 student |
| STUDENT–ENROLMENT–COURSE | M:N | Student: 0..many enrolments | Course: 0..many enrolments |
| COURSE prerequisite COURSE | M:N unary | Requires 0..many | Required by 0..many |
| STUDENT is billed FEE_INVOICE | 1:M | Student: 0..many invoices | Invoice: exactly 1 student |
| FEE_INVOICE settled by PAYMENT | 1:M | Invoice: 0..many payments | Payment: exactly 1 invoice |
| STUDENT submits EXAM_FORM | 1:M | Student: 0..many forms | Form: exactly 1 student |
| MARKS (STUDENT–COURSE–EXAM_TYPE) | ternary | Each parent: 0..many marks | Each mark: exactly 1 of each |

*ℹ️ 11 relationships, drawn as 14 lines: ENROLMENT adds 2 lines (to STUDENT and COURSE) and MARKS adds 3 (to STUDENT, COURSE, EXAM_TYPE).*

#### 🛠 ACTIVITY — "Review a classmate's ERD" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Swap, check, return with the ONE most important fix**

> **Run it:** **Swap** your capstone drawing with the next pair (1 min). **Run the 9-row review checklist;** mark each failed
> check on their diagram (3 min). **Return it with the ONE most important fix** (1 min).

> 🎙️ Speaker note: Most common findings — foreign keys drawn inside boxes; missing minimums (only one symbol per end);
> 'semester' inside STUDENT instead of ENROLMENT; MARKS linked only to STUDENT; fee receipt drawn as an entity.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** PARTY, ROLE, AGREEMENT are typical of a:
a) physical model  b) ✅ **universal packaged data model**  c) DFD  d) industry-specific model
*(Why: they are patterns every organisation has, not one sector's entities.)*

**MCQ 2.** Removing HOUSING_ASSIGNMENT from a packaged model is called:
a) renaming  b) extending  c) ✅ **pruning**  d) normalising
*(Why: it deletes an out-of-scope part — the college has no hostel module.)*

**MCQ 3.** In the capstone, how many associative entities are there?
a) 0  b) 1  c) ✅ **2 (ENROLMENT, MARKS)**  d) 4
*(Why: ENROLMENT resolves the M:N; MARKS is the ternary. PREREQUISITE stays a plain loop in the capstone.)*

**Discussion prompt:** *What is ONE risk of adopting a foreign higher-education model unchanged at a TU-affiliated college?*

> 🎙️ Speaker note: Good answers — Gregorian semester dates instead of BS; credit-hour billing instead of semester invoices; no
> guardians; no back-paper fee; card payments instead of eSewa/Khalti.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** this diagram is the **contract between Model College and Fewa Tech:** every screen, report and table
in the real SIS will trace back to a box or a line on it. When a dispute arises in month 7 — "the system won't let us record a
second instalment" — the first thing both sides open is the E-R diagram.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Packaged models** (universal or industry-specific) are tested starting points — **map, rename, prune, extend, validate.**
2. **Review every ERD:** real entities, good identifiers, both cardinalities, M:N resolved, rules written, DFD stores covered.
3. **The SIS capstone:** 11 entity types, 2 associative, 1 unary, 1 ternary, rules beside the diagram.

**Next unit (Unit 6 — Design):** transform this E-R diagram into relations, normalise to 3NF, merge relations and design the physical database — then forms and interfaces.

---
---

# 📄 UNIT 5 (PART B) — CHEAT SHEET
*One-page revision reference — what to read the night before the exam.*

| Topic | The compressed essentials |
|---|---|
| **Conceptual modelling (S22)** | WHAT data, no technology. Conceptual (E-R) → logical (relations, Unit 6) → physical (MySQL). Deliverable = E-R diagram + repository definitions, checked against DFD stores. Gather top-down (interviews → entities) + bottom-up (forms → attributes). |
| **Entities & attributes (S23)** | Entity type = box (STUDENT), instance = row. Not entities: one-of-a-kind, users, reports, values, derived totals. Attributes: required/optional · composite ( ) · multivalued { } · derived [ ]. Identifier underlined: stable, never null, not intelligent; surrogate for long composite. |
| **Relationships (S24)** | Named verb line, read both ways. Degree: unary (COURSE–COURSE), binary, ternary (STUDENT–COURSE–EXAM_TYPE). Crow's foot: inner = max (bar 1 / foot many), outer = min (circle 0 / bar 1); read at FAR end. `\|\|` (1,1) · `o\|` (0,1) · `\|<` (1,N) · `o<` (0,N). |
| **Associative entities (S25)** | Convert M:N when it has own attributes/meaning/relationships. Crow's feet point AT it; parents get `\|\|`. ENROLMENT (semester, year); MARKS ternary (student+course+exam_type). Ternary ≠ three binaries. |
| **Subtypes & rules (S26)** | Supertype = shared attrs; subtypes = unique, inherit. Total = double line / partial = single. d = disjoint (one value discriminator) / o = overlap (flags). Rules: entity integrity, referential integrity, domains, triggers (rule·event·entity·condition·action). |
| **Packaged models (S27)** | Universal (PARTY, ROLE, AGREEMENT) vs industry (higher-ed). Map · rename · prune · extend · validate. Review checklist before design. |

---

# 📖 UNIT 5 (PART B) — GLOSSARY
*Key terms — quick reference.*

| Term | Definition |
|---|---|
| **Conceptual data model** | Technology-independent picture of an organisation's data. |
| **E-R diagram** | Diagram of entity types, attributes and relationships. |
| **Repository / data dictionary** | Written definitions of every entity, attribute, relationship. |
| **Top-down** | Gathering from business understanding and interviews. |
| **Bottom-up** | Gathering from existing forms, reports and screens. |
| **Entity type** | Category of things the business keeps data about (one box). |
| **Entity instance** | One occurrence of an entity type (one row). |
| **Attribute** | Named property of an entity type. |
| **Composite attribute** | Made of parts, e.g. address (ward, municipality, district). |
| **Multivalued attribute** | Several values per instance, e.g. {phone}. |
| **Derived attribute** | Computed from others, e.g. [age]. |
| **Candidate key** | Attribute(s) that could uniquely identify an instance. |
| **Identifier** | Chosen candidate key; underlined; stable, never null. |
| **Relationship** | Named association between entity instances. |
| **Degree** | Number of entity types in a relationship (unary, binary, ternary). |
| **Cardinality** | Min and max number of related instances. |
| **Associative entity** | Relationship turned into an entity because it has its own facts. |
| **Supertype / subtype** | General entity type / subgroup with unique attributes. |
| **Total specialisation** | Every supertype instance is in some subtype (double line). |
| **Disjoint / overlap** | Instance in at most one subtype (d) / in several (o). |
| **Subtype discriminator** | Attribute whose value(s) say which subtype(s) apply. |
| **Business rule** | Statement that defines or constrains the business. |
| **Entity integrity** | Every instance has a unique, non-null identifier. |
| **Referential integrity** | A link must refer to an existing instance. |
| **Domain** | The allowed data type and values of an attribute. |
| **Triggering operation** | Rule fired by insert/update/delete: event, condition, action. |
| **Packaged data model** | Generic pre-built model (universal or industry-specific). |

---

# 📋 UNIT 5 (PART B) — END-OF-UNIT QUIZ
*Use as a 15–20 min in-class quiz or a take-home review. Answer key at the end.*
*(Note: no IT 242 past paper was available — these are built from the syllabus and Valacich & George ch 8.)*

### Section A — Multiple Choice (1 mark each)
1. A conceptual data model contains:
   a) MySQL data types and indexes  b) foreign keys and primary-key columns  c) entities, attributes & relationships — no data types  d) DFD processes and data flows
2. Reading the fee receipt field by field is:
   a) bottom-up information gathering  b) top-down information gathering  c) normalisation  d) a JAD session
3. One box in an ERD represents:
   a) one entity instance (one student)  b) one attribute  c) one relationship  d) an entity type (instances are rows)
4. {phone} in VG notation is:
   a) a derived attribute  b) a multivalued attribute  c) a composite attribute  d) the identifier
5. The best STUDENT identifier is:
   a) name + dob  b) the TU registration number  c) a college-issued student_id (stable, never null)  d) BIM-2083-017
6. The crow's-foot symbol touching the box shows:
   a) the maximum cardinality  b) the minimum cardinality  c) the degree  d) the identifier
7. COURSE is prerequisite for COURSE is:
   a) binary, one-to-many  b) ternary  c) unary, one-to-one  d) unary, many-to-many
8. "semester" of STUDENT takes COURSE belongs on:
   a) STUDENT  b) the associative entity ENROLMENT  c) COURSE  d) PROGRAMME
9. MARKS (student, course, exam_type) is a:
   a) ternary relationship  b) unary relationship  c) set of three binary relationships  d) multivalued attribute
10. A double line from supertype to circle means:
    a) overlap rule  b) disjoint rule  c) total specialisation  d) partial specialisation
11. A payment for a non-existent invoice breaks:
    a) entity integrity  b) a domain  c) disjointness  d) referential integrity
12. PARTY / ROLE / AGREEMENT belong to a:
    a) physical data model  b) universal packaged data model  c) industry-specific packaged model  d) data flow diagram

### Section B — Short Answer (2 marks each)
13. **Distinguish conceptual, logical and physical** data models.
14. **Compare top-down and bottom-up** information gathering.
15. **Define composite, multivalued and derived attributes** with SIS examples.
16. State **four criteria for a good identifier.**
17. Explain **min and max cardinality** in crow's foot.
18. Distinguish **total/partial specialisation** and **disjoint/overlap** rules.

### Section C — Applied (3 marks each)
19. **Draw a crow's-foot ERD** for: a hospital has doctors; patients book appointments with doctors on a date and time; each patient has one or more phone numbers. Resolve any M:N.
20. **Model PAYMENT → CASH / ONLINE / BANK** with completeness, disjointness and discriminator; write **three domains and one triggering operation.**
21. Show **why a ternary STUDENT–COURSE–EXAM_TYPE relationship cannot be replaced by three binaries.**

### Section D — Discussion (open-ended)
22. "**Starting from a packaged data model is always better than building from scratch.**" Argue for and against, using Model College as the case.

---

### ✅ Answer Key (Section A)
1-c · 2-a · 3-d · 4-b · 5-c · 6-a · 7-d · 8-b · 9-a · 10-c · 11-d · 12-b

> **Sections B–D: grade on key terms.** **Q13** — conceptual = WHAT data, E-R, no technology, users + analysts (analysis);
> logical = relations with PK/FK in 3NF, DBMS type but no product (Unit 6); physical = CREATE TABLE, data types, indexes for one
> product such as MySQL; credit the SIS example (STUDENT belongs to PROGRAMME → STUDENT(…, programme_code FK) → student_id INT
> PRIMARY KEY). **Q14** — top-down starts from business understanding (mission, rules, interviews, JAD) and finds mainly
> entities and relationships; bottom-up starts from existing forms, reports and screens and finds attributes, identifiers and
> formats; each alone misses something, so both are combined. **Q15** — composite = made of meaningful parts, address (ward,
> municipality, district); multivalued = several values per instance, {phone}; derived = computed from other data, [age] from
> dob or [balance] from amount − payments. **Q16** — unique; does not change over the instance's life; never null from creation;
> no built-in meaning (not "intelligent"); credit "replace a long composite with a surrogate". **Q17** — minimum = must it be
> related (circle 0 / bar 1), outer symbol; maximum = how many (bar 1 / crow's foot many), inner symbol touching the box; read
> at the FAR end; example FEE_INVOICE `||——o<` PAYMENT. **Q18** — total (double line): every supertype instance is in ≥1
> subtype; partial (single line): some are in none; disjoint (d): at most one subtype; overlap (o): several; credit an example
> of each (PAYMENT total + disjoint; STAFF partial; PERSON overlap). **Q19** — DOCTOR and PATIENT, M:N resolved by associative
> entity APPOINTMENT (date, time, fee): PATIENT `||——o<` APPOINTMENT `>o——||` DOCTOR; patient phones as {phone} (or a PHONE
> entity); identifiers underlined; no foreign keys drawn. **Q20** — PAYMENT (payment_id, amount, paid_on, method) with double
> line (total) and d (disjoint) to CASH_PAYMENT (receipt_book_no, received_by), ONLINE_PAYMENT (wallet, txn_ref), BANK_DEPOSIT
> (bank_name, voucher_no); discriminator method; domains e.g. method ∈ {cash, eSewa, Khalti, bank}, amount > 0 and ≤ invoice
> balance, paid_on a valid BS date not in the future; trigger e.g. on PAYMENT insert, if amount > invoice balance, reject.
> **Q21** — "Sita · IT 242 · board · 68" needs all three at once; three binaries (student–course, course–exam_type,
> student–exam_type) store only disconnected pairs, so which exam and which course a mark belongs to is lost; the ternary MARKS
> keeps one row identified by student + course + exam_type. **Q22** — for: faster first model, proven coverage, tested
> definitions; against: must be adapted to BS dates, eSewa/Khalti, TU back-paper rules and guardians, licence cost, risk of
> forcing the college into a foreign model; reward a balanced conclusion that any model must be mapped, renamed, pruned,
> extended and validated with users.

---

## ✅ Unit 5 (Part B) complete (full lecturer-ready depth)
The deck is built: **IT242_Unit5b.pptx** — self-contained and PDF-safe, carrying all **41 §7A depth
tables** (the running-case table plus comparison, concrete-example, scaffolding, decision-aid, domain,
trigger, checklist and answer-key tables) across 6 sessions and 22 concepts, **9 solved problems** (S23
attribute classification and narrative → first-cut ERD; S24 six cardinalities; S25 ENROLMENT, unary
prerequisite and ternary MARKS; S26 PERSON hierarchy and FEE/PAYMENT rules; S27 capstone SIS ERD), and
**21 crow's-foot diagrams** (`s22_*.png … s27_*.png`, each described in words above). This Markdown
source carries those **same 41 depth tables inline**, in deck order, so the source of truth and the deck
stay in sync. Regenerate with `/usr/bin/python3 build_unit5b_pptx.py` → `IT242_Unit5b.pptx` (imports
`deckkit.py`); diagrams via `/usr/bin/python3 build_unit5b_images.py`. Built to
**COURSE_MATERIAL_STANDARD.md**, Nepal-localised throughout; the Model College SIS is fictional. **Next:
Unit 6 — Design** (E-R → relations, normalisation, database, forms & interfaces).

