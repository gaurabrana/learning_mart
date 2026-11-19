# IT 242 — Unit 6: Design
### Full Lecturer-Ready Session Material (S28–S35)

**Program:** BIM, 5th Semester · **Course:** IT 242 Software Design and Development · **Unit weight:** 8 lecture hours
**Sessions:** S28–S35 (50 min each, one session per lecture hour) · **Local context:** Nepal / South Asia
**Format:** Markdown — source of truth; the built deck is `IT242_Unit6.pptx`, regenerated via `/usr/bin/python3 build_unit6_pptx.py` → `IT242_Unit6.pptx` (imports `deckkit.py`). Diagrams are built by `/usr/bin/python3 build_unit6_images.py` into `images/` (`s28_*.png` … `s35_*.png`). Built to **COURSE_MATERIAL_STANDARD.md** — self-contained, PDF-safe, and carrying the **§7A depth tables** (every confusable set → a comparison table; every "X vs not-X" idea → a concrete-example table; every claim → a scaffolding table). Localised to Nepal's colleges and offices.
**Sources:** **Valacich & George**, *Modern Systems Analysis and Design* 9e, ch9–11 (lead text — logical & physical database design, normalization, E-R transformation, view integration, forms & reports, interfaces & dialogues) · **Dennis, Wixom & Roth**, *Systems Analysis and Design* 7e (ch9–11, secondary) · this repo's **IT 220** normalization and E-R mapping material (framing only). Topic-by-topic mapping is in `Unit6_content_outline.md` §0.

> **How to read this file.** This is written to **carry a full 50 minutes on its own.** Each session has **minute
> markers** `[~X min]`, the actual **explanation to deliver** (prose, not just bullets), a **worked Model College
> example**, a **common misconception + correction**, a **🎯 exam-ready answer**, embedded **§7A depth tables**,
> **solved problems** worked step by step, a **timed in-class activity**, and lecturer cue cards in `> 🎙️` blocks.
> `[SLIDE]` marks slide-ready blocks; `🖼️` marks a diagram, and every diagram is **described in words** so this file
> is usable without the PNGs. Pace tags: `[THEORY] [EXAMPLE] [ACTIVITY] [QUIZ]`. Total per session: **5 + 35 + 5 + 3 +
> 2 = 50 min.** The **44 depth tables** below (including the running-case table and the final-schema table) are the
> SAME ones generated in `build_unit6_pptx.py`, in the same order, with identical headers and rows, so this source and
> the deck stay in sync.
>
> **Relation notation.** In worked schemas, **bold** attributes form the primary key and `attribute → TABLE` marks a
> foreign key (an attribute that is both is bold *and* has an arrow). `{ … }` marks a repeating group. FD means
> functional dependency, written `A → B`.

> ⚠️ **Exam-alignment note.** **No IT 242 past paper was available.** Every **🎯 exam-ready answer** and the
> end-of-unit quiz are derived from the **syllabus wording + the prescribed textbooks** (Valacich & George as the lead
> text), not from a real past paper. Treat the framings as strong model answers, and replace them with real-paper
> phrasing if a TU/BIM IT 242 paper surfaces.

> 📌 **Numbering note.** The official IT 242 syllabus has **no Unit 3** — the units run 1, 2, 4, 5, 6, 7, 8 and total
> **48 lecture hours.** Unit 6 (Design) is sessions **S28–S35**; it follows Unit 5 (Analysis, S16–S27) and leads into
> Unit 7 (Implementation & Maintenance, S36–S40).

> 🏫 **Running case — FICTIONAL.** *Model College* (Lakeside Road, Pokhara) and its *Student Information System (SIS)*,
> built by the software firm *Fewa Tech*, are invented for teaching. The college, its people, its numbers and its
> project are fictional; real Nepali services named alongside it (eSewa, Khalti, TU, Ncell, NTC, Nagarik App) are used
> only as familiar context.

---

## Unit 6 — Learning Outcomes
By the end of this unit, students will be able to:
1. Explain logical vs physical database design, the relational model, and well-structured relations (S28).
2. Normalize a user view (marksheet, fee receipt) to 3NF using functional dependencies (S29).
3. Transform an E-R diagram — M:N, multivalued, weak, unary, ternary, supertype/subtype — into relations (S30).
4. Merge normalized views and choose data types, integrity controls, file organisation and indexes (S31).
5. Distinguish forms from reports, classify reports, and run the form/report design process (S32).
6. Apply formatting and usability guidelines and redesign a poor form (S33).
7. Compare interaction methods & devices; lay out forms, validate input, give feedback and help (S34).
8. Design dialogues with dialogue diagrams and apply GUI design rules (S35).

> Unit 5 told us WHAT the SIS must do (DFDs, E-R model). Unit 6 decides HOW: the tables MySQL will hold, and the
> screens and reports people will touch. Unit 7 then builds, tests and installs exactly this design.

### Unit 6 — Roadmap
| This unit (S28–S35) | Where the rest of the course sits |
|---|---|
| S28  Database design & the relational model; well-structured relations | Unit 1  Systems development environment |
| S29  Normalization: 1NF → 2NF → 3NF | Unit 2  Project management |
| S30  Transforming E-R diagrams into relations | Unit 4  Planning |
| S31  Merging relations + physical file & database design | Unit 5  Analysis (requirements, DFDs, E-R) |
| S32  Designing forms & reports | Unit 7  Implementation & maintenance |
| S33  Formatting forms & reports (usability) | Unit 8  Object-oriented development (UML) |
| S34  Interaction methods & devices; designing interfaces |  |
| S35  Designing dialogues & GUI design (+ unit capstone) |  |

### The running case used in every session

[SLIDE] **Model College SIS — what we are designing in this unit**

> **Deliver (≈2 min, at the start of S28 or as pre-reading):** "In Unit 5 we analysed Model College's Student
> Information System — what it must do, its data flows, and its E-R model. In this unit we design it: the tables MySQL
> will hold, and the screens, reports and journeys the accountant, the exam chief, teachers and students will use."
> Walk the table row by row and point out that each row is one session's deliverable. Stress the business rule at the
> bottom — **dues must be zero before an exam form is accepted** — because it shapes the database (S29–S31), the fee
> form (S33), the validation rules (S34) and the dialogue (S35).

**📊 Depth table — Model College SIS — what we are designing in this unit**

| Design area | What we design for the SIS | Session |
|---|---|---|
| Logical database | Normalized relations: STUDENT, COURSE, ENROLMENT, PAYMENT… | S28–S30 |
| Merged schema | Admission, Accounts and Exam views combined into one schema | S31 |
| Physical database | MySQL types, integrity rules, indexes, backup (~1,800 students) | S31 |
| Forms | Admission form, fee-payment entry, exam form, marks entry | S32–S34 |
| Reports | Fee receipt, daily collection, dues list, marksheet | S32–S33 |
| Dialogues | Student portal: login → exam form → dues check → pay → submit | S35 |

*ℹ️ Rule from Unit 4/5 that drives many designs below: dues must be zero before an exam form is accepted; late fee NPR 50/day, max NPR 1,000.*

---
---

# S28 — Database Design & the Relational Model
**Lecture hour 1 of 8 (Unit 6) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **Database Design & the Relational Model — the opening story**

> **Deliver (≈2 min):** Sita changes her mobile number at the admission desk. A week later Accounts sends her dues SMS
> to the old number, and the exam section has a third number. One fact about one student is stored in three places,
> and the three copies disagree. Database design exists to stop exactly this. How do we decide which tables to build?
>
> **Run a quick reaction (≈3 min):** Ask the room: "Where does Model College keep a student's phone number today?"
> Take answers — the admission register, the accounts Excel sheet, the exam section's own list, the class teacher's
> phone. Write each place on the board. Then ask: "If Sita changes her number, how many of these get updated?" The
> honest answer is "one, maybe two". That gap is what database design closes. Land the agenda: **design stages → the
> relational model → well-structured relations → choosing keys.**

> 🎙️ Speaker note: Ask: where does Model College store a student's phone today? Agenda: design stages → relational
> model → well-structured relations → keys.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Database Design: Logical and Physical `[THEORY]` `[~9 min]`

[SLIDE] **Conceptual = what · Logical = which tables · Physical = how stored.**

> **Deliver:** Start with the definition and write it on the board. **Database design turns the conceptual data model
> — the E-R diagram drawn in analysis — into a working database.** It happens at two levels, and students must keep
> them apart:
> - **Logical design** answers *which tables and which keys?* It produces normalized relations with primary and
>   foreign keys, and it is **DBMS-independent** — the same answer whether the college later runs MySQL, PostgreSQL or
>   Oracle.
> - **Physical design** answers *how is it stored, and how fast?* Data types, indexes, file organisation, RAID and
>   backup — decisions that only make sense for one specific DBMS on one specific server.
> - **Forms and reports feed logical design.** Each user view (the marksheet, the fee receipt, the admission form) is
>   normalized on its own, and then all the views are merged into one schema.
> - Valacich & George give logical design **four steps**: model each user view, merge the views, translate the E-R
>   model, then compare and reconcile the two results.
>
> Close with the line students should copy: **conceptual = what exists, logical = which tables, physical = how
> stored.**

> 🖼️ Visual: `s28_db_design_flow.png` — four coloured boxes run left to right with arrows between them: **CONCEPTUAL** (E-R diagram, Unit 5: entities, relationships) → **LOGICAL** (relations + keys, normalized to 3NF, S28–S31) → **PHYSICAL** (data types, indexes, file organisation, backup, S31) → **BUILT DATABASE** (MySQL tables used by the Laravel SIS app). Under each box is its question: *What things & links? · Which tables, which keys? · How stored & how fast? · Runs on the server.* Above the logical box a pale box labelled *User views: forms & reports (admission form, fee receipt, marksheet)* points down into it, with the note *each view is normalized, then all views are MERGED (S31)*. The caption reads: *Logical design is independent of any DBMS; physical design is where MySQL, disks and speed come in.*

- 🇳🇵 **Local example (walk through it):** Model College: the E-R diagram says STUDENT enrols in COURSE. Logical design turns that into an ENROLMENT relation keyed by student_id + course_code + year. Physical design then says student_id is CHAR(6), course_code is CHAR(6), year is SMALLINT, and adds an index on course_code because the exam section lists 'all students in IT242' every semester.

> ❌ **Common misconception:** *"Database design = writing CREATE TABLE statements."*
> ✅ **Correction — say it out loud:** "CREATE TABLE is the last step. First come logical decisions (which tables, which keys, normalized?) that are the same for MySQL, Oracle or PostgreSQL — and only then physical, DBMS-specific choices."

> 🎯 **Exam-ready answer:** "Database design converts the conceptual E-R model into a database. Logical design produces normalized, DBMS-independent relations with primary and foreign keys — built by normalizing each user view, merging them, translating the E-R diagram and reconciling the two. Physical design then specifies how the relations are stored in a chosen DBMS: data types, integrity controls, file organisation, indexes, and backup — balancing storage, speed and integrity."

> 🎙️ Speaker note: ~9 min. Walk the picture left to right using the SIS. Key terms: conceptual · logical · physical design · user view · view integration · DBMS-independent.

**📊 Depth table — Three levels of data design — with the SIS**

| Level | Key question | Input | Output | SIS example |
|---|---|---|---|---|
| Conceptual | What things & links exist? | Interviews, documents | E-R diagram | STUDENT enrols in COURSE (M:N) |
| Logical | Which relations & keys? | E-R + forms & reports | Normalized relations | ENROLMENT(student_id, course_code, year…) |
| Physical | How stored, how fast? | Relations + volumes + DBMS | Table & field specs, indexes | student_id CHAR(6) PK; index on phone |
| Built DB | Does it run? | Physical specs | MySQL tables | CREATE TABLE enrolment (…) |

*ℹ️ Read one column at a time: the Input of each row is the Output of the row above it. The SIS example column shows the same enrolment fact getting more concrete at every level.*

**📊 Depth table — Valacich & George: the four steps of logical database design**

| Step | What you do | SIS example |
|---|---|---|
| 1. Model each user view | Normalize every form/report into well-structured relations | Marksheet → STUDENT, PROGRAMME, COURSE, MARKS |
| 2. Merge (view integration) | Combine all normalized views into one set of relations | Admission + Accounts + Exam views → one STUDENT |
| 3. Translate the E-R model | Turn the Unit 5 E-R diagram into relations with rules | M:N enrols in → ENROLMENT relation |
| 4. Compare & reconcile | Check steps 1–2 against step 3; fix gaps both ways | A field on the receipt missing from the E-R → add it |

*ℹ️ Bottom-up (steps 1–2, from forms) and top-down (step 3, from the E-R) designs must agree before physical design starts.*

#### Concept 2 — The Relational Model `[THEORY]` `[~8 min]`

[SLIDE] **A relation is a table with rules: atomic cells, unique rows, a key.**

> **Deliver:** Students met tables in IT 220, so keep this brisk — but be exact with the vocabulary, because exam
> answers are marked on it. **The relational model stores all data in relations: two-dimensional tables with named
> columns (attributes) and rows (tuples).** Then add the keys:
> - **Primary key (PK):** the attribute (or attributes) whose value is unique and never null — it identifies exactly
>   one row. In the SIS, `student_id`.
> - **Foreign key (FK):** an attribute whose value must match a primary key in another relation (or the same one).
>   `STUDENT.programme_code` must match a row in PROGRAMME — that is how two tables are linked without copying data.
> - **Notation used in exams:** `STUDENT(student_id, name, dob, phone, programme_code)` with the primary key
>   underlined. In this file, primary-key attributes are shown in **bold** and a foreign key is written
>   `programme_code → PROGRAMME`.
> - A relation is **not just any table**. It must satisfy six properties (next table): a unique name, atomic cells,
>   unique column names, one domain per column, no duplicate rows, and no meaning in row or column order.
>
> Point at the six properties and say: "A spreadsheet allows every one of these to be broken. A relation forbids all
> six — which is exactly why it can be queried reliably."

> 🖼️ Visual: `s28_relation_anatomy.png` — a drawn STUDENT table (label *relation name: STUDENT*) with columns student_id, name, dob, phone, programme_code and four rows — MC1001 Sita Gurung 2004-02-11 9846012345 BIM; MC1002 Ram Thapa 2003-11-30 9806554321 BIM (this row is highlighted yellow); MC1103 Anu Poudel 2004-07-05 9825112233 BBA; MC1210 Bikash KC 2002-09-19 9817665544 BBS. A teal frame around the student_id column is labelled **PRIMARY KEY — unique, never null**; an amber frame around programme_code is labelled **FOREIGN KEY — must match a PROGRAMME row**. An arrow to the highlighted row says *one ROW = one tuple = one student*; an arrow to the header says *one COLUMN = one attribute (named, one domain)*. The footer: *Every cell holds ONE value (atomic). Row order and column order do not matter. No two rows are identical — the primary key guarantees it.*

- 🇳🇵 **Local example (walk through it):** Model College's fee Excel sheet has a column 'Phone(s)' with '9846012345 / 9856023456' and some rows repeated after copy-paste. As a relation this breaks two properties: cells are not atomic and rows are not unique. In the SIS, phones move to their own rows and payment_id becomes the PK, so a duplicate payment cannot be stored.

> ❌ **Common misconception:** *"Any spreadsheet is already a relation."*
> ✅ **Correction — say it out loud:** "A spreadsheet allows merged cells, lists in one cell, blank keys and duplicate rows. A relation forbids all of these — that is what makes it reliable to query."

> 🎯 **Exam-ready answer:** "The relational model represents data as relations: named two-dimensional tables whose columns are attributes drawn from a domain and whose rows are tuples. A relation has a unique name, atomic cell values, unique attribute names, values of one domain per column, no duplicate rows, and no meaning in row or column order. A primary key uniquely identifies each row; a foreign key references a primary key to link relations."

> 🎙️ Speaker note: ~8 min. Students know tables from IT 220 — keep it brisk; stress the six properties. Key terms: relation · attribute · tuple · domain · primary key · foreign key · composite key · atomic.

**📊 Depth table — Relational vocabulary — formal, everyday, SIS**

| Formal term | Everyday term | SIS example |
|---|---|---|
| Relation | Table | STUDENT |
| Attribute | Column / field | phone |
| Tuple | Row / record | MC1001, Sita Gurung, 2004-02-11, 9846012345, BIM |
| Domain | Allowed values | programme_code ∈ {BIM, BBA, BBS} |
| Primary key | Unique identifier | student_id |
| Foreign key | Link to another table | FEE_INVOICE.student_id → STUDENT |
| Composite key | Key of 2+ columns | ENROLMENT(student_id, course_code, year) |

*ℹ️ Students may use either column in an exam, but the formal term (left) earns the marks in a definition question. The composite-key row previews S29, where most keys become composite.*

**📊 Depth table — Six properties of a relation — and what breaks if you ignore them**

| Property | Violation in the SIS | Consequence |
|---|---|---|
| Unique relation name | Two tables called 'student' in two modules | Programs read the wrong one |
| Atomic (single-valued) cells | phone = '9846012345, 9856023456' | Cannot search or SMS one number |
| Unique attribute names | Two columns both called 'date' | Nobody knows which date is which |
| All values of a column from one domain | amount holds '30000' and 'paid' | Totals crash or go wrong |
| No duplicate rows | Same payment entered twice | Student shown as overpaid |
| Row & column order irrelevant | Report relies on 'row 5 = principal' | Breaks when a row is added |

*ℹ️ Each violation here was taken from the college's old Excel files. Notice that every consequence is a practical failure — wrong totals, failed SMS, wrong person — not just a 'rule broken'.*

#### Concept 3 — Well-Structured Relations & Anomalies `[THEORY]` `[~10 min]`

[SLIDE] **Two topics in one table → redundancy → three anomalies.**

> **Deliver:** Define the target first. **A well-structured relation contains minimal redundancy and allows users to
> insert, modify and delete rows without errors or inconsistencies.** The practical test is simple: **one relation =
> one topic** — one entity, or one relationship.
>
> Then show what happens when a relation mixes two topics. STUDENT_FEE holds student facts *and* invoice facts in one
> table, so Sita's name and programme repeat on every invoice row. That redundancy causes three **anomalies**:
> - **Insertion anomaly** — you cannot add one fact without an unrelated fact. The college starts BCA, but "BCA"
>   cannot be stored until some BCA student is invoiced, because invoice_no is part of the key and cannot be null.
> - **Deletion anomaly** — deleting one fact destroys another. Bikash is the only BBS row; delete his invoice and the
>   database forgets BBS exists.
> - **Update anomaly** — a fact stored many times must be changed in every row. Miss one, and the data contradicts
>   itself ("Info Mgmt" in one row, "Info Mgt" in another).
>
> Let students find each anomaly in the picture before you name it. End with: **normalization (S29) is the method that
> removes these three anomalies.**

> 🖼️ Visual: `s28_anomalies.png` — a STUDENT_FEE table with columns student_id, name, prog_code, programme_name, invoice_no, amount and five rows: MC1001 Sita Gurung BIM 'Bachelor of Info. Mgmt' INV-501 32,000; MC1001 Sita Gurung BIM 'Bachelor of Info. Mgmt' INV-622 30,000; MC1002 Ram Thapa BIM 'Bachelor of Info Mgt' INV-502 32,000; MC1103 Anu Poudel BBA INV-540 35,000; MC1210 Bikash KC BBS INV-560 18,000. Sita's repeated name and programme are shaded and labelled *REDUNDANCY*. Three boxes below explain the anomalies: **UPDATE** — the programme name is copied in every row and someone typed 'Info Mgt' in row 3 only, so there are now two spellings; **DELETION** — Bikash is the only BBS row, so deleting his invoice loses the fact that BBS exists; **INSERTION** — the college starts BCA but cannot store it until a BCA student is invoiced, because invoice_no is part of the key.

- 🇳🇵 **Local example (walk through it):** Model College's Excel fee sheet has one row per invoice with the student's name and programme name repeated. When BIM was renamed on a TU circular, the accountant updated 400 rows but missed 12 — those students' receipts now print the old name (update anomaly). Splitting STUDENT, PROGRAMME and FEE_INVOICE means the rename is one change in one row.

> ❌ **Common misconception:** *"One big table is simpler — fewer joins."*
> ✅ **Correction — say it out loud:** "It is simpler only to draw. Every repeated fact must be kept in step by hand forever; anomalies appear the first time someone updates part of the data. Splitting by topic is what makes the data trustworthy."

> 🎯 **Exam-ready answer:** "A well-structured relation has minimal redundancy and allows rows to be inserted, modified and deleted without errors or inconsistencies; in practice each relation describes one topic. Relations that mix topics suffer anomalies: insertion (a fact cannot be added without another), deletion (removing one fact loses another) and update (a repeated fact must be changed in many rows). Normalization removes them."

> 🎙️ Speaker note: ~10 min. Use the picture: let students find each anomaly before you reveal it. Key terms: well-structured relation · redundancy · insertion anomaly · deletion anomaly · update anomaly.

**📊 Depth table — The three anomalies — side by side**

| Anomaly | What goes wrong | SIS example (STUDENT_FEE) | Fix |
|---|---|---|---|
| Insertion | Can't store a fact until an unrelated fact exists | New programme BCA can't be stored until a BCA invoice exists | Separate PROGRAMME relation |
| Deletion | Deleting one fact removes another | Deleting Bikash's only invoice erases that BBS exists | Separate PROGRAMME & STUDENT |
| Update | Same fact stored many times; partial update | Programme name changed in one row only → 2 spellings | Store programme name once |

*ℹ️ The Fix column is the same move every time — give each topic its own relation. That single idea is what S29 turns into a step-by-step method.*

**📊 Depth table — Well-structured or not? — SIS relations judged**

| Relation | Well-structured? | Why | Consequence / fix |
|---|---|---|---|
| STUDENT(student_id, name, dob, programme_code) | Yes | One topic: the student | Each fact stored once |
| STUDENT_FEE(student_id, name, invoice_no, amount) | No | Student + invoice mixed | Name repeats per invoice → split |
| COURSE(course_code, title, credit, teacher_name, teacher_phone) | No | Course + teacher mixed | Teacher phone repeats → TEACHER table |
| PAYMENT(payment_id, invoice_no, amount, method, paid_on) | Yes | One topic: a payment | Clean audit trail |
| MARKS(student_id, course_code, exam_type, marks, student_name) | No | student_name depends on student only | Update anomaly on name change |
| EXAM_FORM(form_id, student_id, semester, status) | Yes | One topic: a form | Status updated in one row |
| NOTICE(notice_id, title, programmes 'BIM,BBA') | No | List in a cell | Not atomic → NOTICE_PROGRAMME |

*ℹ️ The 'No' rows each mix two topics or hide a list in one cell. Ask students to say which topic is the intruder in each — that is the skill normalization formalises.*

#### Concept 4 — Choosing Keys: Candidate, Primary, Natural & Surrogate `[THEORY]` `[~6 min]`

[SLIDE] **A good primary key is unique, never null, never changes, and short.**

> **Deliver:** Define the vocabulary in order. **A candidate key is any attribute, or minimal set of attributes, that
> uniquely identifies a row.** A relation may have several. **The designer chooses one as the primary key**, and a
> good primary key has four properties: it is **unique**, **never null**, **stable** (rarely or never changes) and
> **short**.
> - **Natural key** — a value that comes from the business: phone number, citizenship number, email, TU registration
>   number. Meaningful, but they change, repeat, or are missing for some people.
> - **Surrogate key** — a value the system generates with no business meaning: `student_id = MC1001`. Nothing in real
>   life can force it to change.
> - **Keep the natural key anyway** — as an ordinary column with a UNIQUE constraint, so duplicates are still blocked.
> - **Why it matters so much:** every foreign key in the database copies the primary key. A bad PK — one that changes
>   — spreads the damage into every table that points to it.
>
> Run the next table as a vote: read each candidate aloud and let the class decide before you reveal the verdict.

- 🇳🇵 **Local example (walk through it):** The Model College clerk proposes the mobile number as the student key ('everyone has one'). Then Sita changes her SIM: her invoices, payments, marks and exam forms all point to the old number and would have to be rewritten. With the surrogate student_id MC1001, her phone is just an ordinary column — one update, nothing else moves.

> ❌ **Common misconception:** *"The most meaningful field makes the best key."*
> ✅ **Correction — say it out loud:** "Meaningful fields (phone, name, email) tend to change or repeat. The best primary key is often meaningless — a generated code — precisely because nothing in the business can force it to change."

> 🎯 **Exam-ready answer:** "A candidate key is an attribute or minimal set of attributes that uniquely identifies each row; one candidate is chosen as the primary key. A good primary key is unique, never null, stable and short. Natural keys come from the business (phone, citizenship number) and may change or be missing; surrogate keys are system-generated (student_id) and are usually safer, with natural keys kept as UNIQUE attributes."

> 🎙️ Speaker note: ~6 min. Run the table as a vote: which candidate would you choose? Key terms: candidate key · primary key · natural key · surrogate key · UNIQUE · stability.

**📊 Depth table — Which primary key for STUDENT? — candidates judged**

| Candidate | Unique? | Never null? | Stable? | Verdict / consequence |
|---|---|---|---|---|
| student_id (MC1001) | Yes | Yes | Yes | ✅ Choose — short surrogate key |
| phone | Mostly | Yes | No — numbers change | ❌ Changing it breaks every FK |
| name | No — two Ram Thapas | Yes | Can change | ❌ Duplicates collide |
| name + dob | Almost | Yes | Mostly | ❌ Rare duplicates still possible |
| citizenship no. | Yes | No — under-16s lack it | Yes | ❌ Nulls not allowed in a PK |
| TU registration no. | Yes | No — issued months later | Yes | ❌ Keep as UNIQUE column, not PK |
| email | Mostly | No — some have none | No | ❌ Missing and changing |

*ℹ️ Only one candidate passes all three tests. Point out that 'TU registration no.' is perfectly unique — it fails only because it does not exist yet on admission day, and a PK can never be null.*

#### 🛠 ACTIVITY — "Spot the anomalies" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Spot the anomalies**

> **Run it:**
> 1. In pairs (3 min): take the relation COURSE_TEACHER(course_code, title, credit, teacher_id, teacher_name,
>    teacher_phone).
> 2. Assume one teacher teaches several courses. Write one insertion, one deletion and one update anomaly.
> 3. Propose the split into well-structured relations and name the PK of each.
> 4. Share (2 min).

> 🎙️ Expected answer / what to draw out: Insertion: a new teacher can't be stored until assigned a course. Deletion:
> deleting a teacher's only course loses the teacher. Update: a teacher's phone repeats for every course → change in
> all rows. Split: COURSE(course_code, title, credit, teacher_id FK) + TEACHER(teacher_id, name, phone).

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** Which design level chooses MySQL data types and indexes?
a) conceptual  b) logical  c) ✅ **physical**  d) analysis
*(Why: logical design is DBMS-independent; types and indexes are physical.)*

**MCQ 2.** Deleting the only BBS invoice also deletes the fact that BBS exists. This is:
a) insertion anomaly  b) ✅ **deletion anomaly**  c) update anomaly  d) referential integrity

**MCQ 3.** The best primary key for STUDENT is:
a) phone  b) name + dob  c) ✅ **a generated student_id**  d) email
*(Why: unique, never null, stable and short; phones and emails change.)*

**Discussion prompt:** *Why is 'one relation = one topic' a good test for a well-structured relation?*

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** Every bank, cooperative and college system you meet in Nepal runs on relational tables. Badly structured tables are why so many offices still 'fix the data' by hand at month-end. Ask students to look at their own college ID card or bank account number: almost every one is a surrogate key, issued by the system precisely because names and phones are not reliable identifiers.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. Database design: conceptual (E-R) → logical (normalized relations) → physical (types, indexes, files).
2. A relation: atomic cells, unique rows, a primary key; foreign keys link relations.
3. Mixing topics causes insertion, deletion and update anomalies; choose stable, non-null surrogate PKs.

**Next session (S29):** Normalization: a step-by-step method (1NF → 2NF → 3NF) that removes anomalies using functional dependencies.

---
---

# S29 — Normalization: 1NF → 2NF → 3NF
**Lecture hour 2 of 8 (Unit 6) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **Normalization: 1NF → 2NF → 3NF — the opening story**

> **Deliver (≈2 min):** Sita's Semester-5 marksheet is one sheet of paper: her ID, name, programme, and four courses
> with titles, credits and marks. Store it as it looks and the programme name repeats on every course row, a course
> title repeats on every student's marksheet, and a renamed course means editing 1,800 rows. Why does the database
> need four tables to print one page — and how do we find them systematically?
>
> **Run a quick reaction (≈3 min):** Hold up a printed marksheet (or show the picture). Ask: "How many different
> *topics* are on this one page?" Take answers until the class has found four — the student, the programme, the
> courses, and the marks. Then ask: "If we store this page exactly as it looks, what repeats?" Students will spot the
> programme name on every row and the course title on every student's sheet. Land the agenda: **functional dependency
> → 1NF → 2NF → 3NF → two complete worked problems.**

> 🎙️ Speaker note: Hold up (or show) a printed marksheet. Agenda: functional dependency → 1NF → 2NF → 3NF → two full
> worked problems.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Functional Dependency & Determinant `[THEORY]` `[~8 min]`

[SLIDE] **A → B: tell me A and I can tell you B — always, by business rule.**

> **Deliver:** Everything in normalization rests on one idea, so go slowly. **A functional dependency A → B means that
> each value of A is associated with exactly one value of B: if you know A, you know B.** A is called the
> **determinant**.
> - `student_id → name, dob` — one student ID always means one name and one date of birth.
> - `course_code → title, credit` — the code IT242 fixes its title and its 3 credits for everyone.
> - `(student_id, course_code, exam_type) → marks` — you need all three before you know one mark; any two of them are
>   not enough.
> - **The test is a rule, not a sample.** Ask: "Can two rows ever share the same A but have different B?" If the
>   business says yes, there is no dependency — no matter what today's data happens to show.
>
> Stress the source: **dependencies come from business rules, confirmed with users** — the exam chief, the accountant
> — not from staring at a spreadsheet. Then run the table below as a quiz: for each row, students say "holds" or
> "doesn't hold" and give the reason before you reveal it.

- 🇳🇵 **Local example (walk through it):** Looking at this term's data, every BIM student happens to be in Semester 5, so the sample suggests programme_code → semester. The exam chief confirms the real rule: BIM has students in all 8 semesters. The dependency does not hold, and treating it as one would have wrongly moved semester into PROGRAMME.

> ❌ **Common misconception:** *"If the sample rows show A → B, the dependency exists."*
> ✅ **Correction — say it out loud:** "A sample can show patterns by coincidence. Functional dependencies are business rules — confirm them with users (the exam chief, the accountant), not just by staring at data."

> 🎯 **Exam-ready answer:** "A functional dependency A → B exists when each value of attribute(s) A determines exactly one value of attribute(s) B; A is called the determinant. For example student_id → name and course_code → credit. Dependencies are derived from business rules, not from sample data, and they are the basis of normalization: each normal form removes a particular kind of unwanted dependency."

> 🎙️ Speaker note: ~8 min. Run the FD table as a quiz: holds or not, and why. Key terms: functional dependency · determinant · A → B · business rule · full dependency.

**📊 Depth table — Does the dependency hold at Model College? — tested against business rules**

| Dependency | Holds? | Why (business rule) | Consequence for design |
|---|---|---|---|
| student_id → name | Yes | One ID is issued to one student | name belongs in STUDENT |
| name → student_id | No | Two students can both be 'Ram Thapa' | name cannot be a key |
| programme_code → programme_name | Yes | BIM always means Bachelor of Info. Mgmt | programme_name goes to PROGRAMME |
| course_code → credit | Yes | IT242 is 3 credits for everyone | credit belongs in COURSE |
| student_id → marks | No | A student has many marks (many courses) | marks needs a bigger key |
| (student_id, course_code, exam_type) → marks | Yes | One mark per student, course, exam type | marks goes in MARKS |
| invoice_no → student_id | Yes | An invoice is raised for one student | FK student_id in FEE_INVOICE |
| student_id → invoice_no | No | A student gets an invoice every semester | invoice is the 'many' side |

*ℹ️ The 'No' rows are as important as the 'Yes' rows: name → student_id fails, so a name can never be a key; student_id → marks fails, so marks needs a bigger key. The last column turns each answer into a design decision.*

#### Concept 2 — First Normal Form (1NF) `[THEORY]` `[~7 min]`

[SLIDE] **1NF: one value per cell, one row per repeated item, a key for every row.**

> **Deliver:** Define it. **A relation is in first normal form (1NF) when it has a primary key and contains no
> repeating groups — every cell holds exactly one value.** A *repeating group* is a set of values that occurs many
> times for one key: one student, many courses.
> - **Write the user view as one record first**, putting the repeating part in braces: `MARKSHEET(student_id, name,
>   programme_code, programme_name, {course_code, title, credit, marks})`.
> - **Flatten it:** give each occurrence of the repeating group its own row — one row per student per course.
> - **Choose the key of the new rows:** student_id alone no longer identifies a row (Sita has four), so the key
>   becomes `student_id + course_code`.
> - **Drop calculated values** such as total credits and percentage. They are worked out when the marksheet is
>   printed; storing them invites them to go out of date.
>
> Then warn the class: **1NF usually makes redundancy worse, not better.** Sita's name and programme now appear on
> four rows instead of one. That is expected — 2NF and 3NF clean it up.

> 🖼️ Visual: `s29_marksheet_unf.png` — a cream 'paper' marksheet headed **MODEL COLLEGE, POKHARA — Marksheet — Semester 5 (2083)** with Student ID MC1001, Name Sita Gurung, Programme 'BIM — Bachelor of Information Mgmt', and a course grid: IT242 Software Design & Dev. 3 credits 78 marks; IT244 Web Technology 3 / 84; MGT241 Business Research 3 / 69; ACC240 Cost Accounting 3 / 72; footer 'Total credits: 12 · Percentage: 75.75 %'. The course grid is circled with a dashed red line. On the right: *Written as one record:* `MARKSHEET(student_id, name, programme_code, programme_name, {course_code, title, credit, marks})`; in red, *{ … } = REPEATING GROUP: one student, MANY courses → violates 1NF*; in amber, *Totals & percentage are CALCULATED → not stored*.

- 🇳🇵 **Local example (walk through it):** Sita's marksheet has four course lines under one student header. In 1NF it becomes four rows of MARKS_1NF(student_id, course_code, name, programme_code, programme_name, title, credit, marks) — one per course — keyed by student_id + course_code. Every cell now holds one value, but her name and programme are repeated four times.

> ❌ **Common misconception:** *"1NF means the data is now clean."*
> ✅ **Correction — say it out loud:** "1NF only removes repeating groups and multi-valued cells. The flattened table usually has MORE redundancy than before — student details repeat on every course row. 2NF and 3NF remove that."

> 🎯 **Exam-ready answer:** "A relation is in first normal form (1NF) if it has a primary key and no repeating groups — every attribute value is atomic. An unnormalized view (such as a marksheet listing many courses for one student) is converted to 1NF by placing each occurrence of the repeating group in its own row and choosing a composite primary key (student_id + course_code). Calculated values are not stored."

> 🎙️ Speaker note: ~7 min. Use the marksheet picture. Key terms: 1NF · repeating group · atomic value · composite key · unnormalized form.

#### Concept 3 — Second Normal Form (2NF) — remove partial dependencies `[THEORY]` `[~8 min]`

[SLIDE] **2NF: every non-key attribute needs the WHOLE key.**

> **Deliver:** Define it. **A relation is in second normal form (2NF) when it is in 1NF and every non-key attribute
> depends on the WHOLE primary key.** The thing 2NF removes is a **partial dependency** — a non-key attribute
> determined by only *part* of a composite key.
> - **Only composite keys can have partial dependencies.** If the key is one column, there is no "part" — so a 1NF
>   relation with a single-column key is automatically in 2NF.
> - In `MARKS_1NF(student_id, course_code, …)`, `student_id → name, programme_code` uses only part of the key:
>   **partial**.
> - `course_code → title, credit` also uses only part of the key: **partial**.
> - **The fix:** move each partially dependent group, together with its determinant, into a new relation — STUDENT for
>   the student facts, COURSE for the course facts.
> - **What stays behind** is only what needs the whole key: `(student_id, course_code) → marks`.
>
> Point at the orange and amber arrows in the picture: each arrow that starts from only one half of the key becomes
> its own relation.

> 🖼️ Visual: `s29_fd_diagram.png` — the eight columns of MARKS_1NF in a row — **student_id** and **course_code** shaded teal and underlined as the key, then name, prog_code, prog_name, title, credit, marks. A teal bracket from *both* key columns down to marks is labelled **FULL dependency: student_id + course_code → marks (needs the WHOLE key — keep)**. An orange bracket from student_id alone points to name, prog_code and prog_name: **PARTIAL: student_id → name, prog_code, prog_name (only PART of the key)**. An amber bracket from course_code alone points to title and credit: **PARTIAL: course_code → title, credit**. A small blue curved arrow from prog_code to prog_name is labelled **TRANSITIVE: prog_code → prog_name**. Caption: *2NF removes the two PARTIAL dependencies (orange, amber); 3NF removes the TRANSITIVE one (blue).*

- 🇳🇵 **Local example (walk through it):** MARKS_1NF(student_id, course_code, name, programme_code, programme_name, title, credit, marks): name depends only on student_id; title and credit only on course_code. 2NF splits it into STUDENT_2NF(student_id, name, programme_code, programme_name), COURSE(course_code, title, credit) and MARKS(student_id, course_code, marks). A course title now lives in one row.

> ❌ **Common misconception:** *"A relation with a single-column key might violate 2NF."*
> ✅ **Correction — say it out loud:** "It cannot. Partial dependency means depending on PART of a composite key; with a one-column key there is no 'part', so any 1NF relation with a simple key is automatically in 2NF."

> 🎯 **Exam-ready answer:** "A relation is in second normal form (2NF) if it is in 1NF and contains no partial dependencies — every non-key attribute is fully functionally dependent on the entire primary key. Partial dependencies occur only with composite keys. They are removed by creating a new relation for each part of the key with the attributes it determines, leaving only fully dependent attributes in the original relation."

> 🎙️ Speaker note: ~8 min. Point at the orange and amber arrows. Key terms: 2NF · partial dependency · full functional dependency · composite key · decomposition.

#### Concept 4 — Third Normal Form (3NF) — remove transitive dependencies `[THEORY]` `[~8 min]`

[SLIDE] **Key, the whole key, and nothing but the key.**

> **Deliver:** Define it. **A relation is in third normal form (3NF) when it is in 2NF and has no transitive
> dependency — no non-key attribute determines another non-key attribute.** If `key → A → B`, then B depends on the
> key only *through* A.
> - In `STUDENT_2NF(student_id, name, programme_code, programme_name)`: student_id → programme_code, and
>   programme_code → programme_name. So programme_name reaches the key only through programme_code — **transitive**.
> - **The fix:** move A and B into a new relation where A is the key — `PROGRAMME(programme_code, programme_name)` —
>   and keep A in the original relation as a **foreign key**.
> - **Memory hook** (write it on the board): every non-key attribute must depend on **the key, the whole key, and
>   nothing but the key**. "The key" = 1NF, "the whole key" = 2NF, "nothing but the key" = 3NF.
> - **3NF is the usual target** for business systems such as the SIS. BCNF and 4NF exist, but they are beyond this
>   course (they are covered in IT 220).
>
> Walk up the ladder in the picture, naming at each step the one problem it removes.

> 🖼️ Visual: `s29_nf_ladder.png` — four rising steps. **UNNORMALIZED** (grey) — *repeating group {course, marks…} inside one record*; arrow labelled *flatten: one row per student per course* up to **1NF** (teal) — *atomic values, no repeating groups; key = student_id+course*; arrow labelled *split off what depends on student_id / course_code only* up to **2NF** (blue) — *1NF + NO partial dependency on part of a composite key*; arrow labelled *split off prog_code → prog_name* up to **3NF** (navy) — *2NF + NO transitive dependency between non-key attributes*. Top left: *Memory hook: the key, the WHOLE key, and NOTHING BUT the key.*

- 🇳🇵 **Local example (walk through it):** After 2NF, STUDENT_2NF(student_id, name, programme_code, programme_name) still has student_id → programme_code → programme_name. When TU renames 'Bachelor of Information Management', 600 BIM rows would need editing. 3NF splits PROGRAMME(programme_code, programme_name) and STUDENT(student_id, name, programme_code) — the rename becomes one row.

> ❌ **Common misconception:** *"3NF means splitting until every table has two columns."*
> ✅ **Correction — say it out loud:** "Over-splitting loses nothing in theory but adds joins with no benefit. Split only where a real partial or transitive dependency exists; STUDENT keeps name, dob, phone and programme_code together because they all depend on student_id alone."

> 🎯 **Exam-ready answer:** "A relation is in third normal form (3NF) if it is in 2NF and has no transitive dependencies — no non-key attribute is functionally dependent on another non-key attribute. A transitive dependency key → A → B is removed by placing A and B in a new relation with A as its primary key and keeping A in the original relation as a foreign key. 3NF relations have every non-key attribute depending on the key, the whole key, and nothing but the key."

> 🎙️ Speaker note: ~8 min. Walk up the ladder; tie each step to what it removes. Key terms: 3NF · transitive dependency · non-key attribute · decomposition · foreign key.

**📊 Depth table — 1NF vs 2NF vs 3NF**

| Form | Rule | Removes | Test question | SIS example of the fix |
|---|---|---|---|---|
| 1NF | Atomic values; a key; no repeating groups | Repeating groups, lists in cells | One value per cell? | Marksheet → one row per course |
| 2NF | 1NF + no partial dependency | Facts about PART of a composite key | Does it need the whole key? | title, credit → COURSE |
| 3NF | 2NF + no transitive dependency | Facts about a non-key attribute | Does a non-key decide another? | programme_name → PROGRAMME |

*ℹ️ The 'Test question' column is the fastest exam tool: ask the three questions in order and the first 'no' tells you which normal form is broken.*

**📊 Depth table — Partial vs transitive dependency — the two look-alikes**

| Dimension | Partial dependency | Transitive dependency |
|---|---|---|
| Determinant is… | PART of a composite primary key | A NON-KEY attribute |
| Shape | (A, B) is key; A → C | Key → A, and A → C |
| Possible with a single-column key? | No | Yes |
| Removed by | 2NF | 3NF |
| SIS example | course_code → title in MARKS_1NF | programme_code → programme_name in STUDENT |
| Fix | Move C with A into a new relation | Move C with A into a new relation; A stays as FK |

*ℹ️ The single most useful row is 'Determinant is…': part of a composite key → partial (2NF); a non-key attribute → transitive (3NF). The fix is the same move either way.*

**📊 Depth table — Which normal form is violated? — diagnose SIS relations**

| Relation (key underlined in words) | Problem dependency | Violates | Fix |
|---|---|---|---|
| STUDENT(student_id, name, phones '98…, 98…') | phones is a list | 1NF | One phone per row in a separate table |
| MARKS(student_id+course_code, marks, title) | course_code → title | 2NF | Move title to COURSE |
| ENROLMENT(student_id+course_code+year, name) | student_id → name | 2NF | Move name to STUDENT |
| STUDENT(student_id, programme_code, programme_name) | programme_code → programme_name | 3NF | PROGRAMME relation |
| FEE_INVOICE(invoice_no, student_id, student_phone) | student_id → student_phone | 3NF | Phone stays in STUDENT only |
| PAYMENT(payment_id, invoice_no, method, method_name) | method → method_name | 3NF | PAYMENT_METHOD lookup |
| COURSE(course_code, title, credit) | none | — | Already 3NF |

*ℹ️ Work this as a diagnosis drill. The last row matters: COURSE is already in 3NF, so the right answer is 'do nothing' — over-splitting is also a mistake.*

#### ✏️ SOLVED PROBLEM 1 — Normalize the Model College marksheet to 3NF `[EXAMPLE]` `[~8 min]`

[SLIDE] **Normalize the Model College marksheet to 3NF**

**Problem.** The exam section's marksheet (one per student per semester) shows: student_id, name, programme_code, programme_name, and for each course: course_code, title, credit, marks; plus total credits and percentage. Normalize to 3NF, showing the functional dependencies at each step.

**Steps.**
1. **Write the unnormalized relation.** Put the repeating part in braces and drop what is calculated (total credits = SUM(credit); percentage = average of marks).
   - MARKSHEET(**student_id**, name, programme_code, programme_name, {course_code, title, credit, marks})
   - Dropped as calculated: total credits, percentage.
2. **1NF — remove the repeating group.** One row per student per course; student_id alone no longer identifies a row, so the key becomes student_id + course_code. Sita's sheet becomes four rows (IT242, IT244, MGT241, ACC240).
   - MARKS_1NF(**student_id**, **course_code**, name, programme_code, programme_name, title, credit, marks)
3. **List the functional dependencies** (confirmed with the exam chief, not read off the sample):
   - FD1: student_id → name, programme_code
   - FD2: programme_code → programme_name
   - FD3: course_code → title, credit
   - FD4: (student_id, course_code) → marks
4. **2NF — remove partial dependencies.** FD1 (and, through it, programme_name) depends on only part of the key → move to a student relation. FD3 depends on only the other part → move to COURSE. Only the fully dependent marks stays.
   - STUDENT_2NF(**student_id**, name, programme_code, programme_name) — FDs: student_id → name, programme_code; programme_code → programme_name
   - COURSE(**course_code**, title, credit) — FD: course_code → title, credit
   - MARKS(**student_id** → STUDENT, **course_code** → COURSE, marks) — FD: (student_id, course_code) → marks
5. **3NF — remove the transitive dependency.** In STUDENT_2NF, student_id → programme_code → programme_name: a non-key attribute determines another non-key attribute. Split it, keeping programme_code behind as the foreign key.
   - STUDENT(**student_id**, name, programme_code → PROGRAMME) — FD: student_id → name, programme_code
   - PROGRAMME(**programme_code**, programme_name) — FD: programme_code → programme_name
   - COURSE and MARKS are unchanged — they had no transitive dependency.
6. **Check.** In every relation each non-key attribute depends on the key, the whole key, and nothing but the key. Join MARKS–STUDENT–PROGRAMME–COURSE and the original marksheet prints again with nothing lost; the totals are recalculated at print time.

**Worked answer.** 3NF result: STUDENT(student_id, name, programme_code→PROGRAMME) · PROGRAMME(programme_code, programme_name) · COURSE(course_code, title, credit) · MARKS(student_id→STUDENT, course_code→COURSE, marks) with key (student_id, course_code). Total credits and percentage are calculated when the marksheet is printed. (In the full SIS, MARKS also carries exam_type → EXAM_TYPE in its key.)

> 🎙️ Speaker note: ~8 min. Students write each step before you reveal it.

[SLIDE] **The dependencies we found in MARKS_1NF**

> 🖼️ Visual: `s29_fd_diagram.png` — the diagram described in S29 Concept 3, shown again here as the worked result.
>
> *Caption on the slide: Full (green) stays · partial (orange, amber) removed by 2NF · transitive (blue) removed by 3NF.*

[SLIDE] **The marksheet in 3NF — four relations**

> 🖼️ Visual: `s29_marksheet_3nf.png` — four relation strips, each a navy name cell followed by attribute cells (primary-key cells teal, bold and underlined; foreign-key cells amber with '→ TABLE'): `STUDENT(student_id, name, programme_code → PROGRAMME)` — labelled *from the PARTIAL student_id → …*; `PROGRAMME(programme_code, programme_name)` — *from the TRANSITIVE prog_code → prog_name*; `COURSE(course_code, title, credit)` — *from the PARTIAL course_code → …*; `MARKS(student_id, course_code, marks)` with both key cells teal (each is PK and FK) — *the FULL dependency stays with the whole key*. A legend explains the teal and amber colouring.
>
> *Caption on the slide: Each relation is about one thing; joining them reprints the original marksheet.*

[SLIDE] **The fee receipt — an unnormalized user view**

> 🖼️ Visual: `s29_fee_receipt.png` — a cream receipt headed **MODEL COLLEGE — FEE RECEIPT**: Receipt no R-8841; Date (BS) 2083-08-04; Student MC1001 Sita Gurung; Programme 'BIM — Bachelor of Info. Mgmt'; Paid by eSewa. A grid of fee heads — TUI Tuition fee 28,000; EXM Exam fee 1,650; LAT Late fee 350 — is circled with a dashed red line; below it 'TOTAL NPR 30,000'. On the right: *As one record:* `RECEIPT(receipt_no, date_bs, student_id, student_name, programme_code, programme_name, method, {fee_head_code, head_name, amount}, total)`; in red, *{…} repeating group (many fee heads per receipt) → not 1NF*; in amber, *total is calculated (sum) → do not store it*.
>
> *Caption on the slide: One receipt lists several fee heads (tuition, exam, late fee) → a repeating group.*

#### ✏️ SOLVED PROBLEM 2 — Normalize the fee receipt to 3NF `[EXAMPLE]` `[~7 min]`

[SLIDE] **Normalize the fee receipt to 3NF**

**Problem.** Receipt R-8841 shows: receipt_no, date (BS), student_id, student_name, programme_code, programme_name, payment method, and lines of fee_head_code, head_name, amount; plus a total. Each receipt is for one student. Normalize to 3NF.

**Steps.**
1. **Write the unnormalized relation and drop the calculated total** (it is SUM(amount)).
   - RECEIPT(**receipt_no**, date_bs, student_id, student_name, programme_code, programme_name, method, {fee_head_code, head_name, amount})
2. **1NF — one row per receipt per fee head.** Receipt R-8841 becomes three rows (TUI 28,000; EXM 1,650; LAT 350). Key = receipt_no + fee_head_code.
   - RECEIPT_1NF(**receipt_no**, **fee_head_code**, date_bs, method, student_id, student_name, programme_code, programme_name, head_name, amount)
3. **List the functional dependencies:**
   - FD1: receipt_no → date_bs, method, student_id
   - FD2: student_id → student_name, programme_code
   - FD3: programme_code → programme_name
   - FD4: fee_head_code → head_name
   - FD5: (receipt_no, fee_head_code) → amount
4. **2NF — remove partial dependencies.** Everything determined by receipt_no alone (FD1, and through it FD2–FD3) moves out; head_name (FD4) moves out with fee_head_code.
   - RECEIPT_2NF(**receipt_no**, date_bs, method, student_id, student_name, programme_code, programme_name) — FDs: FD1, FD2, FD3
   - FEE_HEAD(**fee_head_code**, head_name) — FD: FD4
   - RECEIPT_LINE(**receipt_no** → RECEIPT, **fee_head_code** → FEE_HEAD, amount) — FD: FD5
5. **3NF — remove transitive dependencies, one at a time.** In RECEIPT_2NF, receipt_no → student_id → student_name, programme_code is transitive → split off STUDENT. Inside the new STUDENT, programme_code → programme_name is transitive again → split off PROGRAMME.
   - RECEIPT(**receipt_no**, date_bs, method, student_id → STUDENT) — FD: receipt_no → date_bs, method, student_id
   - STUDENT(**student_id**, student_name, programme_code → PROGRAMME) — FD: student_id → student_name, programme_code
   - PROGRAMME(**programme_code**, programme_name) — FD: programme_code → programme_name
   - RECEIPT_LINE and FEE_HEAD are unchanged.
6. **Check and compare.** Five relations, each about one thing. STUDENT and PROGRAMME are the same relations solved problem 1 produced from the marksheet — two user views have discovered the same facts, which is exactly what S31's merging step deals with.

**Worked answer.** 3NF result: RECEIPT(receipt_no, date_bs, method, student_id→STUDENT) · RECEIPT_LINE(receipt_no→RECEIPT, fee_head_code→FEE_HEAD, amount) · FEE_HEAD(fee_head_code, head_name) · STUDENT(student_id, student_name, programme_code→PROGRAMME) · PROGRAMME(programme_code, programme_name). The total is calculated. STUDENT and PROGRAMME are the same relations as in solved problem 1 — S31 merges such overlaps.

> 🎙️ Speaker note: ~7 min.

[SLIDE] **The fee receipt in 3NF — five relations**

> 🖼️ Visual: `s29_receipt_3nf.png` — five relation strips with labels on the right: `RECEIPT(receipt_no, date_bs, method, student_id → STUDENT)` — *partial: receipt_no → …*; `RECEIPT_LINE(receipt_no, fee_head_code, amount)` with both key cells teal — *full: both keys → amount*; `FEE_HEAD(fee_head_code, head_name)` — *partial: fee_head_code → …*; `STUDENT(student_id, student_name, programme_code → PROGRAMME)` — *transitive: receipt_no → student_id → name*; `PROGRAMME(programme_code, programme_name)` — *transitive: prog_code → programme_name*.
>
> *Caption on the slide: Notice STUDENT and PROGRAMME appear again — the same facts from a different user view.*

#### 🛠 ACTIVITY — "Normalize the exam form" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Normalize the exam form**

> **Run it:**
> 1. In pairs: the paper exam form shows form_id, student_id, student_name, semester, and a list of course_code +
>    title the student will sit.
> 2. Write the unnormalized relation and identify the repeating group.
> 3. List the functional dependencies.
> 4. Take it to 3NF and name each relation's key.

> 🎙️ Expected answer / what to draw out: EXAM_FORM(form_id, student_id, semester, status) · EXAM_FORM_COURSE(form_id,
> course_code) · STUDENT(student_id, name…) · COURSE(course_code, title…). FDs: form_id → student_id, semester;
> student_id → name; course_code → title. Partial: form_id → …, course_code → title. Transitive: form_id → student_id
> → name.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** A relation with a single-column primary key that is in 1NF is automatically in:
a) 3NF  b) ✅ **2NF**  c) BCNF  d) none
*(Why: partial dependencies need a composite key.)*

**MCQ 2.** In STUDENT(student_id, programme_code, programme_name), programme_name is:
a) partially dependent  b) ✅ **transitively dependent**  c) a candidate key  d) a repeating group

**MCQ 3.** Total credits on the marksheet should be:
a) stored in STUDENT  b) stored in MARKS  c) ✅ **calculated when printed**  d) a key

**MCQ 4.** course_code → title in MARKS(student_id, course_code, title, marks) violates:
a) 1NF  b) ✅ **2NF**  c) 3NF  d) nothing

**Discussion prompt:** *Why must functional dependencies come from business rules, not sample data?*

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** Every form and report you will design (receipts, marksheets, bills) is a 'user view'. Normalizing them is how a designer turns paperwork into a reliable database — the core skill of the TU exam questions on this unit. When you design a system for a cooperative, a clinic or a school in your lab project, collect their paper forms and printed reports first — each one is a user view waiting to be normalized.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. Functional dependency A → B (business rule) drives normalization; A is the determinant.
2. 1NF: no repeating groups · 2NF: no partial dependency on part of a key · 3NF: no transitive dependency.
3. Normalize each user view (marksheet, receipt): flatten, split partials, split transitives, drop calculated fields.

**Next session (S30):** Transforming the SIS E-R diagram from Unit 5 into relations, rule by rule.

---
---

# S30 — Transforming E-R Diagrams into Relations
**Lecture hour 3 of 8 (Unit 6) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **Transforming E-R Diagrams into Relations — the opening story**

> **Deliver (≈2 min):** In Unit 5 we drew the SIS as boxes, diamonds and ovals: programmes, teachers who teach and
> coordinate, students who enrol in many courses, marks that need a student, a course AND an exam type, courses that
> are prerequisites of other courses. MySQL understands none of those shapes — only tables with keys. Every shape in
> an E-R diagram therefore needs a translation rule. Ten rules turn any E-R diagram into tables.
>
> **Run a quick reaction (≈3 min):** Show the SIS E-R picture from Unit 5 and ask: "MySQL has no CREATE DIAMOND
> statement — so where does 'enrols in' go?" Let two or three students guess (a column in STUDENT? a column in
> COURSE?). Each guess runs into a problem, which is the point: every shape needs a rule. Land the agenda: **entities
> & attributes → multivalued attributes & weak entities → binary relationships → unary, ternary, supertype/subtype →
> the full SIS transformation.**

> 🎙️ Speaker note: Show the SIS E-R picture first. Agenda: entities & attributes → multivalued & weak → binary
> relationships → unary, ternary, supertype/subtype → full SIS transformation.

---

### 📚 CONTENT `[~35 min]`

[SLIDE] **The SIS E-R model we will transform**

> 🖼️ Visual: `s30_sis_er.png` — nine entity boxes. Across the top, PROGRAMME and TEACHER joined by a line marked 1 … 1 *coordinates*. PROGRAMME is joined 1 … N to STUDENT (*enrols*) and 1 … N to COURSE (*offers*); TEACHER is joined 1 … N to COURSE (*teaches*). Between STUDENT and COURSE is the diamond **ENROLMENT {semester, year}** marked M … N. On COURSE's right a diamond **prereq {min_grade}** connects COURSE to itself, M … N (unary). Below, a diamond **MARKS {marks}** connects STUDENT, COURSE and EXAM_TYPE — labelled *ternary: STUDENT + COURSE + EXAM_TYPE*. STUDENT is joined 1 … N to GUARDIAN (*has*), to EXAM_FORM and to FEE_INVOICE, and FEE_INVOICE 1 … N to PAYMENT. Legend: *Boxes = entities · diamonds = relationships · { } = attributes · 1 / N / M = cardinality.*
>
> *Caption on the slide: Same entities as Unit 5. By the end of this session every box, diamond and oval becomes a relation.*

#### Concept 1 — Regular Entities & Composite Attributes `[THEORY]` `[~6 min]`

[SLIDE] **Entity → relation · identifier → PK · composite → its parts.**

> **Deliver:** This is the easy rule, so move quickly. **Each regular (strong) entity becomes a relation: the entity's
> identifier becomes the primary key, and each simple attribute becomes a column.**
> - STUDENT → `STUDENT(student_id, name, dob, phone, …)`; the identifier student_id becomes the PK.
> - **A composite attribute is stored as its parts.** The E-R shows `address` made of tole, ward, municipality and
>   district. The relation gets four columns — tole, ward_no, municipality, district — and no column called "address".
> - **Derived attributes are usually not stored.** Age can be worked out from dob at any moment; storing it means it
>   is wrong a year later.
> - **Naming:** call the relation after the entity, singular and in capitals — STUDENT, COURSE, PROGRAMME.
>
> Ask why splitting address matters, and take the answer you want: "so the principal can count students by district
> with one query instead of reading 1,800 free-text addresses."

- 🇳🇵 **Local example (walk through it):** Model College's E-R shows PROGRAMME(programme_code, name, years) and STUDENT with composite attribute address. They become PROGRAMME(programme_code, name, years) and STUDENT(student_id, name, dob, phone, tole, ward_no, municipality, district, programme_code). Now the principal can ask 'how many students come from Syangja district?' with one query.

> ❌ **Common misconception:** *"Store address as one long text column — it's simpler."*
> ✅ **Correction — say it out loud:** "One text blob cannot be searched or grouped reliably ('Syangja', 'syanja', 'Syangja Dist.'). Splitting the composite into its parts is what makes district-wise reports possible."

> 🎯 **Exam-ready answer:** "Each regular entity type is transformed into a relation with the same name; its identifier becomes the primary key and each simple attribute becomes an attribute of the relation. A composite attribute is represented by its component simple attributes (e.g. tole, ward, municipality, district), not by the composite name. Derived attributes are normally not stored but calculated."

> 🎙️ Speaker note: ~6 min. Quick; most students know this from IT 220. Key terms: regular entity · identifier → primary key · simple attribute · composite attribute · derived attribute.

#### Concept 2 — Multivalued Attributes & Weak Entities `[THEORY]` `[~8 min]`

[SLIDE] **Multivalued → new table · weak entity → owner's key + its own partial key.**

> **Deliver:** Two rules that both produce a key made of *two* parts.
>
> **Multivalued attribute.** If a guardian can have several phones, `{phone}` cannot live in GUARDIAN — one cell would
> need a list, which breaks 1NF. **The rule: create a new relation holding the owner's primary key plus the attribute;
> together they form the composite primary key, and the owner's key is also a foreign key.** →
> `GUARDIAN_PHONE(guardian_id, phone)`. Sita's father with an Ncell and an NTC number is simply two rows.
> - Never `phone1, phone2, phone3` columns: they cap the count, leave most cells null, and force every query to check
>   three columns.
>
> **Weak entity.** A weak entity cannot be identified on its own. "Instalment 1" means nothing until you say *of which
> invoice*. **The rule: the relation's primary key is the owner's primary key plus the weak entity's partial
> identifier; the owner's key is also a foreign key.** → `INSTALMENT(invoice_no, instalment_no, amount, due_date)`.
>
> Be clear that both are **illustrations**: the core SIS keeps one phone per GUARDIAN row and has no instalments — but
> the rules are examinable.

> 🖼️ Visual: `s30_patterns_b.png` — two panels. **Panel (c) — if GUARDIAN had many {phone}s:** the entity GUARDIAN with a double-ringed (multivalued) oval *phone*; an arrow down to the rule *Move the multivalued attribute to a NEW relation: key = owner's key + the value*, and the result `GUARDIAN(guardian_id, name)` plus `GUARDIAN_PHONE(guardian_id, phone)` where both columns are key and guardian_id is also an FK; note: *Father with 2 mobiles = 2 rows (no 'phone2')*. **Panel (d) — illustration: PERSON → STUDENT / TEACHER / STAFF:** a PERSON supertype box with lines down to three subtype boxes; the rule *One relation for the supertype + one per subtype; subtype key = supertype key (also an FK)*; the result `PERSON(person_id, name, phone, address, person_type)`, `STUDENT(student_id → PERSON, dob, programme_code → PROGRAMME)`, `TEACHER(teacher_id → PERSON, department)` and *(STAFF likewise)*.

- 🇳🇵 **Local example (walk through it):** In the SIS each GUARDIAN row has one phone. If the college later wants several (Sita's father has Ncell and NTC numbers), the rule gives GUARDIAN_PHONE(guardian_id, phone): two rows, and the dues-SMS job loops over both. If the college later lets families pay a semester fee in two instalments, INSTALMENT(invoice_no, instalment_no, …) — weak, owned by FEE_INVOICE — holds 'instalment 1 of INV-622'.

> ❌ **Common misconception:** *"Add phone1 and phone2 columns — guardians rarely have more."*
> ✅ **Correction — say it out loud:** "Then the third number has nowhere to go, most phone2 cells are null, and every query must check both columns. A separate relation handles any number of phones cleanly."

> 🎯 **Exam-ready answer:** "A multivalued attribute is mapped to a separate relation containing the owner's primary key and the multivalued attribute; together they form the composite primary key, and the owner's key is also a foreign key (e.g. GUARDIAN_PHONE(guardian_id, phone)). A weak entity becomes a relation whose primary key is the owner's primary key plus the weak entity's partial identifier, with the owner's key as a foreign key."

> 🎙️ Speaker note: ~8 min. Panel (c) of the picture. GUARDIAN_PHONE and INSTALMENT are illustrations, not in the core SIS. Key terms: multivalued attribute · weak entity · partial identifier · identifying owner · composite primary key.

#### Concept 3 — Binary Relationships: 1:N, M:N and 1:1 `[THEORY]` `[~9 min]`

[SLIDE] **1:N → FK on the many side · M:N → new table · 1:1 → FK on one side.**

> **Deliver:** Now the rules students use most. **A relationship becomes foreign keys** — and where the foreign key
> goes depends on the cardinality.
> - **1:N — put the PK of the 1-side into the N-side as a foreign key.** One programme has many students, so
>   `programme_code` goes inside STUDENT. (Inside PROGRAMME it would need a list of 600 student IDs.)
> - **M:N — create a new associative relation** whose key combines both entities' keys. STUDENT enrols in COURSE →
>   `ENROLMENT(student_id, course_code, year, semester)`. The relationship's own attributes (semester, year) live
>   here, because they describe the *enrolment*, not the student or the course.
> - **1:1 — put a foreign key on one side, preferably the optional side**, and make it UNIQUE. Every programme may
>   have one coordinator, and a teacher coordinates at most one programme → `PROGRAMME.coordinator_id → TEACHER`, NULL
>   allowed, UNIQUE.
>
> Ask the class: "Why not put course_code inside STUDENT?" Let them discover that Sita takes four courses, so one
> column would need four values.

> 🖼️ Visual: `s30_patterns_a.png` — two panels. **(a) 1 : N — PROGRAMME offers STUDENT:** PROGRAMME —1— ◇offers◇ —N— STUDENT; an arrow to the rule *Put the 1-side's key into the N-side as a FOREIGN KEY*; result `PROGRAMME(programme_code, name, years)` and `STUDENT(student_id, name, programme_code → PROGRAMME)`. **(b) M : N — STUDENT enrols in COURSE:** STUDENT —M— ◇ENROLMENT◇ {semester, year} —N— COURSE; the rule *Make a NEW (associative) relation; its key = both entity keys (+ year)*; result `ENROLMENT(student_id, course_code, year, semester)` with student_id → STUDENT and course_code → COURSE, and the note *year is in the key so a back-paper student can re-enrol in the same course in a later year.*

- 🇳🇵 **Local example (walk through it):** Why not put course_code inside STUDENT? Sita takes four courses this semester, so one column would need four values (not 1NF). Why not student_id inside COURSE? IT242 has 120 students. The M:N 'enrols in' therefore becomes ENROLMENT(student_id, course_code, year, semester) — one row per student per course per year; year in the key lets a back-paper student re-enrol.

> ❌ **Common misconception:** *"For M:N, put the foreign key on whichever side you like."*
> ✅ **Correction — say it out loud:** "Any single FK forces a list into a cell or duplicates whole rows. M:N always needs a third, associative relation — and that relation is also where relationship attributes like semester and year belong."

> 🎯 **Exam-ready answer:** "Binary relationships are represented with foreign keys. In a 1:N relationship the primary key of the entity on the 1-side becomes a foreign key in the relation on the N-side. An M:N relationship becomes a new associative relation whose primary key combines the primary keys of both entities (each also a foreign key) and which holds the relationship's attributes. A 1:1 relationship places a foreign key in one relation, preferably the optional side."

> 🎙️ Speaker note: ~9 min. Ask: why not put course_code inside STUDENT? (a student has many courses). Key terms: 1:N · M:N · 1:1 · associative relation · relationship attribute · foreign key.

**📊 Depth table — 1:1 vs 1:N vs M:N — how each becomes relations**

| Cardinality | Mapping rule | Where the FK goes | SIS example |
|---|---|---|---|
| 1 : 1 | FK on one side (prefer optional side) | Either table; UNIQUE on FK | PROGRAMME.coordinator_id → TEACHER |
| 1 : N | PK of 1-side copied into N-side | The 'many' table | STUDENT.programme_code → PROGRAMME |
| M : N | New associative relation | Both keys inside the new table | ENROLMENT(student_id, course_code, year) |
| M : N with attributes | Same; attributes go in new table | New table | ENROLMENT also holds semester |

*ℹ️ The 'Where the FK goes' column is what students get wrong under exam pressure: in 1:N the FK always goes to the 'many' table; in M:N neither original table gets one — the new table holds both.*

#### Concept 4 — Unary, Ternary & Supertype/Subtype Relationships `[THEORY]` `[~8 min]`

[SLIDE] **Unary → self-FK · ternary → 3-key table · subtypes share the supertype's key.**

> **Deliver:** Three special shapes, each with a short rule.
> - **Unary (recursive) relationship** — an entity related to itself. If it is **1:N** (a teacher supervises other
>   teachers), add a **self-referencing foreign key**: `TEACHER(teacher_id, …, supervisor_id → TEACHER)`. If it is
>   **M:N** (a course can have many prerequisites and be a prerequisite of many), create an **associative relation
>   with two foreign keys to the same table**: `PREREQUISITE(course_code, prereq_code, min_grade)`.
> - **Ternary relationship** — one fact that needs three participants at once. A mark belongs to a student, a course
>   *and* an exam type. **Create one associative relation with three foreign keys**, usually all in the key:
>   `MARKS(student_id, course_code, exam_type, marks)`.
> - **Supertype/subtype** — PERSON with common data, and STUDENT / TEACHER / STAFF with their own extra data. **Create
>   one relation per type; each subtype's primary key is the supertype's key, which is also a foreign key.** A
>   `person_type` column (the subtype discriminator) says which subtype a row belongs to.
>
> Tell students which are real and which are teaching illustrations: PREREQUISITE and MARKS are in the core SIS;
> TEACHER supervises TEACHER and the PERSON hierarchy are illustrations.

- 🇳🇵 **Local example (walk through it):** Marks at Model College need three things at once: which student, which course, and which exam type (internal, final, back). That is a ternary relationship, so MARKS(student_id, course_code, exam_type, marks) has all three keys in its PK, each an FK. EXAM_TYPE(exam_type, name, weight) holds the weight once — the result program reads it instead of hard-coding 40/60.

> ❌ **Common misconception:** *"A ternary is just two binary relationships."*
> ✅ **Correction — say it out loud:** "Splitting MARKS into STUDENT–COURSE and COURSE–EXAM_TYPE loses which exam type a student's mark belongs to. When a fact needs all three participants, keep one associative relation with all three keys."

> 🎯 **Exam-ready answer:** "A unary 1:N relationship adds a foreign key in the same relation referencing its own primary key; a unary M:N relationship becomes an associative relation with two foreign keys to the same relation. A ternary relationship becomes an associative relation whose key includes the three participating primary keys. For a supertype/subtype hierarchy, create a relation for the supertype (with a subtype discriminator) and one per subtype whose primary key is the supertype's key, also a foreign key."

> 🎙️ Speaker note: ~8 min. PREREQUISITE and MARKS are in the core SIS; the PERSON supertype is a teaching illustration. Key terms: unary (recursive) relationship · ternary relationship · supertype · subtype · subtype discriminator.

**📊 Depth table — Unary, ternary and supertype/subtype — mapped**

| E-R construct | SIS-style example | Resulting relation(s) | Benefit |
|---|---|---|---|
| Unary 1:N | TEACHER supervises TEACHER (illus.) | TEACHER(teacher_id, …, supervisor_id→TEACHER) | HOD hierarchy in one table |
| Unary M:N | COURSE requires COURSE | PREREQUISITE(course_code, prereq_code, min_grade) | Any number of prerequisites |
| Ternary | STUDENT + COURSE + EXAM_TYPE | MARKS(student_id, course_code, exam_type, marks) | One mark per student-course-exam |
| Supertype | PERSON (name, phone, address) | PERSON(person_id, …, person_type) | Common data stored once |
| Subtype | STUDENT is a PERSON | STUDENT(student_id→PERSON, dob, programme_code) | Student-only fields separate |
| Subtype | TEACHER (and STAFF) is a PERSON | TEACHER(teacher_id→PERSON, department) | No null 'dob' for teachers |

*ℹ️ The Benefit column answers 'why bother with the special rule?' — e.g. the subtype split means teachers never carry an empty dob column, and PREREQUISITE allows any number of prerequisites.*

[SLIDE] **Supertype/subtype mapping (illustration) — PERSON → STUDENT / TEACHER / STAFF**

> 🖼️ Visual: `s30_patterns_b.png` — the diagram described in S30 Concept 2, shown again here as the worked result.
>
> *Caption on the slide: One relation per type; subtype key = supertype key (PK and FK); person_type says which subtype a row is. The core SIS keeps STUDENT and TEACHER as plain entities.*

**📊 Depth table — E-R → relation mapping rules (the whole set on one page)**

| If the E-R shows… | Then create / do… | Key of the result | SIS example |
|---|---|---|---|
| Regular entity | A relation | Entity identifier | STUDENT, COURSE, PROGRAMME |
| Composite attribute | Its parts as columns | — | address → tole, ward, district |
| Multivalued attribute | New relation (owner key + value) | Both | GUARDIAN_PHONE (illustration) |
| Weak entity | Relation with owner's key + partial key | Composite | INSTALMENT (illustration) |
| 1:N relationship | FK on the N-side | — | STUDENT.programme_code |
| 1:1 relationship | FK on the optional side | — | PROGRAMME.coordinator_id |
| M:N relationship | Associative relation | Both entity keys (+) | ENROLMENT |
| Unary 1:N | Self-referencing FK | — | TEACHER.supervisor_id (illustration) |
| Unary M:N | Associative relation, 2 FKs to same table | Both FKs | PREREQUISITE |
| Ternary | Associative relation with 3 FKs | Usually all three | MARKS (STUDENT+COURSE+EXAM_TYPE) |
| Supertype/subtype | One relation per type, shared key | Supertype key | PERSON → STUDENT/TEACHER (illus.) |

*ℹ️ This is the one-page decision aid for the whole session: find the shape in the left column, apply the rule, and check the key. Students should be able to reproduce it from memory for the exam.*

#### ✏️ SOLVED PROBLEM — Transform the SIS E-R diagram into relations `[EXAMPLE]` `[~10 min]`

[SLIDE] **Transform the SIS E-R diagram into relations**

**Problem.** Transform the Model College E-R (Unit 5) into relations with PKs and FKs. Entities: PROGRAMME, TEACHER, STUDENT, GUARDIAN, COURSE, EXAM_TYPE, FEE_INVOICE, PAYMENT, EXAM_FORM. Relationships: TEACHER coordinates PROGRAMME (1:1, optional) · PROGRAMME enrols STUDENT (1:N) · PROGRAMME offers COURSE (1:N) · TEACHER teaches COURSE (1:N) · STUDENT has GUARDIAN (1:N) · STUDENT–COURSE M:N via ENROLMENT {semester, year} · COURSE prerequisite of COURSE (unary M:N {min_grade}) · MARKS ternary STUDENT+COURSE+EXAM_TYPE {marks} · STUDENT 1:N FEE_INVOICE 1:N PAYMENT · STUDENT 1:N EXAM_FORM.

**Steps.**
1. **Regular entities → relations; identifier → PK.** PROGRAMME(**programme_code**, name, years) · TEACHER(**teacher_id**, name, department) · STUDENT(**student_id**, name, dob, phone, address) · GUARDIAN(**guardian_id**, name, phone, relation) · COURSE(**course_code**, title, credit, semester) · EXAM_TYPE(**exam_type**, name, weight) · FEE_INVOICE(**invoice_no**, semester, amount, due_date) · PAYMENT(**payment_id**, amount, method, paid_on) · EXAM_FORM(**form_id**, semester, status).
2. **1:N → FK on the N-side.** STUDENT.programme_code → PROGRAMME · COURSE.programme_code → PROGRAMME · COURSE.teacher_id → TEACHER · GUARDIAN.student_id → STUDENT · FEE_INVOICE.student_id → STUDENT · PAYMENT.invoice_no → FEE_INVOICE · EXAM_FORM.student_id → STUDENT.
3. **1:1 coordinates (optional) → FK on the optional side.** PROGRAMME.coordinator_id → TEACHER, NULL allowed, UNIQUE (one programme per coordinator).
4. **M:N STUDENT–COURSE → associative relation.** ENROLMENT(**student_id** → STUDENT, **course_code** → COURSE, **year**, semester); year is in the key so a back-paper student can re-enrol.
5. **Unary M:N prerequisite → associative relation with two FKs to COURSE.** PREREQUISITE(**course_code** → COURSE, **prereq_code** → COURSE, min_grade).
6. **Ternary → one relation with three FKs, all in the key.** MARKS(**student_id** → STUDENT, **course_code** → COURSE, **exam_type** → EXAM_TYPE, marks). Finally check that every relation is in 3NF and every FK points to an existing PK.

**The resulting schema, relation by relation** (bold = primary key, `→` = foreign key):
- PROGRAMME(**programme_code**, name, years, coordinator_id → TEACHER)
- TEACHER(**teacher_id**, name, department)
- STUDENT(**student_id**, name, dob, phone, address, programme_code → PROGRAMME)
- GUARDIAN(**guardian_id**, name, phone, relation, student_id → STUDENT)
- COURSE(**course_code**, title, credit, semester, programme_code → PROGRAMME, teacher_id → TEACHER)
- PREREQUISITE(**course_code** → COURSE, **prereq_code** → COURSE, min_grade)
- ENROLMENT(**student_id** → STUDENT, **course_code** → COURSE, **year**, semester)
- EXAM_TYPE(**exam_type**, name, weight)
- MARKS(**student_id** → STUDENT, **course_code** → COURSE, **exam_type** → EXAM_TYPE, marks)
- FEE_INVOICE(**invoice_no**, student_id → STUDENT, semester, amount, due_date)
- PAYMENT(**payment_id**, invoice_no → FEE_INVOICE, amount, method, paid_on)
- EXAM_FORM(**form_id**, student_id → STUDENT, semester, status)

**Worked answer.** 12 relations: PROGRAMME(programme_code, name, years, coordinator_id→TEACHER) · TEACHER · STUDENT(…, programme_code→PROGRAMME) · GUARDIAN(…, student_id→STUDENT) · COURSE(…, programme_code→PROGRAMME, teacher_id→TEACHER) · PREREQUISITE(course_code, prereq_code, min_grade) · ENROLMENT(student_id, course_code, year, semester) · EXAM_TYPE · MARKS(student_id, course_code, exam_type, marks) · FEE_INVOICE · PAYMENT · EXAM_FORM. All in 3NF.

> 🎙️ Speaker note: ~10 min. This is the unit's core procedural skill — let pairs attempt steps 1–3 first.

[SLIDE] **Final SIS relational schema — people & programmes**

> 🖼️ Visual: `s30_sis_schema_a.png` — six relation strips (teal = PK, amber = FK with its target): `PROGRAMME(programme_code, name, years, coordinator_id → TEACHER)`; `TEACHER(teacher_id, name, department)`; `STUDENT(student_id, name, dob, phone, address, programme_code → PROGRAMME)`; `GUARDIAN(guardian_id, name, phone, relation, student_id → STUDENT)`; `COURSE(course_code, title, credit, semester, programme_code → PROGRAMME, teacher_id → TEACHER)`; `PREREQUISITE(course_code → COURSE, prereq_code → COURSE, min_grade)` with both key cells teal. Footnote: *coordinator_id: optional (NULL allowed) and UNIQUE — that is how a 1:1 is enforced. PREREQUISITE: both keys point to COURSE (unary M:N).*
>
> *Caption on the slide: Teal = primary key; amber = foreign key; a teal cell with '→ X' is both. PROGRAMME↔TEACHER is the 1:1; PREREQUISITE is the unary M:N.*

[SLIDE] **Final SIS relational schema — courses, marks, fees, exam forms**

> 🖼️ Visual: `s30_sis_schema_b.png` — six more strips: `ENROLMENT(student_id → STUDENT, course_code → COURSE, year, semester)` with the first three cells teal; `EXAM_TYPE(exam_type, name, weight)`; `MARKS(student_id → STUDENT, course_code → COURSE, exam_type → EXAM_TYPE, marks)` with three teal key cells and the note *MARKS = ternary: its key has all three participants' keys*; `FEE_INVOICE(invoice_no, student_id → STUDENT, semester, amount, due_date)`; `PAYMENT(payment_id, invoice_no → FEE_INVOICE, amount, method, paid_on)`; `EXAM_FORM(form_id, student_id → STUDENT, semester, status)`.
>
> *Caption on the slide: PAYMENT → FEE_INVOICE → STUDENT is the chain the exam-form dues check follows.*

#### 🛠 ACTIVITY — "Map the library extension" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Map the library extension**

> **Run it:**
> 1. The college adds a library: BOOK(accession_no, title, isbn) with multivalued {author}; STUDENT borrows BOOK (M:N,
>    attributes issue_date, return_date).
> 2. In pairs, write the relations with PKs and FKs.
> 3. Decide the key of the borrowing relation if a student may borrow the same book again later.
> 4. Share (2 min).

> 🎙️ Expected answer / what to draw out: BOOK(accession_no, title, isbn) · BOOK_AUTHOR(accession_no, author) ·
> LOAN(student_id→STUDENT, accession_no→BOOK, issue_date, return_date) with key (student_id, accession_no, issue_date)
> — issue_date in the key allows re-borrowing, like year in ENROLMENT.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** A 1:N relationship PROGRAMME–STUDENT is implemented by:
a) a new relation  b) ✅ **programme_code as FK in STUDENT**  c) student_id in PROGRAMME  d) merging both tables

**MCQ 2.** The M:N 'enrols in' with attributes semester and year becomes:
a) FK in COURSE  b) ✅ **an associative relation ENROLMENT holding both keys + semester, year**  c) a multivalued column  d) nothing

**MCQ 3.** STUDENT has GUARDIAN (1:N) is implemented by:
a) guardian_id in STUDENT  b) a new associative relation  c) ✅ **student_id as FK in GUARDIAN**  d) phone1, phone2 columns

**MCQ 4.** MARKS relates STUDENT, COURSE and EXAM_TYPE. Its primary key is:
a) student_id  b) (student_id, course_code)  c) ✅ **(student_id, course_code, exam_type)**  d) marks

**Discussion prompt:** *Why must PROGRAMME.coordinator_id be UNIQUE as well as an FK?*

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** These rules are mechanical, which is why CASE tools (MySQL Workbench, draw.io → SQL) can generate tables from an E-R diagram. Knowing them lets you check — and fix — what the tool produces. In the lab, draw your E-R diagram in draw.io or MySQL Workbench, let the tool generate tables, then check every M:N, weak entity and 1:1 against the rules table — tools often get the 1:1 and the composite keys wrong.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. Entity → relation (identifier → PK); composite → its parts; multivalued → new relation; weak → owner key + partial key.
2. 1:N → FK on the many side; M:N → associative relation (both keys + relationship attributes); 1:1 → FK on one side.
3. Unary → self-FK or 2-FK table; ternary → 3-FK table; subtypes share the supertype's key (PK + FK).

**Next session (S31):** Merging the views we normalized, and physical design: data types, integrity, files, indexes and backup.

---
---

# S31 — Merging Relations + Physical File & Database Design
**Lecture hour 4 of 8 (Unit 6) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **Merging Relations + Physical File & Database Design — the opening story**

> **Deliver (≈2 min):** The admission office calls the student's number roll_no; Accounts calls it student_id. Both
> offices have a column called phone — but Admission means the student's own mobile and Accounts means the guardian's
> number for dues SMS. Merge the two views carelessly and you get duplicate columns or, worse, SMS reminders sent to
> 18-year-olds instead of parents. Then: how will ~1,800 students' data actually sit on the server?
>
> **Run a quick reaction (≈3 min):** Put two column lists on the board — Admission's (roll_no, name, phone, address,
> prog_code, prog_name) and Accounts' (student_id, name, phone, fee_balance) — and ask: "Which columns are the same
> thing?" Most students will say name and phone. Then reveal that roll_no and student_id are the same thing, but the
> two phones are not. Land the agenda: **merging views (synonyms, homonyms, transitive dependencies, subtypes) → field
> design → integrity controls → files, indexes, denormalization, RAID & backup.**

> 🎙️ Speaker note: Agenda: merging (synonyms, homonyms, transitive, supertype/subtype) → field design → integrity
> controls → files, indexes, denormalization, RAID & backup.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Merging Relations (View Integration) `[THEORY]` `[~9 min]`

[SLIDE] **Same key → merge; then fix synonyms, homonyms, transitives, subtypes.**

> **Deliver:** Define it. **Merging relations — also called view integration — combines the normalized relations from
> different user views into one non-redundant set.** The basic move is mechanical: **relations with the same primary
> key are merged into one.** But four problems hide in the merge, and the designer must resolve each:
> - **Synonyms** — two names for the *same* attribute. Admission's roll_no and Accounts' student_id identify the same
>   student → agree on one name (student_id) and use it everywhere.
> - **Homonyms** — one name for *different* attributes. Both offices have "phone", but Admission means the student's
>   mobile and Accounts means the guardian's number for dues SMS → rename them so they can't be confused.
> - **Transitive dependencies created by the merge** — each view was in 3NF on its own, but together prog_code →
>   prog_name reappears → split it out again.
> - **Supertype/subtype situations** — two views describe "a student" with different extra fields (a hostel student, a
>   scholarship student) → model them as subtypes rather than one relation full of nulls.
>
> Show the picture and let students spot the two "phone" columns before you point at them.

> 🖼️ Visual: `s31_merge.png` — top half: **View A — Admission office** `STUDENT_A(roll_no, name, phone, address, prog_code, prog_name)` and **View B — Accounts office** `STUDENT_B(student_id, name, phone, fee_balance)`. To the right, four numbered issues: **1 SYNONYM** — roll_no ≡ student_id, same thing, two names → keep one name (student_id); **2 HOMONYM** — 'phone' = student's mobile in A but the guardian's SMS number in B → rename; **3 TRANSITIVE** — after merging, prog_code → prog_name → split off PROGRAMME; **4 DERIVED** — fee_balance = invoices − payments → calculate it, do not store it. Below a dashed line, **Merged result**: `STUDENT(student_id, name, student_phone, address, programme_code → PROGRAMME)`, `PROGRAMME(programme_code, programme_name)`, `GUARDIAN(guardian_id, name, phone, relation, student_id → STUDENT)`, with the note *fee_balance → computed by a query (SUM of FEE_INVOICE.amount − SUM of PAYMENT.amount)*.

- 🇳🇵 **Local example (walk through it):** Admission's view calls the student's number roll_no and Accounts' view calls it student_id; both have a column called phone. Merged blindly, the SIS would carry two ID columns that drift apart and one 'phone' column holding two different facts — and the dues SMS would go to 18-year-old students instead of their parents. The merge (solved problem 1 below) standardises on student_id, renames the student's mobile to student_phone, and moves the guardian's number into GUARDIAN where it belongs.

> ❌ **Common misconception:** *"If every view is already in 3NF, merging them is just putting the columns together."*
> ✅ **Correction — say it out loud:** "Merging can re-create problems the separate views did not have: synonyms become duplicate columns, homonyms become one column with two meanings, and a new transitive dependency can appear. Every merge must be followed by a fresh 3NF check."

> 🎯 **Exam-ready answer:** "Merging relations (view integration) combines the normalized relations obtained from separate user views into a single non-redundant set; relations with the same primary key are merged. Four problems must be resolved: synonyms (different names for the same attribute — adopt one name), homonyms (one name for different attributes — rename them), transitive dependencies created by the merge (normalize again to 3NF), and supertype/subtype relationships (model the specialised views as subtypes)."

> 🎙️ Speaker note: ~9 min. Picture first; let students spot the two 'phone' columns. Key terms: view integration · merging relations · synonym · homonym · transitive dependency · supertype/subtype.

**📊 Depth table — Synonym vs homonym**

| Dimension | Synonym | Homonym |
|---|---|---|
| Meaning | Different names, SAME attribute | SAME name, different attributes |
| Danger if ignored | Duplicate columns holding the same fact | One column holding two different facts |
| Fix | Agree on one standard name | Rename to distinct, meaningful names |
| SIS example | roll_no (Admission) = student_id (Accounts) | phone = student mobile vs guardian SMS number |
| Detected by | Comparing meanings across views | Asking each office what the field means |

*ℹ️ A quick memory aid: SYNonym = SAME thing (two names); HOMonym = HOMe name shared by two different things. Both are found only by asking users what a field means — the column names alone won't tell you.*

**📊 Depth table — Synonyms and homonyms found while merging Model College views**

| Fields compared | Type | Decision | What goes wrong if missed |
|---|---|---|---|
| roll_no (Admission) · student_id (Accounts) | Synonym | Use student_id everywhere | Two ID columns drift apart |
| dob · birth_date (Exam) | Synonym | Use dob | Two dates, one wrong |
| amount (FEE_INVOICE) · amount (PAYMENT) | Homonym | Keep both; billed vs paid in separate tables | Paid treated as billed → dues vanish |
| phone (Admission) · phone (Accounts) | Homonym | student_phone + GUARDIAN.phone | Dues SMS to the student, not parent |
| semester (COURSE) · semester (EXAM_FORM) | Homonym | Course's set semester vs term applied | Back-paper forms rejected |
| prog · programme_code | Synonym | Use programme_code | Joins fail on mismatched names |
| status (EXAM_FORM) · status (PAYMENT) | Homonym | form_status, payment_status | Report filters the wrong status |

*ℹ️ Notice how many homonyms there are — 'amount', 'semester', 'status', 'phone'. Generic names are the commonest source of merge errors; specific names (form_status, payment_status) prevent them.*

#### ✏️ SOLVED PROBLEM 1 — Merge the Admission and Accounts views `[EXAMPLE]` `[~7 min]`

[SLIDE] **Merge the Admission and Accounts views**

**Problem.** View A (Admission): STUDENT_A(roll_no, name, phone, address, prog_code, prog_name) — phone is the student's mobile. View B (Accounts): STUDENT_B(student_id, name, phone, fee_balance) — phone is the guardian's number for dues SMS. Merge into one 3NF set of relations.

**Steps.**
1. **Check the keys.** roll_no (Admission) and student_id (Accounts) identify the same student → **synonym**. Standardise on student_id; the two relations now share a key, so they can be merged.
   - STUDENT_A(**student_id**, name, phone, address, prog_code, prog_name)
   - STUDENT_B(**student_id**, name, phone, fee_balance)
2. **Combine the attributes.** 'name' means the same in both views → keep it once. 'phone' appears twice with different meanings, so for now label them phone(A) and phone(B).
   - STUDENT_M(**student_id**, name, phone(A), address, prog_code, prog_name, phone(B), fee_balance)
3. **Resolve the homonym 'phone'.** phone(A) is the student's own mobile → rename it student_phone. phone(B) is the guardian's number for dues SMS — a fact about the guardian, not the student → it belongs in GUARDIAN.
   - GUARDIAN(**guardian_id**, name, phone, relation, student_id → STUDENT)
4. **Remove the derived field.** fee_balance = SUM(FEE_INVOICE.amount) − SUM(PAYMENT.amount) for the student → do not store it; calculate it in a query or view.
5. **Re-check 3NF.** The merged relation contains student_id → prog_code → prog_name — a **transitive dependency created by the merge** → split off PROGRAMME and rename prog_code to the standard programme_code.
   - FDs before the split: student_id → name, student_phone, address, prog_code; prog_code → prog_name
   - STUDENT(**student_id**, name, student_phone, address, programme_code → PROGRAMME) — FD: student_id → name, student_phone, address, programme_code
   - PROGRAMME(**programme_code**, programme_name) — FD: programme_code → programme_name

**Worked answer.** STUDENT(student_id, name, student_phone, address, programme_code→PROGRAMME) · PROGRAMME(programme_code, programme_name) · GUARDIAN(guardian_id, name, phone, relation, student_id→STUDENT) · fee_balance computed from FEE_INVOICE and PAYMENT. One synonym, one homonym, one transitive dependency and one derived field resolved.

> 🎙️ Speaker note: ~7 min.

#### Concept 2 — Physical Design: Fields, Data Types, Calculated Fields & Coding `[THEORY]` `[~8 min]`

[SLIDE] **Pick the smallest type that holds every valid value and blocks invalid ones.**

> **Deliver:** Now move from *which tables* to *how each field is stored*. **Physical field design chooses, for every
> attribute, a data type that represents all valid values, allows the operations needed, uses little space, and
> improves integrity** — plus two further decisions:
> - **Data types with consequences.** Money → `DECIMAL(10,2)`, never FLOAT: binary floating point cannot store 0.10
>   exactly, and paisa errors accumulate across 9,000 payments. Phones and IDs → CHAR/VARCHAR: they are never added
>   up, and a leading zero must survive. Dates → DATE/DATETIME so that "days late" can be calculated.
> - **Calculated (derived) fields** — dues, age, late fee. Compute them when needed; store one only for a clear
>   reason, such as freezing the amount actually charged on a printed receipt.
> - **Coding** — replace long, repeated text with short codes plus a lookup table: method 'E' = eSewa, decoded through
>   PAYMENT_METHOD. It saves space and kills spelling variants ('esewa', 'E-Sewa'), at the cost of needing the decode
>   table.
>
> Rule to remember: **pick the smallest type that holds every valid value and blocks the invalid ones.** Then run the
> table, asking for each row: what breaks with the wrong choice?

- 🇳🇵 **Local example (walk through it):** Model College's late fee is NPR 50/day after the due date, max NPR 1,000. Storing late_fee in FEE_INVOICE goes stale every day. The SIS calculates it at payment time — LEAST(50 × days_late, 1000) — and records the figure actually charged on the receipt, because that historical amount must never change after the receipt is printed.

> ❌ **Common misconception:** *"Store every value you might show — it's faster."*
> ✅ **Correction — say it out loud:** "Stored calculated values go out of date the moment an input changes (a new payment changes dues). Calculate by default; store only a frozen historical figure (what was charged on that receipt) or when measured performance demands it."

> 🎯 **Exam-ready answer:** "Field design specifies, for each attribute, a data type that represents all valid values, supports the needed operations, minimizes storage and improves integrity (e.g. DECIMAL for money, DATE for dates, CHAR for codes). Calculated (derived) fields such as dues or late fee are normally computed rather than stored. Coding replaces long repeated values with short codes plus a lookup table, saving space and reducing inconsistency."

> 🎙️ Speaker note: ~8 min. Ask what breaks with each wrong choice in the table. Key terms: data type · DECIMAL vs FLOAT · calculated field · coding · lookup table · compression.

**📊 Depth table — Choosing data types for SIS fields — and what a wrong choice costs**

| Field | Good type | Wrong choice | Consequence of the wrong choice |
|---|---|---|---|
| amount (PAYMENT) | DECIMAL(10,2) | FLOAT | Totals off by paisa; audit mismatch |
| phone | CHAR(10) | INT | Arithmetic on phones; overflow on 98… |
| student_id | CHAR(6) 'MC1001' | INT auto only | Can't print the agreed ID format |
| dob / paid_on | DATE / DATETIME | VARCHAR '2060-10-28' | No date arithmetic for late fee; BS/AD mix |
| method | CHAR(1) code + lookup | VARCHAR free text | 'esewa', 'E-Sewa', 'Esewa' all differ |
| status (EXAM_FORM) | ENUM('draft','submitted','accepted') | VARCHAR(50) | Typos create unknown statuses |
| marks | DECIMAL(5,2) CHECK 0–100 | VARCHAR | 'A+' or '105' accepted |

*ℹ️ Every 'wrong choice' here is something real systems do. The consequence column shows that type choice is an integrity decision, not only a storage one.*

#### Concept 3 — Controlling Data Integrity `[THEORY]` `[~7 min]`

[SLIDE] **Put the rule in the database once — every form and program obeys it.**

> **Deliver:** Define it. **Integrity controls are rules the DBMS itself enforces on every insert and update, so bad
> data cannot enter whichever program writes it.** Valacich & George list five:
> - **Default value** — the value used when nothing is entered: `paid_on` defaults to now; an exam form starts as
>   'draft'.
> - **Input mask (picture)** — a pattern the value must match: phone = `98########`.
> - **Range control** — numeric or date limits: marks 0–100; amount > 0; late fee ≤ NPR 1,000.
> - **Null value control** — the field must have a value: a payment without student, amount or method is refused.
> - **Referential integrity** — every foreign-key value must match an existing primary key, and deletions are
>   controlled: no payment for an invoice that does not exist; no deleting a student who has payments.
>
> Then the key argument: the SIS has several doors — the web form, the mobile app, an Excel-import script, an admin
> running SQL. **A rule placed in the database guards all of them; a rule placed in one form guards only that form.**

- 🇳🇵 **Local example (walk through it):** A teacher entering marks at 10 pm types 780 instead of 78. The marks-entry form forgot to check, but the MARKS table has CHECK (marks BETWEEN 0 AND 100), so the database rejects the row and the form shows an error. The same rule protects the mobile app and the Excel-import script — none of them can save 780.

> ❌ **Common misconception:** *"Validation belongs in the form, not the database."*
> ✅ **Correction — say it out loud:** "Forms validate for a friendly message, but the SIS has several entry points (web form, mobile app, import script, admin SQL). Only rules in the database protect all of them — do both."

> 🎯 **Exam-ready answer:** "Data integrity controls are constraints enforced by the DBMS on every update. Default values supply a value when none is entered; input masks (pictures) restrict format; range controls limit numeric or date values; null value controls require a value; referential integrity ensures every foreign-key value matches an existing primary key (and controls deletions). Enforcing them in the database protects data from every application."

> 🎙️ Speaker note: ~7 min. Key terms: integrity control · default value · input mask · range control · null control · referential integrity.

**📊 Depth table — Integrity controls on the SIS — what each one prevents**

| Control | SIS rule | Bad data it stops | Consequence avoided |
|---|---|---|---|
| Default value | PAYMENT.paid_on = NOW() | Payment with no date | Late fee can't be computed |
| Default value | EXAM_FORM.status = 'draft' | Form created as 'accepted' | Unchecked form reaches exam section |
| Input mask / picture | phone = 98######## | '98460' or letters | SMS bounce |
| Range control | marks BETWEEN 0 AND 100 | Marks 780 (typo for 78) | Wrong result published |
| Range control | PAYMENT.amount > 0 | Negative payment | Hidden refunds / fraud |
| Null control | PAYMENT.method NOT NULL | Payment without method | Cash book won't reconcile |
| Referential integrity | PAYMENT.invoice_no → FEE_INVOICE | Payment for a non-existent invoice | Money with no owner |
| Referential (on delete) | Block deleting STUDENT with payments | Deleting a paying student | Lost audit trail |

*ℹ️ Read the right-hand column as the business case for each constraint. 'Money with no owner' and 'lost audit trail' are exactly the problems auditors look for in a college's accounts.*

#### Concept 4 — Physical Tables & Files: Denormalization, File Organisation, Indexes, RAID & Backup `[THEORY]` `[~9 min]`

[SLIDE] **Normalize for correctness; index and (rarely) denormalize for speed.**

> **Deliver:** The last layer: how the tables physically sit on disk. Cover five ideas briskly.
> - **Denormalization** — deliberately combining tables or copying data to speed up frequent reads, accepting
>   redundancy. Use it rarely and only for proven read-heavy needs (the result-day summary), never as a default.
> - **File organisation** — how rows are placed: **sequential** (in key order — great for printing everything in
>   order, slow to find one row), **indexed** (rows in any order plus a sorted index — fast lookups by several keys),
>   **hashed** (a formula turns the key into an address — fastest exact match, useless for ranges).
> - **Indexes** — index primary keys, foreign keys, and the columns people search and sort by. Don't index tiny tables
>   or columns with only a few values. Every index speeds reads but slows inserts.
> - **RAID** — spreading data over several disks. RAID 1 mirrors two disks, so one can fail with no data loss. **RAID
>   is not a backup.**
> - **Backup and recovery** — nightly full backup plus logs, a copy off-site or in the cloud, and a test restore every
>   month.
>
> Use the picture to compare the three ways of placing rows, then the tables for the index and RAID/backup decisions.

> 🖼️ Visual: `s31_file_org.png` — three panels. **SEQUENTIAL** (*rows stored in student_id order*): a stack MC1001, MC1002, MC1003, MC1004, …, MC1799 with a long downward arrow — *to find MC1799, read from the start → slow lookup; fast for printing ALL marksheets in order*. **INDEXED** (*a sorted index points to the rows*): an *index on name* — Gurung, Sita → r1; KC, Bikash → r4; Poudel, Anu → r3; Thapa, Ram → r2 — with arrows into unsorted rows r1 Sita, r2 Ram, r3 Anu, r4 Bikash — *search by ID OR by name, and ranges (all MC10xx); index must be updated on every insert*. **HASHED** (*a formula computes the row's address*): 'eSewa ref 7Y3KQ9' → *hash(ref) mod 5 = 3* → bucket 3 of buckets 0–4 highlighted — *exact-match lookup in one step (is this eSewa ref already paid?); useless for ranges or sorted lists*.

- 🇳🇵 **Local example (walk through it):** Result day: 1,800 students and parents hit the SIS within minutes. Computing every GPA from MARKS live would be slow, so after results are approved the SIS writes a denormalized RESULT_SUMMARY(student_id, semester, gpa, result) and indexes it on student_id. The server's disks are RAID 1, and a nightly backup is copied to cloud storage weekly.

> ❌ **Common misconception:** *"RAID means we don't need backups."*
> ✅ **Correction — say it out loud:** "RAID protects against a disk failing; it faithfully mirrors mistakes too — a wrongly run DELETE or ransomware is copied to both disks instantly. Only separate, tested backups (ideally off-site) let you go back in time."

> 🎯 **Exam-ready answer:** "Physical table design decides whether to denormalize — combine or duplicate data to speed frequent reads at the cost of redundancy. File organisation arranges rows: sequential (key order, good for batch and ranges), indexed (any order plus a sorted index, good for many lookups) or hashed (address from a hash function, fastest exact match). Indexes speed retrieval but slow updates. RAID provides fault tolerance; regular tested backups allow recovery."

> 🎙️ Speaker note: ~9 min. Picture: three ways to place rows. Key terms: denormalization · sequential · indexed · hashed · index · RAID · backup & recovery.

**📊 Depth table — Sequential vs indexed vs hashed file organisation**

| Dimension | Sequential | Indexed | Hashed |
|---|---|---|---|
| Rows placed by | Order of a key | Any order + sorted index | Address = hash(key) |
| Find one row | Slow — scan from start | Fast | Fastest (one step) |
| Range / sorted list | Excellent | Good | Poor |
| Insert / delete | Slow (keep order) | Moderate (update index) | Fast |
| Extra space | None | Index storage | Spare buckets |
| SIS use | Archive & print all marksheets | STUDENT by id or name | Is this eSewa ref already paid? |

*ℹ️ No organisation wins every row. The SIS uses all three ideas: sequential order for archive printing, indexes for everyday lookups, and hashing behind the UNIQUE check on eSewa references.*

**📊 Depth table — Index or not? — SIS columns**

| Column | Index? | Reason |
|---|---|---|
| STUDENT.student_id | Yes (PK) | Every join and lookup uses it |
| FEE_INVOICE.student_id | Yes (FK) | Dues check for every exam form joins on it |
| PAYMENT.invoice_no | Yes (FK) | Summing payments per invoice |
| PAYMENT.paid_on | Yes | Daily collection report filters by date |
| PAYMENT.gateway_ref | Yes (UNIQUE) | Stops the same eSewa/Khalti ref being recorded twice |
| STUDENT.name | Yes | Clerks search by name at the counter |
| PAYMENT.method | No | Only 4 values — index barely narrows the search |
| PROGRAMME (3 rows) | No (beyond PK) | Table so small a scan is instant |

*ℹ️ Every index speeds reads but slows inserts and uses space; PAYMENT gets many inserts on admission day, so index only what the reports need.*

**📊 Depth table — Denormalize, RAID, backup — payoff and cost for the SIS**

| Decision | What it gives | What it costs | SIS verdict |
|---|---|---|---|
| RESULT_SUMMARY table (GPA per student) | Result-day page loads from one table | Must refresh after re-totaling | Yes — published results only |
| Copy programme_name into STUDENT | Saves one join | Update anomaly on rename | No — join is cheap |
| RAID 1 (mirror) on the server | Survives one disk failure | 2 disks for 1 disk of space | Yes |
| RAID 5 | Fault tolerance with less wasted space | Slower writes, ≥3 disks | Optional |
| Nightly full backup + logs | Restore to last night or last minute | Storage, a job to check | Yes |
| Off-site / cloud copy | Survives fire, theft, flood | Upload bandwidth, cost | Yes — weekly |
| Test restore each month | Proves backups actually work | Staff time | Yes |

*ℹ️ Two 'No'/'Optional' rows matter as much as the 'Yes' rows: copying programme_name saves almost nothing and brings back the S28 update anomaly; RAID 5 is a cost decision, not a requirement.*

#### ✏️ SOLVED PROBLEM 2 — Physical specs for STUDENT and PAYMENT `[EXAMPLE]` `[~7 min]`

[SLIDE] **Physical specs for STUDENT and PAYMENT**

**Problem.** For STUDENT(student_id, name, dob, phone, programme_code) and PAYMENT(payment_id, invoice_no, amount, method, paid_on, gateway_ref), choose a data type, integrity controls and indexes for each field. Volumes: ~1,800 students; ~9,000 payments a year, half of them in the two admission months.

**Steps.**
1. STUDENT: student_id CHAR(6) PK (format MC####) · name VARCHAR(80) NOT NULL · dob DATE NOT NULL, range: age 15–60 · phone CHAR(10), mask 9[78]########, UNIQUE · programme_code CHAR(3) NOT NULL FK → PROGRAMME.
2. STUDENT indexes: PK on student_id; index on name (counter search); index on programme_code (programme lists); UNIQUE on phone.
3. PAYMENT: payment_id INT AUTO_INCREMENT PK · invoice_no FK → FEE_INVOICE, NOT NULL · amount DECIMAL(10,2) NOT NULL CHECK > 0 · method CHAR(1) NOT NULL in {C,E,K,B} → PAYMENT_METHOD lookup.
4. PAYMENT continued: paid_on DATETIME NOT NULL DEFAULT NOW() · gateway_ref VARCHAR(30) UNIQUE, required when method is E or K (stops double recording).
5. PAYMENT indexes: PK; invoice_no (dues = SUM per invoice); paid_on (daily report); UNIQUE gateway_ref. No index on method (4 values).
6. Calculated, not stored: dues and late fee. Store dates in AD (DATE) and convert to BS for receipts and screens.

**The two specifications, field by field:**
- STUDENT(**student_id** CHAR(6) 'MC####', name VARCHAR(80) NOT NULL, dob DATE NOT NULL [age 15–60], phone CHAR(10) mask 9[78]######## UNIQUE, programme_code CHAR(3) NOT NULL → PROGRAMME) — indexes: PK, name, programme_code, UNIQUE phone
- PAYMENT(**payment_id** INT AUTO_INCREMENT, invoice_no NOT NULL → FEE_INVOICE, amount DECIMAL(10,2) NOT NULL CHECK > 0, method CHAR(1) NOT NULL ∈ {C, E, K, B} → PAYMENT_METHOD, paid_on DATETIME NOT NULL DEFAULT NOW(), gateway_ref VARCHAR(30) UNIQUE [required when method is E or K]) — indexes: PK, invoice_no, paid_on, UNIQUE gateway_ref

**Worked answer.** STUDENT: CHAR(6) PK · VARCHAR(80) NN · DATE NN with age range · CHAR(10) masked UNIQUE · CHAR(3) FK NN; indexes on name, programme_code. PAYMENT: INT auto PK · invoice_no FK NN · DECIMAL(10,2) NN > 0 · CHAR(1) coded FK to lookup · DATETIME default now · gateway_ref UNIQUE; indexes on invoice_no, paid_on. Dues and late fee calculated; AD stored, BS displayed.

> 🎙️ Speaker note: ~7 min.

#### 🛠 ACTIVITY — "Spec the MARKS table" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Spec the MARKS table**

> **Run it:**
> 1. In pairs: MARKS(student_id, course_code, exam_type, marks). Teachers enter ~7,000 marks a semester; students view
>    their own.
> 2. Choose a data type and integrity control for each field.
> 3. Decide which indexes to add, and one thing you would NOT index.
> 4. Share (2 min).

> 🎙️ Expected answer / what to draw out: student_id CHAR(6) FK NN · course_code CHAR(6) FK NN · exam_type FK →
> EXAM_TYPE NN · marks DECIMAL(5,2) CHECK 0–100, NULL allowed until entered (or 'absent' flag). PK (student_id,
> course_code, exam_type); index course_code for teacher's class list. Don't index marks itself.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** roll_no in one view and student_id in another mean the same thing. This is a:
a) homonym  b) ✅ **synonym**  c) transitive dependency  d) subtype

**MCQ 2.** The best data type for a payment amount in NPR is:
a) FLOAT  b) VARCHAR  c) ✅ **DECIMAL(10,2)**  d) INT

**MCQ 3.** 'PAYMENT.invoice_no must match an existing FEE_INVOICE' is:
a) range control  b) default value  c) ✅ **referential integrity**  d) null control

**MCQ 4.** Fastest file organisation for exact-match lookups such as 'is this eSewa ref already recorded?':
a) sequential  b) indexed  c) ✅ **hashed**  d) heap

**Discussion prompt:** *When is denormalizing the SIS worth its update cost?*

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** Nepali banks and colleges that lost data in disk failures or ransomware had RAID but no tested off-site backup. Physical design decisions are where a system's reliability is actually decided. Before you hand over any system — even a lab project — restore last night's backup onto a spare machine once. If you have never restored it, you do not yet know that you have a backup.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. Merging views: same key → merge; resolve synonyms, homonyms, new transitive dependencies, subtypes.
2. Field design: right data type, calculate derived values, code repeated values; enforce integrity in the DBMS.
3. Files & tables: sequential / indexed / hashed; index keys & search columns; denormalize rarely; RAID ≠ backup.

**Next session (S32):** Designing the forms and reports people will use on top of this database.

---
---

# S32 — Designing Forms & Reports
**Lecture hour 5 of 8 (Unit 6) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **Designing Forms & Reports — the opening story**

> **Deliver (≈2 min):** On the first day of admission season the Model College accountant records about 300 payments.
> If the fee form costs her five extra seconds each — a needless field, a slow lookup, a confusing date box — that is
> 25 minutes lost and a queue out of the door. Users never see your normalized tables; they judge the whole SIS by its
> forms and reports. How do we design them deliberately?
>
> **Run a quick reaction (≈3 min):** Do the arithmetic on the board with the class: 300 payments × 5 extra seconds =
> 1,500 seconds = 25 minutes, every admission day, for one clerk. Then ask: "Which do the accountant and the students
> ever see — our normalized tables, or the screens and printouts?" The answer frames the next four sessions. Land the
> agenda: **forms vs reports → report types → the design process & prototyping → the design specification.**

> 🎙️ Speaker note: Agenda: forms vs reports → report types → the design process & prototyping → the design
> specification.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Forms vs Reports `[THEORY]` `[~7 min]`

[SLIDE] **Form = data IN (edit). Report = data OUT (read).**

> **Deliver:** Define both, side by side, because the difference is the purpose — not the medium.
> - **A form is a business document that contains some predefined data and areas where the user fills in or changes
>   data.** Data goes **IN**. It usually shows one record at a time: the admission form, the fee-payment entry, the
>   exam form, the marks-entry screen.
> - **A report is a business document that contains only predefined data; it is passive — for reading or viewing
>   only.** Data comes **OUT**. It often covers many records and summaries: the fee receipt, the daily collection
>   report, the dues list, the marksheet.
> - **A form may show computed values** (the dues on the fee form), but the user's job on it is still to enter or
>   update.
> - **Same data, two designs:** the fee form records a payment; the receipt reports it. Each needs its own design.
>
> Then the trap students fall into: *screen vs paper* is the medium, *form vs report* is the purpose. A dues list on
> screen is still a report; a printed admission form filled in by hand is still a form.

> 🖼️ Visual: `s32_form_vs_report.png` — two halves. **Left — a window titled 'SIS · New Admission (FORM)'** with editable fields: Student name 'Sita Gurung', Date of birth (BS) '2060-10-28', Mobile '9846012345', Programme 'BIM ▾', Guardian name 'Hari Gurung', Guardian mobile '9856023456', and buttons Cancel and 'Save admission' — note: *user TYPES and CHOOSES values*. **Right — a cream printout 'Daily Fee Collection — 2083-08-04 (BS)', Model College · Accounts section**, with columns receipt, student, method, NPR: R-8838 MC1002 Ram T. cash 32,000; R-8839 MC1103 Anu P. Khalti 35,000; R-8840 MC1210 Bikash bank 18,000; R-8841 MC1001 Sita G. eSewa 30,000; R-8842 MC1015 Nabin S. cash 2,350; 'Total collected: NPR 1,17,350'; 'Cash 34,350 · eSewa 30,000 · Khalti 35,000 · Bank 18,000' — note: *user only READS — printed or on screen*.

- 🇳🇵 **Local example (walk through it):** The accountant asks for 'a screen to see who hasn't paid'. That is a report, not a form: read-only, many students, sorted by amount due, with a total at the bottom. If it is designed as an editable grid, someone will 'fix' a balance by typing over it — bypassing PAYMENT entirely and breaking the audit trail.

> ❌ **Common misconception:** *"Anything on a screen is a form."*
> ✅ **Correction — say it out loud:** "Screen vs paper is the medium; form vs report is the purpose. A dues list on screen is still a report (read-only); a printed admission form filled by hand is still a form."

> 🎯 **Exam-ready answer:** "A form is a business document that contains some predefined data and areas where the user fills in or changes data, usually one record at a time (e.g. fee-payment entry). A report contains only predefined data and is passive — it is read or viewed, often covering many records and summaries (e.g. daily collection report). Either may appear on screen or on paper; the difference is whether the user enters data."

> 🎙️ Speaker note: ~7 min. Key terms: form · report · data entry · read-only · on-screen vs printed.

**📊 Depth table — Form vs report**

| Dimension | Form | Report |
|---|---|---|
| Purpose | Capture or change data | Present data for reading/decisions |
| User action | Type, choose, submit | Read, print, export |
| Records shown | Usually one at a time | Usually many, often summarised |
| Editable? | Yes | No (read-only) |
| Design focus | Speed & accuracy of entry, validation | Clarity, layout, totals, comparisons |
| SIS example | Fee-payment entry form | Daily fee collection report |

*ℹ️ The 'Design focus' row is the practical consequence: forms are judged on speed and accuracy of entry, reports on clarity of reading. Different goals, different guidelines.*

**📊 Depth table — Model College SIS — forms and reports catalogue**

| Document | Form or report? | Main user | Used when |
|---|---|---|---|
| Admission entry | Form | Admission clerk | Admission season, at the counter |
| Fee-payment entry | Form | Accountant | Every payment (cash/bank) |
| Exam form | Form | Student (portal) | Before each exam, online |
| Marks entry | Form | Teacher | After each exam, often at home |
| Fee receipt | Report | Student / parent | After each payment (printed or PDF) |
| Daily fee collection | Report | Accountant, principal | Every evening |
| Dues list | Report | Accountant, exam chief | Before exam-form deadline |
| Marksheet | Report | Student, TU | After results |

*ℹ️ Use the catalogue as a checklist for your lab report's design chapter: every document the organisation uses should be classified, with its main user and when it is used.*

#### Concept 2 — Types of Reports `[THEORY]` `[~7 min]`

[SLIDE] **Scheduled = regular · key-indicator = vital signs · exception = problems only.**

> **Deliver:** Reports are classified by *when* and *why* they are produced. Give the five types with one SIS example
> each:
> - **Scheduled report** — produced at fixed intervals for routine information: the daily fee collection report, every
>   evening.
> - **Key-indicator report** — a short summary of a few critical numbers, produced regularly: this month's collection
>   vs target on the principal's dashboard.
> - **Exception report** — shows only the items outside normal limits: students whose dues are above zero three days
>   before the exam-form deadline.
> - **Drill-down report** — a summary the reader can open into supporting detail: programme pass rate → click BIM →
>   each student's marks.
> - **Ad hoc report** — unplanned, produced once on request to answer one question: "How many students come from
>   Syangja?"
>
> Make the management point: **managers have limited attention.** Exception and key-indicator reports are valuable
> *because* they leave things out.

- 🇳🇵 **Local example (walk through it):** Before the exam-form deadline the exam chief does not want the full list of 1,800 students' balances — she wants the 74 who still owe money. An exception report (dues > 0, sorted by amount, with guardian phone) lets her act in ten minutes; the full scheduled ledger would hide those 74 among 1,726 cleared rows.

> ❌ **Common misconception:** *"More data in a report means more value."*
> ✅ **Correction — say it out loud:** "Managers have limited attention. Exception and key-indicator reports are valuable precisely because they leave things out — showing only what needs action or what signals health."

> 🎯 **Exam-ready answer:** "Reports can be classified as scheduled (produced at fixed intervals for routine information), key-indicator (concise summaries of critical information produced regularly), exception (only data that falls outside normal limits), drill-down (summary that can be expanded into supporting detail), and ad hoc (unplanned, produced on request for a specific question). Each suits a different decision need."

> 🎙️ Speaker note: ~7 min. Key terms: scheduled report · key-indicator report · exception report · drill-down report · ad hoc report.

**📊 Depth table — Five report types — compared on the SIS**

| Type | Produced | Shows | SIS example | Main reader |
|---|---|---|---|---|
| Scheduled | At fixed times | Routine activity | Daily fee collection | Accountant |
| Key-indicator | Regularly, short | A few critical numbers | Monthly collection vs target | Principal |
| Exception | When limits are crossed | Only out-of-range items | Students with dues before deadline | Exam chief |
| Drill-down | On request, layered | Summary → detail | Pass rate → programme → student | Principal, HOD |
| Ad hoc | Once, on demand | Answer to one question | Students from Syangja district | Any manager |

*ℹ️ Ask 'what decision does each report support?' — routine checking (scheduled), health at a glance (key-indicator), action on problems (exception), investigation (drill-down), a one-off question (ad hoc).*

#### Concept 3 — The Form & Report Design Process `[THEORY]` `[~8 min]`

[SLIDE] **Ask who · what · when · where · how — then prototype and test.**

> **Deliver:** **Designing forms and reports is a user-focused activity that usually follows a prototyping approach.**
> Three steps in a loop:
> 1. **Collect and structure the requirements** by asking five questions — **who** will use it (skills, training,
>    language)? **what** is its purpose and what data does it need? **when** is it needed (daily, peak times)?
>    **where** is it used (counter, phone, home)? **how many** people use it, how often?
> 2. **Build a prototype** — a paper sketch or an on-screen mock-up, filled with realistic SIS data.
> 3. **Let users assess it** — the accountant and clerks try it for speed, accuracy and ease — then refine and re-test
>    until it works for them.
>
> Stress why prototyping suits this work so well: **most users cannot describe a layout in words, but they react
> instantly to a picture.** Interviews give you the who/what/when/where/how; the prototype reveals the details nobody
> thought to mention.

> 🖼️ Visual: `s32_design_process.png` — three boxes in a row with arrows: **1 COLLECT** — *Who will use it? What is its purpose? When & where is it used? How many people use it?* → **2 PROTOTYPE** — *sketch / mock-up of the fee form or dues report with real SIS data* → **3 ASSESS** — *accountant & clerks try it: speed, accuracy, ease; note problems*. A red curved arrow loops from ASSESS back to PROTOTYPE: *not good enough? refine & re-test*. A final arrow leads to a navy box **DESIGN SPEC: 1 narrative overview · 2 sample design · 3 testing & usability results**. Caption: *Deliverable = design specification. Users judge forms by looking at them, so show early and often.*

- 🇳🇵 **Local example (walk through it):** Fewa Tech shows the accountant a paper sketch of the fee form in sprint 1. She immediately asks for the student's name to appear after entering the ID ('I need to see I'm charging the right Sita') and for BS dates. Two changes on paper cost minutes; the same changes after coding would cost days.

> ❌ **Common misconception:** *"Users can describe the form they want; just ask them."*
> ✅ **Correction — say it out loud:** "Most users cannot specify a layout in words but react instantly to a picture. Interviews give requirements (who/what/when/where/how); prototypes reveal the details."

> 🎯 **Exam-ready answer:** "Designing forms and reports is user-focused and usually prototyped. The analyst first collects and structures information by asking who will use the form or report, what its purpose and data are, when and how often it is needed, where it will be used and how many people use it. A prototype is built and assessed by users, then refined in iterations until it meets their needs."

> 🎙️ Speaker note: ~8 min. Key terms: user-focused design · who/what/when/where/how · prototyping · iteration · usability assessment.

**📊 Depth table — The five design questions — answered for the fee-payment form**

| Question | Answer for Model College | Design consequence |
|---|---|---|
| Who will use it? | Accountant + 1 assistant; good with Excel; Nepali/English | English labels, Nepali date (BS), keyboard-friendly |
| What is its purpose? | Record one payment against an invoice | Show the invoice & dues; one payment per save |
| When is it used? | All day; 300/day in admission weeks | Must be fast: lookup by ID, few keystrokes |
| Where is it used? | Accounts counter, desktop PC, receipt printer | Print receipt from the same screen |
| How many & how often? | ~9,000 payments a year | Defaults and drop-downs to avoid typing |

*ℹ️ Each answer in the middle column produces a concrete design decision on the right. If an answer does not change the design, the question was not really asked.*

#### Concept 4 — Deliverable: the Design Specification `[THEORY]` `[~5 min]`

[SLIDE] **Spec = narrative + sample design + usability results.**

> **Deliver:** **The deliverable of form and report design is a design specification**, and it has three parts:
> - **Narrative overview** — who uses the form or report, for which task, on which device, and in what setting (system
>   and environment characteristics).
> - **Sample design** — the layout or prototype itself, ideally filled with realistic data so users and developers see
>   exactly what it will look like.
> - **Testing and usability assessment** — what users were asked to do, what was measured (time, errors,
>   satisfaction), and what problems were found.
>
> Explain who uses the spec next: developers build from it, and testers in Unit 7 test against it. A screenshot alone
> is not a specification — it shows the *look*, not the *users*, the *setting*, or whether it *worked*.

- 🇳🇵 **Local example (walk through it):** For the daily collection report, the spec's narrative says it is read by the accountant at 5 pm and by the principal weekly as a PDF; the sample design shows receipts R-8838…R-8842 with method subtotals (cash 34,350, eSewa 30,000…); the usability section records that the accountant reconciled three days of cash in under five minutes.

> ❌ **Common misconception:** *"A screenshot of the layout is enough of a spec."*
> ✅ **Correction — say it out loud:** "A picture shows what it looks like, not who uses it, in what setting, or whether it actually worked for them. Without the narrative and the test results, developers guess and testers have nothing to check against."

> 🎯 **Exam-ready answer:** "The deliverable of form and report design is a design specification with three sections: (1) a narrative overview describing the users, tasks, system and environment characteristics; (2) a sample design — the layout or prototype, ideally with realistic data; and (3) testing and usability assessment results, recording what users did, measured performance and problems found."

> 🎙️ Speaker note: ~5 min. Key terms: design specification · narrative overview · sample design · usability assessment.

**📊 Depth table — Design specification for the daily fee collection report**

| Part | Contents | Model College example |
|---|---|---|
| 1. Narrative overview — users | Who reads it, their skills | Accountant (daily), principal (weekly) |
| 1. Narrative overview — task | What decision it supports | Reconcile cash box with SIS; spot gaps |
| 1. Narrative overview — environment | Device, setting, timing | A4 print at 5 pm; also PDF to principal |
| 2. Sample design | Layout with realistic data | Receipt list, method subtotals, grand total |
| 3. Testing & usability | What was tested, results | Reconciled 3 days' cash in < 5 min, no errors |

*ℹ️ Notice the three narrative rows (users, task, environment) before the layout. A developer reading only the sample design would not know the report is printed at 5 pm and also sent as a PDF.*

#### 🛠 ACTIVITY — "Classify and question" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Classify and question**

> **Run it:**
> 1. In pairs: classify each as form or report and, if a report, its type — (a) marks-entry screen, (b) list of
>    students absent in 3+ exams, (c) principal's dashboard of today's collection vs target, (d) one-off list of BBS
>    students from Kaski.
> 2. For (a), answer the five design questions (who, what, when, where, how many).
> 3. Share (2 min).

> 🎙️ Expected answer / what to draw out: (a) form; (b) exception report; (c) key-indicator report; (d) ad hoc report.
> For (a): teachers; enter one exam's marks for a class; after each exam, often evenings; at home on a laptop or
> phone; ~40 teachers × several classes — so mobile-friendly, keyboard tab order, range-checked marks.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** A document whose only purpose is to be read, with no data entry, is a:
a) form  b) ✅ **report**  c) dialogue  d) menu

**MCQ 2.** 'Students whose dues are above zero three days before the deadline' is a(n):
a) scheduled report  b) ad hoc report  c) ✅ **exception report**  d) drill-down report

**MCQ 3.** Which is NOT one of the five design questions?
a) who  b) when  c) where  d) ✅ **which programming language**

**MCQ 4.** The three parts of a design specification are narrative overview, sample design and:
a) source code  b) ✅ **testing & usability assessment**  c) ER diagram  d) budget

**Discussion prompt:** *Why is prototyping especially suited to designing forms and reports?*

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** Nepali users judge eSewa, Nagarik App or a college portal by its screens, not its database. Forms and reports are where your design meets real people — and where most complaints start. When you test a mobile wallet or a government portal, you are informally doing step 3 of this process. In your own projects, do it on purpose: sit next to a real user and watch, without helping.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. Form = data in (editable, usually one record); report = data out (read-only, often many records).
2. Report types: scheduled, key-indicator, exception, drill-down, ad hoc — each fits a different decision.
3. Design process: who/what/when/where/how → prototype → user assessment; deliverable = design specification.

**Next session (S33):** Formatting guidelines and usability: titles, layout, colour, tables vs charts, and a full redesign of a bad fee form.

---
---

# S33 — Formatting Forms & Reports (Usability)
**Lecture hour 6 of 8 (Unit 6) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **Formatting Forms & Reports (Usability) — the opening story**

> **Deliver (≈2 min):** Two versions of the same fee screen were tried in Model College's accounts office. Same
> fields, same data. On version A the accountant made 12 errors in 100 entries; on version B, 2. Version B simply had
> clear labels, units, a meaningful title, the student's name shown for confirmation, and computed totals. Formatting
> is not decoration — it decides speed and accuracy.
>
> **Run a quick reaction (≈3 min):** Show the two numbers big on the board — **12 errors** vs **2 errors** per 100
> entries — and ask: "What could make a six-fold difference if the fields and the data are identical?" Collect guesses
> (labels, colours, order, showing the student's name). Every guess is a formatting guideline. Land the agenda:
> **general guidelines → highlighting & colour → text, tables & charts → usability → a full redesign of a bad fee
> form.**

> 🎙️ Speaker note: Agenda: general guidelines → highlighting & colour → text, tables, charts → usability → redesign
> solved problem.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — General Formatting Guidelines `[THEORY]` `[~7 min]`

[SLIDE] **Title · meaningful info · balanced layout · easy navigation.**

> **Deliver:** Four guidelines apply to every form and report. Give each with its SIS face:
> - **Meaningful titles** — clear, specific, with dates or versions where relevant. 'Fee Payment — Record a Payment',
>   not 'Form1'. A printed report carries the date and period it covers.
> - **Meaningful information** — show what the user needs, in a usable form, and nothing more. Show dues and late fee;
>   hide internal IDs nobody uses.
> - **Balanced layout** — adequate spacing and margins, related fields grouped, labels aligned, white space between
>   groups.
> - **Easy navigation** — show users where they are and how to move: 'page 3 of 12', a menu path, clear Next/Back, and
>   the main action in the same place on every screen.
>
> Make the point that these are not cosmetic. Correct data shown badly still produces wrong actions — the wrong
> student charged, an old list acted on.

- 🇳🇵 **Local example (walk through it):** The old dues printout at Model College had no date. A clerk acted on a three-day-old copy and phoned parents of students who had already paid. The SIS dues report now carries a meaningful title with a timestamp — 'Dues list — as of 2083-08-12, 4:00 pm' — and page numbers with programme headings, so a stale or partial printout is obvious.

> ❌ **Common misconception:** *"Formatting is cosmetic; get the data right and the rest doesn't matter."*
> ✅ **Correction — say it out loud:** "Correct data shown badly still causes wrong actions — the wrong student charged, an old list acted on. Titles, information selection, layout and navigation directly affect error rates."

> 🎯 **Exam-ready answer:** "General guidelines for formatting forms and reports are: use meaningful titles (clear, specific, including dates and version where relevant); include only meaningful information that users need, in a usable form; use a balanced layout with adequate spacing, margins, grouping and clear labels; and design for easy navigation, showing users where they are (e.g. page x of y) and how to move between parts."

> 🎙️ Speaker note: ~7 min. Key terms: meaningful title · meaningful information · balanced layout · easy navigation · white space.

**📊 Depth table — The four guidelines — poor vs good on SIS screens**

| Guideline | Poor (seen in old college software) | Good (SIS) | Benefit |
|---|---|---|---|
| Meaningful title | 'Form1', 'Report' | 'Daily Fee Collection — 2083-08-04 BS' | User knows what & when |
| Meaningful title | No date on a printed dues list | 'Dues as of 2083-08-12, 4 pm' | Stale printouts recognised |
| Meaningful info | Internal invoice_id shown, name hidden | Name + programme shown, internal IDs hidden | Right student confirmed |
| Meaningful info | All 40 student fields on fee screen | Only fee-related fields | Faster, fewer errors |
| Balanced layout | Fields scattered, no grouping | Student / Dues / Payment sections | Eye follows the task |
| Easy navigation | Long report, no page numbers | 'Page 3 of 12', programme headings | Find a student quickly |
| Easy navigation | Save button moves on each screen | Main action always bottom-right | Muscle memory works |

*ℹ️ Every 'poor' cell was seen in real college software. Ask students which row they have personally suffered from — 'Form1' titles and moving Save buttons are common answers.*

#### Concept 2 — Highlighting & Colour `[THEORY]` `[~7 min]`

[SLIDE] **Highlight little, mean the same thing everywhere, and never by colour alone.**

> **Deliver:** **Highlighting** draws attention using colour, intensity (bold), size, font, boxes, reverse video,
> blinking or underlining. Give three rules:
> - **Use it for what needs attention** — errors, warnings, required fields, totals, the one item needing action.
> - **Use it sparingly and consistently** — one or two methods, each meaning the same thing on every SIS screen. If
>   everything is highlighted, nothing stands out.
> - **Never rely on colour alone.** Roughly 8% of men are red–green colour-blind, receipt printers are
>   black-and-white, and phones wash out in sunlight. Pair colour with text or an icon: red *and* '✗ Dues pending'.
>
> Then weigh colour honestly with the comparison table: it speeds recognition and grouping, but only as a consistent
> *second cue*.

- 🇳🇵 **Local example (walk through it):** The SIS dues list first showed paid students in green and unpaid in red, nothing else. A colour-blind clerk could not tell them apart, and the black-and-white printout lost the difference entirely. The fix kept the colours but added a status column with '✓ Paid' / '✗ Due NPR 2,350' — readable for everyone, on screen and paper.

> ❌ **Common misconception:** *"Colour makes a screen easier to use, so more colour is better."*
> ✅ **Correction — say it out loud:** "Colour helps only as a consistent, sparing second cue. Many colours, or meaning carried by colour alone, slow users down and exclude colour-blind users and black-and-white printouts."

> 🎯 **Exam-ready answer:** "Highlighting (colour, intensity, size, fonts, boxes, reverse video, blinking, underlining) should be used sparingly and consistently to draw attention to errors, warnings, required items and key values. Colour can improve recognition, grouping and emphasis, but it causes problems for colour-blind users, on monochrome printers and on poor displays, so information must never depend on colour alone."

> 🎙️ Speaker note: ~7 min. Key terms: highlighting · reverse video · intensity · colour-blindness · consistent meaning · second cue.

**📊 Depth table — Highlighting methods — appropriate vs overused in the SIS**

| Method | Good use | Misuse | Consequence of misuse |
|---|---|---|---|
| Colour | Red border on the invalid marks field | Every label a different colour | Users stop noticing red |
| Bold / intensity | Total payable in bold | Whole form bold | Nothing stands out |
| Boxes | Box around 'Dues after payment' | Box around every field | Visual clutter |
| Size | Larger receipt number | Mixed sizes at random | Looks careless; hard to scan |
| Blinking | (avoid) — maybe a critical alarm | Blinking 'Welcome!' banner | Distracting, tiring |
| Reverse video | Selected row in the dues list | Reverse on all headings | Selected row lost |
| Underline | (avoid on screen — looks like a link) | Underlined labels | Users click them |

*ℹ️ Read the 'Good use' column as a short list of what deserves highlighting in the SIS; read 'Misuse' as the reason highlighting stops working. Blinking and underlining are best avoided on screens altogether.*

**📊 Depth table — Colour vs no colour — benefits and problems**

| Aspect | Benefits of colour | Problems with colour |
|---|---|---|
| Recognition | Status seen instantly (paid green, due red) | ~8% of men are red–green colour-blind |
| Grouping | Sections and categories separated | Too many colours confuse |
| Emphasis | Errors and warnings stand out | Overuse removes all emphasis |
| Output | Attractive on screen | Lost on black-and-white receipt printers |
| Display | Modern look | Washes out on projectors / sunlit phones |
| Rule for the SIS | Use as a second cue | Always pair with text or icon |

*ℹ️ The last row is the design rule for the whole SIS: colour is always a second cue, never the only carrier of meaning.*

#### Concept 3 — Text, Tables & Lists, and Charts `[THEORY]` `[~8 min]`

[SLIDE] **Exact → table · compare → bar · over time → line.**

> **Deliver:** Three kinds of content, each with its own rules.
> - **Text** — mixed case (ALL CAPS is slower to read and feels like shouting), short lines, left-justified, normal
>   punctuation, and only familiar abbreviations (NPR and BS are fine; MTHD and STDNT are not).
> - **Tables and lists** — every column labelled, with units ('Amount (NPR)'); a useful sort order; grouping with
>   headings or a blank line every five rows; **text left-aligned, numbers right-aligned on the decimal point** so
>   30,000.00 sits above 350.00 and can be added by eye; totals shown clearly.
> - **Charts vs tables** — choose by the reader's question. *How much exactly?* → a table. *Which is bigger?* → a bar
>   chart. *Which way is it going?* → a line chart. *What share of the whole?* (few parts) → a pie chart.
>
> Use the picture: the same SIS data shown three ways.

> 🖼️ Visual: `s33_table_vs_charts.png` — three displays under the title *Same SIS data, three displays — choose by the question the reader asks*. **TABLE → exact values:** Month / Fees (NPR lakh) — Shrawan 9.8, Bhadra 6.1, Asoj 4.2, Kartik 3.0, Mangsir 7.5, Poush 5.4, numbers right-aligned. **BAR → compare categories:** Semester-5 pass rate — BIM 82%, BBA 76%, BBS 64%. **LINE → trend over time:** fees collected (NPR lakh) across the same six months, peaking at Shrawan with the note *admission season*, falling to Kartik and rising again in Mangsir.

- 🇳🇵 **Local example (walk through it):** The principal asks 'Is our fee collection better or worse than last year?' A table of 12 monthly figures makes her compare numbers in her head; a line chart of this year vs last year answers in two seconds. The accountant reconciling the cash box needs the opposite: exact figures in a table, right-aligned, with a total.

> ❌ **Common misconception:** *"Charts are always better than tables because they look professional."*
> ✅ **Correction — say it out loud:** "A chart hides exact values; a table hides patterns. Choose by the reader's question — 'how much exactly?' → table; 'which is bigger?' → bar; 'which way is it going?' → line."

> 🎯 **Exam-ready answer:** "Text on forms and reports should use mixed case, conventional punctuation, adequate spacing and only familiar abbreviations. Tables and lists need meaningful labels with units, useful sorting, grouping, left-aligned text and right-aligned numbers on the decimal point. Tables are best for exact values; graphs for patterns — bar charts compare categories, line charts show trends over time, pie charts show parts of a whole."

> 🎙️ Speaker note: ~8 min. Key terms: mixed case · justification · right-align numbers · table vs graph · bar chart · line chart.

**📊 Depth table — Formatting rules for text, tables and lists — SIS examples**

| Element | Guideline | SIS example |
|---|---|---|
| Text case | Mixed case; caps only for short headings | 'Exam form submitted' not 'EXAM FORM SUBMITTED' |
| Abbreviations | Only familiar ones, or explain them | 'NPR', 'BS' OK; 'MTHD', 'STDNT' not |
| Labels | Every column labelled, with units | 'Amount (NPR)', 'Date (BS)' |
| Sorting | Sort in a useful order | Dues list sorted by amount due, largest first |
| Grouping | Headings / blank line every few rows | Marksheet grouped by programme |
| Alignment — text | Left-align text columns | Student names |
| Alignment — numbers | Right-align on the decimal point | 30,000.00 / 1,650.00 / 350.00 |
| Totals | Show computed totals clearly | Daily collection grand total + per method |

*ℹ️ The two alignment rows are the most testable: text left, numbers right on the decimal point. Point to the example column — 30,000.00 / 1,650.00 / 350.00 — and show how right alignment lets you add them by eye.*

**📊 Depth table — Table vs bar chart vs line chart — when to use which**

| Display | Best for | SIS example | Avoid when |
|---|---|---|---|
| Table | Exact values, looking up one item | Fee receipt; marks of one student | Reader needs a trend at a glance |
| Bar chart | Comparing categories | Pass rate BIM vs BBA vs BBS | Many categories (>10) or exact figures needed |
| Line chart | Change over time; trends | Monthly fee collection across the year | Categories have no order |
| Pie chart | Parts of one whole (few parts) | Payment methods share (cash/eSewa/Khalti/bank) | Comparing many or similar slices |

*ℹ️ The 'Avoid when' column is as useful as 'Best for'. A pie chart of 12 similar slices or a line chart of unordered categories are common mistakes in student reports.*

#### Concept 4 — Usability `[THEORY]` `[~6 min]`

[SLIDE] **Usable = fast, accurate, consistent, easy — and you measure it, not guess it.**

> **Deliver:** Define it. **Usability is an overall evaluation of how useful a system is in helping users accomplish
> their tasks.** Valacich & George give four characteristics:
> - **Speed** — tasks are done efficiently: a returning student's fee entry in under 30 seconds.
> - **Accuracy** — the output is what the user intended: wrong-student payments near zero because the name is shown to
>   confirm.
> - **Consistency** — similar tasks work the same way everywhere: Save bottom-right, dates always BS, NPR always two
>   decimals.
> - **Ease** — self-explanatory: a new clerk records a payment correctly on day 1 without a manual.
>
> Then the measurement point: **usability is measured, not guessed** — time to learn, speed of performance, rate of
> errors, retention over time, and subjective satisfaction, each with a target and a way to measure it.

- 🇳🇵 **Local example (walk through it):** After go-live Model College times the accountant: 45 seconds per payment, mostly spent typing the student's name to search. The team changes the form to look up by student_id with auto-filled details, re-measures 22 seconds, and the error audit drops to zero wrong-student entries that month. Usability was improved by measuring, not by opinion.

> ❌ **Common misconception:** *"Usability = making it look nice."*
> ✅ **Correction — say it out loud:** "Usability is about task performance — speed, accuracy, consistency, ease — and is measured with real users (time, error rate, retention, satisfaction). A beautiful form that doubles entry time is less usable."

> 🎯 **Exam-ready answer:** "Usability is an overall evaluation of how useful a system is in accomplishing users' tasks. Usable forms and reports are fast (efficient), accurate (correct output), consistent (similar tasks done the same way) and easy (self-explanatory). Usability is assessed by measuring time to learn, speed of performance, rate of errors, retention over time and subjective satisfaction with real users."

> 🎙️ Speaker note: ~6 min. Key terms: usability · speed · accuracy · consistency · ease of use · error rate · retention · satisfaction.

**📊 Depth table — Measuring usability of the fee form — targets the SIS set**

| Measure | What it asks | Target for the fee form | How measured |
|---|---|---|---|
| Time to learn | How long until a new user is productive? | < 1 hour for a new clerk | Observe a new assistant |
| Speed of performance | How fast is a typical task? | < 30 s per payment | Timed during admission week |
| Rate of errors | How many mistakes? | < 1 wrong entry per 200 | Audit vs bank/eSewa statements |
| Retention over time | Remembered after a break? | Usable after Dashain break unaided | Re-test after holidays |
| Subjective satisfaction | Do users like it? | ≥ 4 / 5 | Short survey of accounts staff |

*ℹ️ Each measure has a number and a method. 'Usable after the Dashain break' is a retention test — a very Nepali way of checking whether the form is memorable.*

[SLIDE] **BEFORE — the fee-entry form the accountant hates**

> 🖼️ Visual: `s33_fee_form_before.png` — a grey-titled window **'Form1'** on a garish lime-green background. Field labels in red ALL CAPS: STDNT (empty), AMT '30000', DT (mm/dd/yy) '11/20/26', MTHD (C/E/K/B) 'E', LATE? (empty), REF (empty). A red line shouts 'ENTER ALL FIELDS CORRECTLY!!!'. Buttons: OK (grey), CLEAR (red, right beside OK), Cancel (far right). Eight red numbered badges mark the problems, listed under *What is wrong*: 1 cryptic labels (STDNT, MTHD) & ALL CAPS; 2 amount with no NPR unit and no due shown; 3 AD date typed free-text, but receipts need BS; 4 codes C/E/K/B must be memorised; 5 late fee left to the clerk to compute; 6 shouting message, no real help; 7 CLEAR next to OK — one slip wipes all; 8 meaningless title 'Form1', garish colours, student name never shown to confirm.
>
> *Caption on the slide: Eight numbered problems. Try to name the guideline each one breaks before the next slides.*

#### ✏️ SOLVED PROBLEM — Redesign the fee-entry form against the guidelines `[EXAMPLE]` `[~8 min]`

[SLIDE] **Redesign the fee-entry form against the guidelines**

**Problem.** The old fee-entry form (previous slide) has a title 'Form1', cryptic ALL-CAPS labels, AD dates typed free-text, method codes C/E/K/B to memorise, a manually typed late fee, a shouting error message, CLEAR next to OK, garish colours, and never shows the student's name. Redesign it and justify each change by a guideline.

**Steps.**
1. Meaningful title: 'SIS · Fees › Record a Payment' — tells the user where they are (navigation) and what the form does.
2. Meaningful information & accuracy: enter student_id → Find → show name, programme, semester read-only, so the accountant confirms the right student.
3. Computed values: show the invoice, fee due and late fee (7 days × 50, max 1,000) as read-only grey fields — the clerk no longer calculates.
4. Structure data entry: method as a drop-down (Cash/eSewa/Khalti/Bank); Ref no. required for eSewa/Khalti; amount labelled NPR and right-aligned; date in BS with today as default.
5. Balanced layout: three groups (Student · Dues · Payment) top-to-bottom in task order; mixed-case labels; one calm colour scheme.
6. Feedback & safe actions: live line 'Dues after this payment: NPR 0 — exam form can be accepted'; Cancel far from the main action 'Save & print receipt'.

**Worked answer.** Redesigned form: meaningful title with menu path · lookup by ID with name shown to confirm · dues and late fee computed, read-only · drop-down method, conditional Ref no., NPR units, right-aligned amounts, BS date defaulted · grouped Student/Dues/Payment layout in mixed case · live dues feedback · clearly named primary action with Cancel apart. Expected effect: faster entry, near-zero wrong-student and late-fee errors.

> 🎙️ Speaker note: ~8 min.

[SLIDE] **AFTER — the redesigned fee-entry form**

> 🖼️ Visual: `s33_fee_form_after.png` — a window titled **'SIS · Fees › Record a Payment'** with three labelled groups. *Student:* Student ID 'MC1001' with a Find button; Name (grey, read-only) 'Sita Gurung · BIM · Sem 5'. *Dues:* Invoice 'INV-622 (due 2083-07-27 BS)'; Fee due (NPR) '30,000.00'; Late fee (NPR) '350.00' with the note '7 days × 50 (max 1,000)' — all grey and read-only, amounts right-aligned. *Payment:* Method 'eSewa ▾', Ref no. '7Y3KQ9', Amount (NPR) '30,350.00' right-aligned, Date (BS) '2083-08-04'. A teal bar reads '✓ Dues after this payment: NPR 0 — exam form can be accepted'. Buttons: Cancel (bottom-left, plain) and 'Save & print receipt' (bottom-right, teal). Eight green badges list *What was fixed*: 1 meaningful title + menu path; 2 look up by ID — no retyping; 3 name & programme shown to CONFIRM; 4 due and late fee COMPUTED (read-only, grey); 5 drop-down (Cash/eSewa/Khalti/Bank); 6 NPR units, numbers right-aligned, BS date; 7 live feedback on dues status; 8 safe buttons — Cancel apart from the main action, 'Save & print' named clearly.
>
> *Caption on the slide: Each green number answers the same-numbered problem on the BEFORE slide.*

**📊 Depth table — Before → after, guideline by guideline**

| # | Problem (before) | Guideline broken | Fix (after) |
|---|---|---|---|
| 1 | STDNT, MTHD, ALL CAPS | Text: mixed case, no cryptic abbreviations | 'Student ID', 'Method' |
| 2 | Amount with no unit, no due | Meaningful information | 'Amount (NPR)' + fee due shown |
| 3 | AD date typed mm/dd/yy | Structure data entry; consistency | BS date picker, default today |
| 4 | Codes C/E/K/B to recall | Recognise, don't recall | Drop-down list |
| 5 | Late fee typed by clerk | Accuracy; computed values | Calculated, read-only |
| 6 | 'ENTER ALL FIELDS CORRECTLY!!!' | Feedback & help | Specific inline messages |
| 7 | CLEAR beside OK | Error prevention; safe navigation | Cancel apart from 'Save & print' |
| 8 | 'Form1'; no name shown | Meaningful title; accuracy | Menu-path title; name to confirm |

*ℹ️ This table is the marking scheme for a 'redesign this form' question: name the problem, name the guideline it breaks, state the fix. All three columns are needed for full marks.*

#### 🛠 ACTIVITY — "Fix the dues report" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Fix the dues report**

> **Run it:**
> 1. In pairs: a dues report is printed in ALL CAPS, unsorted, with amounts left-aligned, no date, and unpaid rows
>    shown only in red.
> 2. List at least four problems and the guideline each breaks.
> 3. Sketch the improved header and the first three rows.
> 4. Share (2 min).

> 🎙️ Expected answer / what to draw out: Problems: no title/date (meaningful title) · ALL CAPS (text) · unsorted (sort
> by amount due) · left-aligned amounts (right-align numbers) · red only (colour alone; fails in B/W print) · no
> totals. Fix: 'Dues list — as of 2083-08-12, 4 pm', sorted by amount, right-aligned NPR, status column '✗ Due', total
> at the bottom.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** Numbers in a table column should be:
a) left-aligned  b) centred  c) ✅ **right-aligned on the decimal point**  d) in bold

**MCQ 2.** To show how monthly fee collection changed over the year, use a:
a) table  b) pie chart  c) ✅ **line chart**  d) exception report

**MCQ 3.** The main risk of showing paid/unpaid by colour alone is:
a) slow printing  b) ✅ **colour-blind users and B/W printouts lose the meaning**  c) more storage  d) none

**MCQ 4.** Which is NOT a usability measure?
a) time to learn  b) error rate  c) retention  d) ✅ **number of database tables**

**Discussion prompt:** *Name one SIS screen where showing LESS information would make it more usable.*

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** Every Nepali office that 'went digital' and then went back to Excel usually did so because the screens were slow or error-prone — a usability failure, not a database failure. Open any app you use daily — a bank app, Daraz, the TU results site — and find one screen that breaks a guideline from today. Naming the guideline is the habit that makes a good designer.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. Guidelines: meaningful titles, meaningful information, balanced layout, easy navigation.
2. Highlight sparingly and consistently; never rely on colour alone; text in mixed case; numbers right-aligned.
3. Table for exact values, bar to compare, line for trends; usability = speed, accuracy, consistency, ease — measured.

**Next session (S34):** How users interact with the SIS: interaction methods and devices, form layout, data-entry rules, validation, feedback and help.

---
---

# S34 — Interaction Methods & Devices; Designing Interfaces
**Lecture hour 7 of 8 (Unit 6) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **Interaction Methods & Devices; Designing Interfaces — the opening story**

> **Deliver (≈2 min):** At 9 pm a Model College teacher enters 120 internal marks on her phone, thumb-typing on a bus.
> Next morning the exam chief, at a desktop with two monitors, checks the same marks for the whole department. Same
> SIS, completely different interaction needs. How should users tell the system what to do, with which device, and how
> should the screen guide and check what they enter?
>
> **Run a quick reaction (≈3 min):** Ask: "Who in this room has filled in an exam form or a bank form on a phone?"
> Nearly every hand goes up. "And who has done it on a desktop?" Far fewer. Then contrast the teacher on the bus with
> the exam chief at two monitors: same data, different fingers, different screen size, different patience. Land the
> agenda: **interaction methods → devices → form layout → data entry & validation → feedback & help.**

> 🎙️ Speaker note: Agenda: interaction methods → devices → form layout → data entry & validation → feedback & help.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Interaction Methods `[THEORY]` `[~9 min]`

[SLIDE] **Command · menu · form · object (icon) · natural language.**

> **Deliver:** Define it. **An interaction method is the way users tell the system what to do.** There are five, and
> most real systems mix several:
> - **Command language** — the user types commands: `sis> dues MC1001`. Fast and flexible for experts, but the syntax
>   must be memorised.
> - **Menu interaction** — the user chooses from a list: Fees ▸ Dues by student. Its great strength is *recognise
>   rather than recall*. Keep menus shallow, grouped and consistently ordered.
> - **Form interaction** — the user fills in labelled fields, like a paper form: the fee-payment form. Familiar, and
>   good for entering many values at once.
> - **Object-based interaction** — the user clicks or taps icons that stand for things or actions: Students, Fees,
>   Exams. Compact and touch-friendly, but icons can be ambiguous.
> - **Natural language** — the user types or speaks ordinary sentences: "How much does Sita owe?" No training needed,
>   but hard to build and ambiguous (which Sita?).
>
> The picture shows one task done all five ways — use it to compare before the table.

> 🖼️ Visual: `s34_interaction_methods.png` — five panels, all doing the task *'show the dues of student MC1001'*. **1 COMMAND LANGUAGE:** a black terminal — `sis> dues MC1001` → `Balance: NPR 2,350` → `sis> _` (*fast for experts, must memorise*). **2 MENU:** a menu Students / **Fees ▸** / Exams / Reports opening a sub-menu Collect payment / **Dues by student** / Dues list (all) (*recognise, don't recall*). **3 FORM:** a field Student ID 'MC1001', a 'Show dues' button and the result 'Dues: NPR 2,350' (*guided entry, like paper*). **4 OBJECT-BASED (icons):** four coloured icons Students, Fees, Exams, Reports with the Fees icon circled (*click / tap the icon — touch-friendly*). **5 NATURAL LANGUAGE:** a chat bubble 'How much does Sita Gurung owe?' and the reply 'MC1001 owes NPR 2,350.' (*no training, but ambiguous*).

- 🇳🇵 **Local example (walk through it):** Model College's SIS mixes methods by user: students use object-based icons on the mobile portal; the accountant uses menus to reach the fee form, then form interaction; the IT officer uses command language to run the nightly backup and bulk SMS. A natural-language chatbot ('When is the exam form deadline?') is on the wish list but not in release 1.

> ❌ **Common misconception:** *"Natural language is the most advanced method, so it is always best."*
> ✅ **Correction — say it out loud:** "It is the hardest to build and the most ambiguous ('Sita' — which Sita?). For frequent, precise tasks, forms and menus are faster and safer; choose the method by user and task."

> 🎯 **Exam-ready answer:** "Interaction methods are the ways users communicate with a system: command language (typed commands — fast for experts, needs memorisation), menu interaction (choose from a list — easy, recognition not recall), form interaction (fill in labelled fields — familiar for data entry), object-based interaction (icons representing actions or objects — compact, touch-friendly) and natural language (everyday speech or text — no training, but ambiguous)."

> 🎙️ Speaker note: ~9 min. Same task, five ways — the picture does the comparison. Key terms: command language · menu · pop-up / drop-down menu · form interaction · object-based (icon) · natural language.

**📊 Depth table — Five interaction methods compared**

| Method | How the user acts | Strength | Weakness | SIS use |
|---|---|---|---|---|
| Command language | Types a command | Fast, flexible for experts | Must memorise syntax | Admin console, bulk jobs |
| Menu | Picks from a list | Easy to learn; few errors | Slow for experts if deep | Main navigation |
| Form | Fills labelled fields | Familiar; many inputs at once | Needs good layout & validation | Admission, fee, exam forms |
| Object-based (icons) | Clicks/taps icons | Touch-friendly; little space | Icons can be ambiguous | Mobile home screen |
| Natural language | Types/speaks a sentence | No training | Ambiguous; hard to build | Chatbot FAQ (future) |

*ℹ️ The 'SIS use' column shows the mix: no single method serves every user. The method follows the user and the task.*

**📊 Depth table — Menu design guidelines — applied to the SIS**

| Guideline | SIS example | What goes wrong otherwise |
|---|---|---|
| Wording: short, specific action words | 'Record payment', not 'Process' | Users guess what an item does |
| Group related items | All fee items under Fees | Users hunt across menus |
| Keep it shallow (≤ 3 levels) | Fees ▸ Dues ▸ By student | Users get lost in deep menus |
| Consistent order everywhere | Students · Fees · Exams · Reports on every screen | Muscle memory breaks |
| Show where the user is | Breadcrumb 'Fees › Record a Payment' | Users don't know how to go back |
| Grey out unavailable items | 'Submit exam form' disabled while dues > 0 | Clicks that fail with errors |

*ℹ️ The last row links menus to error prevention: a greyed-out 'Submit exam form' while dues are pending stops a click that would only fail.*

#### Concept 2 — Interaction Devices `[THEORY]` `[~7 min]`

[SLIDE] **Match the device to the task: typing → keyboard, pointing → mouse, mobile → touch.**

> **Deliver:** **Interaction devices are the hardware users input with** — keyboard, mouse, touch screen, pen/stylus
> and voice, plus joystick, trackball and graphics tablet. No device is best for everything; each has usability
> problems the designer must work around. Valacich & George list seven:
> - **Visual blocking** — the finger or device hides part of the screen.
> - **User fatigue** — tiring with long use.
> - **Movement scaling** — a small hand movement does not map neatly to screen movement.
> - **Durability** — the device wears out or breaks.
> - **Adequate feedback** — the user cannot tell whether the input was received.
> - **Speed** — the device is slow for the task.
> - **Pointing accuracy** — small targets are hard to hit.
>
> Then match device to task: **typing numbers → keyboard; precise pointing → mouse; on the move → touch, with big
> targets.** In Nepal, design for a mid-range Android phone first wherever students are the users.

- 🇳🇵 **Local example (walk through it):** Analytics show 80% of Model College students submit exam forms from phones. The first portal used small desktop checkboxes; students tapped the wrong course (pointing accuracy) and couldn't see the warning under their thumb (visual blocking). The redesign uses full-width tap rows and shows confirmations at the top of the screen.

> ❌ **Common misconception:** *"If it works with a mouse, it works on a phone."*
> ✅ **Correction — say it out loud:** "Fingers are larger, less precise and cover what they touch; there is no hover. Designs must be tested on the device users actually use — in Nepal that is usually a mid-range Android phone."

> 🎯 **Exam-ready answer:** "Interaction devices include the keyboard, mouse, joystick, trackball, touch screen, light pen/stylus, graphics tablet and voice. Their suitability depends on the task and on usability problems: visual blocking, user fatigue, movement scaling, durability, adequate feedback, speed and pointing accuracy. Designers match the device to the task and design the interface around its weaknesses."

> 🎙️ Speaker note: ~7 min. Key terms: keyboard · mouse · touch screen · stylus · voice · visual blocking · fatigue · pointing accuracy.

**📊 Depth table — Devices for SIS tasks — best fit and the problem to design for**

| Device | Best SIS task | Usability problem | Design response |
|---|---|---|---|
| Keyboard | Accountant's fee entry | Speed limited by typing skill | Tab order, defaults, drop-downs |
| Mouse | Exam chief reviewing lists | Movement scaling; hand leaves keyboard | Keyboard shortcuts too |
| Touch screen | Student exam form on a phone | Visual blocking; poor pointing accuracy | Large buttons (≥ 9 mm), spacing |
| Touch (marks entry) | Teacher on a phone at night | User fatigue over 120 entries | Numeric keypad; one class per screen |
| Pen / stylus | Signature on admission tablet | Durability; pen gets lost | Tethered pen; type-name fallback |
| Voice | Visually impaired student checking result | Noise; accent; mixed language | Offer screen-reader support instead |
| Barcode scanner | ID card at the fee counter | Needs feedback that a scan worked | Beep + show student name |

*ℹ️ The 'Design response' column turns each device weakness into a concrete design choice — larger tap targets, a numeric keypad, a beep on scan. That is the skill being tested.*

**📊 Depth table — Seven usability problems of input devices — explained**

| Problem | Meaning | SIS example |
|---|---|---|
| Visual blocking | The device/finger hides the screen | Thumb covers the 'Submit' confirmation |
| User fatigue | Tiring with long use | Marks entry by mouse clicks for 120 students |
| Movement scaling | Small hand move ≠ screen move | Trackpad overshoots tiny checkboxes |
| Durability | Device wears or breaks | Shared counter keyboard keys wear out |
| Adequate feedback | User can't tell input was received | Scan with no beep → scanned twice |
| Speed | Slow for the task | Voice for numbers is slower than keypad |
| Pointing accuracy | Hard to hit small targets | Fingers on 4 mm radio buttons |

*ℹ️ Learn the seven names exactly — they are a classic short-answer list. The SIS column gives one memorable example per problem.*

#### Concept 3 — Designing Interface Layouts `[THEORY]` `[~7 min]`

[SLIDE] **Header · sequence/time · instructions · body · totals · authorisation.**

> **Deliver:** **A well-laid-out form follows a standard structure**, top to bottom:
> - **Header** — who and what: the college and the form's name.
> - **Sequence and time information** — form number and date.
> - **Instructions** — one or two lines on how to fill it in.
> - **Body** — the data itself.
> - **Totals** — computed summaries.
> - **Authorisation and comments** — declaration, signatures, remarks.
>
> Add the layout rules: fields flow **top-to-bottom, left-to-right in the order the user thinks** (find student → see
> dues → record payment); related fields are grouped with headings and white space; read-only computed values look
> different (grey); and navigation is consistent — Tab moves in a logical order, and the main action is in the same
> place on every screen. Importance is shown by highlighting, never by breaking the task order.

> 🖼️ Visual: `s34_form_zones.png` — the SIS exam form divided into six coloured zones, each labelled on the right. **HEADER — who, what form:** 'Model College · Exam Form — Semester 5 (2083)'. **SEQUENCE & TIME — form no., date:** 'Form no. EF-2083-0412 · Date: 2083-08-05 BS'. **INSTRUCTIONS — how to fill it:** 'Tick each course you will sit. Back-papers are charged separately.' **BODY — the data itself:** Student 'MC1001 Sita Gurung (BIM)'; Courses '☑ IT242 ☑ IT244 ☑ MGT241 ☑ ACC240'; Back-paper 'none'. **TOTALS — computed summary:** 'Exam fee: NPR 1,650 · Back-paper fee: NPR 0 · Total: NPR 1,650'. **AUTHORISATION & COMMENTS:** '☐ I declare the above is correct.', 'Accounts: dues cleared ✓ · Exam section: ____', 'Remarks: ____'. Side note: *Order = how the student thinks; group related fields; computed values read-only.*

- 🇳🇵 **Local example (walk through it):** The SIS exam form puts the college and form name in the header, the form number EF-2083-0412 and BS date next, a one-line instruction about back-papers, the student's details and course ticks in the body, the exam fee total below, and the declaration tick-box with 'Accounts: dues cleared ✓' at the bottom — the same order the paper form used, so staff recognise it instantly.

> ❌ **Common misconception:** *"Put the most important field at the top, whatever the task order."*
> ✅ **Correction — say it out loud:** "Users work in task order; a form that jumps around (payment amount before the student is identified) causes errors. Importance is shown by highlighting, not by breaking the natural sequence."

> 🎯 **Exam-ready answer:** "Interface layout should follow a standard structure — header information, sequence and time-related information, instructions, the body or data details, totals or summaries, and authorisation or comments — arranged top-to-bottom and left-to-right in the user's natural task order, with related fields grouped, adequate white space, distinguishable read-only fields and consistent navigation between fields and screens."

> 🎙️ Speaker note: ~7 min. Key terms: form layout · header · body · totals · authorisation · task order · grouping.

#### Concept 4 — Structuring Data Entry & Controlling Input `[THEORY]` `[~9 min]`

[SLIDE] **Type less, check more: defaults and lists in, validation tests on every field.**

> **Deliver:** Two halves of one idea: **type less, check more.**
>
> **Structuring data entry** means the user types as little as possible:
> - **Entry** — never ask for data the system already has (name and programme come from student_id).
> - **Defaults** — pre-fill the likely value (date = today).
> - **Units** and **format** — show 'Amount (NPR)', 'Date (BS) YYYY-MM-DD'.
> - **Replacement** — pick from a list rather than type a code.
> - **Captioning** — a clear label beside every field; **justify** numbers right, text left; **help** available for
>   every field.
>
> **Controlling input** means every entry passes validation tests before it is accepted. There are ten:
> **class/composition, combinations, expected values, missing data, pictures/templates, range, reasonableness,
> self-checking digits, size, and values** (exists in the database).
>
> Make the key point with the NPR 300,000 example: most costly errors are *well-formed but wrong* — a valid-looking
> number with an extra zero. Only range, reasonableness, combination and values tests catch them.

- 🇳🇵 **Local example (walk through it):** A clerk records an eSewa payment of NPR 300,000 for invoice INV-622 (NPR 30,000). Range alone would pass it (positive amount). The reasonableness test flags 'Payment is 10× the invoice — confirm?' and the combination test notes the eSewa ref is missing. The extra zero is caught before any receipt prints.

> ❌ **Common misconception:** *"Validation is just checking fields aren't empty."*
> ✅ **Correction — say it out loud:** "Missing-data checks are one of about ten tests. Most costly errors are well-formed but wrong values — a valid-looking amount with an extra zero — which only range, reasonableness, combination and values tests catch."

> 🎯 **Exam-ready answer:** "Structuring data entry minimises keystrokes and errors: do not ask for data the system already has, provide defaults, show units and formats, use replacement (selection lists), caption every field, justify numbers, and provide help. Controlling input applies validation tests — class/composition, combinations, expected values, missing data, pictures/templates, range, reasonableness, self-checking digits, size and values — before data is accepted."

> 🎙️ Speaker note: ~9 min. Key terms: data entry · defaults · replacement · validation · range · reasonableness · check digit · picture.

**📊 Depth table — Structuring data entry — guidelines with SIS examples**

| Guideline | Meaning | SIS example |
|---|---|---|
| Entry | Don't make users enter data the system has | Name, programme filled from student_id |
| Defaults | Pre-fill the most likely value | paid_on = today; method = Cash at counter |
| Units | Show the unit of each quantity | 'Amount (NPR)', 'Credit (hours)' |
| Replacement | Pick from a list instead of typing | Method drop-down; course tick-list |
| Captioning | A clear label beside every field | 'Guardian mobile' not 'Ph2' |
| Format | Show the expected pattern | '98XXXXXXXX'; date picker YYYY-MM-DD (BS) |
| Justify | Right-justify numbers, left-justify text | Amounts line up on the decimal |
| Help | Help available for every field | '?' beside 'Back-paper' explains the fee |

*ℹ️ Every row reduces typing or guessing. Count how many keystrokes the 'Entry' and 'Defaults' rows alone save across 9,000 payments a year.*

**📊 Depth table — Validation tests on SIS input — what each catches**

| Test | What it checks | SIS example | Error prevented |
|---|---|---|---|
| Class / composition | Right kind of characters | phone digits only | '98460O1234' (letter O) |
| Combinations | Fields agree with each other | Ref no. required if method = eSewa/Khalti | Online payment with no ref |
| Expected values | Value from an allowed set | programme ∈ {BIM, BBA, BBS} | 'BlM' typo |
| Missing data | Required fields present | student_id, amount not empty | Payment with no student |
| Pictures / templates | Matches a pattern | student_id = MC + 4 digits | 'MC10O1' |
| Range | Within limits | marks 0–100; late fee ≤ 1,000 | Marks 780 |
| Reasonableness | Plausible though legal | Payment > 3× invoice → confirm | Extra zero typed |
| Self-checking digit | Check digit inside the code | Receipt no. with check digit | Mistyped receipt lookup |
| Size | Correct length | phone exactly 10 digits | '984601234' |
| Values | Exists in the database | course_code exists in COURSE | Form for a non-existent course |

*ℹ️ Ten tests, ten different errors. Notice that 'Missing data' — the only test many beginners write — catches just one row of this table.*

#### Concept 5 — Providing Feedback & Help `[THEORY]` `[~6 min]`

[SLIDE] **Tell users what happened, what to do next, and how to fix it.**

> **Deliver:** **Feedback tells users what the system is doing and what happened.** It comes in three forms:
> - **Status information** — what is happening now: 'Saving payment…' then 'Saved — receipt R-8841 printed'.
> - **Prompting cues** — what to do next: 'Enter the student ID, then press Find'.
> - **Error and warning messages** — what went wrong *and how to fix it*.
>
> Rules for good messages: **specific, polite, in the user's language, free of codes and jargon, and always saying how
> to correct the problem.** 'Invalid input' and 'ERROR 22' fail every rule.
>
> **Help** should be easy to reach, context-sensitive (a '?' beside the field it explains), short, task-oriented with
> an example, and must let the user get straight back to their work.

- 🇳🇵 **Local example (walk through it):** The first SIS build showed 'Error 1062' when the accountant re-entered an eSewa payment — a raw MySQL duplicate-key code. She assumed the system had failed and entered it again on paper. The fixed message reads 'This eSewa reference was already recorded on receipt R-8841 at 10:42' with a link to that receipt.

> ❌ **Common misconception:** *"Error messages are for developers."*
> ✅ **Correction — say it out loud:** "Users read them, and a cryptic one makes them retry, give up, or work around the system. Messages must be in users' language, say what happened, and say exactly how to fix it."

> 🎯 **Exam-ready answer:** "Interfaces provide feedback through status information (what the system is doing), prompting cues (what the user should do next) and error and warning messages. Messages should be specific, polite, free of jargon and codes, and should state how to correct the problem. Help should be easy to access, context-sensitive, brief, task-oriented and allow the user to return to their work."

> 🎙️ Speaker note: ~6 min. Key terms: feedback · status information · prompting cue · error message · warning · context-sensitive help.

**📊 Depth table — Error & warning messages — bad vs good in the SIS**

| Situation | Bad message | Good message | Benefit |
|---|---|---|---|
| Marks out of range | 'ERROR 22' | 'Marks must be 0–100. You typed 780.' | Fixed in seconds |
| Dues pending | 'Not allowed' | 'NPR 2,350 due. Pay now to submit your exam form.' | Student knows next step |
| Wrong date | 'Invalid input' | 'Use BS date YYYY-MM-DD, e.g. 2083-08-04.' | Format clear |
| Session timeout | Form silently lost | 'Saved as draft. Log in again to continue.' | No data lost |
| Duplicate eSewa ref | 'Duplicate key' | 'This eSewa ref was recorded on R-8841 today.' | No double recording |
| Delete a payment | No confirmation | 'Delete R-8841 (NPR 30,000)? This cannot be undone.' | Accidents avoided |
| Long report running | Screen freezes | 'Preparing dues list… 40%' | User doesn't click again |

*ℹ️ Every good message names the problem, the value the user gave or the next step, and nothing technical. Students can reuse this pattern for any error message they write.*

#### 🛠 ACTIVITY — "Validate the admission form" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Validate the admission form**

> **Run it:**
> 1. In pairs: the admission form has name, dob (BS), mobile, programme, guardian name, guardian mobile, previous
>    school GPA.
> 2. For each field, choose one structuring guideline and one validation test.
> 3. Write one good error message for the most likely mistake.
> 4. Share (2 min).

> 🎙️ Expected answer / what to draw out: e.g. dob: date picker, BS format (structure); range — age 15–40 (validation).
> mobile: picture 9[78]######## and size 10. programme: replacement drop-down; expected values. GPA: range 0–4,
> reasonableness. Message: 'Mobile must be 10 digits starting 97 or 98 — you typed 9 digits.'

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** 'Recognise rather than recall' is the main strength of:
a) command language  b) ✅ **menu interaction**  c) natural language  d) voice

**MCQ 2.** A student's thumb hides the confirmation message on a phone. This device problem is:
a) movement scaling  b) durability  c) ✅ **visual blocking**  d) speed

**MCQ 3.** 'Reference number is required when method is eSewa' is which validation test?
a) range  b) ✅ **combinations**  c) size  d) picture

**MCQ 4.** The best error message is:
a) 'Invalid input'  b) 'ERROR 22'  c) ✅ **'Marks must be 0–100. You typed 780.'**  d) no message

**Discussion prompt:** *Which SIS screens should be designed phone-first, and which desktop-first?*

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** Nepal's government and banking apps are judged in app-store reviews almost entirely on these points — confusing menus, tiny buttons, cryptic errors. They are cheap to get right at design time. App-store reviews of Nepali banking and government apps are a free usability lab: read ten one-star reviews and classify each complaint as a method, device, layout, validation or feedback problem.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. Methods: command, menu, form, object-based, natural language — choose by user and task.
2. Devices bring trade-offs (blocking, fatigue, scaling, accuracy…); layout follows header → body → totals → authorisation.
3. Structure entry (defaults, lists, units), validate with ~10 tests, and give specific feedback and help.

**Next session (S35):** Designing the dialogue (the sequence of screens) with dialogue diagrams, and GUI design rules — plus the unit capstone.

---
---

# S35 — Designing Dialogues & GUI Design (+ Unit Capstone)
**Lecture hour 8 of 8 (Unit 6) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **Designing Dialogues & GUI Design (+ Unit Capstone) — the opening story**

> **Deliver (≈2 min):** A student opens the exam form, ticks her four courses, presses Submit — and is told she owes
> NPR 2,350. She pays by eSewa, comes back, and the form has forgotten every tick. The database is perfect and every
> screen is well formatted; the problem is the SEQUENCE between screens. Designing that sequence is dialogue design.
>
> **Run a quick reaction (≈3 min):** Tell the story slowly, then ask: "Which table is wrong? Which screen is badly
> formatted?" Let students realise the answer is *none* — every piece was right, but the journey between them lost her
> work. Land the agenda: **dialogue guidelines → dialogue diagrams → GUI windows & controls → the unit capstone.**

> 🎙️ Speaker note: Agenda: dialogue guidelines → dialogue diagrams → GUI windows & controls → unit capstone.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Designing Dialogues `[THEORY]` `[~8 min]`

[SLIDE] **Dialogue = the conversation between screens; design the sequence, not just the screens.**

> **Deliver:** Define it. **A dialogue is the sequence of interaction between a user and the system — which display
> follows which action.** **Dialogue design** plans that sequence and checks it against guidelines. The method has two
> steps:
> - **List the user's task steps, then map each step to a display.** Design the *unhappy* paths too: dues pending,
>   payment failed, session timed out.
> - **Check the sequence against the guidelines:** consistency, shortcuts and logical sequence, feedback for every
>   action, **closure** (a clear end to each task), error handling, error prevention, **reversal** (undo), user
>   control, and ease.
>
> Two guidelines deserve extra time. **Closure** — every task should end with a clear message: 'Exam form EF-2083-0412
> submitted'. **Error handling with work kept** — a detour (to pay dues) must not throw away what the user already
> did. Close with: users experience *journeys*, not screens.

- 🇳🇵 **Local example (walk through it):** The fixed SIS dialogue saves the exam form as a draft before sending the student to pay dues. After a successful eSewa payment it returns her to the same form with her four courses still ticked and a message 'Payment of NPR 2,350 received ✓ — you can now submit'. Error handling, feedback and control have all been designed into the sequence.

> ❌ **Common misconception:** *"If each screen is well designed, the system is well designed."*
> ✅ **Correction — say it out loud:** "Users experience journeys, not screens. Lost data on a detour, dead ends without 'Back', or no confirmation at the end are dialogue failures that perfect individual screens cannot fix."

> 🎯 **Exam-ready answer:** "Dialogue design specifies the sequence of displays and user actions in a system. The designer identifies the user's task sequence, maps it to displays (often with a dialogue diagram), and checks it against guidelines: consistency, shortcuts and logical sequence, feedback for every action, closure at the end of tasks, error handling and prevention, reversal of actions, user control and ease of use."

> 🎙️ Speaker note: ~8 min. Key terms: dialogue · dialogue sequence · closure · reversal · error prevention · consistency.

**📊 Depth table — Dialogue design guidelines — applied to the exam-form flow**

| Guideline | Meaning | SIS exam-form example |
|---|---|---|
| Consistency | Same actions work the same way | 'Back' always returns to the previous display |
| Shortcuts & sequence | Experts can skip steps; logical order | Dashboard tile 'Exam form' opens it directly |
| Feedback | Every action gets a response | 'Payment received ✓' on return from eSewa |
| Closure | A clear end to each task | Form no. + 'Download admit-card request' |
| Error handling | Errors explained, work kept | Ticks kept after the dues detour |
| Error prevention | Make errors impossible | Submit disabled until declaration ticked |
| Reversal | Undo is possible | Edit or withdraw before the deadline |
| Control & ease | User feels in charge; simple | No surprise logout mid-form; draft autosave |

*ℹ️ Each guideline row maps to a moment in the exam-form journey. Use it as a checklist when drawing the dialogue diagram in the solved problem.*

#### Concept 2 — Dialogue Diagrams `[THEORY]` `[~8 min]`

[SLIDE] **Box = display: top number · middle name · bottom destinations.**

> **Deliver:** **A dialogue diagram represents a human-computer dialogue with boxes and lines.** Each box is one
> display and is divided into three sections:
> - **Top** — a unique reference number (0, 1, 2 …), used to refer to the display.
> - **Middle** — the display's name or description ('Exam form: choose courses').
> - **Bottom** — the reference numbers of the displays that can be reached from this one (1, 3, 4).
>
> **Lines** connect the boxes to show the main flow; returns such as 'back to the menu' are listed in the bottom
> section instead of drawn, to keep the diagram readable.
>
> Explain why designers bother: the diagram makes **missing paths and dead ends visible before any code is written.**
> And contrast it with a DFD — a DFD shows how *data* moves between processes and stores; a dialogue diagram shows how
> the *user* moves between displays.

> 🖼️ Visual: `s35_dialogue_diagram.png` — seven three-section boxes (top = number, middle = name, bottom = destinations). **0 Login** [1] → *valid login* → **1 Student main menu** [0, 2, 5] (with a *logout* line back to 0) → *Exam form* → **2 Exam form: choose courses** [1, 3, 4] (with a *back* line to 1). From 2, a red arrow *submit & dues > 0* goes down to **3 Dues notice ('NPR 2,350 due')** [1, 5], shaded red; a teal arrow *submit & dues = 0* goes to **4 Review & confirm** [2, 6]. From 3, a red *Pay now* arrow goes to **5 Pay fees (eSewa / Khalti)** [1, 2], and from 5 a blue arrow *paid → back to form* returns to 2. From 4, an *edit* arrow returns to 2 and a teal *Confirm* arrow goes down to **6 Submitted: form no. + print** [1], shaded teal. A note says *Lines show the main path. Every 'back to menu' link (→ 1) is listed in the bottom row of its box.* A legend box explains *top = unique reference number, middle = name of the display, bottom = displays reachable from here.*

- 🇳🇵 **Local example (walk through it):** Drawing the SIS exam-form dialogue showed Fewa Tech a missing link: display 3 (Dues notice) originally had no route to display 5 (Pay fees) — students had to go back to the menu and find payments themselves. Adding '5' to box 3's bottom section, and a route from 5 back to 2, fixed the journey before any code was written.

> ❌ **Common misconception:** *"A dialogue diagram is the same as a DFD."*
> ✅ **Correction — say it out loud:** "A DFD shows how DATA flows between processes and stores. A dialogue diagram shows how the USER moves between displays. One is about data, the other about navigation."

> 🎯 **Exam-ready answer:** "A dialogue diagram represents the sequence of displays in a human-computer dialogue. Each display is a box divided into three sections: the top holds a unique reference number, the middle holds the display's name or description, and the bottom lists the reference numbers of the displays that can be reached from it. Lines connect displays to show the flow, making missing paths and dead ends visible before building."

> 🎙️ Speaker note: ~8 min. Key terms: dialogue diagram · display · reference number · navigation flow · dead end.

#### ✏️ SOLVED PROBLEM 1 — Draw the dialogue diagram for exam-form submission `[EXAMPLE]` `[~8 min]`

[SLIDE] **Draw the dialogue diagram for exam-form submission**

**Problem.** Model College students submit exam forms on the SIS portal. Rules: they must log in; from the main menu they can open the exam form or pay fees; on submit, if dues > 0 they see a dues notice from which they can pay; after paying they return to the form with ticks kept; if dues = 0 they review and confirm; confirmation shows the form number. Every display can return to the main menu.

**Steps.**
1. List the displays in task order: 0 Login · 1 Student main menu · 2 Exam form (choose courses) · 3 Dues notice · 4 Review & confirm · 5 Pay fees (eSewa/Khalti) · 6 Submitted (form no. + print).
2. Login: 0 → 1 on valid login; 1 → 0 on logout. Menu: 1 → 2 (Exam form) and 1 → 5 (Pay fees).
3. Submit from 2 branches on the dues rule: dues > 0 → 3; dues = 0 → 4. Display 3 offers 'Pay now' → 5 or menu → 1.
4. From 5, a successful payment returns to 2 with the draft (ticks kept); 5 can also go to 1.
5. From 4: 'Edit' → 2, 'Confirm' → 6. From 6 → 1 (closure, then back to the menu).
6. Fill each box's bottom section with its destinations, then check: no dead ends, every path ends in closure or the menu.

**The finished boxes, written out** (top · middle · bottom):
- **0** · Login · can go to 1
- **1** · Student main menu · can go to 0, 2, 5
- **2** · Exam form: choose courses · can go to 1, 3, 4
- **3** · Dues notice ('NPR 2,350 due') · can go to 1, 5
- **4** · Review & confirm · can go to 2, 6
- **5** · Pay fees (eSewa / Khalti) · can go to 1, 2
- **6** · Submitted: form no. + print · can go to 1

Check for dead ends: every box has at least one destination, and every path ends either at 6 (closure) or back at 1 (the menu).

**Worked answer.** Boxes (ref · name · destinations): 0 Login · 1 | 1 Main menu · 0, 2, 5 | 2 Exam form · 1, 3, 4 | 3 Dues notice · 1, 5 | 4 Review & confirm · 2, 6 | 5 Pay fees · 1, 2 | 6 Submitted · 1. The dues rule from Unit 4 appears as the branch at display 2; the draft saved before display 5 is what keeps the student's ticks.

> 🎙️ Speaker note: ~8 min.

[SLIDE] **The exam-form dialogue diagram**

> 🖼️ Visual: `s35_dialogue_diagram.png` — the diagram described in S35 Concept 2, shown again here as the worked result.
>
> *Caption on the slide: Red path = dues pending (3 → 5 → 2). Green path = no dues (2 → 4 → 6).*

#### Concept 3 — Designing Interfaces & Dialogues in Graphical Environments `[THEORY]` `[~7 min]`

[SLIDE] **Right control for each input; same window furniture on every screen.**

> **Deliver:** **In a graphical user interface (GUI) users work with windows, menus, icons, dialog boxes and
> controls.** GUI design applies all the form and dialogue guidelines to that environment, and adds three habits:
> - **Choose the right control for each input.** Radio buttons when exactly one of a few visible options may be chosen
>   (Regular / Back-paper); check boxes when any number may be chosen (courses to sit); a drop-down for one of many
>   fixed options (semester, payment method); a text box only for free, unpredictable input (name, remarks); a date
>   picker for dates.
> - **Keep window furniture consistent** — title bar, menu bar, toolbar and status bar in the same places on every SIS
>   screen.
> - **Disable what is not yet allowed and show the state** — Submit stays grey until the form is valid; the status bar
>   shows 'Dues: NPR 0 ✓ · Deadline 2083-08-15 BS'.
>
> Walk the labelled window in the picture element by element.

> 🖼️ Visual: `s35_gui_window.png` — a window titled **'SIS — Exam Form (Semester 5)'** with a menu bar (File, Edit, View, Help), three tabs (Courses — selected, Fees, Declaration), a Semester drop-down '5 ▾', Type radio buttons '◉ Regular ○ Back-paper', four ticked check boxes (IT242 Software Design & Dev., IT244 Web Technology, MGT241 Business Research, ACC240 Cost Accounting), an unticked '☐ I declare the information is correct.', a Cancel button and a greyed-out Submit button, and a status bar 'Dues: NPR 0 ✓ · Deadline 2083-08-15 BS'. Callouts on the right: *Title bar: says which window & which record · Menu bar: same menus on every SIS screen · Tabs split a long form into logical pages · Drop-down for a fixed list (no typing) · Radio buttons: choose exactly ONE · Check boxes: choose ANY number · Declaration must be ticked before Submit · Submit DISABLED (grey) until form is valid · Status bar: live feedback (dues, deadline).*

- 🇳🇵 **Local example (walk through it):** The first SIS exam form used a text box for 'Exam type' — students typed 'regular', 'Regular ', 'reg' and 'back'. Replacing it with two radio buttons (Regular / Back-paper) made invalid values impossible. The Submit button stays grey until the declaration box is ticked, and the status bar shows 'Dues: NPR 0 ✓ · Deadline 2083-08-15 BS'.

> ❌ **Common misconception:** *"A GUI is easy to use because it is graphical."*
> ✅ **Correction — say it out loud:** "Wrong controls (text boxes for fixed choices, check boxes for single choices), inconsistent window layouts and hidden states make GUIs as error-prone as command lines. GUI design is about choosing and arranging controls deliberately."

> 🎯 **Exam-ready answer:** "Designing interfaces and dialogues in graphical environments means applying form and dialogue guidelines to windows, menus, dialog boxes and controls. Designers choose the control that fits the input (text box, radio buttons for one choice, check boxes for many, drop-down lists, date pickers, command buttons, tabs), keep window elements consistent, disable unavailable actions, and give status feedback."

> 🎙️ Speaker note: ~7 min. Key terms: GUI · window · dialog box · radio button · check box · drop-down list · status bar · disabled control.

**📊 Depth table — Which GUI control? — chosen by the kind of input**

| Control | Use when | SIS example | Avoid when |
|---|---|---|---|
| Text box | Free, unpredictable input | Student name, remarks | Value comes from a fixed list |
| Radio buttons | Exactly ONE of 2–5 visible options | Regular / Back-paper | Many options (> 6) |
| Check boxes | ANY number of options | Courses to sit | Only one may be chosen |
| Drop-down list | One of many fixed options | Semester 1–8; payment method | Users must compare all options |
| Date picker | Dates | Payment date (BS) | Year of birth only |
| Command button | Trigger an action | 'Save & print receipt' | Navigation between pages (use links) |
| Tabs | Split a long form into pages | Courses · Fees · Declaration | Steps must be done in strict order |

*ℹ️ The 'Avoid when' column catches the classic mistakes: check boxes where only one choice is allowed, radio buttons for twenty options, a text box for a value that comes from a fixed list.*

#### ✏️ UNIT CAPSTONE — Design the 'submit exam form' feature end to end `[EXAMPLE]` `[~8 min]`

[SLIDE] **Design the 'submit exam form' feature end to end**

**Problem.** Bring Unit 6 together for one SIS feature: a student submits a Semester-5 exam form online; the form is accepted only if her dues are zero. Specify (a) the relations involved, (b) one physical integrity rule, (c) the form design, (d) the dialogue.

**Steps.**
1. (a) Logical: EXAM_FORM(form_id, student_id→STUDENT, semester, status); the courses on the form come from ENROLMENT; dues = SUM(FEE_INVOICE.amount) − SUM(PAYMENT.amount) for the student — calculated, not stored (S29–S31).
2. (b) Physical: status ENUM('draft','submitted','accepted') DEFAULT 'draft'; FK student_id; index FEE_INVOICE.student_id and PAYMENT.invoice_no so the dues check is fast at deadline time; acceptance blocked unless dues = 0 (S31).
3. (c) Form: header (college, form name), sequence (form no., BS date), instruction line, body (student read-only, course check boxes, Regular/Back-paper radio buttons), totals (exam fee), declaration tick-box; Submit disabled until valid (S32–S35).
4. (c) continued: validation — at least one course ticked (missing data), back-paper courses must be from earlier semesters (combinations); messages specific ('NPR 2,350 due — Pay now').
5. (d) Dialogue: 0 Login → 1 Menu → 2 Exam form → (dues > 0) 3 Dues notice → 5 Pay → back to 2 with draft kept; (dues = 0) 4 Review → 6 Submitted with form no. (S35).

**Worked answer.** Relations: EXAM_FORM + ENROLMENT + FEE_INVOICE + PAYMENT (dues calculated). Integrity: status default 'draft', FKs, indexes on the dues path, dues = 0 before acceptance. Form: standard zones, read-only student data, check boxes + radio buttons, computed totals, Submit disabled until valid, specific messages. Dialogue: the 0–6 diagram with the dues branch and draft kept across payment. Every Unit 6 session contributes one layer of the same feature.

> 🎙️ Speaker note: ~8 min. Groups each take one part, then combine.

#### 🛠 ACTIVITY — "Diagram the marks-entry dialogue" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Diagram the marks-entry dialogue**

> **Run it:**
> 1. In pairs: a teacher logs in, picks a course and exam type, enters marks for the class, reviews, and submits;
>    after submission marks are locked unless the exam chief unlocks them.
> 2. List the displays and number them.
> 3. Draw the dialogue diagram with each box's three sections.
> 4. Mark one place where you would add closure and one where you would prevent errors.

> 🎙️ Expected answer / what to draw out: Displays: 0 Login · 1 Teacher menu (0, 2) · 2 Choose course & exam type (1,
> 3) · 3 Enter marks (2, 4) · 4 Review (3, 5) · 5 Submitted & locked (1). Closure at 5 ('120 marks submitted for IT242
> internal'). Error prevention at 3: range 0–100 and a warning for blank marks before moving to 4.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** In a dialogue-diagram box, the bottom section holds:
a) the display's name  b) its reference number  c) ✅ **the displays reachable from it**  d) the data stored

**MCQ 2.** Showing 'Exam form EF-2083-0412 submitted' at the end of the task follows the guideline of:
a) shortcuts  b) ✅ **closure**  c) reversal  d) consistency

**MCQ 3.** Choosing exactly one of 'Regular' or 'Back-paper' needs:
a) check boxes  b) a text box  c) ✅ **radio buttons**  d) tabs

**MCQ 4.** A dialogue diagram differs from a DFD because it shows:
a) data stores  b) ✅ **the user's movement between displays**  c) processes  d) entities

**Discussion prompt:** *Which guideline did the original 'ticks forgotten after payment' design break?*

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** Unit 6 is the blueprint the developers in Unit 7 build from. The same SIS feature — exam-form submission — now has its tables, rules, screen and journey designed, which is exactly what your lab report's design chapter must show. Use the capstone as its template: for each key feature of your chosen organisation, show the relations, one integrity rule, the form layout and a dialogue diagram.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. Dialogue = sequence of displays; check it against consistency, feedback, closure, error handling, reversal, control.
2. Dialogue diagram: box per display — top ref number, middle name, bottom reachable displays; lines show flow.
3. GUI: right control for each input, consistent windows, disabled actions until valid, status feedback.

**Next unit (Unit 7 — Implementation & Maintenance):** coding, testing, installation, documentation, training and support.

---
---

# 📄 UNIT 6 — CHEAT SHEET
*One-page revision reference — what to read the night before the exam.*

| Topic | The compressed essentials |
|---|---|
| **Database design & relations (S28)** | Conceptual (E-R) → logical (normalized relations, DBMS-independent) → physical (types, indexes, files). VG logical steps: normalize each view → merge → translate E-R → reconcile. Relation: atomic cells, unique rows, PK; FK links. Anomalies: insertion, deletion, update. Good PK: unique, non-null, stable, short (surrogate). |
| **Normalization (S29)** | FD A → B (business rule). 1NF: atomic, no repeating groups. 2NF: no partial dependency (part of composite key → non-key). 3NF: no transitive dependency (non-key → non-key). 'The key, the whole key, nothing but the key.' Drop calculated fields. |
| **E-R → relations (S30)** | Entity → relation; composite → parts; multivalued → new relation (owner key + value); weak → owner key + partial key. 1:N → FK on N-side; 1:1 → FK on optional side (UNIQUE); M:N → associative relation; unary → self-FK or 2-FK table; ternary → 3-FK table; subtype key = supertype key. |
| **Merging & physical (S31)** | Merge same-key relations; fix synonyms (2 names, 1 thing), homonyms (1 name, 2 things), new transitive deps, subtypes. Types: DECIMAL money, DATE dates, CHAR codes. Integrity: default, mask, range, null, referential. Files: sequential / indexed / hashed. Index PK, FK, search columns. Denormalize rarely. RAID ≠ backup. |
| **Forms & reports (S32–S33)** | Form = data in; report = data out. Reports: scheduled, key-indicator, exception, drill-down, ad hoc. Process: who/what/when/where/how → prototype → assess; spec = narrative + sample design + usability results. Guidelines: meaningful title & info, balanced layout, easy navigation; highlight sparingly; colour never alone; numbers right-aligned; table = exact, bar = compare, line = trend. Usability: speed, accuracy, consistency, ease; measured. |
| **Interfaces & dialogues (S34–S35)** | Methods: command, menu, form, object, natural language. Devices: keyboard, mouse, touch, pen, voice — blocking, fatigue, scaling, accuracy. Layout: header, sequence/time, instructions, body, totals, authorisation. Validation: class, combination, expected, missing, picture, range, reasonableness, check digit, size, values. Dialogue guidelines; dialogue diagram box = ref · name · destinations. GUI controls: radio = one, check = many, drop-down = fixed list. |

### The final SIS schema — one page

**📊 Depth table — Final Model College SIS schema (12 relations, 3NF)**

| Relation | Primary key | Foreign keys |
|---|---|---|
| PROGRAMME(programme_code, name, years, coordinator_id) | programme_code | coordinator_id → TEACHER (NULL, UNIQUE) |
| TEACHER(teacher_id, name, department) | teacher_id | — |
| STUDENT(student_id, name, dob, phone, address, programme_code) | student_id | programme_code → PROGRAMME |
| GUARDIAN(guardian_id, name, phone, relation, student_id) | guardian_id | student_id → STUDENT |
| COURSE(course_code, title, credit, semester, +2 FKs) | course_code | programme_code → PROGRAMME, teacher_id → TEACHER |
| PREREQUISITE(course_code, prereq_code, min_grade) | course_code + prereq_code | both → COURSE |
| ENROLMENT(student_id, course_code, year, semester) | student_id + course_code + year | → STUDENT, → COURSE |
| EXAM_TYPE(exam_type, name, weight) | exam_type | — |
| MARKS(student_id, course_code, exam_type, marks) | all three ids | → STUDENT, COURSE, EXAM_TYPE |
| FEE_INVOICE(invoice_no, student_id, semester, amount, due_date) | invoice_no | student_id → STUDENT |
| PAYMENT(payment_id, invoice_no, amount, method, paid_on) | payment_id | invoice_no → FEE_INVOICE |
| EXAM_FORM(form_id, student_id, semester, status) | form_id | student_id → STUDENT |

*ℹ️ This is the schema every later unit builds on: Unit 7 creates these tables in MySQL, and Unit 8 maps the same entities to classes. Check each FK in the right column against the PK of the table it names.*

---

# 📖 UNIT 6 — GLOSSARY
*Key terms — quick reference.*

| Term | Definition |
|---|---|
| **Logical database design** | DBMS-independent normalized relations with keys. |
| **Physical database design** | Types, indexes, files & backup for a specific DBMS. |
| **Relation** | Named table with atomic cells and unique rows. |
| **Primary key** | Unique, non-null identifier of a row. |
| **Foreign key** | Attribute referencing a primary key elsewhere. |
| **Well-structured relation** | Minimal redundancy; no anomalies on insert, update, delete. |
| **Anomaly** | Insertion, deletion or update error caused by redundancy. |
| **Surrogate key** | System-generated key with no business meaning. |
| **Functional dependency** | A → B: each A value determines one B value. |
| **1NF** | Atomic values; no repeating groups; a key. |
| **2NF** | 1NF + no partial dependency. |
| **3NF** | 2NF + no transitive dependency. |
| **Partial dependency** | Non-key attribute depends on part of a composite key. |
| **Transitive dependency** | Non-key attribute depends on another non-key attribute. |
| **Associative relation** | Relation that resolves an M:N (or ternary) relationship. |
| **Weak entity** | Entity identified only together with its owner's key. |
| **View integration** | Merging normalized user views into one schema. |
| **Synonym / homonym** | Two names one meaning / one name two meanings. |
| **Referential integrity** | Every FK value matches an existing PK. |
| **Denormalization** | Deliberately adding redundancy for speed. |
| **Indexed / hashed file** | Rows found via a sorted index / via a hash formula. |
| **Form / report** | Document for entering data / for reading data. |
| **Exception report** | Shows only items outside normal limits. |
| **Design specification** | Narrative overview + sample design + usability results. |
| **Usability** | Speed, accuracy, consistency and ease of use, measured. |
| **Interaction method** | Command, menu, form, object-based, natural language. |
| **Validation test** | Check on input: range, picture, combination, reasonableness… |
| **Dialogue** | Sequence of displays and user actions. |
| **Dialogue diagram** | Boxes (ref · name · destinations) showing display flow. |
| **GUI control** | Text box, radio button, check box, drop-down, button, tab. |

---

# 📋 UNIT 6 — END-OF-UNIT QUIZ
*Use as a 15–20 min in-class quiz or a take-home review. Answer key at the end.*
*(Note: no IT 242 past paper was available — these are built from the syllabus and Valacich & George.)*

### Section A — Multiple Choice (1 mark each)
1. Choosing data types and indexes for the SIS belongs to:
   a) conceptual design  b) logical design  c) physical design  d) requirements analysis
2. Deleting Bikash's only invoice also erases the fact that the BBS programme exists. This is:
   a) an insertion anomaly  b) a deletion anomaly  c) an update anomaly  d) a referential-integrity violation
3. A non-key attribute that depends on only part of a composite primary key is a:
   a) partial dependency (removed by 2NF)  b) transitive dependency (removed by 3NF)  c) repeating group (removed by 1NF)  d) full functional dependency
4. In STUDENT(student_id, programme_code, programme_name), programme_code → programme_name is a:
   a) partial dependency  b) repeating group  c) candidate key  d) transitive dependency (removed by 3NF)
5. An M:N relationship between STUDENT and COURSE is implemented as:
   a) course_code as an FK in STUDENT  b) an associative relation holding both keys  c) student_id as an FK in COURSE  d) a multivalued column in STUDENT
6. MARKS relates STUDENT, COURSE and EXAM_TYPE in one fact. This is a:
   a) unary relationship  b) 1:1 relationship  c) ternary relationship with a three-part key  d) supertype/subtype hierarchy
7. roll_no in the Admission view and student_id in the Accounts view name the same attribute. They are:
   a) synonyms  b) homonyms  c) derived attributes  d) subtypes
8. The best data type for an NPR payment amount is:
   a) FLOAT  b) VARCHAR(20)  c) INT  d) DECIMAL(10,2)
9. A list of only the students whose dues are above zero before the exam-form deadline is:
   a) a scheduled report  b) an ad hoc report  c) an exception report  d) a drill-down report
10. To show how monthly fee collection changed across the year, the best display is a:
   a) pie chart  b) line chart  c) table of exact figures  d) exception report
11. 'Ref no. is required when the method is eSewa or Khalti' is the validation test called:
   a) combinations  b) range  c) size  d) picture / template
12. The bottom section of a dialogue-diagram box holds:
   a) the display's name  b) its unique reference number  c) the data stored by the display  d) the displays that can be reached from it

### Section B — Short answer (2 marks each)
13. Distinguish logical and physical database design.
14. Define a well-structured relation and the three anomalies.
15. State 1NF, 2NF and 3NF.
16. Distinguish forms and reports; list five report types.
17. List four general formatting guidelines.
18. Name five interaction methods.

### Section C — Applied (3 marks each)
19. Normalize a hostel mess bill (student, room, month, items with qty and rate) to 3NF, showing the FDs at each step.
20. Transform an E-R diagram with an M:N with attributes, a 1:1, a unary M:N and a multivalued attribute into relations with PKs and FKs.
21. Draw a dialogue diagram for a student viewing and downloading her marksheet, including a 'results withheld for dues' branch.

### Section D — Discussion (open-ended)
22. 'Normalization slows the system, so denormalize everything.' Argue for and against using the SIS result-day example.

---

### ✅ Answer Key (Section A)
1-c · 2-b · 3-a · 4-d · 5-b · 6-c · 7-a · 8-d · 9-c · 10-b · 11-a · 12-d

> **Sections B–D: grade on key terms.** **Q13** — logical: DBMS-independent, normalized relations with primary and
> foreign keys (normalize views, merge, translate E-R, reconcile); physical: specific DBMS — data types, integrity
> controls, file organisation, indexes, RAID, backup. **Q14** — minimal redundancy, insert/update/delete without
> errors (one relation = one topic) + insertion, deletion and update anomalies, each with an example. **Q15** — 1NF: a
> key, atomic values, no repeating groups; 2NF: 1NF + no partial dependency on part of a composite key; 3NF: 2NF + no
> transitive dependency between non-key attributes ("the key, the whole key, nothing but the key"). **Q16** — form =
> data in, editable, usually one record; report = data out, read-only, often many records; scheduled, key-indicator,
> exception, drill-down, ad hoc. **Q17** — meaningful titles, meaningful information, balanced layout, easy
> navigation. **Q18** — command language, menu, form, object-based, natural language. **Q19** — a model answer:
> MESS_BILL(**bill_no**, student_id, student_name, room_no, month, {item_code, item_name, qty, rate}) → 1NF key
> bill_no + item_code (drop line and bill totals) → FDs bill_no → student_id, month; student_id → student_name,
> room_no; item_code → item_name, rate; (bill_no, item_code) → qty → 2NF: BILL(**bill_no**, student_id, student_name,
> room_no, month), ITEM(**item_code**, item_name, rate), BILL_LINE(**bill_no**, **item_code**, qty) → 3NF:
> BILL(**bill_no**, student_id → STUDENT, month), STUDENT(**student_id**, student_name, room_no), with ITEM and
> BILL_LINE unchanged; credit a student who notes that a rate that changes over time must be copied into BILL_LINE.
> **Q20** — marks for applying each rule: M:N with attributes → associative relation holding both keys + attributes;
> 1:1 → FK on the optional side, UNIQUE; unary M:N → relation with two FKs to the same table; multivalued → new
> relation (owner key + value). **Q21** — displays such as 0 Login · 1 Menu · 2 Results (semester picker) · 3 Results
> withheld — dues notice · 4 Pay fees · 5 Marksheet view · 6 Download PDF, with each box's three sections, the dues
> branch at 2 (dues > 0 → 3 → 4 → back to 2) and closure at 6. **Q22** — reward a balanced argument: normalization
> protects correctness (no anomalies; rename once); selective denormalization (RESULT_SUMMARY for result day,
> refreshed after re-totaling) buys speed where reads dominate; "denormalize everything" brings back the S28
> anomalies.

---

## ✅ Unit 6 complete (full lecturer-ready depth)
The deck is built: **IT242_Unit6.pptx** — self-contained and PDF-safe, carrying all **44 §7A depth tables** (the running-case table, comparison, concrete-example, scaffolding and decision-aid tables, and the final-schema table) across 8 sessions and 32 concepts, **8 solved problems** (marksheet → 3NF, fee receipt → 3NF, SIS E-R → relations, merging the Admission and Accounts views, physical specs for STUDENT and PAYMENT, the fee-form redesign, the exam-form dialogue diagram, and the unit capstone) and **25 diagrams**. This Markdown source carries those same tables inline, in deck order, and describes every diagram in words. Regenerate with `/usr/bin/python3 build_unit6_pptx.py` → `IT242_Unit6.pptx` (imports `deckkit.py`); diagrams via `/usr/bin/python3 build_unit6_images.py`. Built to **COURSE_MATERIAL_STANDARD.md**. **Next: Unit 7 — Implementation & Maintenance.**
