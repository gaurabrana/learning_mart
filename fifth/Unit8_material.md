# IT 242 — Unit 8: Object-Oriented Development
### Full Lecturer-Ready Session Material (S41–S48) · the final unit of the course

**Program:** BIM, 5th Semester · **Course:** IT 242 Software Design and Development · **Unit weight:** 8 lecture hours
**Sessions:** S41–S48 (50 min each, one session per lecture hour) · **Local context:** Nepal / South Asia
**Format:** Markdown — source of truth; the built deck is `IT242_Unit8.pptx`. Diagrams: `/usr/bin/python3
build_unit8_images.py` → `images/s41_*.png … s48_*.png`. Deck: `/usr/bin/python3 build_unit8_pptx.py` →
`IT242_Unit8.pptx` (imports `deckkit.py`). Built to **COURSE_MATERIAL_STANDARD.md** — self-contained, PDF-safe, and
carrying the **§7A depth tables** (every confusable set → a comparison table; every "X vs not-X" idea → a
concrete-example table; every claim → a scaffolding table). Every UML diagram is drawn in correct UML 2.x notation and
is also **described fully in words below**, so this file can be taught without the PNGs.
**Sources:** **Dennis, Wixom & Tegarden (DWT)**, *Systems Analysis & Design: An Object-Oriented Approach with UML* 5e
(lead text for this unit — OO characteristics, OOSAD, the Unified Process, functional / structural / behavioral
models, CRC cards, CRUDE analysis) · **Valacich & George**, *Modern Systems Analysis and Design* 9e (OO appendix —
objects, classes, UML history, use cases, class/sequence/state diagrams) · **Sommerville**, *Software Engineering* 10e
(RUP, UML in practice). Topic-by-topic mapping is in `Unit8_content_outline.md` §0.

> **How to read this file.** This is written to **carry a full 50 minutes on its own.** Each session has **minute
> markers** `[~X min]`, the actual **explanation to deliver** (prose, not just bullets), a **worked Nepal example**, a
> **common misconception + correction**, a **🎯 exam-ready answer**, the embedded **§7A depth tables**, a **timed
> in-class activity**, and lecturer cue cards in `> 🎙️` blocks. `[SLIDE]` marks slide-ready blocks; `🖼️` marks diagram
> cues (the PNG name in `images/`, followed by a word-for-word description of what the diagram shows). Pace tags:
> `[THEORY] [EXAMPLE] [ACTIVITY] [QUIZ]`. Total per session: **5 + 35 + 5 + 3 + 2 = 50 min.** The **47 depth tables**
> below
> (including the running-case table) are the SAME ones generated in `build_unit8_pptx.py`, in the same order and with
> identical headers and rows, so this source and the deck stay in sync.

> ⚠️ **Exam-alignment note.** **No IT 242 past paper was available.** Every **🎯 exam-ready answer** and the
> end-of-unit quiz are derived from the **syllabus wording** ("Introduction to Object-Oriented Development; Unified
> Modeling Language; Functional, Structural and Behavioral Models") **+ the prescribed textbooks** (Dennis, Wixom &
> Tegarden as the lead text for this unit), not from a real past paper. Treat the framings as strong model answers,
> and replace them with real-paper phrasing if a TU/BIM IT 242 paper surfaces.

> 📌 **Numbering note.** The official IT 242 syllabus has **no Unit 3** — the units run 1, 2, 4, 5, 6, 7, 8 and total
> **48 lecture hours.** Unit 8 is the **last unit** of the course, so S48 closes with a whole-course recap instead of
> a "next unit".

> 🏫 **Running case — FICTIONAL.** *Model College* (Lakeside Road, Pokhara), its *Student Information System (SIS)*,
> and the software firm *Fewa Tech* that builds it are invented for teaching. The college, its people, its numbers,
> and its project are fictional; real Nepali services named alongside it
> (eSewa, Khalti, IMEPay, Daraz, Pathao, NEA, Nagarik App, etc.) are used only as familiar context.

---

## Unit 8 — Learning Outcomes
By the end of this unit, students will be able to:
1. **Explain** classes & objects, attributes, methods & messages, encapsulation & information hiding (S41).
2. **Explain** inheritance, polymorphism & dynamic binding; **describe** OOSAD and the Unified Process (S42).
3. **Describe** UML 2.x, its diagram families, and the functional / structural / behavioral views (S43).
4. **Draw** an activity diagram with swimlanes, decisions and fork/join (S44).
5. **Write** a use-case description and **draw** a use-case diagram with «include», «extend», generalization (S45).
6. **Build** CRC cards, a class diagram with multiplicities, and an object diagram (S46).
7. **Draw** sequence & communication diagrams and **build** a CRUDE matrix (S47).
8. **Draw** a behavioral state machine and **connect** every model into one specification (S48).

> Units 5–6 modelled the SIS the **STRUCTURED** way (DFDs for processes, E-R for data). Unit 8 models the **SAME**
> system the **OBJECT-ORIENTED** way with UML — and S48 shows exactly how the two map onto each other.

### Unit 8 — Roadmap
| This unit · S41–S48 (final) | Earlier units you build on here |
|---|---|
| S41 OO development: classes, objects, messages, encapsulation | None to come — Unit 8 is the LAST unit of IT 242 |
| S42 Inheritance, polymorphism, OOSAD & the Unified Process | Unit 1 — SDLC & iterative models (UP is iterative) |
| S43 UML overview: diagram families & the three model views | Unit 5 — Requirements, DFDs, E-R model |
| S44 Functional models I — activity diagrams | Unit 6 — Relations, forms & interfaces |
| S45 Functional models II — use-case descriptions & diagrams | Lab — the analysis + design report: add UML models to it |
| S46 Structural models — CRC cards, class & object diagrams | |
| S47 Behavioral models I — sequence, communication, CRUDE | |
| S48 Behavioral state machines + course finale | |

### The running case used in every session

[SLIDE] **Our running case — Model College SIS (fictional), seen through OO eyes**

> **Deliver (≈2 min, at the start of S41 or as pre-reading):** "You already know this system. In Unit 5 you drew its
> DFDs and its E-R model; in Unit 6 you normalised its relations and designed its forms. In this unit we look at
> exactly the same college through **object-oriented eyes.**" Walk the table row by row and translate each row into
> the OO vocabulary students are about to learn: the **people** become **actors** in use-case diagrams; the **data**
> becomes **classes** in a class diagram; the **rules** become **constraints, guards and methods** that live inside
> those classes. Stress the last row: because every UML diagram in this unit models THIS one system, students can see
> how the diagrams fit together — and at the end (S48) we will trace one rule through all of them.

**📊 Depth table — Our running case — Model College SIS (fictional), seen through OO eyes**

| Item | Detail |
|---|---|
| Organisation | Model College, Lakeside Road, Pokhara — ~1,800 BIM/BBA/BBS students (fictional) |
| System | Student Information System: admission, fees (cash + eSewa/Khalti), exam forms, marks & results, notices, parent portal |
| People (→ actors) | Students, parents, admission clerk, accountant, exam section, teachers; eSewa/Khalti as external systems |
| Data (→ classes) | Student, Programme, Course, Enrolment, Guardian, Teacher, FeeInvoice, Payment, ExamForm, Marks, ExamType |
| Rules (→ constraints) | Dues must be 0 before an exam form is accepted; late fee NPR 50/day, max NPR 1,000; BS dates on receipts |
| Why one case | Every UML diagram in this unit models THIS system, so you can see how all the models fit together |

*ℹ️ The class diagram in S46 uses exactly the entities of the Unit 5 E-R model and the Unit 6 relations. Read the right-hand column as a preview: actors (S45), classes (S46), and constraints that show up again as guards in activity diagrams (S44) and state machines (S48).*

> 🎙️ Speaker note: Remind students that the S46 class diagram is deliberately built from the **same eleven entities**
> as the Unit 5 E-R model, so nothing about the data changes — only the way we model it. That makes the S48 comparison
> (E-R ↔ class diagram) concrete rather than abstract.

---
---

# S41 — Introduction to Object-Oriented Development
**Lecture hour 1 of 8 (Unit 8) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"A row in a table — or an object that knows things and does things?"**

> **Deliver (≈2 min):** "In Unit 6, a Model College student was a **ROW** in the STUDENT table, and separate programs
> did things **TO** that row — one program calculated her dues, another printed her admit card, another sent her an
> SMS. In object-oriented development, the student becomes an **OBJECT** that holds her own data **AND** knows how to
> enrol, report her dues and submit an exam form."
>
> **Run a quick reaction (≈3 min):** Ask the class: **"What changes when data and behaviour live together?"** Take two
> or three answers. Typical guesses: "the code is shorter", "it is more like real life", "it is easier to change".
> Accept them all, then push on the last one: if the late-fee rule changes, where do you go to change it? In a
> structured design you hunt through the processes; in an OO design you go to the one class that owns the fee. Land
> the agenda: **OO vs structured → classes & objects → attributes, methods, messages → encapsulation.**

> 🎙️ Speaker note: Keep the phrase "a row vs an object" on the board. Every concept in this session is a step from the
> first picture to the second.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — What Is Object-Oriented Development? `[THEORY]` `[~8 min]`

[SLIDE] **Structured = data and processes apart. OO = data + behaviour packed into objects.**

> **Deliver:** Give the definition and write it on the board. **Object-oriented (OO) development builds a system as a
> set of interacting OBJECTS. Each object bundles data (what it knows) with behaviour
> (what it can do), and objects cooperate by sending each other messages. Analysis, design and code all use the same
> objects, so models flow straight into programs.** Then make four moves:
> - **Structured approach (Units 5–6):** processes (DFDs) and data (E-R) are modelled **SEPARATELY.** The DFD says
>   what happens; the E-R diagram says what is stored; nothing says which data belongs to which behaviour.
> - **OO approach:** one model of objects that hold their own data **AND** their own operations.
> - **One class, all the way through:** the same Student class appears in analysis (UML), in design, and in code (a
>   PHP or Java class). No translation step from "DFD language" to "code language".
> - **Change is local:** alter how a FeeInvoice computes late fees, and only that class changes.
>
> Ask the question from the slide: **"Where does the late-fee rule live in a DFD model? In an OO model?"** In the DFD
> it is buried inside a process bubble; in the OO model it is a method of the FeeInvoice class.

- 🇳🇵 **Local example (walk through it):** In Unit 5 the late-fee rule sat inside DFD process **'3.2 Compute dues'**,
  while the invoice data sat in data store **D3**. In the OO model of the Model College SIS, a **FeeInvoice** object
  holds **amount** and **dueDate** AND owns **applyLateFee()**. When the college changes the cap from NPR 1,000 to NPR
  1,500, **only the FeeInvoice class changes** — no other screen, report or process has to be touched.

> ❌ **Common misconception:** *"OO is just a programming style — analysts don't need it."*
> ✅ **Correction — say it out loud:** "OO is a way of **ANALYSING and DESIGNING** too: the classes found in analysis
> (UML) become the classes in code. Skipping OO modelling means programmers invent the objects themselves,
> inconsistently."

> 🎯 **Exam-ready answer:** "Object-oriented development builds a system as a collection of interacting objects, each
> combining data (attributes) and behaviour (methods). Unlike the structured approach, which models processes (DFDs)
> and data (E-R) separately, OO uses one set of classes from analysis through design to code, so changes stay local
> and models map directly to programs."

> 🎙️ Speaker note: ~8 min. Ask: where does the late-fee rule live in a DFD model? In an OO model? Key terms: object ·
> object-oriented development · structured approach · data + behaviour · UML.

**📊 Depth table — Structured vs object-oriented development**

| Dimension | Structured (Units 5–6) | Object-oriented (Unit 8) |
|---|---|---|
| Basic building block | Process (function) + separate data store | Object = data + behaviour together |
| Main models | DFD, E-R diagram, decision tables | UML: use case, activity, class, sequence, state |
| How the system is split | Top-down into processes | Into collaborating classes of objects |
| Where a rule lives | Inside a process box ('3.2 Compute fee') | Inside the class it belongs to (FeeInvoice) |
| Analysis → design → code | Different notations at each step | Same classes all the way through |
| Effect of a change | May touch many processes | Usually local to one class |
| Typical languages | C, COBOL, plain SQL scripts | Java, C#, Python, PHP (Laravel), Kotlin |

*ℹ️ Read the "Where a rule lives" and "Effect of a change" rows together — they are the practical reason organisations moved to OO. The language row shows that almost every framework a Nepali software house uses today (Laravel, Django, Spring, Android) is object-oriented.*

**📊 Depth table — Objects are everywhere in systems you already use**

| System | Example objects | What one object knows | What it can do |
|---|---|---|---|
| Model College SIS | Student, FeeInvoice, ExamForm | Ram's id, dob, phone | enrol(), getDues() |
| eSewa | Wallet, Transaction, Merchant | Balance NPR 2,350 | pay(), topUp() |
| Daraz | Cart, Product, Order | 3 items, total NPR 4,200 | addItem(), checkout() |
| NEA bill payment | Customer, Meter, Bill | Units used: 142 | calculateBill() |
| Nagarik App | Citizen, Document, Service | Citizenship no., PAN | showDocument() |
| Pathao | Rider, Trip, Fare | Pickup Lakeside, drop Prithvi Chowk | estimateFare(), start() |
| Hospital system | Patient, Appointment, Bill | OPD ticket no., doctor | book(), cancel() |

*ℹ️ Each row: the object holds its own data (column 3) AND the operations on that data (column 4).*

#### Concept 2 — Classes and Objects `[THEORY]` `[~8 min]`

[SLIDE] **Class = cookie cutter. Object = each cookie.**

> **Deliver:** Define both, side by side. **A CLASS is a template that defines the attributes and methods shared by a
> set of similar things (e.g. Student). An OBJECT (instance) is one specific thing created from that class, with its
> own values (e.g. Ram Gurung, MC1142). One class → many objects.** Then:
> - **The class is written once; objects are created at run time** — one per real student.
> - **Every object of a class has the SAME attributes but its OWN values.** Ram and Sita both have a phone number; the
>   numbers differ.
> - **Every object has an identity.** Two students both called "Sita Thapa" are still two objects — identity does not
>   depend on the values.
> - **UML notation:** a class name is written in **bold**; an object is written **'name : Class'** and **underlined**
>   (for example, ram : Student, drawn with a line under it).
>
> Use the analogy from the slide: the cookie cutter is designed once; each cookie is a separate thing that can be
> eaten, broken, or decorated on its own.

> 🖼️ Visual: `s41_class_object.png` — **One CLASS (template) → many OBJECTS (instances).** On the left, one
> three-compartment class box **Student** with attributes `- studentId : String`, `- name : String`, `- dob : Date`,
> `- phone : String` and operations `+ enrol(c : Course)`, `+ getDues() : Money`, `+ submitExamForm()`; under it the
> label "CLASS = blueprint (written once, in code)". On the right, three underlined object boxes: **ram : Student**
> (studentId = "MC1142", name = "Ram Gurung", phone = "9846…"), **sita : Student** ("MC1143", "Sita Thapa", "9856…")
> and **bikash : Student**
> ("MC1201", "Bikash KC", "9806…"). Each object has a dashed «instanceOf» arrow pointing to the class. Caption:
> "OBJECTS = real students at run time (same structure, own values)."

- 🇳🇵 **Local example (walk through it):** The Model College SIS has **ONE Student class.** On admission day the
  admission clerk registers **450 new students** — the system creates **450 Student objects**, each with its own
  studentId, name and phone. The rule **'phone must be 10 digits'** is written **once** in the class and applies to
  all 450 objects.

> ❌ **Common misconception:** *"Class and object mean the same thing."*
> ✅ **Correction:** "A class is the **definition** (like a blank admission form design); an object is **one filled-in
> instance** (Ram's form). Exam answers that use the words interchangeably lose marks."

> 🎯 **Exam-ready answer:** "A class is a template that defines the common attributes and methods of a group of similar
> things, e.g. Student. An object is a single instance of a class with its own attribute values and identity, e.g. Ram
> Gurung with id MC1142. A class is defined once; many objects are created from it at run time."

> 🎙️ Speaker note: ~8 min. Point at the picture: one Student class, three student objects. Key terms: class · object ·
> instance · instantiation · identity · template.

**📊 Depth table — Class vs object**

| Dimension | Class | Object (instance) |
|---|---|---|
| What it is | Template / blueprint | One concrete thing made from the template |
| How many | One per kind of thing | Many — one per real-world thing |
| Attribute values | Declares names & types only | Holds actual values |
| When it exists | Written at design / coding time | Created & destroyed at run time |
| UML notation | Student (bold, 3 compartments) | ram : Student (underlined) |
| SIS example | Student | Ram Gurung, MC1142, BIM 5th sem |
| Database analogy | Table definition (CREATE TABLE) | One row in the table |

*ℹ️ The "Database analogy" row connects to Unit 6: a class is like a CREATE TABLE definition, an object like one row — but unlike a row, an object also carries behaviour.*

**📊 Depth table — One class → many objects (Model College + Nepal)**

| Class | Example objects | Shared attributes | Why model it as a class |
|---|---|---|---|
| Student | Ram (MC1142), Sita (MC1143) | id, name, dob, phone | 1,800 students, one structure |
| Course | IT242, IT220, MGT201 | code, title, credit | Same rules for every course |
| FeeInvoice | INV-5521, INV-5522 | invoiceNo, amount, dueDate | Late-fee rule written once |
| ExamForm | Ram's 5th-sem form, Sita's form | formId, semester, status | Same approval steps |
| Programme | BIM, BBA, BBS | code, name, years | Programme rules shared |
| eSewa Transaction | Ref 0X7HQ2, 0X7HQ3 | refId, amount, time | Every payment verified the same way |
| NEA Bill | Bill for meter 012-345 | units, amount, month | Tariff applied identically |

*ℹ️ Every row follows the same pattern: many real things, one shared structure, one place to write the rule. That "write the rule once" column is the payoff of thinking in classes.*

#### Concept 3 — Attributes, Methods and Messages `[THEORY]` `[~8 min]`

[SLIDE] **Attributes = what I know. Methods = what I do. Messages = how others ask me.**

> **Deliver:** Define the three words that make objects work. **ATTRIBUTES are the data an object holds
> (studentId, phone). METHODS (operations) are what an object can do (getDues()). A MESSAGE is a request from one
> object to another to run one of its methods — objects never reach into each other; they ask.** Then:
> - **Attribute = noun-like property;** the current values of all its attributes form the object's **STATE.** An
>   invoice with balance 0 is in a different state from one with balance 45,000.
> - **Method = verb-like behaviour;** it may read or change the object's attributes.
> - **Message = 'receiver.method(arguments)',** e.g. `inv5521.markPaid(45000)` — the receiver is the invoice INV-5521,
>   the method is markPaid, the argument is the amount.
> - **A whole use case is a chain of messages** between objects — we will draw such chains as sequence diagrams in S47.
>
> **Act it out (≈2 min):** one student plays **FeeController**, another plays **FeeInvoice.** The controller passes a
> "message card" reading `markPaid(45000)`. The invoice student — and only that student — updates the balance written
> on her own sheet. Nobody else may write on it.

- 🇳🇵 **Local example (walk through it):** Sita opens **'My Dues'** in the parent portal. The **FeePage** object sends
  the message `sita.getDues()` to her **Student** object; Student sends `getAmountDue()` to each of her **FeeInvoice**
  objects and adds the answers: **NPR 45,000 + NPR 450 late fee = NPR 45,450.** No object read another's data directly
  — every number arrived as the answer to a message.

> ❌ **Common misconception:** *"A method is just a function anywhere in the program."*
> ✅ **Correction:** "A method **belongs to a class** and works on **THAT object's data;** it is triggered by a message
> to a specific object. `getDues()` on Sita's object returns Sita's dues, not Ram's."

> 🎯 **Exam-ready answer:** "Attributes are the data values an object holds, which together form its state (e.g. a
> FeeInvoice's amount and due date). Methods are the operations an object can perform on its data (e.g.
> applyLateFee()). Objects interact by sending messages — requests to a specific receiver object to execute one of its
> methods, e.g. inv5521.markPaid(45000)."

> 🎙️ Speaker note: ~8 min. Act it out: one student is FeeController, another is FeeInvoice; pass a 'message' card. Key
> terms: attribute · state · method / operation · message · receiver · argument.

**📊 Depth table — SIS classes — attributes, methods and a typical message**

| Class | Attributes (knows) | Methods (does) | Example message |
|---|---|---|---|
| Student | studentId, name, dob, phone | enrol(), getDues() | ram.getDues() |
| FeeInvoice | invoiceNo, amount, dueDate | applyLateFee(), markPaid() | inv5521.markPaid(45000) |
| Payment | paymentId, amount, method, paidOn | process() | p901.process() |
| ExamForm | formId, semester, status | submit(), accept(), reject() | form77.accept() |
| Enrolment | semester, year | getGrade() | e1.getGrade() |
| Course | courseCode, title, credit | getCredit() | it242.getCredit() |

*ℹ️ Attributes are named with nouns, methods with verbs. Messages always name a receiver object. These six classes return in S46's class diagram; the methods column becomes the operations compartment, and the message column previews the arrows of S47's sequence diagram.*

#### Concept 4 — Encapsulation and Information Hiding `[THEORY]` `[~8 min]`

[SLIDE] **Ask the object; never reach inside it.**

> **Deliver:** Define the pair carefully — they are related but not identical. **ENCAPSULATION packages an object's
> data and the methods that use it into one unit. INFORMATION HIDING makes the data private, so other objects can
> reach it only through public methods. Together they protect an object's rules from being bypassed.** Then:
> - **Private attributes (–) are invisible outside the class; public methods (+) form its interface.**
> - **The invoice itself enforces 'late fee ≤ NPR 1,000'** — nobody can set lateFee = 5,000 directly, because nobody
>   outside the invoice can touch lateFee at all.
> - **Internals can change without breaking callers,** as long as the interface stays the same. If the college changes
>   the late-fee formula, screens that call applyLateFee() do not notice.
> - **Callers know WHAT a method does, not HOW** — the "black box" idea. You press "withdraw" at an ATM without seeing
>   the bank's ledger code.
>
> Ask the class: **"What could go wrong if any screen could write amount directly?"** Collect answers
> (wrong invoices, fraud, inconsistent totals) and point at the examples table.

> 🖼️ Visual: `s41_encapsulation.png` — **Encapsulation: data hidden inside, reached only through methods.** A large
> circle labelled **": FeeInvoice (object)"**. Its inner core (amber) is labelled **PRIVATE DATA** and lists `-
> invoiceNo`, `- amount`, `- dueDate`, `- balance`. Around the core, on the outer ring, sit four blue method badges —
> `+ getAmountDue()`, `+ applyLateFee()`, `+ markPaid(amt)`, `+ applyScholarship(pct)` — under the heading **PUBLIC
> METHODS (the interface).** Outside the circle, a **:FeeController** box sends a green arrow to a method badge,
> marked **"message ✔".** Below it, a red dashed arrow tries to go straight to the data core with the text **"amount =
> 0 (direct access NOT allowed)"** and is crossed out with a large ✖. Caption: "Other objects ask; they never reach
> in. The invoice guards its own rules (late fee max NPR 1,000)."

- 🇳🇵 **Local example (walk through it):** In the old Excel system an accountant once typed a late fee of **NPR 4,500**
  by mistake. In the SIS, FeeInvoice keeps **lateFee private.** The only way to change it is **applyLateFee()**, which
  adds **NPR 50 per day and stops at NPR 1,000.** The mistake is now **impossible**, whichever screen or clerk
  triggers it.

> ❌ **Common misconception:** *"Encapsulation means the data is encrypted or secret."*
> ✅ **Correction:** "It is **not security encryption.** It means other objects must go through the object's methods;
> the data is private to the class so its own rules are always applied."

> 🎯 **Exam-ready answer:** "Encapsulation combines an object's data and the methods that operate on it into a single
> unit. Information hiding keeps that data private so other objects can access it only through the object's public
> interface (methods). This protects business rules — e.g. a FeeInvoice's late fee never exceeds NPR 1,000 — and lets
> internals change without affecting other objects."

> 🎙️ Speaker note: ~8 min. Ask what could go wrong if any screen could write amount directly. Key terms: encapsulation
> · information hiding · private (–) · public (+) · interface · black box.

**📊 Depth table — Encapsulation vs information hiding vs abstraction**

| Idea | What it means | SIS example | Benefit |
|---|---|---|---|
| Encapsulation | Bundle data + methods in one unit | FeeInvoice holds amount AND applyLateFee() | Rules sit next to the data |
| Information hiding | Make the internals private; expose methods | amount is private; use getAmountDue() | No one bypasses the rules |
| Abstraction | Show only what matters for the purpose | Student shows id, name — not her hobbies | Simpler models |
| Interface | The set of public methods others may call | +getAmountDue(), +markPaid() | Callers depend on a stable contract |

*ℹ️ Encapsulation is about WHERE things live (together); information hiding is about WHO can touch them (only the class); abstraction is about WHAT is shown (only what matters). Exams often ask for the difference between the first two.*

**📊 Depth table — Without vs with encapsulation — what goes wrong**

| Situation | Without encapsulation | With encapsulation | Consequence avoided |
|---|---|---|---|
| Late fee | Any screen sets lateFee = 5000 | applyLateFee() caps at NPR 1,000 | Overcharging, complaints |
| Exam form | Clerk sets status = 'accepted' with dues | accept() checks dues = 0 first | Rule broken silently |
| eSewa payment | Code marks invoice paid before verifying | markPaid() only after verify() | Fake payments accepted |
| Phone number | Saved as '98456' by one form | setPhone() validates 10 digits | SMS reminders fail |
| Scholarship | Amount edited by hand in two places | applyScholarship(pct) one place | Inconsistent invoices |
| Bank ATM (Nepal) | Card app edits balance directly | withdraw() checks balance & limit | Overdraft fraud |
| Formula change | Every screen recalculates dues itself | Only getDues() changes | Weeks of rework |

*ℹ️ Every "without" column is a real failure mode of spreadsheets and copy-pasted code; every "with" column is one method guarding one rule. The last column is what the college saves.*

#### 🛠 ACTIVITY — "Find the objects" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Read a short scenario and pull out the classes, attributes and methods**

> **Run it:** Read aloud: *"A student logs in, views her fee invoice, pays it by Khalti, and downloads a receipt; the
> accountant sees the payment."* In pairs (3 min): list the **CLASSES** (nouns that hold data) and for each, **2
> attributes and 1 method.** Mark which nouns are **actors** (people outside) and which are **classes** (inside the
> system). Share (2 min).

> 🎙️ Speaker note: Expected answer — Classes: **Student** (id, name; getDues), **FeeInvoice** (amount, dueDate;
> markPaid), **Payment** (amount, method; process), **Receipt** (receiptNo, date; print). Actors: **student,
> accountant, Khalti** — outside the system, they USE it. If a pair lists "Accountant" as a class, ask: does the SIS
> need to remember anything about the accountant to process this scenario? (No — she is a role using the system.)

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** 'ram : Student' (underlined) in UML is:
a) a class  b) ✅ **an object**  c) an attribute  d) a message
*(Why: an underlined 'name : Class' is an instance (object) of the class Student.)*

**MCQ 2.** inv5521.markPaid(45000) is an example of:
a) an attribute  b) a class  c) ✅ **a message**  d) inheritance
*(Why: it names a receiver object (inv5521) and asks it to run one of its methods with an argument.)*

**MCQ 3.** Making amount private and exposing getAmountDue() is:
a) polymorphism  b) ✅ **information hiding**  c) generalization  d) instantiation
*(Why: internals are hidden; others reach them only through public methods.)*

**Discussion prompt:** *Where does the late-fee rule live in Unit 5's DFD model, and where in the OO model?*

> 🎙️ Speaker note: Target answer — DFD: inside process 3.2 'Compute dues', separate from data store D3; OO: inside
> FeeInvoice.applyLateFee(), next to the data it uses.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** Laravel, Django, Android, Spring — every framework Nepali software houses use
is object-oriented. The SIS developers at Fewa Tech will literally write a `Student` class. An analyst
who already thinks in classes, attributes and methods hands developers a model they can turn into code
almost line for line; an analyst who does not leaves them to invent the objects themselves.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **OO development builds a system from objects that bundle data and behaviour;** structured keeps them apart.
2. **Class = template; object = instance with its own values;** attributes, methods and messages make them work.
3. **Encapsulation + information hiding:** data private, methods public — rules can't be bypassed.

**Next session (S42):** inheritance, polymorphism, and how an OO project is run: OOSAD and the Unified Process.

---
---

# S42 — Inheritance, Polymorphism, OOSAD & the Unified Process
**Lecture hour 2 of 8 (Unit 8) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Why write the same thing twice — and how does one command handle many kinds?"**

> **Deliver (≈2 min):** "Students and teachers at Model College both have a **name, a phone number, an address and a
> login.** Fees can be paid by **cash, eSewa, Khalti or bank deposit** — but the accountant just wants to say
> **'process the payment'.**"
>
> **Run a quick reaction (≈3 min):** Ask two questions and write both on the board: **"How does OO avoid writing the
> same thing twice?"** and **"How does it handle many kinds with one command?"** Take guesses. Someone will say
> "copy-paste the login code" — ask what happens when the college adds OTP login and the copy in Teacher is forgotten.
> Someone will say "use if-else for each payment type" — ask what happens when IMEPay is added next year. Land the
> agenda: **inheritance → polymorphism & dynamic binding → OOSAD → Unified Process.**

> 🎙️ Speaker note: The first question is answered by inheritance (Concept 1), the second by polymorphism (Concept 2).
> Tick each one off on the board when you reach it.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Inheritance `[THEORY]` `[~8 min]`

[SLIDE] **Write it once in the parent; every child gets it.**

> **Deliver:** Define it. **INHERITANCE lets a SUBCLASS reuse the attributes and methods of a more general SUPERCLASS
> and add its own. It models an 'is-a' relationship: a Student IS A Person. A superclass that never has objects of its
> own is ABSTRACT.** Then walk the hierarchy:
> - **The superclass (general) holds what all share:** Person → name, phone, address, login().
> - **Subclasses (specialised) add their own:** Student → studentId, enrol(); Teacher → enterMarks().
> - **UML notation:** a line with a **HOLLOW triangle** pointing **to the superclass** — this is called generalization
>   (read upward) or specialization (read downward).
> - **Abstract class:** its name is written in *italics* (or marked «abstract»); no plain Person object is ever
>   created — every real person in the SIS is either a Student or a Teacher.
>
> **Callback to Unit 5:** this is the **supertype/subtype** idea from the E-R model, now with behaviour added — the
> subtypes inherit not only attributes but also operations.

> 🖼️ Visual: `s42_inheritance.png` — **Inheritance: general → specialised ("is-a").** At the top, the class **Person**
> marked «abstract» with its name in italics; attributes `# name : String`, `# phone : String`, `# address : String`
> (the # means protected, visible to subclasses); operations `+ getContactInfo()` and `+ login()`. Below it, two
> classes: **Student** (`- studentId : String`, `- dob : Date`, `- programmeCode`; `+ enrol(c : Course)`, `+ getDues()
> : Money`) and **Teacher**
> (`- teacherId : String`, `- department`; `+ enterMarks()`, `+ viewTimetable()`). Lines from both subclasses join
> into one line that ends in a single **hollow triangle touching Person**, labelled "hollow triangle =
> generalization". Caption: "Student and Teacher INHERIT name, phone, address, login() — written once in Person.
> Italic name = abstract class (no plain 'Person' object is ever created)."

- 🇳🇵 **Local example (walk through it):** In the Model College SIS both Student and Teacher need name, phone, address
  and login(). The analyst creates an **abstract Person class** holding those **once**; Student adds studentId and
  enrol(), Teacher adds department and enterMarks(). When the college adds **two-step OTP login**, only
  **Person.login()** changes — both subclasses get it automatically.

> ❌ **Common misconception:** *"Inheritance is for any two classes that are related."*
> ✅ **Correction:** "Only use it for **'is-a'.** A Student **HAS A** Guardian — that is an **association,** not
> inheritance; 'Guardian is a Student' is false, so Guardian must not inherit from Student."

> 🎯 **Exam-ready answer:** "Inheritance is a relationship in which a subclass acquires the attributes and methods of a
> more general superclass and adds or overrides its own. It models an 'is-a' relationship, e.g. Student is a Person,
> and is drawn in UML with a hollow triangle pointing to the superclass. It avoids duplication: shared features are
> written once in the superclass."

> 🎙️ Speaker note: ~8 min. Callback: this is the supertype/subtype idea from Unit 5 E-R, now with behaviour. Key
> terms: inheritance · superclass · subclass · is-a · abstract class · generalization / specialization.

**📊 Depth table — Inheritance hierarchies — and what they save**

| Superclass | Subclasses | Inherited by all | Benefit |
|---|---|---|---|
| Person (abstract) | Student, Teacher | name, phone, address, login() | Login code written once |
| Payment (abstract) | CashPayment, ESewaPayment, KhaltiPayment | amount, paidOn, process() | New method = new subclass only |
| Student | RegularStudent, BackPaperStudent | id, dob, enrol() | Back-paper fee rule isolated |
| Notice | SMSNotice, PortalNotice | text, date, send() | One 'send to all' loop |
| Account (bank) | SavingAccount, CurrentAccount | accNo, balance, deposit() | Interest rule per type only |
| Vehicle (Pathao) | Bike, Car | plateNo, driver, fare() | Fare differs; trip logic shared |
| Employee | Clerk, Accountant, ITOfficer | staffId, salary, logAttendance() | Payroll handles all staff |

*ℹ️ Apply the "is a kind of" test to every row: an ESewaPayment IS a kind of Payment; a Bike IS a kind of Vehicle. The Benefit column always says the same thing in different words — shared code written once, differences isolated.*

**📊 Depth table — Abstract vs concrete class**

| Dimension | Abstract class | Concrete class |
|---|---|---|
| Objects created? | Never directly | Yes |
| Purpose | Collect what subclasses share | Represent real things in the system |
| UML notation | Name in italics or «abstract» | Normal bold name |
| May declare methods without code? | Yes (subclasses must provide them) | No — every method has code |
| SIS example | Person, Payment | Student, Teacher, ESewaPayment |

*ℹ️ Abstract classes exist only to be inherited from. In the SIS, every Person object is really a Student or a Teacher, and every Payment is really a cash, eSewa, Khalti or bank payment.*

#### Concept 2 — Polymorphism and Dynamic Binding `[THEORY]` `[~8 min]`

[SLIDE] **Same message, many forms — the receiver decides.**

> **Deliver:** Define both terms. **POLYMORPHISM ('many forms') means the same message can produce different behaviour
> depending on which object receives it. DYNAMIC (late) BINDING means the system decides which method code to run at
> RUN TIME, from the actual object's class.** Then:
> - **Each subclass OVERRIDES the inherited method** with its own version of process().
> - **The sender just says `payment.process()`;** it need not know the payment's real type.
> - **At run time,** an ESewaPayment runs eSewa's process(); a CashPayment prints a counter receipt.
> - **A new type (IMEPayPayment) = a new subclass;** the sender's code does not change at all.
>
> Point out the honesty note on the slide: the S46 class diagram keeps **'method'** as an attribute of Payment, to
> match the Unit 5 E-R model and Unit 6 relations exactly. The Payment subclasses shown here are a **design
> refinement** used to teach polymorphism.

> 🖼️ Visual: `s42_polymorphism.png` — **Polymorphism + dynamic binding: ONE message, different behaviour per object.**
> On the left, a navy box **:FeeController** containing the call `payment.process()`. Four grey arrows fan out from it
> to four object boxes, each followed by what `process()` does for that object: **:CashPayment** → "Print counter
> receipt; accountant's cash book +1"; **:ESewaPayment** → "Redirect to eSewa, verify refId via eSewa API";
> **:KhaltiPayment** → "Open Khalti widget, verify token via Khalti API"; **:BankPayment** → "Check deposit voucher
> no. against bank statement". Under the controller: "The controller does not know or care which kind it holds" and,
> in red, "Which process() runs is decided at RUN TIME by the real object = dynamic (late) binding". Caption: "All
> four classes inherit from an abstract Payment class that declares process(); each OVERRIDES it. Add 'IMEPayPayment'
> later → controller code unchanged."

- 🇳🇵 **Local example (walk through it):** The SIS **FeeController** holds a list of today's payments and calls
  **process()** on each. For **Ram's ESewaPayment** it verifies with eSewa; for **Sita's father's CashPayment** it
  prints a counter receipt. Next year the college adds **IMEPay**: Fewa Tech writes **one IMEPayPayment subclass** and
  the controller is **untouched.**

> ❌ **Common misconception:** *"Polymorphism means one class with many methods."*
> ✅ **Correction:** "No — it means **ONE message** understood differently by objects of **DIFFERENT classes** (usually
> subclasses sharing a superclass). Many methods in one class is just a bigger class."

> 🎯 **Exam-ready answer:** "Polymorphism means the same message can be interpreted differently by objects of different
> classes, e.g. process() behaves differently for CashPayment and ESewaPayment. Dynamic binding is the mechanism that
> makes this work: the method to execute is selected at run time according to the actual class of the receiving
> object, not at compile time."

> 🎙️ Speaker note: ~8 min. Note: the S46 class diagram keeps 'method' as an attribute of Payment to match the E-R;
> subclasses here are a design refinement. Key terms: polymorphism · dynamic (late) binding · static binding ·
> overriding · overloading.

**📊 Depth table — One message, different behaviour per receiver**

| Message | Receiver object | What actually happens | Why it helps |
|---|---|---|---|
| process() | CashPayment | Print counter receipt, update cash book | Controller code stays the same |
| process() | ESewaPayment | Redirect to eSewa, verify refId | Add gateways without rewrites |
| process() | KhaltiPayment | Open Khalti widget, verify token | Same as above |
| send() | SMSNotice | Send via SMS gateway to phone | One 'notify all' loop |
| send() | PortalNotice | Post on student dashboard | Same loop, other channel |
| calculateExamFee() | BackPaperStudent | Base fee + NPR 500 per back paper | Special rule in one class |
| fare() | Bike vs Car (Pathao) | Different per-km rates | App calls fare() for any vehicle |

*ℹ️ Look at the "Why it helps" column: in every row the sender's code stays the same while the receivers differ. That is the whole point of polymorphism.*

**📊 Depth table — Overriding vs overloading · static vs dynamic binding**

| Term | Meaning | SIS example | Decided when |
|---|---|---|---|
| Overriding | Subclass redefines an inherited method (same name & parameters) | ESewaPayment.process() replaces Payment.process() | Run time (dynamic) |
| Overloading | Same name, different parameter lists in one class | pay(amount) vs pay(amount, method) | Compile time (static) |
| Static binding | Method chosen from the declared type | A non-overridable helper method | Compile time |
| Dynamic binding | Method chosen from the actual object's class | payment.process() on an ESewaPayment | Run time |

*ℹ️ Overriding goes with dynamic binding (decided at run time); overloading goes with static binding (decided at compile time). Exams love to swap these pairs.*

#### Concept 3 — OOSAD — Object-Oriented Systems Analysis & Design `[THEORY]` `[~6 min]`

[SLIDE] **Driven by use cases · built around an architecture · grown in increments.**

> **Deliver:** Define it. **OOSAD is analysis and design with objects and UML. Dennis, Wixom & Tegarden give it three
> characteristics: it is USE-CASE DRIVEN, ARCHITECTURE-CENTRIC, and ITERATIVE & INCREMENTAL.** Explain each in one
> sentence and link it to a model students will draw this unit:
> - **Use-case driven:** use cases (what users want) drive every model, from analysis to testing — S45's use cases are
>   the starting point for S46's classes and S47's sequence diagrams.
> - **Architecture-centric:** the functional, static and dynamic views of **one** architecture are kept consistent —
>   S43's three model views, cross-checked in S47's CRUDE matrix.
> - **Iterative & incremental:** analysis–design–build is repeated in cycles, each adding a working piece.
> - **Callback to Unit 1:** this is the **"heart of the process"** loop between analysis and design, made formal.

- 🇳🇵 **Local example (walk through it):** Fewa Tech starts the SIS from **use cases** (Register Student, Pay Fee
  Online, Submit Exam Form). Each use case is modelled as an activity, classes and sequences, built in a **two-week
  increment,** and shown to the IT coordinator. **Increment 1** delivers fees with eSewa; **increment 2** exam forms;
  **increment 3** results.

> ❌ **Common misconception:** *"Iterative means we can skip analysis and just keep coding."*
> ✅ **Correction:** "Every iteration still does **analysis, design, build and test** — on a smaller slice. Iterating
> without models gives the same chaos Unit 1 warned about, only faster."

> 🎯 **Exam-ready answer:** "OOSAD (object-oriented systems analysis and design) models a system as collaborating
> objects using UML. It is use-case driven (use cases are the primary model that all others trace to),
> architecture-centric (functional, static and dynamic views of one architecture), and iterative & incremental
> (repeated cycles, each delivering a working increment)."

> 🎙️ Speaker note: ~6 min. Link each characteristic to a model students will draw this unit. Key terms: OOSAD ·
> use-case driven · architecture-centric · iterative · incremental.

**📊 Depth table — OOSAD's three characteristics — in the SIS project**

| Characteristic | Meaning | SIS example | Benefit |
|---|---|---|---|
| Use-case driven | Use cases are the primary model; all others trace to them | 'Pay Fee Online' drives the classes, messages, tests | Nothing built that no user needs |
| Architecture-centric | Functional, structural & behavioral views of one architecture | Use cases, class diagram & sequences agree | Consistent, stable design |
| Iterative | Analysis–design–build repeated in cycles | Fee module modelled, built, refined over 3 cycles | Errors found early |
| Incremental | Each cycle adds a usable piece | Increment 1 fees; 2 exam forms; 3 results | Users get value early |

*ℹ️ Iterative and incremental are listed separately because they are different ideas: iterative = repeat and refine; incremental = add a new usable piece each time. Good projects do both.*

#### Concept 4 — The Unified Process (UP) `[THEORY]` `[~8 min]`

[SLIDE] **Phases = WHEN. Workflows = WHAT kind of work. Every workflow runs in every phase.**

> **Deliver:** Define it. **The Unified Process is a specific OOSAD methodology. TIME is split into four PHASES —
> Inception, Elaboration, Construction, Transition — each made of iterations. EFFORT is split into WORKFLOWS
> (requirements, analysis & design, implementation, test, deployment…) that run in every phase.** Then give one line
> per phase, with its link to earlier units:
> - **Inception:** business case & scope; is the project feasible? (≈ **Unit 4** planning)
> - **Elaboration:** most requirements & the architecture; the biggest risks are removed.
> - **Construction:** build & test the remaining features in increments.
> - **Transition:** beta test, train users, deploy, switch over (≈ **Unit 7**).
>
> **Read the hump chart two ways:** across a row (one workflow over time — it never stops completely, it just grows
> and shrinks) and down a column (one phase — it always mixes several kinds of work).

> 🖼️ Visual: `s42_unified_process.png` — **The Unified Process: 4 phases (time) × workflows (effort) — iterative
> humps.** Across the top, four coloured phase bars from left to right: **Inception** (short), **Elaboration**,
> **Construction** (the longest), **Transition.** Down the left, eight workflow rows: six engineering workflows —
> **Business modelling, Requirements, Analysis & design, Implementation, Testing, Deployment** — then a line, then two
> supporting workflows — **Project management, Config. & change mgmt.** Each row has a filled "hump" curve showing
> effort over time: business modelling peaks in inception; requirements peak late in inception/early elaboration;
> analysis & design peaks in elaboration; implementation peaks in construction; testing rises through construction and
> peaks in transition; deployment peaks in transition; project management stays fairly level throughout; configuration
> & change management grows through construction and transition. Along the bottom, the iterations **I1 | E1, E2 | C1,
> C2, C3 | T1, T2.** Caption: "Read across a row: every workflow runs in EVERY phase, only the amount changes. Read
> down a column: each phase mixes all workflows."

- 🇳🇵 **Local example (walk through it):** For the Model College SIS: **Inception (2 weeks)** — vision, business case,
  12 key use cases. **Elaboration (6 weeks)** — use-case descriptions, class diagram, and a **working eSewa test
  payment** to kill the biggest risk. **Construction (5 months)** — 4 increments. **Transition (1 month)** — training,
  data migration, go-live before admission season.

> ❌ **Common misconception:** *"Each UP phase does only one activity — inception = requirements, construction = coding."*
> ✅ **Correction:** "No: **every workflow runs in every phase;** only the AMOUNT changes (the humps). Elaboration
> already writes code (an architecture prototype); construction still refines requirements."

> 🎯 **Exam-ready answer:** "The Unified Process is an iterative, incremental, use-case driven OO methodology. Its four
> phases — Inception (business case, scope), Elaboration (requirements, architecture, risk), Construction (building
> increments) and Transition (delivery to users) — each contain iterations. Engineering workflows (business modelling,
> requirements, analysis & design, implementation, test, deployment) and supporting workflows run across all phases."

> 🎙️ Speaker note: ~8 min. Read the hump chart across rows and down columns. Key terms: Unified Process · inception ·
> elaboration · construction · transition · workflow · iteration.

**📊 Depth table — The four UP phases — goal, milestone, SIS deliverable**

| Phase | Main goal | Ends with (milestone) | SIS deliverable |
|---|---|---|---|
| Inception | Business case, scope, feasibility | Lifecycle objectives agreed | Vision; NPR 28 lakh business case; key use cases |
| Elaboration | Requirements & architecture; kill top risks | Lifecycle architecture stable | Use-case model; class diagram; eSewa link proven |
| Construction | Build & test all features in increments | Initial operational capability | Fees, exam forms, results modules working |
| Transition | Deliver to users | Product release | Training, data migration, go-live before admission |

*ℹ️ Each phase ends with a milestone — a decision point where the sponsor can continue, re-plan or stop. The NPR 28 lakh business case is the same figure used in Unit 4's feasibility study.*

**📊 Depth table — UP workflows — engineering and supporting**

| Workflow | Type | What is done | Peaks in |
|---|---|---|---|
| Business modelling | Engineering | Understand the college's processes | Inception |
| Requirements | Engineering | Use cases, descriptions | Inception–Elaboration |
| Analysis & design | Engineering | Class, sequence, state models | Elaboration |
| Implementation | Engineering | Write code for each increment | Construction |
| Testing | Engineering | Test increments & the release | Construction–Transition |
| Deployment | Engineering | Install, migrate data, go live | Transition |
| Project management | Supporting | Plan iterations, manage risk | All phases |
| Configuration & change mgmt | Supporting | Version control, change requests | Construction–Transition |
| Environment | Supporting | Tools & standards for the team | Inception–Elaboration |

*ℹ️ The "Peaks in" column is the hump chart written as text. Supporting workflows never peak sharply — they run steadily alongside the engineering work.*

**📊 Depth table — Unified Process vs waterfall (Unit 1)**

| Dimension | Waterfall | Unified Process |
|---|---|---|
| Structure | Phases = activities, done once | Phases = time periods; all workflows in each |
| Iterations | None | Several per phase |
| Working software | At the end | After each construction iteration |
| Risk handling | Late (found in testing) | Early (elaboration removes top risks) |
| Models | Mostly structured (DFD, E-R) | UML, use-case driven |
| SIS fit | Rules partly unclear → poor fit | Good fit: increments shown to the PO |

*ℹ️ The biggest difference is the first row: in waterfall a phase IS an activity; in UP a phase is a period of time in which all activities happen in different amounts.*

#### 🛠 ACTIVITY — "Is-a or has-a?" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Inheritance, association, or neither? Justify each in one sentence.**

> **Run it:** For each pair decide: **inheritance (is-a), association (has-a / uses), or neither.**
> (a) Student–Person (b) Student–Guardian (c) ESewaPayment–Payment (d) FeeInvoice–Payment
> (e) Teacher–Course (f) SMSNotice–Notice (g) Course–Programme. Compare with a neighbour; justify each answer with one
> sentence.

> 🎙️ Speaker note: Expected answer — **Inheritance: (a), (c), (f).** **Association:** (b) a student has guardians; (d)
> an invoice has payments (composition); (e) a teacher teaches a course; (g) a programme offers courses (aggregation).
> The test: **'X is a kind of Y' must be true.** "A course is a kind of programme" is false — so (g) is not
> inheritance.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** The hollow triangle in a class diagram shows:
a) aggregation  b) ✅ **generalization (inheritance)**  c) composition  d) dependency
*(Why: the hollow triangle sits at the superclass end of an is-a relationship.)*

**MCQ 2.** payment.process() runs eSewa code for an ESewaPayment object. The run-time choice is:
a) static binding  b) overloading  c) ✅ **dynamic binding**  d) encapsulation
*(Why: the method is chosen at run time from the actual object's class.)*

**MCQ 3.** In which UP phase are the biggest risks removed and the architecture fixed?
a) inception  b) ✅ **elaboration**  c) construction  d) transition
*(Why: elaboration's milestone is a stable lifecycle architecture.)*

**MCQ 4.** 'Use-case driven' means:
a) ✅ **use cases are the primary model every other model traces to**  b) users write the code  c) no class diagram

**Discussion prompt:** *Why is a Payment superclass better than one big if-else for cash/eSewa/Khalti/bank?*

> 🎙️ Speaker note: Target answer — with a superclass, adding a gateway means adding one subclass; with an if-else,
> every place that branches on payment type must be found and edited, and one missed branch is a bug.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** when eSewa, Khalti and IMEPay all need support, polymorphism is what lets a
Nepali software house add a gateway **in a day** instead of rewriting the fee module. And when a client
asks "how will you run this project?", answering in UP terms — "we will remove the payment-gateway risk
in elaboration before we build the rest" — shows the client you manage risk, not just write code.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Inheritance (is-a):** subclasses reuse a superclass; abstract classes have no objects; hollow triangle in UML.
2. **Polymorphism:** one message, behaviour chosen by the receiver at run time (dynamic binding, overriding).
3. **OOSAD is use-case driven, architecture-centric, iterative & incremental;** UP = 4 phases × workflows.

**Next session (S43):** UML itself — the diagram families and the three model views (functional, structural, behavioral).

---
---

# S43 — The Unified Modeling Language (UML)
**Lecture hour 3 of 8 (Unit 8) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"One drawing language that everyone reads the same way"**

> **Deliver (≈2 min):** "A building drawing made by an architect in **Pokhara** can be read by an engineer in
> **Kathmandu** or in **Japan**, because everyone uses the same symbols — a dashed line is a hidden edge, a hatched
> area is a cut wall. Before UML, each OO method had its own symbols — so models could not be shared. **UML is the
> common drawing language for software.**"
>
> **Run a quick reaction (≈3 min):** Ask: "Has anyone tried to read another team's diagram and had no idea what a
> symbol meant?" Students who have done group lab work usually have — one member's flowchart used diamonds for
> decisions, another used them for data. Then ask: **"What would you need before two teams could share models?"** — a
> shared notation. Land the agenda: **what UML is → the diagram families → functional / structural / behavioral views
> → picking a diagram.**

> 🎙️ Speaker note: The key distinction of today is "notation vs methodology". Plant it early — UML tells you HOW to
> draw, not WHEN or WHY.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — What UML Is — and Is Not `[THEORY]` `[~8 min]`

[SLIDE] **UML = the shared drawing language; UP = one way of using it.**

> **Deliver:** Give the definition. **The Unified Modeling Language (UML) is a standard graphical notation for
> specifying, visualising and documenting object-oriented systems. It merged the methods of Booch, Rumbaugh and
> Jacobson and is maintained by the OMG (Object Management Group). UML 2.x defines 14 diagram types in two families:
> structure and behavior.** Then:
> - **Structure diagrams** show what the system **IS**: classes, objects, components, deployment.
> - **Behavior diagrams** show what it **DOES**: activities, use cases, states, interactions.
> - **UML is a NOTATION (a language), not a method** — the Unified Process (S42) is a method that uses UML. You could
>   equally use UML inside Scrum.
> - **This course uses 7 of the 14:** activity, use case, class, object, sequence, communication, state machine — the
>   starred boxes on the diagram.

> 🖼️ Visual: `s43_uml_families.png` — **UML 2.x — 14 diagram types in two families (★ = used in this course).** A
> tree. At the top: **UML 2.x diagram.** Two children joined to it by hollow generalization triangles: **STRUCTURE
> diagrams (what the system IS made of)** and **BEHAVIOR diagrams (what the system DOES).** Under Structure, a list of
> seven: **★ Class, ★ Object,** Package, Component, Deployment, Composite structure, Profile. Under Behavior, three
> direct children: **★ Activity, ★ Use case, ★ State machine,** plus a sub-family box **INTERACTION diagrams (objects
> sending messages)** which holds **★ Sequence, ★ Communication,** Timing, Interaction overview. Starred boxes are
> shaded; unstarred ones are plain grey. Caption: "Dennis/Wixom/Tegarden group the starred ones by purpose: FUNCTIONAL
> (activity, use case) · STRUCTURAL (class, object + CRC cards) · BEHAVIORAL (sequence, communication, state
> machine)."

- 🇳🇵 **Local example (walk through it):** Fewa Tech's analyst draws the SIS class diagram in **StarUML.** The Model
  College IT coordinator, a tester in Pokhara, and a freelance Laravel developer in Kathmandu all read the same
  diagram the same way: **hollow triangle = inheritance, filled diamond = composition.** No one needs Fewa Tech's
  private conventions.

> ❌ **Common misconception:** *"UML tells us how to run the project."*
> ✅ **Correction:** "UML is **only the notation.** HOW and WHEN to draw which diagram comes from a methodology such as
> the Unified Process. You can even use UML inside Scrum."

> 🎯 **Exam-ready answer:** "UML (Unified Modeling Language) is a standard, language-independent graphical notation,
> maintained by the OMG, for specifying, visualising and documenting object-oriented systems. UML 2.x has 14 diagrams
> in two families: structure diagrams (e.g. class, object) and behavior diagrams (e.g. activity, use case, state
> machine, sequence, communication). It is a notation, not a methodology."

> 🎙️ Speaker note: ~8 min. Stress: we use 7 of 14 diagrams; the starred boxes. Key terms: UML · OMG · structure
> diagram · behavior diagram · interaction diagram · notation vs methodology.

**📊 Depth table — UML is … / UML is not …**

| UML IS | UML is NOT |
|---|---|
| A standard notation (OMG) for OO models | A methodology telling you which steps to follow |
| Language-independent (Java, PHP, Python…) | Tied to one programming language |
| Used in analysis, design AND documentation | Only for programmers |
| 14 diagram types; use only those you need | A rule that every project draws all 14 |
| Readable by users (use cases, activities) | Unreadable to non-technical staff |

*ℹ️ Each "is not" row is a misconception students actually hold. The most important is the first: UML is the language; a methodology (UP, Scrum) decides how to use it.*

**📊 Depth table — The 14 UML 2.x diagrams — family and purpose (★ used in this unit)**

| Diagram | Family | Shows | Session |
|---|---|---|---|
| ★ Class | Structure | Classes, attributes, operations, relationships | S46 |
| ★ Object | Structure | Objects & links at one moment | S46 |
| Package / component / deployment | Structure | Grouping, software parts, hardware nodes | — |
| Composite structure / profile | Structure | Internal parts; UML extensions | — |
| ★ Activity | Behavior | Flow of actions, decisions, parallel work | S44 |
| ★ Use case | Behavior | Actors and the goals they achieve | S45 |
| ★ State machine | Behavior | States of one object and transitions | S48 |
| ★ Sequence | Behavior · interaction | Messages ordered in time | S47 |
| ★ Communication | Behavior · interaction | Messages over object links | S47 |
| Timing / interaction overview | Behavior · interaction | Timing constraints; flow of interactions | — |

*ℹ️ Only the seven starred diagrams are examinable in this course. The unstarred ones are listed so students know they exist and which family they belong to.*

#### Concept 2 — Functional, Structural and Behavioral Models `[THEORY]` `[~8 min]`

[SLIDE] **Function = what it does · Structure = what it is · Behaviour = how it acts.**

> **Deliver:** Explain the grouping the lead text uses. **Dennis, Wixom & Tegarden group the UML models by the
> question they answer. FUNCTIONAL models: what the system does for users. STRUCTURAL models: what things it knows
> about and how they relate. BEHAVIORAL models: how objects interact and change over time.** Then map each group to
> the sessions ahead:
> - **Functional:** activity diagrams, use-case descriptions, use-case diagrams (**S44–S45**).
> - **Structural:** CRC cards, class diagrams, object diagrams (**S46**).
> - **Behavioral:** sequence, communication, state machines + CRUDE analysis (**S47–S48**).
> - **Order:** functional → structural → behavioral, then iterate and cross-check. The order follows "use-case
>   driven": first find out what users need, then what the system must know to do it, then how the objects work
>   together.

> 🖼️ Visual: `s43_three_models.png` — **Three views of ONE system — the Model College SIS.** Three coloured columns
> side by side, each with four stacked boxes. Column 1, **FUNCTIONAL models**: question "What does the system DO for
> its users?"; diagrams "Activity diagram · Use-case description · Use-case diagram"; SIS example "'Pay Fee Online'
> use case; exam-form activity flow". Column 2, **STRUCTURAL models**: "What THINGS does it know about, and how are
> they linked?"; "CRC cards · Class diagram · Object diagram"; "Student, Course, Enrolment, FeeInvoice, Payment
> classes". Column 3, **BEHAVIORAL models**: "How do objects COLLABORATE and CHANGE over time?"; "Sequence diagram ·
> Communication diagram · State machine (+ CRUDE)"; "Messages in 'Pay via eSewa'; EXAM_FORM states". Small arrows lead
> from column 1 to 2 to 3. Caption: "Built in this order (use-case driven): functional → structural → behavioral —
> then the views are cross-checked against each other."

- 🇳🇵 **Local example (walk through it):** The IT coordinator asks three things: **'What will parents be able to do?'**
  (functional — use cases), **'Will it remember both of Ram's guardians?'** (structural — class diagram multiplicity),
  and **'What happens if eSewa says FAILED?'** (behavioral — the alt fragment in a sequence diagram). Each question is
  answered by a **different view.**

> ❌ **Common misconception:** *"Behavioral and functional are the same — both are about what the system does."*
> ✅ **Correction:** "Functional is the **users' outside view** (goals, steps). Behavioral is the **inside view:**
> which objects send which messages and how one object's state changes."

> 🎯 **Exam-ready answer:** "OO systems are modelled in three complementary views. Functional models
> (activity diagrams, use-case descriptions and diagrams) describe what the system does for its users. Structural
> models (CRC cards, class and object diagrams) describe the things the system knows about and their relationships.
> Behavioral models (sequence, communication and state machine diagrams, CRUDE analysis) describe how objects interact
> and change over time."

> 🎙️ Speaker note: ~8 min. Map each column to the sessions ahead. Key terms: functional model · structural model ·
> behavioral model · static vs dynamic view.

**📊 Depth table — Functional vs structural vs behavioral models**

| Dimension | Functional | Structural | Behavioral |
|---|---|---|---|
| Question | What does the system do for users? | What does it know about? | How do objects collaborate & change? |
| UML models | Activity, use-case description & diagram | CRC cards, class, object diagram | Sequence, communication, state machine |
| Viewpoint | External (user's view) | Internal, static | Internal, dynamic |
| Structured cousin | DFD (Unit 5) | E-R diagram (Unit 5) | (no direct DFD/E-R equivalent) |
| SIS example | Pay Fee Online | FeeInvoice ◆— Payment | Issued → Paid states |

*ℹ️ The "Structured cousin" row is the bridge to Units 5–6: a DFD is the structured cousin of the functional view, an E-R diagram of the structural view. The behavioral view has no structured equivalent — that is what OO adds.*

**📊 Depth table — Which view answers this SIS question?**

| Question about the SIS | View | Diagram to draw | Why |
|---|---|---|---|
| What can a parent do in the portal? | Functional | Use-case diagram | Actors & goals |
| What steps happen in exam-form week, and who does each? | Functional | Activity (swimlanes) | Flow + responsibility |
| What does the system store about a fee invoice? | Structural | Class diagram | Attributes & links |
| Can one student have two guardians? | Structural | Class diagram (multiplicity) | 1..* at Guardian end |
| Which objects talk when Ram pays by eSewa? | Behavioral | Sequence diagram | Messages in time order |
| When can an exam form be edited again? | Behavioral | State machine | States & transitions |
| What does Ram's record look like right now? | Structural | Object diagram | A snapshot of values |

*ℹ️ Two of the seven questions are functional, three structural and two behavioral. The point: ordinary user questions map cleanly onto one view each, so the analyst always knows which diagram to open.*

#### Concept 3 — Picking the Right Diagram `[THEORY]` `[~6 min]`

[SLIDE] **Pick the diagram by the question, not by habit.**

> **Deliver:** State the principle. **No project draws every diagram. Choose a diagram by the question you need
> answered and the audience who will read it. Users read use cases and activity diagrams; developers need class,
> sequence and state diagrams.** Four quick rules:
> - **Talking to users** → use-case diagram + description, activity diagram.
> - **Designing the database & code** → class diagram (check it against the E-R).
> - **Designing one scenario's logic** → sequence diagram.
> - **An object with a status field and rules about it** → state machine.
>
> Let the decision-aid table do the work — read the left column as a question and the middle column as the answer.

- 🇳🇵 **Local example (walk through it):** For the **principal's sign-off meeting** the analyst brings only the
  **use-case diagram and two activity diagrams** — the principal can read them. For **Fewa Tech's developers** she
  adds the **class diagram, three sequence diagrams and the ExamForm state machine.** Same system, different
  audiences, different diagrams.

> ❌ **Common misconception:** *"A good analysis report contains all 14 UML diagrams."*
> ✅ **Correction:** "Drawing unneeded diagrams wastes time and creates models that **drift out of date.** Draw the
> ones that answer real questions for real readers."

> 🎯 **Exam-ready answer:** "The diagram is chosen by the question and the audience: use-case diagrams and descriptions
> for users' goals; activity diagrams for business processes; CRC cards and class diagrams for structure; object
> diagrams for example snapshots; sequence and communication diagrams for message flow in a scenario; and state
> machines for objects whose status changes under rules."

> 🎙️ Speaker note: ~6 min. Decision aid table does the work. Key terms: diagram selection · audience · model purpose.

**📊 Depth table — If you need to show this… → draw this UML diagram**

| If you need to show… | …draw | SIS example |
|---|---|---|
| Who uses the system and for which goals | Use-case diagram | Student, Parent, Accountant, eSewa |
| One goal's steps, alternatives and rules | Use-case description | Pay Fee Online (normal + alternate flows) |
| A business process with several departments | Activity diagram with swimlanes | Exam-form week |
| Responsibilities of classes, quickly, with users | CRC cards | Student, FeeInvoice cards |
| Classes, attributes, links, multiplicities | Class diagram | Student 1..* — 1 Programme |
| Example data to test the class diagram | Object diagram | ram : Student linked to bim : Programme |
| Message order in one scenario | Sequence diagram | Pay Fee via eSewa |
| Which objects are linked in a scenario | Communication diagram | Same scenario as a network |
| Life of one object with a status | State machine | ExamForm, FeeInvoice |

*ℹ️ This table is a good one-page revision aid: every row of it is used later in the unit, in the same order — S45, S45, S44, S46, S46, S46, S47, S47, S48.*

#### 🛠 ACTIVITY — "Match the question to the diagram" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Name the best UML diagram for each question**

> **Run it:** In pairs, name the best UML diagram for each question: **(a)** Which staff do what during admission?
> **(b)** What happens to a fee invoice after its due date? **(c)** Which classes does Pay Fee Online need? **(d)** In
> what order do objects talk during login? **(e)** What can an accountant do in the SIS? Then classify each answer as
> functional, structural or behavioral.

> 🎙️ Speaker note: Expected answer — (a) **activity diagram with swimlanes;** (b) **state machine**
> (Issued → Overdue); (c) **CRC cards / class diagram;** (d) **sequence diagram;** (e) **use-case diagram.** Draw out
> that (a) and (e) are **functional,** (c) **structural,** (b) and (d) **behavioral.**

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** UML is best described as:
a) a methodology  b) ✅ **a standard modelling notation**  c) a programming language  d) a CASE tool
*(Why: UML defines symbols and diagrams; a methodology such as UP decides when to use them.)*

**MCQ 2.** Which is a STRUCTURAL model?
a) sequence diagram  b) activity diagram  c) ✅ **class diagram**  d) state machine
*(Why: the class diagram shows what the system knows and how things are linked — the static structure.)*

**MCQ 3.** Sequence and communication diagrams belong to the sub-family:
a) structure  b) ✅ **interaction (behavior)**  c) functional only  d) deployment
*(Why: both show objects exchanging messages — UML calls them interaction diagrams.)*

**Discussion prompt:** *Which UML diagrams would you show the Model College principal, and which only to developers?*

> 🎙️ Speaker note: Target answer — principal: use-case diagram, activity diagrams (perhaps a use-case description);
> developers only: class, sequence, communication, state machine diagrams.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** job ads from Nepali software houses list **'UML'** next to **'SRS'** and
**'ERD'.** Being able to draw the right diagram for the right reader is the analyst's daily work: the
client signs off use cases, the developers build from class and sequence diagrams, and the tester writes
cases from both. One analyst, one system, several audiences.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **UML = standard OO notation (OMG);** 14 diagrams in structure & behavior families; a notation, not a method.
2. **Three views:** functional (what it does), structural (what it knows), behavioral (how objects act & change).
3. **Pick diagrams by question and audience** — users read use cases & activities; developers need class, sequence, state.

**Next session (S44):** the first functional model — activity diagrams with swimlanes.

---
---

# S44 — Functional Models I: Activity Diagrams
**Lecture hour 4 of 8 (Unit 8) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Four parties, two decisions, work in parallel — one picture"**

> **Deliver (≈2 min):** "Exam-form week at Model College: students **tick subjects,** the system **works out dues,**
> some students **pay,** accounts **clears** them, the exam section **checks attendance,** admit cards are
> **printed.** Four parties, two decisions, work running in parallel. **One picture can show all of it.**"
>
> **Run a quick reaction (≈3 min):** Ask: "If you tried to explain exam-form week in a paragraph, what would be hard
> to show?" Draw out three things: **who** does each step, **what happens when** a student still owes money, and that
> **two things happen at once** at the end (the admit card and the exam roll). Then ask: "Could a Unit 5 DFD show
> those three?" (No — DFDs show no order, no responsibility and no parallelism.) Land the agenda: **activity diagram &
> notation → swimlanes, decisions, fork/join, guidelines → solved problem.**

> 🎙️ Speaker note: Keep the three "hard to show" items on the board — swimlanes, decisions and fork/join answer them
> one by one.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Activity Diagrams and Their Notation `[THEORY]` `[~8 min]`

[SLIDE] **Rounded box = do something · diamond = choose · bar = do in parallel.**

> **Deliver:** Define it. **An activity diagram models the flow of a business process or use case: actions in order,
> decisions, parallel work, and objects passed along. Dennis et al. use it as the first functional model, to
> understand HOW the business works before writing use cases.** Then the four notation rules:
> - **Start and end:** it starts at a **solid black initial node;** it ends at an **activity final** (a bull's-eye).
> - **Actions** are **rounded rectangles** named with **verb phrases** ('Calculate dues').
> - **A decision diamond** splits the flow on **[guards];** a **merge diamond** joins the branches again.
> - **A fork bar** splits into parallel flows; a **join bar** waits for all of them.
>
> Walk the legend top to bottom, giving one SIS example per symbol.

> 🖼️ Visual: `s44_activity_notation.png` — **Activity diagram notation.** A vertical legend of eight symbols, each
> with its meaning: a solid black dot — **Initial node** (where the flow starts); a rounded rectangle "Submit form" —
> **Action** (one step of work, verb phrase); an arrow — **Control flow** (what happens next); a diamond — **Decision
> / merge** (branch on a [guard]); a thick black bar — **Fork / join** (split into / wait for parallel flows); a plain
> rectangle "Receipt" — **Object node**
> (a document/data that flows); a bull's-eye — **Activity final** (the whole activity ends); a circle with an X —
> **Flow final** (only this branch ends). Caption: "Swimlanes (partitions) = vertical columns showing WHO does each
> action."

- 🇳🇵 **Local example (walk through it):** Before writing any use case, the analyst sits with Model College's **exam
  section chief** and draws exam-form week as an activity diagram on the whiteboard. The chief immediately spots a
  missing step — **'we also check attendance ≥ 80% before accepting'.** That becomes the **'Verify eligibility'**
  action. A ten-minute drawing found a requirement that a written questionnaire had missed.

> ❌ **Common misconception:** *"An activity diagram is just a flowchart."*
> ✅ **Correction:** "It looks similar but adds **swimlanes** (who), **fork/join** (parallel work), **object nodes**
> (documents) and **guards** from UML — and it models **business processes and use cases,** not program code line by
> line."

> 🎯 **Exam-ready answer:** "An activity diagram is a UML behavior diagram used as a functional model to show the flow
> of a business process or use case. It uses an initial node, actions (rounded rectangles), control flows, decision
> and merge nodes with guard conditions, fork and join bars for parallel flows, object nodes, swimlanes for
> responsibility, and activity/flow final nodes."

> 🎙️ Speaker note: ~8 min. Walk the legend top to bottom. Key terms: activity diagram · action · control flow ·
> decision / merge · guard · fork / join · object node · final node.

**📊 Depth table — Activity diagram notation — with SIS examples**

| Element | Symbol | Meaning | SIS example |
|---|---|---|---|
| Initial node | ● solid circle | Where the flow starts | Student opens exam-form page |
| Action | Rounded rectangle | One step of work (verb phrase) | Calculate dues |
| Control flow | Arrow | Order of actions | Submit → Calculate dues |
| Decision / merge | ◇ diamond + [guards] | Branch on a condition / rejoin | [dues > 0] / [dues = 0] |
| Fork / join | Thick bar | Start / synchronise parallel flows | Admit card AND exam roll |
| Object node | Rectangle | A document or data that flows | Receipt, admit card |
| Swimlane | Vertical column | Who performs the actions | Student · SIS · Accounts · Exam section |
| Activity final / flow final | ◉ bull's-eye / ⊗ | Whole activity ends / one branch ends | Admit card issued / SMS sent |

*ℹ️ Note the two different end symbols in the last row: the activity final (bull's-eye) stops the WHOLE activity; the flow final (circle with X) stops only one branch while the others continue.*

#### Concept 2 — Swimlanes, Decisions vs Forks, and Guidelines `[THEORY]` `[~8 min]`

[SLIDE] **Diamond = OR (one path). Bar = AND (all paths).**

> **Deliver:** Three ideas in one concept. **SWIMLANES (partitions) divide the diagram into columns, one per actor or
> department, so each action shows WHO does it. A DECISION chooses ONE path; a FORK starts ALL paths at once.
> Following a few drawing rules keeps diagrams readable.** Then:
> - **Flows may cross lanes** — and every crossing is a **hand-off** between departments. Hand-offs are where files
>   used to sit for days, so they are exactly what the college wants to see.
> - **Decision:** exactly **one** outgoing branch is taken; guards must **not overlap** — `[dues > 0]` / `[dues = 0]`
>   is correct; `[dues ≥ 0]` / `[dues ≤ 0]` is wrong because both are true when dues = 0.
> - **Fork:** **every** outgoing branch runs; a **join** waits until **all** are finished.
> - **Drawing rules:** keep one level of detail; name actions with verbs; flow top-to-bottom, left-to-right.
>
> The decision-vs-fork comparison table below is the exam point — spend most time there.

- 🇳🇵 **Local example (walk through it):** In the exam-form diagram, the **'Calculate dues'** action sits in the
  **SIS** lane, **'Record payment'** in the **Accounts** lane and **'Verify eligibility'** in the **Exam section**
  lane. After eligibility is confirmed, a **fork** starts **'Generate admit card'** and **'Add to exam roll'**
  together; a **join** waits for **both** before the activity ends.

> ❌ **Common misconception:** *"A fork is just a decision with two arrows."*
> ✅ **Correction:** "A decision takes **ONE** branch based on a guard; a fork takes **ALL** branches at once, in
> parallel. Drawing a fork where you mean 'either-or' says **both things happen.**"

> 🎯 **Exam-ready answer:** "Swimlanes partition an activity diagram by actor or department to show who performs each
> action. A decision node selects exactly one outgoing flow according to mutually exclusive guard conditions and is
> closed by a merge; a fork node splits the flow into concurrent flows that all execute, and a join synchronises them,
> continuing only when all have completed."

> 🎙️ Speaker note: ~8 min. The comparison table is the exam point. Key terms: swimlane / partition · decision · merge
> · fork · join · guard condition · concurrency.

**📊 Depth table — Decision/merge vs fork/join**

| Dimension | Decision / merge | Fork / join |
|---|---|---|
| Symbol | ◇ diamond | Thick bar |
| Outgoing paths taken | Exactly ONE | ALL of them |
| Needs guards? | Yes — [conditions] on each branch | No |
| Closing node | Merge — continues when ANY branch arrives | Join — continues when ALL branches arrive |
| Logic word | OR | AND (in parallel) |
| SIS example | [dues > 0] pay / [dues = 0] continue | Generate admit card AND add to exam roll |

*ℹ️ Memorise the "Logic word" row: decision = OR, fork = AND. Everything else in the table follows from it.*

**📊 Depth table — Activity-diagram guidelines — rule, reason, bad example**

| Guideline | Why | Bad example (SIS) |
|---|---|---|
| Name actions with a verb phrase | Shows work being done | 'Dues' instead of 'Calculate dues' |
| One initial node; clear final node(s) | Reader knows start and end | Two black dots, no end |
| Guards on every decision branch, no overlap | Exactly one path is taken | [dues ≥ 0] and [dues ≤ 0] |
| Every fork has a matching join (if flows rejoin) | Avoids hanging parallel work | Admit card branch never ends |
| Use swimlanes when ≥ 2 parties are involved | Shows responsibility & hand-offs | No idea who verifies attendance |
| Keep one level of detail per diagram | Readable; detail goes in sub-activities | 'Click button' next to 'Run exams' |
| Avoid crossing lines; flow top→bottom | Easy to follow | Arrows going back and forth |

*ℹ️ Each "Bad example" is a mistake seen in real student lab reports. Use the table as a checklist before submitting any activity diagram.*

**📊 Depth table — Activity diagram vs DFD vs flowchart**

| Dimension | Activity diagram (UML) | DFD (Unit 5) | Program flowchart |
|---|---|---|---|
| Shows | Flow of CONTROL between actions | Flow of DATA between processes | Steps of one program |
| Order / sequence? | Yes | No — DFDs show no order | Yes |
| Who does it? | Swimlanes | External entities only | No |
| Parallel work? | Fork / join | Not shown | Not standard |
| Data stores? | Object nodes (optional) | Yes — central | No |
| Used for | Business processes, use cases | Process modelling (structured) | Algorithm design |

*ℹ️ The activity diagram is the only one of the three that shows order, responsibility AND parallel work together. A DFD remains the better tool for showing where data is stored.*

#### ✏️ SOLVED PROBLEM — Activity diagram: exam-form submission with swimlanes `[EXAMPLE]` `[~6 min]`

[SLIDE] **Activity diagram — exam-form submission with swimlanes**

**Problem.** Draw an activity diagram for Model College's exam-form submission. Parties: **Student,
SIS, Accounts section, Exam section.** Rule: **dues must be zero before the form is accepted;** if
eligible, an admit card is generated **AND** the student is added to the exam roll.

**Steps.**
1. Identify the parties → four swimlanes: Accounts section, Student, SIS (system), Exam section.
2. List the actions in order with verbs: log in → tick subjects → submit → calculate dues → … → admit card.
3. Place each action in the lane of whoever does it (calculate dues = SIS; record payment = Accounts).
4. First decision after 'Calculate dues': [dues > 0] → Student pays → Accounts records → loop back to a MERGE before calculation.
5. [dues = 0] → Exam section 'Verify eligibility'; second decision: [eligible] / [not eligible] → 'Reject with reason' → end.
6. [eligible] → FORK: 'Generate admit card & SMS' (SIS) and 'Add to exam roll' (Exam) run in parallel → JOIN → final node.
7. Check: one initial node; every decision has non-overlapping guards; the fork has a matching join; no crossing lines.

**Worked answer.** The finished diagram has **4 swimlanes, 2 decisions + 1 merge (the payment loop), 1
fork + 1 join, and two final nodes** (accepted path, rejected path). The **loop back through the merge
enforces the rule 'dues must be zero before acceptance'** — a student cannot leave the loop until the
recalculated dues are zero.

> 🖼️ Visual: `s44_exam_form_activity.png` — **Exam-form submission — activity diagram with swimlanes.** Four vertical
> swimlanes with dark headers, left to right: **Accounts section · Student · SIS (system) · Exam section.** Reading
> the flow:
> 1. In the **Student** lane: initial node ● → **"Log in & open exam form"** → **"Tick subjects (+ back papers, if
>    any)"** → **"Submit exam form"**.
> 2. The flow crosses into the **SIS** lane to a **merge** diamond (labelled "merge"), then to **"Calculate dues (fees
>    + back-paper + late fee)"**, then to a **decision** diamond.
> 3. Branch **[dues > 0]** (red) goes left into the Student lane to **"Pay dues (eSewa / Khalti / cash)"**, then
>    further left into the Accounts lane to **"Record payment, clear balance"**; from there an arrow runs up the
>    Accounts lane, across the top, and back down into the SIS **merge** diamond — labelled **"loop back: re-check
>    dues"**.
> 4. Branch **[dues = 0]** (green) goes right into the **Exam section** lane to **"Verify eligibility (attendance,
>    registration)"**, then to a second **decision** diamond.
> 5. Branch **[not eligible]** goes right to **"Reject with reason"** and down to an **activity final** ◉.
> 6. Branch **[eligible]** goes down to a horizontal **fork** bar spanning the SIS and Exam lanes. From it, two
>    parallel actions: **"Generate admit card & SMS student"** (SIS lane) and **"Add to exam roll & seat plan"** (Exam
>    section lane).
> 7. Both flows enter a vertical **join** bar; after the join, a second **activity final** ◉.
>
> Slide caption: "Merge + loop enforces 'dues = 0 first'; fork/join shows admit card and exam roll happening in parallel."

> 🎙️ Speaker note: ~6 min. Build it on the board step by step before showing the image. Ask students to point at each
> hand-off (every arrow that crosses a lane — Student → SIS on submit, SIS → Student when dues are owed, Student →
> Accounts, Accounts → SIS on the loop, SIS → Exam section when dues are zero). Each is a place where work used to
> wait on someone's desk.

#### 🛠 ACTIVITY — "Draw admission day" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Admission day as an activity diagram — swimlanes, one decision, one fork/join**

> **Run it:** In pairs, draw an activity diagram for admission with four lanes: **Applicant, Admission Clerk,
> Accountant, SIS.** The applicant submits documents → the clerk checks them → **[incomplete]** return documents /
> **[complete]** register student. Then the accountant **collects the admission fee AND** the SIS **creates the
> student login** (in parallel). Use swimlanes, one decision, one fork/join.

> 🎙️ Speaker note: Expected answer — Lanes: Applicant · Clerk · Accountant · SIS. Decision after 'Check documents'
> with **[incomplete]/[complete]**; fork after 'Register student' into **'Collect admission fee'** (Accountant) and
> **'Create login & send SMS'** (SIS); join → final node. Common error: a decision diamond instead of a fork for the
> fee + login step — ask "does only ONE of them happen?"

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** Which node lets ALL outgoing flows run in parallel?
a) decision  b) merge  c) ✅ **fork**  d) final
*(Why: a fork starts every outgoing branch at once; a decision picks only one.)*

**MCQ 2.** Swimlanes show:
a) data stores  b) ✅ **who performs each action**  c) class attributes  d) time order of messages
*(Why: each lane is one actor or department, so an action's lane says who does it.)*

**MCQ 3.** Guards [dues ≥ 0] and [dues ≤ 0] on one decision are wrong because:
a) guards need verbs  b) ✅ **they overlap — both can be true when dues = 0**  c) decisions take no guards
*(Why: decision guards must be mutually exclusive so exactly one branch is taken.)*

**Discussion prompt:** *What does an activity diagram show that a DFD cannot?*

> 🎙️ Speaker note: Target answer — order of steps, who does each step (swimlanes), decisions with guards, and parallel
> work (fork/join).

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** process diagrams with swimlanes are what banks and colleges in Nepal **sign
off before automation** — they reveal hand-offs where files used to sit for days. An analyst who can draw
the as-is process with a department head in ten minutes, and point at the slow hand-off, earns the
trust that the rest of the project needs.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Activity diagram = functional model of a process:** initial node, actions, flows, decision/merge, fork/join, final.
2. **Swimlanes show who does what;** decision = one path (OR); fork = all paths (AND), closed by a join.
3. **Unlike a DFD it shows ORDER,** responsibility and parallel work.

**Next session (S45):** use cases — the use-case description and the use-case diagram with «include» and «extend».

---
---

# S45 — Functional Models II: Use-Case Descriptions & Use-Case Diagrams
**Lecture hour 5 of 8 (Unit 8) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"WHO will use the system — and WHAT does each of them want from it?"**

> **Deliver (≈2 min):** "Before a single SIS screen is designed, Fewa Tech asks Model College two questions: **WHO**
> will use the system, and **WHAT** does each of them want to achieve with it? A student wants to **pay fees online;**
> the accountant wants to **record counter cash;** eSewa must **confirm payments.** Those goals are **use cases.**"
>
> **Run a quick reaction (≈3 min):** Ask the class to shout out users of the SIS and one goal each. Write them as "WHO
> → WANTS TO…" on the board: Student → pay fees, Parent → see results, Clerk → register a new student, Exam section →
> approve forms. When someone says "eSewa", pause: eSewa is not a person — is it a user? (Yes — an external system
> that interacts with the SIS is an actor too.) Land the agenda: **use-case description → diagram elements &
> relationships → finding use cases → two solved problems.**

> 🎙️ Speaker note: Keep the "WHO → WANTS TO" list — it becomes the actor and use-case list in Solved problem 1.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Use Cases and Use-Case Descriptions `[THEORY]` `[~8 min]`

[SLIDE] **One use case = one actor goal, written as steps + what-ifs.**

> **Deliver:** Define both terms. **A USE CASE describes one goal an actor achieves with the system, as a set of steps
> (normal flow) plus the variations (alternate and exceptional flows). The USE-CASE DESCRIPTION is the text form — the
> most important functional model, because every later model traces back to it.** Then walk the four parts of a
> description:
> - **Overview:** name (verb–noun), ID, importance, primary actor, stakeholders & interests.
> - **Trigger and preconditions:** what starts it, and what must already be true.
> - **Normal flow:** numbered steps of the main success scenario; sub-flows hold extra detail.
> - **Alternate / exceptional flows and postconditions:** what can differ, and what is true at the end.
>
> The template table follows; the full "Pay Fee Online" example is Solved problem 2.

- 🇳🇵 **Local example (walk through it):** While writing **'Pay Fee Online'** with Model College's accountant, the
  analyst reaches the alternate flows and asks **'what if eSewa deducts the money but the callback never arrives?'**
  The accountant says this happened **twice** with the old Excel process. It becomes **exceptional flow 5b** — and
  later an **alt fragment** in the sequence diagram (S47).

> ❌ **Common misconception:** *"A use case is a screen or a menu item."*
> ✅ **Correction:** "A use case is a **GOAL** with all its steps and variations, **independent of screens.** 'Pay Fee
> Online' may use three screens; one screen may serve several use cases."

> 🎯 **Exam-ready answer:** "A use case represents a goal an actor achieves through the system. A use-case description
> documents it: overview (name, ID, importance, primary actor, stakeholders & interests), trigger, preconditions,
> normal flow of events, sub-flows, alternate/exceptional flows, postconditions and relationships. It is the primary
> functional model from which the other models are derived in a use-case-driven approach."

> 🎙️ Speaker note: ~8 min. The template table follows; the full Pay Fee Online example is the solved problem. Key
> terms: use case · use-case description · primary actor · trigger · precondition · normal flow · alternate flow ·
> postcondition.

**📊 Depth table — Use-case description template (Dennis/Wixom/Tegarden style)**

| Section | What to write | Pay Fee Online (short) |
|---|---|---|
| Name · ID · importance | Verb–noun goal; unique ID; High/Med/Low | Pay Fee Online · UC-07 · High |
| Primary actor | Who starts it to reach a goal | Student (or Parent) |
| Stakeholders & interests | Who cares, and what they want | Accountant: accurate ledger; College: no leakage |
| Trigger · type | Event that starts it; external/temporal | Student clicks 'Pay now' · external |
| Preconditions | Must be true before | Logged in; an unpaid invoice exists |
| Normal flow | Numbered main success steps | 1 select invoice … 7 receipt shown |
| Alternate / exceptional flows | Variations and errors | 3a late fee added · 5a eSewa fails |
| Postconditions | True after success | Payment saved; invoice balance 0; SMS sent |
| Relationships | Include / extend / generalization | «include» Verify Payment; «extend» Apply Late Fee |

*ℹ️ The right-hand column is a short version of Solved problem 2 — show it now, then return to it in full later in the session.*

#### Concept 2 — Use-Case Diagrams: Elements and Relationships `[THEORY]` `[~8 min]`

[SLIDE] **Include = always (points to the part). Extend = sometimes (points to the base).**

> **Deliver:** Define it. **A use-case diagram is a one-picture summary of the system's functions: ACTORS (stick
> figures, outside) linked to USE CASES (ovals, inside a system boundary). Use cases can be related by «include»,
> «extend» and generalization; actors by generalization.** Then the four elements:
> - **Actor** = a **ROLE** (Student, Accountant) or an **external system** (eSewa/Khalti), always **outside** the
>   boundary.
> - **Association** = a plain line: the actor takes part in that use case.
> - **Dashed arrows:** **«include»** = always runs (arrow from **base → included**); **«extend»** = sometimes runs
>   (arrow from **extension → base**).
> - **Generalization** (hollow triangle): a special actor or use case inherits from a general one.
>
> Arrow direction is the most-tested exam point. Say it three times: "include points to the part; extend points to the
> base."

> 🖼️ Visual: `s45_include_extend.png` — **«include» vs «extend» — read the arrow direction!** Two panels. Left panel
> (green), **"«include» = ALWAYS happens (mandatory sub-step)"**: oval **Submit Exam Form** with a dashed open arrow
> labelled «include» pointing **to** oval **Check Dues.** Text: "Base → included. Every exam-form submission runs
> Check Dues. Also reused by Approve Exam Form." Right panel
> (amber), **"«extend» = SOMETIMES happens (optional, on a condition)"**: oval **Apply Late Fee** with a dashed open
> arrow labelled «extend» pointing **to** oval **Pay Fee Online.** Text: "Extension → base. Only IF paid after the due
> date (extension point), NPR 50/day up to NPR 1,000 is added."

- 🇳🇵 **Local example (walk through it):** In the SIS diagram, **Submit Exam Form «include»s Check Dues** — every
  submission checks dues. **Apply Late Fee «extend»s Pay Fee Online** at the extension point **'after due date'** — it
  runs only for late payers. **Student and Parent both specialise Portal User,** so both inherit the association with
  View Dues & Results.

> ❌ **Common misconception:** *"Include and extend arrows both point from the main use case."*
> ✅ **Correction:** "No: **«include»** points **FROM the base TO the included** use case; **«extend»** points **FROM
> the extension TO the base.** Reversing the extend arrow is the classic exam mistake."

> 🎯 **Exam-ready answer:** "A use-case diagram shows actors (roles or external systems) outside a system boundary
> associated with use cases (ovals) inside it. «include» is a dashed arrow from a base use case to a use case it
> always performs; «extend» is a dashed arrow from an optional use case to the base it extends under a condition
> (extension point); generalization (hollow triangle) relates a specialised actor or use case to a general one."

> 🎙️ Speaker note: ~8 min. Arrow direction is the most-tested exam point. Key terms: actor · use case · system
> boundary · association · «include» · «extend» · extension point · generalization.

**📊 Depth table — «include» vs «extend» vs generalization**

| Dimension | «include» | «extend» | Generalization |
|---|---|---|---|
| Meaning | Base ALWAYS uses the included steps | Extension SOMETIMES adds steps | Specialised version of a general one |
| Arrow direction | Base → included | Extension → base | Child → parent (triangle at parent) |
| Line style | Dashed, open arrow | Dashed, open arrow | Solid, hollow triangle |
| Condition? | No — mandatory | Yes — at an extension point | No |
| Typical reason | Reuse common steps | Optional / exceptional behaviour | Variants of one goal or actor |
| SIS example | Submit Exam Form → Check Dues | Apply Late Fee → Pay Fee Online | Pay Fee Online → Pay Fee |

*ℹ️ The "Condition?" row is the fastest test: if the extra steps ALWAYS run, it is «include»; if they run only under a condition, it is «extend»; if one use case is a special KIND of another, it is generalization.*

**📊 Depth table — Classify the relationship (Model College + Nepal)**

| Pair of use cases / actors | Relationship | Why |
|---|---|---|
| Submit Exam Form — Check Dues | «include» | Dues are ALWAYS checked |
| Approve Exam Form — Check Dues | «include» | Same sub-goal reused by another use case |
| Pay Fee Online — Apply Late Fee | «extend» | Only IF paid after due date |
| Pay Fee Online — Verify Payment with Gateway | «include» | Every online payment is verified |
| Pay Fee Online / Record Counter Payment — Pay Fee | Generalization | Two ways to achieve one goal |
| Student / Parent — Portal User | Actor generalization | Both inherit View Dues & Results |
| Withdraw Cash (ATM) — Print Mini-statement | «extend» | Only if the customer asks |
| Book Ticket (bus app) — Make Payment | «include» | No booking without payment |

*ℹ️ Apply the "always or sometimes?" test to each row before reading the answer column. The ATM and bus-ticket rows show the same reasoning outside the college.*

#### Concept 3 — Finding Actors and Use Cases `[THEORY]` `[~6 min]`

[SLIDE] **Actor = role outside. Use case = one complete goal, verb + noun.**

> **Deliver:** Give the two finding questions. **Find ACTORS by asking who or what interacts with the system from
> outside. Find USE CASES by asking what goal each actor wants to achieve. Name use cases with a verb + noun at the
> level of one complete goal — not a single click, not the whole business.** Then:
> - **Actor = role, not a person:** 'Accountant', not 'Mr Shrestha'. One person may play several roles.
> - **External systems that exchange data** (eSewa, Khalti, SMS gateway) are actors too.
> - **Granularity test:** does the actor walk away satisfied after this use case? If yes, it is the right size.
> - **DWT guideline:** a manageable diagram has roughly **3–9 use cases per actor group.**

- 🇳🇵 **Local example (walk through it):** At Model College the IT coordinator, **Mr Gurung,** also teaches. In the SIS
  he is two actors: **Teacher** (enter marks) and — through the admin role — he is not an actor at all for students'
  fees. The analyst lists **roles** (Student, Parent, Admission Clerk, Accountant, Exam Section) plus **eSewa/Khalti
  as external systems.**

> ❌ **Common misconception:** *"Every person in the organisation is an actor, and the system itself is an actor."*
> ✅ **Correction:** "Actors are **ROLES OUTSIDE** the system that interact with it. The SIS is the **boundary,** never
> an actor; a person who never touches the SIS is not one."

> 🎯 **Exam-ready answer:** "Actors are found by identifying the roles of people and the external systems that interact
> with the system from outside its boundary. Use cases are found by asking what goal each actor wants to achieve. Each
> use case should be named verb + noun and represent one complete goal that delivers value to the actor — neither a
> single UI step nor the whole business."

> 🎙️ Speaker note: ~6 min. Good-vs-bad names table. Key terms: actor identification · role · external system · goal ·
> granularity · verb-noun naming.

**📊 Depth table — Good vs bad use-case names — and the fix**

| Bad name | Problem | Better name |
|---|---|---|
| Fee | Not a goal, no verb | Pay Fee Online |
| Click Pay button | A UI step, too small | Pay Fee Online |
| Manage College | Whole business, too big | Register Student / Publish Results … |
| Database update | Technical, not a user goal | Record Counter Payment |
| Mr Shrestha prints invoice | Names a person, not a role | Generate Fee Invoice (Accountant) |
| Exam | Ambiguous | Submit Exam Form / Approve Exam Form |
| Send data to eSewa | System-internal step | Part of Verify Payment with Gateway |

*ℹ️ Every bad name fails one of three tests — no verb, wrong size (a click or the whole business), or it names a person or a technical step instead of an actor's goal.*

#### ✏️ SOLVED PROBLEM 1 — Use-case diagram for the Model College SIS `[EXAMPLE]` `[~6 min]`

[SLIDE] **Use-case diagram for the Model College SIS**

**Problem.** Draw the use-case diagram. **Actors:** Student, Parent, Admission Clerk, Accountant, Exam
Section, eSewa/Khalti. **Goals:** register students, view dues & results, pay fees online or at the
counter, apply late fee when late, verify online payments, submit/approve exam forms (dues must be
checked), generate invoices, publish results.

**Steps.**
1. Draw the system boundary 'Model College SIS'; actors outside it (eSewa/Khalti as a «system» actor).
2. Student and Parent share portal goals → general actor 'Portal User' with actor generalization.
3. One oval per goal, verb + noun: Register Student, View Dues & Results, Pay Fee Online, Record Counter Payment, …
4. Associations: Clerk–Register Student; Portal User–View Dues, Pay Fee Online; Student–Submit Exam Form; Accountant–Generate Fee Invoice, Record Counter Payment; Exam Section–Approve Exam Form, Publish Results; eSewa/Khalti–Verify Payment.
5. Two ways to pay → general use case 'Pay Fee' with Pay Fee Online and Record Counter Payment as children.
6. Always-steps → «include»: Pay Fee Online → Verify Payment; Submit/Approve Exam Form → Check Dues.
7. Conditional step → «extend»: Apply Late Fee → Pay Fee Online [paid after due date].

**Worked answer.** The diagram has **6 actors, 12 use cases, 3 «include», 1 «extend», 1 use-case
generalization and 1 actor generalization.** Check: every use case has an actor or is included/extended;
arrows point the right way.

> 🖼️ Visual: `s45_usecase_sis.png` — **Model College SIS — use-case diagram.** A large rectangle labelled **"Model
> College SIS (system boundary)"** holds twelve ovals:
> - Left column: **Register Student, View Dues & Results, Pay Fee Online, Apply Late Fee, Submit Exam Form.**
> - Middle column: **Pay Fee, Verify Payment with Gateway, Check Dues.**
> - Right column: **Generate Fee Invoice, Record Counter Payment, Publish Results, Approve Exam Form.**
>
> **Actors on the left (outside the boundary):** **Admission Clerk** — line to Register Student. **Portal User** —
> lines to View Dues & Results and Pay Fee Online. Below Portal User, **Parent** and **Student**, each joined to
> Portal User by a generalization line with a hollow triangle at Portal User
> (actor generalization). **Student** also has its own line to Submit Exam Form.
> **Actors on the right:** **Accountant** — lines to Generate Fee Invoice and Record Counter Payment. **Exam Section**
> — lines to Publish Results and Approve Exam Form. **eSewa / Khalti** drawn as a box marked «system» — line to Verify
> Payment with Gateway.
> **Relationships inside the boundary:** Pay Fee Online and Record Counter Payment each have a hollow triangle
> pointing to **Pay Fee** (use-case generalization, labelled "generalization (use case)"). Dashed **«include»**
> arrows: Pay Fee Online → Verify Payment with Gateway; Submit Exam Form → Check Dues; Approve Exam Form → Check Dues.
> Dashed **«extend»** arrow: Apply Late Fee → Pay Fee Online, with the condition "[paid after due date]".
>
> Slide caption: "Include = always (base → part); extend = sometimes (extension → base); triangles = generalization."

> 🎙️ Speaker note: ~6 min. "6 actors" counts the six real roles/systems; Portal User is the general actor added in
> step 2 to avoid drawing two identical sets of lines. Point out that Check Dues has no actor line of its own — it is
> reached only through «include», which is allowed.

#### ✏️ SOLVED PROBLEM 2 — Use-case description: "Pay Fee Online" `[EXAMPLE]` `[~6 min]`

[SLIDE] **Use-case description — 'Pay Fee Online'**

**Problem.** Write a full use-case description for **Pay Fee Online** in the Model College SIS (primary
actor Student; eSewa/Khalti as supporting actors). Include stakeholders, trigger, preconditions, normal
flow, alternate/exceptional flows and postconditions. Rule: **late fee NPR 50/day after due date, max
NPR 1,000; receipts show BS dates.**

**Steps.**
1. Overview: name, ID, importance, primary actor, stakeholders & what each wants (the overview table below).
2. Trigger: student clicks 'Pay now' on an unpaid invoice (external). Preconditions: logged in; invoice unpaid.
3. Normal flow: list each user action and system response as numbered steps, ending with the receipt.
4. Alternate flows: 3a paid after due date → «extend» Apply Late Fee; 2a Khalti chosen instead of eSewa.
5. Exceptional flows: 5a gateway reports FAILED; 5b no callback in 15 min → status 'pending', accountant alerted.
6. Postconditions: Payment saved; invoice balance updated (0 if full); BS-dated receipt & SMS sent.

**Worked answer.** See the two description tables that follow. The normal flow's **steps 4–6 become the
«include» Verify Payment with Gateway;** **3a is the «extend» Apply Late Fee** — so the description and
the diagram agree.

**📊 Depth table — Pay Fee Online — overview, trigger, conditions**

| Field | Entry |
|---|---|
| Use case · ID · importance | Pay Fee Online · UC-07 · High |
| Primary actor / supporting | Student (or Parent) / eSewa or Khalti (external system) |
| Stakeholders & interests | Student: quick, safe payment + receipt · Accountant: ledger matches gateway · College: no fee leakage |
| Brief description | A student pays an outstanding fee invoice online and receives a BS-dated receipt |
| Trigger · type | Student clicks 'Pay now' on an unpaid invoice · external |
| Preconditions | Student is logged in; at least one invoice has balance > 0 |
| Postconditions | Payment recorded; invoice balance reduced (0 if full); receipt + SMS sent |
| Relationships | «include» Verify Payment with Gateway · «extend» Apply Late Fee · child of Pay Fee |

*ℹ️ This is the top half of a use-case description. Every field here was named in the template table of Concept 1.*

**📊 Depth table — Pay Fee Online — normal, alternate and exceptional flows**

| Step | Actor action / system response |
|---|---|
| 1 | Student opens 'My Dues'; system lists unpaid invoices with amounts and due dates |
| 2 | Student selects invoice INV-5521 and chooses eSewa (2a: chooses Khalti → same steps with Khalti) |
| 3 | System calculates amount due (3a: after due date → «extend» Apply Late Fee, NPR 50/day, max 1,000) |
| 4 | System redirects to eSewa with amount and invoice no. |
| 5 | Student confirms on eSewa with ID + MPIN; eSewa returns a reference id |
| 6 | System verifies the reference with eSewa («include» Verify Payment with Gateway) |
| 7 | System records Payment, updates invoice balance, shows BS-dated receipt, sends SMS |
| 5a | Exception: eSewa reports FAILED → show error, invoice unchanged, student may retry |
| 5b | Exception: no callback within 15 min → mark 'pending', alert accountant to reconcile |

*ℹ️ Steps 1–7 are the normal flow; 2a and 3a are alternate flows (written beside the step they branch from); 5a and 5b are exceptional flows. Step 3a is the «extend»; steps 4–6 (labelled at step 6) are the «include» — exactly as in the diagram.*

> 🎙️ Speaker note: ~6 min. Ask students to underline every step that is a SYSTEM response and circle every step that
> is a USER action — a good description alternates between the two.

#### 🛠 ACTIVITY — "Write one use case" `[ACTIVITY]` `[~5 min]`

[SLIDE] **A short description for 'Submit Exam Form'**

> **Run it:** In pairs write a SHORT description for **'Submit Exam Form':** primary actor, trigger, 2 preconditions,
> a 5-step normal flow, one alternate flow, one exceptional flow, postcondition. Mark where **Check Dues** is
> «include»d. Swap with another pair and check: is every step a user action or a system response?

> 🎙️ Speaker note: Expected answer — **Trigger:** student clicks 'Fill exam form'. **Pre:** logged in; exam-form
> window open. **Flow:** open form → tick subjects → submit → system checks dues («include» Check Dues) → form queued
> for exam section. **Alt:** back-paper subjects added. **Exception:** dues > 0 → form held, student told to pay.
> **Post:** form status Submitted.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** 'Apply Late Fee' runs only if payment is after the due date. Its relationship to Pay Fee Online is:
a) «include»  b) ✅ **«extend»**  c) generalization  d) association
*(Why: it adds steps only under a condition — the extension point "after due date".)*

**MCQ 2.** The «extend» arrow points:
a) from base to extension  b) ✅ **from extension to base**  c) both ways  d) to the actor
*(Why: the optional use case points at the base it extends.)*

**MCQ 3.** eSewa in the SIS use-case diagram is:
a) a use case  b) ✅ **an actor (external system)**  c) the system boundary  d) a class
*(Why: it is outside the SIS and exchanges data with it.)*

**MCQ 4.** Which section says what must be true BEFORE the use case starts?
a) trigger  b) ✅ **preconditions**  c) postconditions  d) normal flow
*(Why: the trigger starts the use case; preconditions must already hold when it does.)*

**Discussion prompt:** *Is 'Log In' a use case on its own? When would you model it with «include»?*

> 🎙️ Speaker note: Good answers note that logging in is rarely a goal by itself (nobody logs in just to log in) — it
> is usually a precondition, or an «include» shared by many use cases when its steps need to be described once.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** every SRS that Nepali software houses sign with clients — banks, colleges,
government — has a use-case section. It is the **contract of WHAT the system will do.** When a client
later says "but we expected it to handle failed payments", the analyst opens the use-case description
and points at exceptional flow 5a. Use cases protect both sides.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Use case = one actor goal;** its description holds trigger, pre/postconditions, normal + alternate/exceptional flows.
2. **Diagram:** actors outside, ovals inside a boundary; «include» always (base → part), «extend» sometimes (ext → base).
3. **Actors are roles or external systems;** use cases are verb + noun, one complete goal.

**Next session (S46):** structural models — CRC cards, class diagrams and object diagrams for the SIS.

---
---

# S46 — Structural Models: CRC Cards, Class Diagrams & Object Diagrams
**Lecture hour 6 of 8 (Unit 8) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"What must the SIS remember — and how are those things linked?"**

> **Deliver (≈2 min):** "The SIS must remember **thousands of students, courses, invoices and payments** — and how
> they are linked. **Can one student have two guardians? Does a payment survive if its invoice is deleted?** The
> structural model answers these questions **before any table is created.**"
>
> **Run a quick reaction (≈3 min):** Put the two questions to a vote. Most students will say "yes" to two guardians;
> the second splits the room. Tell them both answers are **business rules** that must be decided by the college, and
> that the class diagram is where each decision gets written down — "1..*" for the first, a filled diamond for the
> second. Land the agenda: **CRC cards & textual analysis → class notation → relationships & multiplicity → object
> diagrams → solved problems.**

> 🎙️ Speaker note: Students drew the E-R version of this model in Unit 5. Tell them up front that today's class
> diagram will contain the same eleven entities — the new things are operations, visibility, and the diamond/triangle
> symbols.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Finding Classes: Textual Analysis and CRC Cards `[THEORY]` `[~8 min]`

[SLIDE] **Nouns → classes, verbs → operations; CRC = knows / does / needs.**

> **Deliver:** Two techniques, used together. **Candidate classes are found by TEXTUAL ANALYSIS of use cases: nouns
> suggest classes or attributes, verbs suggest operations. A CRC card
> (Class–Responsibilities–Collaborators) then records, for each class, what it KNOWS and DOES and which other classes
> it needs.** Then the four rules of thumb:
> - **A common noun** ('invoice') → a class; **a noun describing another noun** ('due date') → an attribute.
> - **A doing verb** ('pays', 'submits') → an operation; **'has / consists of'** → a relationship.
> - **Knowing responsibilities** → attributes; **doing responsibilities** → operations.
> - **Collaborators** → associations on the class diagram. Cards are then **role-played** against use cases: students
>   hold the cards and "act out" Pay Fee Online to check every step can be done.
>
> Run the textual-analysis table on the SIS narrative before showing the cards.

> 🖼️ Visual: `s46_crc.png` — **CRC cards — Class · Responsibilities · Collaborators.** Two index-card shapes side by
> side, each split into a wide left column (Responsibilities — knows / does) and a narrow right column
> (Collaborators). **Card 1, Class: Student** — responsibilities: "Know studentId, name, dob, phone"; "Know own
> programme"; "Enrol in courses for a semester"; "Report total dues"; "Submit an exam form". Collaborators: Programme,
> Enrolment / Course, FeeInvoice, ExamForm. **Card 2, Class: FeeInvoice** — responsibilities: "Know invoiceNo,
> semester, amount, due date"; "Apply scholarship reduction"; "Add late fee (NPR 50/day, max 1,000)"; "Know balance
> after payments"; "Mark itself paid". Collaborators: Student, Payment. Caption: "Responsibilities → later become
> attributes & operations; collaborators → later become associations on the class diagram."

- 🇳🇵 **Local example (walk through it):** From the sentence **'A student pays an invoice; the system records the
  payment and updates the balance'**, the analyst underlines **student, invoice, payment, balance** (nouns) and
  **pays, records, updates** (verbs). **Balance describes invoice → attribute.** The **FeeInvoice CRC card** gets
  'know balance', 'mark itself paid' and collaborator **Payment.**

> ❌ **Common misconception:** *"Every noun becomes a class."*
> ✅ **Correction:** "Many nouns are **attributes** (due date), **actors outside the system**
> (accountant), or **synonyms** (fee, bill, invoice = one class). Textual analysis gives **CANDIDATES** that must be
> filtered."

> 🎯 **Exam-ready answer:** "Textual analysis examines use-case descriptions: common nouns suggest classes, descriptive
> nouns suggest attributes, and verbs suggest operations. A CRC card records a class's responsibilities — knowing (→
> attributes) and doing (→ operations) — and its collaborators
> (→ associations). Cards are role-played against use cases to check that each scenario can be carried out."

> 🎙️ Speaker note: ~8 min. Run the textual-analysis table on the SIS narrative. Key terms: textual analysis ·
> candidate class · CRC card · responsibility · collaborator · role-play.

**📊 Depth table — Textual analysis guidelines — applied to the SIS narrative**

| Word in the text | Usually becomes | SIS example |
|---|---|---|
| Common noun | Class | student, course, invoice, payment, exam form |
| Proper noun / specific thing | Object (instance) | Ram Gurung, IT242, INV-5521 |
| Noun describing another noun | Attribute | due date, phone, credit, semester |
| Doing verb | Operation | pays, submits, enrols, publishes |
| 'has', 'consists of', 'belongs to' | Association / aggregation / composition | programme has courses; invoice has payments |
| 'is a kind of' | Generalization | a student is a person |
| Adjective / rule | Constraint or state | 'overdue' invoice, 'accepted' form |

*ℹ️ The second row is a common trap: a proper noun (Ram Gurung, IT242) is an OBJECT, not a class. The last row previews S48 — words like "overdue" and "accepted" become states.*

**📊 Depth table — Parts of a CRC card — with the Student card**

| Part | Meaning | Student card |
|---|---|---|
| Class | Name of the class | Student |
| Responsibilities — knowing | What the class must remember | studentId, name, dob, phone, programme |
| Responsibilities — doing | What the class must do | enrol in courses, report dues, submit exam form |
| Collaborators | Other classes it works with | Programme, Enrolment/Course, FeeInvoice, ExamForm |
| Back of card (DWT) | Attributes & relationships detail | Associations, aggregation, generalization |

*ℹ️ The front of a CRC card is for the quick, informal session with users; the back (last row) is filled in later, as the class diagram takes shape.*

#### Concept 2 — Class Diagram Notation and Visibility `[THEORY]` `[~6 min]`

[SLIDE] **Three boxes: who · what it knows · what it does.**

> **Deliver:** Define it. **A CLASS DIAGRAM shows the classes of the system, their attributes and operations, and the
> relationships between them. Each class is a box with three compartments: name, attributes, operations. A VISIBILITY
> sign before each member shows who may use it.** Then the syntax:
> - **Attribute:** `visibility name : type`, e.g. `– dueDate : Date`. A **derived** attribute (computed from others)
>   starts with `/`.
> - **Operation:** `visibility name(parameters) : returnType`, e.g. `+ getAmountDue() : Money`.
> - **Visibility:** `+` public · `–` private · `#` protected (the class and its subclasses) · `~` package.
> - **Usual rule:** attributes private (–), operations public (+) — this is encapsulation from S41, written in notation.

> 🖼️ Visual: `s46_class_notation.png` — **Class diagram notation — one class box, six relationships.** On the left,
> the class **FeeInvoice** in three compartments: name; attributes `- invoiceNo : String`, `- amount : Money`, `-
> dueDate : Date`, `# balance : Money`; operations `+ getAmountDue() : Money`, `+ applyLateFee()`, `+ markPaid(amt :
> Money)`, `- recalcBalance()`. Pointers label the three parts "1. name compartment", "2. attributes", "3.
> operations"; below: "Visibility: + public - private # protected ~ package". On the right, a legend of six
> relationship lines with an SIS example each: **Association** (plain line) — "Student ——— Programme (structural
> link)"; **Aggregation (hollow ◇)** — "Programme ◇— Course (whole–part; part can live alone)"; **Composition (filled
> ◆)** — "FeeInvoice ◆— Payment (part dies with whole)"; **Generalization (hollow △)** — "Student —▷ Person (is-a;
> points to parent)"; **Dependency (dashed →)** — "FeeController - - → ESewaGateway (uses)"; **Multiplicity** — a line
> with "1" at one end and "0..*" at the other — "1 0..1 0..* 1..* (how many at that end)".

- 🇳🇵 **Local example (walk through it):** The **FeeInvoice** box lists **– invoiceNo, – amount, – dueDate** (private),
  **# balance** (protected, so a future **InstalmentInvoice** subclass can use it), and **+ getAmountDue(), +
  applyLateFee(), + markPaid(amt)** (public). **– recalcBalance()** is private: only the invoice itself calls it.

> ❌ **Common misconception:** *"Visibility is about which users can see the data on screen."*
> ✅ **Correction:** "It is about which **CLASSES** can access a member in the design/code. A private attribute can
> still be shown on a screen — **through a public method.**"

> 🎯 **Exam-ready answer:** "A class diagram is a structural model showing classes, their attributes and operations,
> and the relationships among them. Each class is drawn as a rectangle with name, attribute and operation
> compartments. Attributes are written 'visibility name : type' and operations 'visibility name(parameters) : return
> type', where visibility is + public, – private, # protected or ~ package."

> 🎙️ Speaker note: ~6 min. The right side of the image previews the relationships (Concept 3). Key terms: class
> diagram · compartment · attribute · operation · visibility · derived attribute.

**📊 Depth table — Visibility markers — who can see the member**

| Marker | Name | Accessible from | SIS example |
|---|---|---|---|
| + | Public | Any class | + getAmountDue() : Money |
| – | Private | Only the class itself | – amount : Money |
| # | Protected | The class and its subclasses | # name : String (in Person) |
| ~ | Package | Classes in the same package | ~ recalcLedger() |
| / | Derived (not visibility) | Value computed from others | / balance = amount – paid |

*ℹ️ The last row is not a visibility marker at all — "/" marks a derived attribute whose value is computed from others, so it never needs to be stored.*

#### Concept 3 — Relationships and Multiplicity `[THEORY]` `[~8 min]`

[SLIDE] **Hollow diamond = can leave. Filled diamond = dies together. Triangle = is-a.**

> **Deliver:** Define the family. **Classes are linked by ASSOCIATIONS (structural links), two special 'whole–part'
> associations — AGGREGATION and COMPOSITION — and GENERALIZATION (is-a). MULTIPLICITY at each end says how many
> objects may be linked.** Then:
> - **Association:** a plain line, often named ('belongs to ▸'). An **association class** holds data about the link
>   itself (Enrolment's semester and year belong to the Student–Course link, not to either class alone).
> - **Aggregation** (hollow ◇ at the whole): the part may exist alone — Programme ◇— Course ('offers').
> - **Composition** (filled ◆ at the whole): the part dies with the whole — FeeInvoice ◆— Payment.
> - **Multiplicity:** 1 · 0..1 · 0..* · 1..* — read from the far end ('a student has 1..* guardians').
>
> **Callback to Unit 5:** multiplicity is the **E-R cardinality** you already know, written with numbers instead of
> crow's feet.

- 🇳🇵 **Local example (walk through it):** Model College's rule **'a student may have more than one guardian'** becomes
  **1..*** at the Guardian end. **ENROLMENT** has its own data (semester, year), so it is an **ASSOCIATION CLASS** on
  the Student–Course many-to-many link — exactly the ENROLMENT relation of Unit 6. **Payment is composed into
  FeeInvoice:** no orphan payments.

> ❌ **Common misconception:** *"Aggregation and composition are the same — both are diamonds."*
> ✅ **Correction:** "**Composition** (filled) means the part **cannot exist without the whole** and is deleted with
> it. **Aggregation** (hollow) means the part **can exist alone** — a course record survives if a programme closes."

> 🎯 **Exam-ready answer:** "Associations are structural links between classes, labelled with multiplicities (1, 0..1,
> 0..*, 1..*) at each end. Aggregation (hollow diamond) is a whole–part relationship where parts can exist
> independently; composition (filled diamond) is a stronger whole–part where parts are owned and destroyed with the
> whole. Generalization (hollow triangle) shows inheritance. An association class stores attributes of a link; a
> reflexive association links a class to itself (Course prerequisite)."

> 🎙️ Speaker note: ~8 min. Callback: multiplicity = E-R cardinality from Unit 5. Key terms: association · multiplicity
> · aggregation · composition · generalization · association class.

**📊 Depth table — Association vs aggregation vs composition vs generalization**

| Dimension | Association | Aggregation | Composition | Generalization |
|---|---|---|---|---|
| Meaning | Objects are linked | Whole–part (shared) | Whole–part (owned) | Is-a kind of |
| Symbol | Plain line | Hollow ◇ at whole | Filled ◆ at whole | Hollow △ at parent |
| Part lives alone? | — | Yes | No — deleted with whole | — |
| Multiplicity? | Yes | Yes | Whole end is 1 | No |
| SIS example | Student — Programme | Programme ◇— Course | FeeInvoice ◆— Payment | Student —▷ Person |
| Test sentence | 'is linked to' | 'has, can share' | 'is made of, owns' | 'is a' |

*ℹ️ Use the "Test sentence" row in exams: say the sentence aloud with the two class names. "A fee invoice is made of payments" sounds right — composition. "A student is a person" — generalization.*

**📊 Depth table — Reading multiplicities in the SIS (match the Unit 5 E-R)**

| Association | Multiplicity | Read as | Consequence in the system |
|---|---|---|---|
| Student — Programme | 0..* — 1 | Each student in exactly 1 programme; a programme has 0..* students | programme_code is mandatory |
| Student — Guardian | 1 — 1..* | A student has ≥1 guardian; each guardian record belongs to 1 student | Admission can't finish without a guardian |
| Student — Course (Enrolment) | 0..* — 1..* | A student enrols in ≥1 course; a course has 0..* students | Enrolment holds semester & year |
| Student — FeeInvoice | 1 — 0..* | An invoice belongs to 1 student; a student has 0..* invoices | No invoice without a student |
| FeeInvoice ◆— Payment | 1 — 0..* | An invoice has 0..* payments (instalments) | Payments deleted with the invoice |
| Student — ExamForm | 1 — 0..* | One form per student per semester (many over time) | Form needs a student |
| Teacher — Course | 1 — 1..* | Each course has exactly 1 teacher; a teacher teaches ≥1 course | No course without a teacher |
| Teacher — Programme | 1 — 0..1 | A programme has 1 coordinator; a teacher coordinates ≤1 | Clear owner for each programme |
| Course — Course (prerequisite) | 0..* — 0..* | A course may need several; may be needed by several | Enrol only after passing (minGrade) |
| Marks — Student / Course / ExamType | 0..* — 1 each | One mark = 1 student × 1 course × 1 exam type | Internal & final marks kept apart |

*ℹ️ Every row has a "Consequence in the system" — a multiplicity is never just a number on a line; it is a rule the database and the screens must enforce. Each row matches the Unit 5 E-R cardinality for the same pair.*

#### Concept 4 — Object Diagrams `[THEORY]` `[~5 min]`

[SLIDE] **Class diagram = all possible worlds. Object diagram = one real moment.**

> **Deliver:** Define it. **An OBJECT DIAGRAM shows actual objects and the links between them at one moment — a
> snapshot of the class diagram with real values. Analysts use it to test a class diagram against concrete examples.**
> Then:
> - **Objects are drawn as 'name : Class',** underlined, with attribute **VALUES** (amount = 45000).
> - **Links are plain lines between objects; no multiplicities** (each link joins exactly two objects).
> - **If a real example can't be drawn, the class diagram is wrong** — e.g. a missing link.
> - **Useful for explaining a complex class diagram to users,** who understand "Ram, BIM, IT242" far more easily than
>   "Student 0..* — 1 Programme".
>
> Have students check the snapshot against the multiplicities: does every link fit?

> 🖼️ Visual: `s46_object_diagram.png` — **Object diagram — one real snapshot (Shrawan 2083) of the class diagram.**
> Six underlined object boxes with values: **ram : Student** (studentId = "MC1142", name = "Ram Gurung", dob =
> 2061-04-12 BS); **bim : Programme** (programmeCode = "BIM", years = 4); **e1 : Enrolment** (semester = 5, year =
> 2083); **it242 : Course** (courseCode = "IT242", credit = 3); **inv5521 : FeeInvoice** (invoiceNo = "INV-5521",
> amount = 45000, dueDate = 2083-05-15); **p901 : Payment** (amount = 45000, method = eSewa). Plain link lines: ram —
> bim; ram — e1 — it242; ram — inv5521; inv5521 — p901. Note: "Objects: underlined name : Class. Links: plain lines
> (NO multiplicities — each link joins exactly two objects)."

- 🇳🇵 **Local example (walk through it):** The analyst draws **ram : Student** linked to **bim : Programme**, **e1 :
  Enrolment** (semester 5, year 2083) → **it242 : Course**, and **inv5521 : FeeInvoice** (NPR 45,000) → **p901 :
  Payment** (eSewa). The accountant asks **'where does Ram's second, partial payment go?'** — a **second Payment
  object on the same invoice:** the 0..* holds.

> ❌ **Common misconception:** *"An object diagram is a class diagram drawn more neatly."*
> ✅ **Correction:** "It contains **no classes at all** — only specific objects with values. It is a **test case** for
> the class diagram, not a replacement for it."

> 🎯 **Exam-ready answer:** "An object diagram is a structural UML diagram showing a set of objects
> (instances, written 'name : Class' and underlined, with attribute values) and the links between them at a particular
> moment. It is a snapshot of the class diagram used to validate it with real examples and to explain it to users."

> 🎙️ Speaker note: ~5 min. Have students check the snapshot against the multiplicities. Key terms: object diagram ·
> instance · link · snapshot · attribute value.

**📊 Depth table — Class diagram vs object diagram**

| Dimension | Class diagram | Object diagram |
|---|---|---|
| Shows | Classes & relationships (types) | Objects & links (instances) |
| Values | Attribute names and types | Actual attribute values |
| Names | Student (bold) | ram : Student (underlined) |
| Lines | Associations with multiplicities | Links, no multiplicities |
| Time | Always true | True at one moment (Shrawan 2083) |
| Purpose | Design the structure | Test / explain it with real data |

*ℹ️ Compare this with the class-vs-object table of S41: an object diagram is simply a picture made entirely of objects, so every row of that earlier table applies here too.*

#### ✏️ SOLVED PROBLEM 1 — Identify classes, attributes and operations from the SIS narrative `[EXAMPLE]` `[~6 min]`

[SLIDE] **From narrative to classes**

**Problem.** Narrative: *'Each student, identified by student ID, belongs to one programme and enrols in
courses each semester. A student may have several guardians. The accountant issues a fee invoice per
semester with an amount and due date; the student pays it in one or more payments by cash, eSewa, Khalti
or bank. Students submit an exam form each semester, accepted only if dues are zero. A teacher teaches
each course and enters marks per exam type (internal, final).'*

**Steps.**
1. Underline common nouns: student, programme, course, semester, guardian, accountant, invoice, payment, exam form, teacher, marks.
2. Remove actors outside the system (accountant) and attribute-nouns (semester, amount, due date, ID) → candidate classes.
3. Classes: Student, Programme, Course, Guardian, FeeInvoice, Payment, ExamForm, Teacher, Marks, ExamType, + Enrolment (data about enrol).
4. Attributes from describing nouns: Student(studentId, name, dob, phone); FeeInvoice(invoiceNo, semester, amount, dueDate); Payment(paymentId, amount, method, paidOn); ExamForm(formId, semester, status).
5. Operations from verbs: enrol(), getDues(), submitExamForm(); applyLateFee(), markPaid(); process(); accept(), reject(); enterMarks().
6. Relationships from phrases: 'belongs to one' → 0..*—1; 'several guardians' → 1..*; 'one or more payments' → composition 1—0..*.

**Worked answer.** **11 classes — Student, Programme, Course, Enrolment, Guardian, Teacher, FeeInvoice,
Payment, ExamForm, Marks, ExamType** — the same entities as the Unit 5 E-R model, now with operations.
**Person** is added as an abstract superclass of Student and Teacher (shared name, phone, address,
login).

> 🎙️ Speaker note: ~6 min. Ask why "accountant" was removed even though she is a noun in the narrative — she is an
> actor who USES the SIS; the SIS does not need to store her as data for this scenario.

#### ✏️ SOLVED PROBLEM 2 — Class diagram for the Model College SIS `[EXAMPLE]` `[~6 min]`

[SLIDE] **The SIS class diagram — three parts**

**Problem.** Draw the class diagram for the classes found in Solved problem 1, with visibility,
multiplicities matching the CASE_BIBLE rules, generalization, aggregation/composition and an association
class.

**Steps.**
1. Generalization: abstract Person (italic) ← Student, Teacher (hollow triangles).
2. Programme 1 — 0..* Student ('enrols'); Programme 1 ◇— 1..* Course ('offers', aggregation); Teacher 1 — 0..1 Programme ('coordinates').
3. Teacher 1 — 1..* Course ('teaches'); Course 0..* — 0..* Course reflexive 'is prerequisite for' {minGrade}; Student 1 — 1..* Guardian.
4. Student 0..* — 1..* Course is many-to-many WITH data (semester, year) → association class Enrolment (dashed line).
5. Marks links Student, Course and ExamType (1 each, 0..* marks) — the ternary MARKS entity; Student 1 — 0..* FeeInvoice, 0..* ExamForm.
6. FeeInvoice 1 ◆— 0..* Payment (composition); add constraint note {accept() only if getDues() = 0}.
7. Check against an object diagram (Ram, INV-5521, p901) — every link fits a multiplicity.

**Worked answer.** The diagram is split over three images for legibility: **(1) people, programmes,
courses; (2) enrolment and marks; (3) fees, payments, exam forms.** Together they match the Unit 5 E-R
model and the Unit 6 relations one-to-one.

> 🖼️ Visual (diagram 1 of 3): `s46_sis_class_people.png` — **SIS class diagram (1 of 3) — people, programmes, courses.**
> - **Person** «abstract», name in italics: `# name : String`, `# phone : String`, `# address : String`; `+ login()`.
>   Below it, **Student** (`- studentId : String {PK}`, `- dob : Date`; `+ enrol(c : Course)`, `+ getDues() : Money`)
>   and **Teacher** (`- teacherId : String {PK}`, `- department : String`; `+ enterMarks()`) join into one hollow
>   generalization triangle at Person.
> - **Guardian** (`- guardianId {PK}`, `- name, phone`, `- relation : String`; empty operations) hangs below Student:
>   **Student 1 — 1..* Guardian**, labelled "has guardian ▾".
> - **Programme** (`- programmeCode {PK}`, `- name : String`, `- years : int`): **Programme 1 — 0..* Student**,
>   labelled "◂ enrols"; **Teacher 1 — 0..1 Programme**, labelled "◂ coordinates".
> - **Course** (`- courseCode {PK}`, `- title : String`, `- credit : int`, `- semester : int`): **Teacher 1 — 1..*
>   Course**, labelled "teaches ▾"; **Programme 1 ◇— 1..* Course** with the hollow diamond at Programme, labelled
>   "offers ▸".
> - A **reflexive** line leaves the bottom of Course and returns to it, **0..*** at both ends, labelled **"is
>   prerequisite for {minGrade}"**.
>
> Slide caption: "Person generalizes Student & Teacher; Programme ◇ Course aggregation; reflexive prerequisite on Course."

> 🖼️ Visual (diagram 2 of 3): `s46_sis_class_enrolment.png` — **SIS class diagram (2 of 3) — enrolment and marks.**
> - **Student** (`- studentId : String {PK}`, `- dob : Date`; `+ enrol(c : Course)`) on the left and **Course** (`-
>   courseCode {PK}`, `- title : String`, `- credit : int`) on the right, joined by an association **Student 0..* —
>   1..* Course**, labelled "enrols in ▸".
> - From the middle of that line a **dashed** line rises to the class **Enrolment** (`- semester : int`, `- year :
>   int`; `+ getGrade()`), labelled **"association class".**
> - Below, the class **Marks** (`- marks : decimal`; `+ isPass() : bool`) is linked to **Student (1 — 0..* Marks)**
>   and to **Course (1 — 0..* Marks)**, and downward to **ExamType** (`- examType {PK}`, `- name : String`, `- weight
>   : decimal`) with **0..* Marks — 1 ExamType.**
> - A note attached to Marks reads: "Marks = one mark for ONE student, in ONE course, for ONE exam type (internal,
>   pre-board, final …) = the ternary MARKS entity of Unit 5."
>
> Slide caption: "Enrolment = association class; Marks links Student, Course and ExamType (the ternary MARKS entity)."

> 🖼️ Visual (diagram 3 of 3): `s46_sis_class_fees.png` — **SIS class diagram (3 of 3) — fees, payments, exam forms.**
> - **Student** (`- studentId : String {PK}`, `- dob : Date`; `+ getDues() : Money`, `+ submitExamForm(sem)`) on the left.
> - **FeeInvoice** (`- invoiceNo : String {PK}`, `- semester : int`, `- amount : Money`, `- dueDate : Date`; `+
>   getAmountDue() : Money`, `+ applyLateFee()`, `+ applyScholarship(pct)`, `+ markPaid(amt)`): **Student 1 — 0..*
>   FeeInvoice**, labelled "billed ▸".
> - **Payment** (`- paymentId {PK}`, `- amount : Money`, `- method : {cash, eSewa, Khalti, bank}`, `- paidOn : Date
>   (BS on receipt)`; `+ process()`): **FeeInvoice 1 ◆— 0..* Payment** with the **filled diamond at FeeInvoice**
>   (composition).
> - **ExamForm** (`- formId {PK}`, `- semester : int`, `- status : FormStatus`; `+ submit()`, `+ accept()`, `+
>   reject(reason)`): **Student 1 — 0..* ExamForm**, labelled "submits ▸".
> - A UML **constraint note** (folded-corner box) attached to ExamForm by a dotted line: **"{ ExamForm. accept() only
>   if student.getDues() = 0 } { late fee ≤ NPR 1,000 }".**
>
> Slide caption: "Payment is composed into FeeInvoice; the business rule is shown as a UML constraint note."

> 🎙️ Speaker note: ~6 min. Payment keeps `method` as an attribute here (cash, eSewa, Khalti, bank) so it matches the
> Unit 5 E-R and Unit 6 PAYMENT relation exactly; the Payment subclasses of S42 were a design refinement for teaching
> polymorphism. Point at each multiplicity and ask which Unit 5 cardinality it matches.

#### 🛠 ACTIVITY — "Check the multiplicity" `[ACTIVITY]` `[~5 min]`

[SLIDE] **Write the multiplicity at BOTH ends — and decide: diamond or no diamond?**

> **Run it:** For each rule, write the multiplicity at **BOTH** ends: **(a)** each course is taught by exactly one
> teacher; a teacher teaches one or more courses. **(b)** each exam form belongs to exactly one student. **(c)** a
> scholarship may apply to an invoice or not. **(d)** Diamond or no diamond? Programme–Course; FeeInvoice–Payment;
> Student–Guardian.

> 🎙️ Speaker note: Expected answer — (a) **Teacher 1 — 1..* Course;** (b) **Student 1 — 0..* ExamForm;** (c)
> **Scholarship 0..1 at the invoice's end;** (d) **Programme ◇ Course** (aggregation, a course record can outlive a
> programme), **FeeInvoice ◆ Payment** (composition), **Student — Guardian plain association** (a guardian is not part
> of a student).

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** A filled diamond at FeeInvoice on the FeeInvoice–Payment line means:
a) aggregation  b) ✅ **composition — payments are deleted with the invoice**  c) inheritance  d) dependency
*(Why: a filled diamond at the whole marks composition; the parts cannot outlive it.)*

**MCQ 2.** '– amount : Money' means amount is:
a) public  b) ✅ **private**  c) protected  d) derived
*(Why: the minus sign is the private visibility marker.)*

**MCQ 3.** Data about the Student–Course link (semester, year) belongs in:
a) Student  b) Course  c) ✅ **an association class (Enrolment)**  d) an object diagram
*(Why: the values describe the link, not either class alone — like the Unit 6 ENROLMENT relation.)*

**MCQ 4.** In textual analysis, a doing verb usually becomes:
a) a class  b) an attribute  c) ✅ **an operation**  d) an actor
*(Why: nouns suggest classes and attributes; doing verbs suggest operations.)*

**Discussion prompt:** *Should Guardian inherit from Person? What would change in the diagram?*

> 🎙️ Speaker note: A good answer: it could — a guardian IS a person with a name and phone — so Guardian would become a
> third subclass under Person and lose its own name/phone attributes. Whether to do it depends on whether guardians
> ever log in (parent portal) and need login().

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** the SIS class diagram is what Fewa Tech's Laravel developers turn into
**Eloquent models** — and what the Unit 6 relations already store. **Get the multiplicities wrong and the
database is wrong:** a "1" where the college needed "1..*" means the second guardian simply cannot be
saved, and nobody notices until admission day.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Find classes by textual analysis** (nouns → classes/attributes, verbs → operations) and record them on CRC cards.
2. **Class box = name · attributes · operations** with visibility (+ – # ~); multiplicities 1, 0..1, 0..*, 1..*.
3. **Association, aggregation (◇), composition (◆), generalization (△), association class;** object diagram = snapshot.

**Next session (S47):** behavioral models — sequence and communication diagrams for 'Pay Fee via eSewa', and CRUDE
analysis.

---
---

# S47 — Behavioral Models I: Sequence & Communication Diagrams, CRUDE Analysis
**Lecture hour 7 of 8 (Unit 8) · 50 minutes**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"A dozen messages in two seconds — which ones, in what order?"**

> **Deliver (≈2 min):** "Ram clicks **'Pay with eSewa'.** In two seconds the fee page, a controller, his invoice,
> eSewa's servers and a new payment object exchange **about a dozen messages** — and if eSewa says **FAILED,** a
> different set. **Which objects talk, in what order, and what happens on failure?**"
>
> **Run a quick reaction (≈3 min):** Ask students to call out what must happen between "click" and "receipt". Write
> their steps down the board in the order they say them (find the invoice, work out the amount, go to eSewa, come
> back, check it is real, save the payment, show a receipt). Then draw a vertical line next to each object they
> mentioned — the board already looks like a sequence diagram. Land the agenda: **sequence diagrams & fragments →
> solved problem → communication diagrams → CRUDE matrix.**

> 🎙️ Speaker note: Leave the students' list on the board; the solved problem's twelve messages will map onto it almost
> exactly.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Sequence Diagrams `[THEORY]` `[~8 min]`

[SLIDE] **Across = who. Down = when. Arrows = messages (each one is an operation).**

> **Deliver:** Define it. **A SEQUENCE DIAGRAM shows the objects taking part in ONE scenario of a use case and the
> messages they exchange, in time order from top to bottom. It turns a use-case description's steps into concrete
> messages — and each message must be an operation of the receiving class.** Then the notation in four lines:
> - **Lifeline** = an object box (or an actor) with a dashed line down; **time runs down the page.**
> - **Activation bar** = a thin rectangle on the lifeline while the object is busy executing.
> - **Synchronous message** = solid line, **filled** arrowhead (the sender waits); **return** = dashed line, **open**
>   arrowhead.
> - **A «create» message** makes a new object (its box starts lower down the page); **combined fragments** (alt, opt,
>   loop) show branches and repeats.
>
> Notation table first, then the fragments table, then the worked eSewa diagram.

- 🇳🇵 **Local example (walk through it):** While drawing **'Pay Fee via eSewa'**, the analyst writes **message 10:
  markPaid(amt)** from FeeController to FeeInvoice. She checks the class diagram: FeeInvoice already has **+
  markPaid(amt)**. **Message 8: verify(refId, amt)** needs an eSewa gateway class — **missing,** so an
  **ESewaGateway** class is added. **The sequence diagram corrected the class diagram.**

> ❌ **Common misconception:** *"A sequence diagram shows the whole system's behaviour."*
> ✅ **Correction:** "One sequence diagram shows **ONE scenario of ONE use case.** Pay Fee Online needs a diagram for
> the normal flow and fragments (or extra diagrams) for its exceptions."

> 🎯 **Exam-ready answer:** "A sequence diagram is a behavioral (interaction) diagram that shows the objects
> participating in a scenario and the messages exchanged between them in time order. It uses actors and object
> lifelines, activation bars, synchronous, return and create messages, and combined fragments such as alt, opt and
> loop. Every message must correspond to an operation of the receiving class."

> 🎙️ Speaker note: ~8 min. Notation table, then the worked eSewa diagram. Key terms: sequence diagram · lifeline ·
> activation · synchronous message · return · «create» · combined fragment · alt / opt / loop.

**📊 Depth table — Sequence diagram notation**

| Element | Drawn as | Meaning | SIS example |
|---|---|---|---|
| Actor | Stick figure + lifeline | Human or system starting the scenario | :Student |
| Object lifeline | Box 'name : Class' + dashed line | An object taking part | :FeeController |
| Activation bar | Thin rectangle on lifeline | Object is executing | FeeInvoice during getAmountDue() |
| Synchronous message | Solid line, filled arrow | Call; sender waits | 3: getAmountDue() |
| Return message | Dashed line, open arrow | Reply / result | NPR 45,450 |
| Create message | Dashed «create» arrow to a new box | New object made | 9: «create» Payment |
| Combined fragment | Frame with operator (alt, opt, loop) | Branch / option / repeat | alt [VERIFIED] / [FAILED] |

*ℹ️ The two arrowheads are the most-confused detail: filled arrowhead on a solid line = a call; open arrowhead on a dashed line = a reply. Message numbers (3:, 9:) let readers refer to steps.*

**📊 Depth table — Combined fragments — operators you need**

| Operator | Meaning | SIS example | Use-case link |
|---|---|---|---|
| alt | Alternatives: exactly one guarded region runs | [VERIFIED] record payment / [FAILED] show error | Normal vs exceptional flow |
| opt | Optional: region runs only if guard true | [after due date] applyLateFee() | «extend» Apply Late Fee |
| loop | Repeat while guard true | loop [for each unpaid invoice] getAmountDue() | 'For each…' step |
| par | Regions run in parallel | Send SMS ∥ update ledger | Fork/join in activity |
| ref | Refers to another sequence diagram | ref: Verify Payment with Gateway | «include» |

*ℹ️ The last column links every fragment back to the functional models: alt = exceptional flow, opt = «extend», ref = «include», par = fork/join. The behavioral view is the functional view seen from inside.*

#### ✏️ SOLVED PROBLEM — Sequence diagram: "Pay Fee via eSewa" `[EXAMPLE]` `[~6 min]`

[SLIDE] **Sequence diagram — 'Pay Fee via eSewa'**

**Problem.** Draw the sequence diagram for the normal flow of **Pay Fee Online** when the student pays
invoice **INV-5521** by eSewa, including what happens if eSewa verification **fails.** Use the classes
from S46.

**Steps.**
1. Pick participants from the use case + classes: :Student (actor), :FeePage, :FeeController, inv5521 : FeeInvoice, eSewa «system».
2. Order from the description: 1 selectInvoice → 2 startPayment → 3 getAmountDue (return NPR 45,450 incl. late fee).
3. 4 redirect(amt, pid) to eSewa → 5 eSewa shows its login page → 6 student confirms with ID + MPIN.
4. 7 eSewa callback(refId, status) → 8 controller verify(refId, amt) → return VERIFIED / FAILED.
5. alt [VERIFIED]: 9 «create» p901 : Payment → 10 markPaid(amt) → 11 showReceipt(BS date) → receipt to student.
6. alt [FAILED]: 12 showError('not verified'); invoice untouched.
7. Check: every message is an operation on the receiver's class (add missing ones); activation bars where busy.

**Worked answer.** The diagram has **6 lifelines, 12 numbered messages, 3 returns, one «create» and one
alt fragment.** Messages **3 and 10** confirm FeeInvoice's **getAmountDue()** and **markPaid();**
message **9** confirms the **FeeInvoice ◆ Payment** composition.

> 🖼️ Visual: `s47_sequence_esewa.png` — **Sequence diagram — "Pay Fee via eSewa" (time runs DOWN the page).**
> Lifelines from left to right: **:Student** (stick-figure actor), **:FeePage**, **:FeeController**, **inv5521 :
> FeeInvoice**, **eSewa «system»** (amber box), and — created part-way down — **p901 : Payment.** Messages from top to
> bottom (solid line + filled arrowhead unless marked as a return, dashed + open):
> 1. Student → FeePage: **1: selectInvoice("INV-5521")**
> 2. FeePage → FeeController: **2: startPayment(inv)**
> 3. FeeController → inv5521: **3: getAmountDue()**; return (dashed) inv5521 → FeeController: **"NPR 45,450 (incl.
>    late fee)"**
> 4. FeeController → eSewa: **4: redirect(amt, pid=INV-5521)**
> 5. eSewa → Student (dashed): **5: show eSewa login & confirm page**
> 6. Student → eSewa: **6: enter eSewa ID + MPIN, confirm**
> 7. eSewa → FeeController: **7: callback(refId, status=OK)**
> 8. FeeController → eSewa: **8: verify(refId, amt)**; return (dashed) eSewa → FeeController: **"VERIFIED / FAILED"**
>
> Then a rectangular **alt** frame spans the lower part of the diagram, divided by a dashed line into two regions:
> - **[VERIFIED]** (upper region): **9: «create»(inv, amt, eSewa)** — a dashed arrow from FeeController to the new box
>   **p901 : Payment**, whose lifeline starts at that point; **10: markPaid(amt)** FeeController → inv5521; **11:
>   showReceipt(BS date)** FeeController → FeePage; return (dashed) FeePage → Student: **"receipt"**.
> - **[FAILED]** (lower region): **12: showError("not verified")** FeeController → FeePage.
>
> Activation bars: FeePage and FeeController are busy for almost the whole scenario; inv5521 is active briefly at
> message 3 and again at message 10; eSewa is active at message 4 and again at message 8.
>
> Slide caption: "Solid filled arrows = calls; dashed open arrows = returns / «create»; the alt frame = normal vs
> exceptional flow."

> 🎙️ Speaker note: ~6 min. Compare with the students' list on the board from the hook. Point out that exceptional flow
> 5a of the use-case description is the [FAILED] region of the alt frame — the functional and behavioral models tell
> the same story.

#### Concept 2 — Communication Diagrams `[THEORY]` `[~6 min]`

[SLIDE] **Sequence = timeline. Communication = network map of the same calls.**

> **Deliver:** Define it. **A COMMUNICATION DIAGRAM shows the same messages as a sequence diagram, but laid out as a
> network: objects connected by LINKS, with numbered messages written along the links. It emphasises WHO collaborates
> with whom; sequence diagrams emphasise WHEN.** Then:
> - **Objects are placed freely;** a **link** means the two objects can send messages (it is an instance of an
>   association).
> - **Messages are numbered** (1, 2, 3 … or 1.1, 1.2 for nesting) with a small arrow showing direction.
> - **Time order is only in the numbers** — so it is harder to read for long scenarios.
> - **Good for spotting objects with too many links** (a "god class" that does everything).
>
> Show the two pictures side by side and let students find message 10 in both.

> 🖼️ Visual: `s47_communication.png` — **Communication diagram — same "Pay Fee via eSewa" scenario, drawn as a
> network.** Objects placed as a network: the actor **:Student** on the left; **:FeePage** to its right;
> **:FeeController** in the centre; **inv5521 : FeeInvoice** above the controller; **p901 : Payment** to the right of
> the controller; **eSewa «system»** below. Links (plain lines) join Student — FeePage, FeePage — FeeController,
> FeeController — inv5521, FeeController — p901, Student — eSewa, and FeeController — eSewa. Messages written along
> the links: on Student—FeePage "1: selectInvoice() →" and "← receipt"; on FeePage—FeeController "2: startPayment() →"
> and "← 11: showReceipt()", "← 12: showError()"; on FeeController—inv5521 "↑ 3: getAmountDue()" and "↑ 10:
> markPaid(amt)"; on FeeController—p901 "9: «create» →"; on Student—eSewa "5: login page (eSewa → Student)" and "6:
> confirm MPIN (Student → eSewa)"; on FeeController—eSewa "4: redirect(amt) (Controller → eSewa)", "7: callback(refId)
> (eSewa → Controller)", "8: verify(refId) (Controller → eSewa)". Caption: "Same messages, same numbers as the
> sequence diagram — but laid out by WHO TALKS TO WHOM (links), not by time."

- 🇳🇵 **Local example (walk through it):** Drawn as a communication diagram, Pay Fee via eSewa shows **:FeeController
  linked to five objects** — the FeePage, the invoice, eSewa, the new Payment and (indirectly) the student. The
  analyst sees the **controller is the hub;** that is fine for a controller, but **if FeeInvoice had five links it
  would signal a badly split class.**

> ❌ **Common misconception:** *"A communication diagram shows data flow like a DFD."*
> ✅ **Correction:** "It shows **MESSAGES (operation calls) between OBJECTS over links,** with an order. A DFD shows
> data moving between processes and stores with no order and no objects."

> 🎯 **Exam-ready answer:** "A communication diagram is a UML interaction diagram showing the objects that participate
> in a scenario, the links between them, and the numbered messages sent along those links. It carries the same
> information as a sequence diagram but emphasises the structural organisation of collaborating objects rather than
> time ordering."

> 🎙️ Speaker note: ~6 min. Compare the two pictures side by side. Key terms: communication diagram · link · message
> numbering · collaboration · interaction diagram.

**📊 Depth table — Sequence vs communication diagram**

| Dimension | Sequence diagram | Communication diagram |
|---|---|---|
| Emphasis | Time order of messages | Links between objects |
| Layout | Lifelines across the top, time downward | Objects anywhere, joined by links |
| Message order shown by | Vertical position (+ numbers) | Numbers only |
| Fragments (alt, loop) | Yes, as frames | Not drawn — use guards on messages |
| Best for | Long or branching scenarios | Seeing collaboration structure |
| Same information? | Yes — UML tools convert one to the other | Yes |

*ℹ️ Same information, two layouts. Choose the sequence diagram when order and branches matter (most exam questions); choose the communication diagram when you want to see which objects are coupled.*

#### Concept 3 — CRUDE Analysis `[THEORY]` `[~6 min]`

[SLIDE] **CRUDE = who Creates, Reads, Updates, Deletes, Executes what.**

> **Deliver:** Define it. **CRUDE analysis builds a matrix of USE CASES against CLASSES and marks how each use case
> uses each class: C = Create, R = Read, U = Update, D = Delete, E = Execute (runs an operation). It checks that the
> behavioral and structural models agree.** Then the four things the matrix reveals:
> - **A class nobody Creates is suspicious** — where do its objects come from?
> - **A use case that touches no class** probably has missing steps or messages.
> - **Many C/U/D letters in one cell or row** → a candidate for a **state machine** (S48).
> - **It also reveals which classes collaborate** — useful when drawing sequence diagrams.
>
> Walk the matrix row by row, asking "which messages in the sequence diagram justify this letter?"

- 🇳🇵 **Local example (walk through it):** Filling the SIS matrix, the analyst finds that **no use case ever Deletes a
  Payment** and **no use case Creates a Guardian.** The second is a **gap:** Register Student must also create
  Guardian objects. The **FeeInvoice** column has **U in three use cases** — a clear hint that the invoice has a **life
  cycle worth a state machine.**

> ❌ **Common misconception:** *"CRUDE is a database checklist only."*
> ✅ **Correction:** "It cross-checks the **WHOLE OO model:** use cases (functional), classes (structural) and messages
> (behavioral). The **E for Execute** has no database meaning at all."

> 🎯 **Exam-ready answer:** "CRUDE analysis is a behavioral-modelling technique that builds a matrix of use cases (or
> classes) against classes, marking whether each use case Creates, Reads, Updates, Deletes or Executes operations of
> each class. It identifies collaborations, finds missing or unused classes and operations, and highlights classes
> with complex life cycles that need state machines."

> 🎙️ Speaker note: ~6 min. Walk the matrix row by row. Key terms: CRUDE matrix · create · read · update · delete ·
> execute · model cross-check.

**📊 Depth table — CRUDE matrix — SIS use cases × classes**

| Use case | Student | FeeInvoice | Payment | ExamForm |
|---|---|---|---|---|
| Register Student | C | — | — | — |
| Generate Fee Invoice | R | C | — | — |
| Pay Fee Online | R | R U E | C | — |
| Record Counter Payment | R | R U E | C | — |
| Apply Late Fee | — | U E | — | — |
| Submit Exam Form | R E | R | — | C |
| Approve Exam Form | R | R | — | R U E |
| View Dues & Results | R | R | R | R |

*ℹ️ FeeInvoice and ExamForm are Updated by several use cases → each gets a state machine in S48. Read down the FeeInvoice column: it is Read by almost every use case and Updated/Executed by Pay Fee Online, Record Counter Payment and Apply Late Fee — a busy life cycle. Note too that no row has a D: deletions are deliberately not part of normal SIS use cases, and no row Creates a Guardian — the gap found in the example above.*

#### 🛠 ACTIVITY — "Sequence a use case" `[ACTIVITY]` `[~5 min]`

[SLIDE] **A sequence diagram for 'Submit Exam Form' — with an alt fragment**

> **Run it:** In pairs, draw a sequence diagram for **'Submit Exam Form'** (normal flow). Participants: **:Student,
> :ExamFormPage, :ExamController, ram : Student, f77 : ExamForm.** Include: **«create» ExamForm,** a call to
> **getDues(),** and **alt [dues = 0] / [dues > 0].** Check every message against the class diagram's operations.

> 🎙️ Speaker note: Expected answer — **1 open() → 2 submit(subjects) → 3 ram.getDues() → return amount → 4 «create»
> f77 : ExamForm → alt [dues = 0]: 5 f77.submit() → status Submitted, confirmation shown; [dues > 0]: 6
> showMessage('clear NPR … first').** Ops needed: **Student.getDues(), ExamForm.submit()** — both exist on the S46
> class diagram.

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** In a sequence diagram, time runs:
a) left to right  b) ✅ **top to bottom**  c) along links  d) not shown
*(Why: lifelines run down the page; a lower message happens later.)*

**MCQ 2.** The frame showing [VERIFIED] vs [FAILED] is the operator:
a) loop  b) opt  c) ✅ **alt**  d) par
*(Why: alt holds alternatives — exactly one guarded region runs.)*

**MCQ 3.** A diagram showing objects joined by links with numbered messages is a:
a) sequence diagram  b) ✅ **communication diagram**  c) object diagram  d) activity diagram
*(Why: links + message numbers is the communication layout; an object diagram has links but no messages.)*

**MCQ 4.** In CRUDE, the letter E stands for:
a) Edit  b) Enter  c) ✅ **Execute (runs an operation)**  d) Exception
*(Why: E marks a use case that runs one of the class's operations, beyond plain database actions.)*

**Discussion prompt:** *A message in your sequence diagram has no matching operation in the class diagram. Which model
is wrong?*

> 🎙️ Speaker note: Good answers: either could be — if the message is genuinely needed, the class diagram is missing an
> operation (add it, as with ESewaGateway); if not, the sequence diagram is wrong. The point is that the two models
> must be made to agree.

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** payment-gateway integration (**eSewa, Khalti, Fonepay, ConnectIPS**) is
documented by the gateways themselves as **sequence diagrams** — reading and drawing them is a real job
skill in Nepal's fintech boom. The first task given to many junior developers is "integrate the gateway";
the first thing they open is the gateway's sequence diagram.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **Sequence diagram:** lifelines, activation bars, call/return/create messages, alt/opt/loop — one scenario, time downward.
2. **Communication diagram:** same messages, numbered on links between objects — collaboration, not time.
3. **CRUDE matrix:** use cases × classes (C R U D E) — cross-checks functional, structural and behavioral models.

**Next session (S48):** behavioral state machines for EXAM_FORM and FEE_INVOICE, and the course finale: how every
model connects.

---
---

# S48 — Behavioral State Machines + How All the Models Connect (Course Finale)
**Lecture hour 8 of 8 (Unit 8) · 50 minutes · the last session of IT 242**

### 🎯 OPENING — Hook `[~5 min]`

[SLIDE] **"Objects have lives. Today we draw them — and then join every model of the course."**

> **Deliver (≈2 min):** "Ram's exam form is not just 'saved'. It starts as a **Draft,** becomes **Submitted,** is
> checked for dues, and ends **Accepted** or **Rejected** — and a rejected form may go back to Draft before the
> deadline. His fee invoice is **Issued,** may become **Overdue,** **PartiallyPaid,** then **Paid.** Objects have
> lives. Today we draw them — and then join every model of the course."
>
> **Run a quick reaction (≈3 min):** Ask: **"Can a student edit an exam form after the exam section has accepted
> it?"** Most say no. Ask: "Where in the SIS is that rule written down?" Nobody can point to a diagram yet — the use
> cases, the class diagram and the sequence diagrams all assume it but none states it. Land the agenda: **state
> machines → two solved problems → models connect (DFD/E-R vs UML) → course recap.**

> 🎙️ Speaker note: This is the final session. Budget the time so the course recap table gets at least four minutes —
> students should leave with the whole course in view, not only state machines.

---

### 📚 CONTENT `[~35 min]`

#### Concept 1 — Behavioral State Machines `[THEORY]` `[~8 min]`

[SLIDE] **State = where it is · event = what happens · guard = only if · action = what it does.**

> **Deliver:** Define it. **A BEHAVIORAL STATE MACHINE shows the different STATES one object passes through during its
> life, the EVENTS that cause TRANSITIONS between states, and the GUARDS and ACTIONS on those transitions. Draw one
> for each class whose objects follow rules that depend on their current status.** Then:
> - **State** = a rounded rectangle (Draft, Submitted); it may list **entry / do / exit** activities — what happens on
>   entering, while inside, and on leaving.
> - **Transition** = an arrow labelled **event [guard] / action**, e.g. `submit() [form complete]`. Read it aloud as
>   "when *event* happens, if *guard* is true, do *action* and move".
> - **Initial pseudo-state ●** and **final state ◉;** a **self-transition** leaves and re-enters the same state.
> - **Good candidates:** classes with a **status attribute** and **many U's in the CRUDE matrix** — the S47 matrix
>   already pointed at FeeInvoice and ExamForm.

- 🇳🇵 **Local example (walk through it):** The exam section asks: **'Can a student edit a form after we accept it?'**
  The ExamForm state machine answers: **edit() is a valid event only in Draft** (and from Rejected back to Draft
  before the deadline). **In Accepted there is no edit transition** — so the developers **disable the Edit button for
  accepted forms.**

> ❌ **Common misconception:** *"Every class needs a state machine."*
> ✅ **Correction:** "Only classes whose **behaviour depends on their status.** Course or Programme objects just exist;
> a state machine for them adds work and no information."

> 🎯 **Exam-ready answer:** "A behavioral state machine models the dynamic behaviour of a single class's objects over
> their lifetime: the states an object can be in (rounded rectangles, with entry/do/exit activities), the events that
> trigger transitions between them, the guard conditions that must be true, and the actions performed, from an initial
> to a final state. It is drawn for classes with complex, status-dependent behaviour."

> 🎙️ Speaker note: ~8 min. Notation table, then the two worked machines. Key terms: state machine · state · event ·
> transition · guard · action · entry/do/exit · initial / final state.

**📊 Depth table — State machine notation — with EXAM_FORM examples**

| Element | Drawn as | Meaning | EXAM_FORM example |
|---|---|---|---|
| State | Rounded rectangle | A condition the object is in | Submitted |
| Initial / final | ● / ◉ | Start / end of the object's life | ● → Draft;  Accepted → ◉ |
| Event | Name on the arrow | Something that happens | submit() |
| Guard | [condition] | Transition fires only if true | [dues = 0] |
| Action | / action | Done during the transition | / notify exam section |
| Entry / do / exit | Inside the state box | Activity on entering / while in / leaving | entry / issue admit card |
| Self-transition | Arrow back to the same state | Event handled without leaving | dayPassed / lateFee += 50 |

*ℹ️ Learn the label pattern from this table: event [guard] / action. Any part may be missing — an arrow with only a guard fires automatically when the guard becomes true.*

**📊 Depth table — State machine vs activity diagram**

| Dimension | State machine | Activity diagram |
|---|---|---|
| Focus | Life of ONE object | Flow of a whole process / use case |
| Boxes are | States (conditions the object is in) | Actions (work being done) |
| Arrows are | Transitions triggered by events | Control flow when an action ends |
| Who is involved | One class's objects | Many actors (swimlanes) |
| Model family | Behavioral | Functional |
| SIS example | EXAM_FORM: Draft → … → Accepted | Exam-form week across 4 departments |

*ℹ️ The two are easy to confuse because both use rounded boxes. Ask: is the box something the object IS (a state) or something someone DOES (an action)?*

**📊 Depth table — Which objects deserve a state machine?**

| Object | States (example) | Needs one? | Why / consequence if missing |
|---|---|---|---|
| ExamForm (SIS) | Draft, Submitted, FeeCheck, Accepted, Rejected | Yes | Edits after acceptance must be blocked |
| FeeInvoice (SIS) | Issued, PartiallyPaid, Overdue, Paid | Yes | Late fee must stop at Paid |
| Course (SIS) | (just exists) | No | No status rules — class diagram is enough |
| eSewa transaction | Initiated, Pending, Completed, Failed, Refunded | Yes | Double-crediting if states unclear |
| Daraz order | Placed, Packed, Shipped, Delivered, Returned | Yes | Return allowed only after delivery |
| Programme (SIS) | (just exists) | No | Rarely changes; no lifecycle rules |
| Citizenship application | Submitted, Verified, Approved, Issued | Yes | Each office acts only in its state |

*ℹ️ The "No" rows matter as much as the "Yes" rows: Course and Programme have no status rules, so drawing a state machine for them would be wasted effort.*

#### ✏️ SOLVED PROBLEM 1 — State machine: EXAM_FORM `[EXAMPLE]` `[~5 min]`

[SLIDE] **State machine — EXAM_FORM**

**Problem.** Draw the state machine for an EXAM_FORM object in the Model College SIS: a student drafts
the form and submits it; the SIS checks dues; with zero dues the form is accepted and an admit card
issued; otherwise it is rejected with an SMS. A rejected form may be edited and resubmitted before the
deadline; after the deadline it is closed.

**Steps.**
1. List the statuses the form can have → states: Draft, Submitted, FeeCheck, Accepted, Rejected.
2. Initial → Draft (do / edit subjects). Event submit() → Submitted (entry / timestamp).
3. Submitted → FeeCheck automatically when [form complete] (do / compute dues).
4. FeeCheck → Accepted on [dues = 0] / notify exam section; Accepted: entry / issue admit card.
5. FeeCheck → Rejected on [dues > 0]; Rejected: entry / SMS reason.
6. Rejected → Draft on edit() [before deadline]; Rejected → final on 'deadline passed'; Accepted → final.
7. Check: guards on FeeCheck's two exits don't overlap; no edit transition out of Accepted.

**Worked answer.** **Five states, eight transitions, two guarded exits from FeeCheck.** The guard
**[dues = 0]** is exactly the CASE_BIBLE rule **'dues must be zero before an exam form is accepted'** —
the same rule as the activity diagram's decision and the class diagram's constraint note.

> 🖼️ Visual: `s48_state_examform.png` — **Behavioral state machine — one EXAM_FORM object's life.** Reading left to right:
> 1. Initial node ● → state **Draft** (inner compartment "do / edit subjects").
> 2. Draft → **Submitted** (entry / timestamp) on the transition labelled **submit()**.
> 3. Submitted → **FeeCheck** (do / compute dues) on the transition labelled **[form complete]**.
> 4. Two exits from FeeCheck: up to **Accepted** (green; entry / issue admit card) labelled **[dues = 0] / notify exam
>    section**; down to **Rejected** (red; entry / SMS reason) labelled **[dues > 0]**.
> 5. From Rejected, a long arrow runs along the bottom of the diagram back to Draft, labelled **edit() [before
>    deadline] — student pays dues, fixes form, resubmits**.
> 6. Accepted → final state ◉; Rejected → the same final state, labelled **deadline passed**.
>
> Caption: "Rounded box = state · arrow = transition labelled event [guard] / action · ● start · ◉ end. Rule from the
> case: dues must be zero before acceptance." Slide caption: "Transitions read event [guard] / action. Accepted has no
> 'edit' exit — the rule the developers must enforce."

> 🎙️ Speaker note: ~5 min. Count the eight transitions with the class, including the arrow from the initial node. Ask
> what would happen if someone drew an edit() arrow from Accepted back to Draft — an accepted student could quietly
> change subjects after admit cards are printed.

#### ✏️ SOLVED PROBLEM 2 — State machine: FEE_INVOICE `[EXAMPLE]` `[~5 min]`

[SLIDE] **State machine — FEE_INVOICE**

**Problem.** Draw the state machine for a FEE_INVOICE: issued with a due date (SMS sent); scholarships
can reduce it while issued; it may be paid in full, or in parts; after the due date it becomes overdue
and gains NPR 50/day late fee up to NPR 1,000; once the balance is zero it is paid and a BS-dated receipt
is issued.

**Steps.**
1. States: Issued, PartiallyPaid, Overdue, Paid (+ initial and final).
2. Issued: entry / SMS due date; self-transition applyScholarship(pct) / reduce amount.
3. Issued → PartiallyPaid on pay(part); Issued → Paid on pay(full) [balance = 0].
4. Issued → Overdue and PartiallyPaid → Overdue on 'dueDate passed'.
5. Overdue self-transition: dayPassed [lateFee < 1,000] / lateFee += 50 — the guard enforces the cap.
6. PartiallyPaid → Paid on pay(rest) [balance = 0]; Overdue → Paid on pay(all incl. late fee); Paid: entry / issue BS receipt → final.

**Worked answer.** **Four states, nine transitions including two self-transitions.** The late-fee rule
(**NPR 50/day, max 1,000**) lives in **one guarded self-transition** — the same rule encapsulated in
**FeeInvoice.applyLateFee()** in S41.

> 🖼️ Visual: `s48_state_invoice.png` — **Behavioral state machine — one FEE_INVOICE object's life.**
> - Initial node ● → **Issued** (entry / SMS due date). A small self-loop under Issued is labelled
>   **applyScholarship(pct) / reduce amount**.
> - Issued → **PartiallyPaid** (inner text "balance > 0") on **pay(part)**.
> - Issued → **Overdue** (red; do / +NPR 50 daily) on **dueDate passed**.
> - Issued → **Paid** (green; entry / issue BS receipt) along the top of the diagram on **pay(full) [balance = 0]**.
> - PartiallyPaid → Paid on **pay(rest) [balance = 0]**; PartiallyPaid → Overdue (straight down) on **dueDate passed**.
> - A self-loop under Overdue labelled **dayPassed [lateFee < 1,000] / lateFee += 50**; Overdue → Paid on **pay(all
>   incl. late fee)**.
> - Paid → final state ◉.
>
> Caption: "Late fee: NPR 50 per day after the due date, capped at NPR 1,000 (the guard stops the self-loop at the
> cap)." Slide caption: "The guard [lateFee < 1,000] stops the daily self-loop at the cap."

> 🎙️ Speaker note: ~5 min. Ask: after how many overdue days does the self-loop stop firing? (20 days — 20 × NPR 50 =
> NPR 1,000.) That arithmetic is the same cap as the S41 encapsulation example.

#### Concept 2 — How All the Models Connect — Structured vs OO `[THEORY]` `[~6 min]`

[SLIDE] **One system, many views — they must all tell the same story.**

> **Deliver:** State the idea that closes the course. **The models of this course are not separate drawings; they are
> views of ONE system that must agree. In OO, use cases drive activities, classes, sequences and state machines. Each
> structured model of Units 5–6 has a UML counterpart.** Then:
> - **The chain:** use case → description → activity diagram → CRC cards → class diagram → sequence → state machine →
>   code.
> - **Cross-checks:** every message is an operation; every use case has an actor; every status class has a machine.
> - **Structured ↔ OO:** DFD (process) ↔ use cases + activity diagrams; E-R (data) ↔ class diagram (+ operations).
> - **Relations (Unit 6)** are generated from the class diagram exactly as from the E-R model.

> 🖼️ Visual: `s48_models_connect.png` — **How the UML models connect — one requirement traced end to end
> ("Pay Fee Online").** Seven boxes in a row joined by arrows, each with an SIS detail beneath it: **Use-case
> diagram** (Pay Fee Online — Student, eSewa) → **Use-case description** (normal flow, alternate flows) → **Activity
> diagram** (steps + who does each — swimlanes) → **CRC cards → class diagram** (FeeInvoice, Payment, Student) →
> **Sequence / communication** (messages = operations needed) → **State machine** (Issued → Paid, life of FeeInvoice)
> → **Code & tests** (classes, methods, acceptance tests). Coloured bands above group them: the first three
> **FUNCTIONAL**, the fourth **STRUCTURAL**, the fifth and sixth **BEHAVIORAL.** A curved red arrow from the sequence
> box back to the class box is labelled "cross-check: every message in a sequence diagram must be an operation on the
> class diagram". Other notes: "every use case needs an actor, a description and (if complex) an activity"; "every
> object with a life (status field) gets a state machine".

- 🇳🇵 **Local example (walk through it):** Trace **'Pay Fee Online'**: use-case diagram (Student, eSewa) → description
  (flows 1–7, 5a, 5b) → activity diagram → FeeInvoice and Payment classes → sequence diagram messages 1–12 →
  FeeInvoice state machine (Issued → Paid) → a Laravel **PaymentController** and an acceptance test. **The rule 'dues
  = 0' appears in four models — and agrees in all four.**

> ❌ **Common misconception:** *"OO replaces everything we learnt in Units 5–6."*
> ✅ **Correction:** "The ideas carry over: **E-R becomes the class diagram, DFD processes become use cases and
> activities,** and the class diagram still becomes normalised relations. OO adds behaviour and one consistent set of
> objects."

> 🎯 **Exam-ready answer:** "The UML models form one integrated specification: use cases (functional) drive activity
> diagrams; CRC cards and class diagrams (structural) supply the objects; sequence/communication diagrams and state
> machines (behavioral) show how they interact and change, and must use only operations defined on the classes.
> Structured models map onto UML: DFDs → use cases/activities, E-R → class diagram, cardinality → multiplicity,
> supertype/subtype → generalization."

> 🎙️ Speaker note: ~6 min. Then the mapping and recap tables. Key terms: model integration · traceability ·
> cross-checking · DFD ↔ use case · E-R ↔ class diagram.

**📊 Depth table — Structured (DFD / E-R) vs UML equivalents**

| Structured model (Units 5–6) | Closest UML model (Unit 8) | What UML adds |
|---|---|---|
| Context diagram / DFD level 0 | Use-case diagram | Goals per actor; include/extend |
| DFD lower levels (processes) | Activity diagrams; use-case descriptions | Order, swimlanes, parallel flows |
| Decision table / structured English | Guards in activity & state diagrams; use-case alternate flows | Rules attached to flows/states |
| E-R diagram (entities, relationships) | Class diagram | Operations, visibility, generalization with behaviour |
| Cardinality (1:N, M:N) | Multiplicity (1, 0..*, 1..*) | Same idea, different symbols |
| Associative entity (ENROLMENT) | Association class (Enrolment) | Can have operations |
| Supertype / subtype | Generalization (inheritance) | Inherited operations, polymorphism |
| Unary M:N (PREREQUISITE) | Reflexive association (+ {minGrade}) | Role names on one class |
| Ternary entity (MARKS) | Class linking three classes | Operations such as isPass() |
| (no equivalent) | Sequence, communication, state machine | Object interaction & life cycles |

*ℹ️ Read the "What UML adds" column as the answer to "why learn UML if we already know DFD and E-R?" — operations, inheritance, and the whole behavioral view (last row) have no structured equivalent.*

**📊 Depth table — The complete SIS model set built in this course**

| Model | Unit / session | What it fixes for the SIS |
|---|---|---|
| Feasibility & baseline plan (NPR 28 lakh, 5 years) | Unit 4 | Whether and why to build it |
| Gantt chart & network diagram | Unit 2 | When and by whom |
| DFDs & decision tables | Unit 5 | Processes and fee/late-fee rules (structured) |
| E-R model | Unit 5 | Data: Student, Course, Enrolment, FeeInvoice, Payment … |
| Normalised relations, forms & interfaces | Unit 6 | Database tables, screens, dialogues |
| Test plan, installation, training | Unit 7 | Going live safely |
| Use-case diagram & descriptions; activity diagrams | S44–S45 | Functional view (OO) |
| CRC cards, class & object diagrams | S46 | Structural view (OO) |
| Sequence, communication, CRUDE, state machines | S47–S48 | Behavioral view (OO) |

*ℹ️ This is the full analysis + design report the lab asks for: every row is a section, and every row describes the same fictional Model College SIS.*

**📊 Depth table — IT 242 in one table — Units 1–8**

| Unit | Big idea | One thing to remember |
|---|---|---|
| 1 Systems development environment | SDLC & models (waterfall, prototyping, spiral, agile) | Pick the model by stability, risk & customer |
| 2 Project management | Plan, schedule, control | Critical path = longest path |
| 4 Planning | Select & justify projects | Feasibility: economic, technical, operational, schedule… |
| 5 Analysis | Requirements, DFDs, E-R | Model processes AND data |
| 6 Design | Normalisation, relations, forms, interfaces | Design for the database AND the user |
| 7 Implementation & maintenance | Test, install, document, train, maintain | Maintenance is most of the lifetime cost |
| 8 OO development | Objects, UML: functional, structural, behavioral | Use cases drive every other model |

*ℹ️ Unit 3 is missing on purpose — the official IT 242 syllabus has no Unit 3. The right-hand column is the one sentence per unit to remember for the exam.*

#### ✏️ CAPSTONE SOLVED PROBLEM — One new requirement through every model `[EXAMPLE]` `[~6 min]`

[SLIDE] **One new requirement through every model**

**Problem.** Model College introduces online **SCHOLARSHIP APPLICATIONS:** a student applies with
documents; the scholarship committee approves or rejects; an approved scholarship reduces the student's
next fee invoice by a percentage. **Which models change, and how?**

**Steps.**
1. Use-case diagram: new actor Scholarship Committee; new use cases Apply for Scholarship (Student) and Decide Scholarship (Committee).
2. Use-case description for Apply for Scholarship: trigger, preconditions (enrolled, no dues), flows, exception 'documents missing'.
3. Activity diagram with swimlanes Student · SIS · Committee · Accounts: decision [approved]/[rejected]; Accounts applies reduction.
4. Class diagram: new class ScholarshipApplication(appId, percentage, status); Student 1 — 0..* ScholarshipApplication; ScholarshipApplication 0..1 — 0..1 FeeInvoice ('reduces').
5. Sequence diagram for Decide Scholarship: committee → controller → application.approve() → invoice.applyScholarship(pct).
6. State machine for ScholarshipApplication: Submitted → UnderReview → Approved / Rejected; CRUDE row added for both use cases.

**Worked answer.** **Changed:** use-case diagram (+1 actor, +2 use cases), 2 descriptions, 1 activity
diagram, class diagram (+1 class, 2 associations), 1 sequence diagram, 1 new state machine, CRUDE
matrix. **Unchanged:** FeeInvoice's state machine — **applyScholarship already exists as a
self-transition in Issued.** That is use-case-driven, model-consistent OO.

> 🎙️ Speaker note: ~6 min. Good revision of the whole unit. Have students name the model before you reveal each step —
> the order of the steps is itself the answer to "use-case driven".

#### 🛠 ACTIVITY — "Draw a life" `[ACTIVITY]` `[~5 min]`

[SLIDE] **A state machine for an eSewa transaction OR a Daraz order**

> **Run it:** In pairs, draw a state machine for an **eSewa transaction OR a Daraz order.** At least **4 states, one
> guard, one action,** an initial and a final state. Name each transition as **event [guard] / action.** Swap with
> another pair: can you find an **impossible transition** they allowed?

> 🎙️ Speaker note: Expected answer (Daraz order) — ● → **Placed** —pack()→ **Packed** —ship() / SMS tracking no.→
> **Shipped** —deliver()→ **Delivered** —return() [within 7 days]→ **Returned;** Placed —cancel()→ **Cancelled;**
> finals after Delivered (7 days) / Returned / Cancelled. **Impossible: Shipped → Placed.**

---

### 🧠 CHECK FOR UNDERSTANDING `[QUIZ]` `[~5 min]`

**MCQ 1.** 'dayPassed [lateFee < 1,000] / lateFee += 50' — the part in brackets is the:
a) event  b) ✅ **guard**  c) action  d) state
*(Why: square brackets hold the guard; the event comes before it and the action after the slash.)*

**MCQ 2.** A state machine describes:
a) many objects interacting  b) ✅ **the life of one object of a class**  c) a business process  d) the database
*(Why: interactions are sequence diagrams; processes are activity diagrams.)*

**MCQ 3.** The UML counterpart of an E-R associative entity is:
a) aggregation  b) a use case  c) ✅ **an association class**  d) a lifeline
*(Why: ENROLMENT in the E-R model becomes the Enrolment association class.)*

**MCQ 4.** Which class most needs a state machine?
a) Programme  b) Course  c) ✅ **ExamForm**  d) Guardian
*(Why: its behaviour depends on its status (Draft, Submitted, Accepted…).)*

**Discussion prompt:** *Name one rule of the SIS and list every model in which it appears.*

> 🎙️ Speaker note: Best example — "dues must be zero before acceptance": activity diagram decision
> (S44), «include» Check Dues (S45), class constraint note (S46), alt fragment in the Submit Exam Form sequence (S47
> activity), guard [dues = 0] in the ExamForm state machine (S48).

---

### 💡 REAL-LIFE APPLICATION `[~3 min]`
**This matters because…** you can now take a real organisation — a college, cooperative or hospital in
Nepal — from **feasibility to a full structured AND object-oriented specification.** That is exactly
what the lab report asks for, and exactly what a junior analyst at a Nepali software house is hired to
produce.

---

### 📝 SUMMARY & TAKEAWAYS `[~2 min]`
1. **State machine:** states, events, transitions event [guard] / action, entry/do/exit — for status-driven classes.
2. **All models are views of one system:** use cases drive activities, classes, sequences and state machines.
3. **DFD → use cases/activities; E-R → class diagram;** cardinality → multiplicity; subtype → generalization.

### 🎓 COURSE COMPLETE — IT 242 in five minutes `[read-aloud recap]`

> **Deliver (instead of a "next unit"):** "This is the last session of IT 242. Let's walk the whole course once, using
> the same college we have used since S1." Read one line per unit:
> - **Unit 1 — Systems development environment:** an information system is people, procedures, data and technology;
>   the SDLC (planning → analysis → design → implementation & maintenance) and its models — waterfall, prototyping,
>   spiral, agile. *Pick the model by stability, risk and customer.*
> - **Unit 2 — Project management:** plan, schedule and control the SIS project with Gantt charts and network
>   diagrams. *The critical path is the longest path.*
> - **Unit 4 — Planning:** select and justify the project; the NPR 28 lakh, five-year business case and its
>   feasibility — economic, technical, operational, schedule.
> - **Unit 5 — Analysis:** gather requirements; model processes with DFDs and decision tables and data with the E-R
>   model. *Model processes AND data.*
> - **Unit 6 — Design:** normalise into relations, design forms, reports and interfaces. *Design for the database AND
>   the user.*
> - **Unit 7 — Implementation & maintenance:** test, install, document, train, and maintain. *Maintenance is most of
>   the lifetime cost.*
> - **Unit 8 — OO development:** objects and UML — functional, structural and behavioral views of the same SIS. *Use
>   cases drive every other model.*
>
> (There is no Unit 3 in the IT 242 syllabus.) Close with: "Revise with the cheat sheet, glossary and consolidated
> quiz that follow, and finish the lab analysis & design report — it is this whole table, applied to a real
> organisation."

> 🎙️ Speaker note: If time is short, skip the capstone discussion rather than this recap — the recap is the course's
> closing frame.

---
---

# 📄 UNIT 8 — CHEAT SHEET
*One-page revision reference — what to read the night before the exam.*

| Topic | The compressed essentials |
|---|---|
| **OO concepts (S41–S42)** | Class = template; object = instance (name : Class, underlined). Attributes = knows; methods = does; message = receiver.method(args). Encapsulation + information hiding: private data (–), public methods (+). Inheritance (is-a, △, abstract class in italics). Polymorphism = one message, many behaviours; dynamic binding chooses at run time (overriding). |
| **OOSAD & UP (S42)** | Use-case driven · architecture-centric · iterative & incremental. UP phases: Inception (business case) → Elaboration (architecture, risks) → Construction (increments) → Transition (deliver). Workflows: business modelling, requirements, analysis & design, implementation, test, deployment + supporting (PM, config, environment). |
| **UML views (S43)** | UML 2.x: 14 diagrams, structure vs behavior; notation not method. FUNCTIONAL: activity, use-case description & diagram. STRUCTURAL: CRC, class, object. BEHAVIORAL: sequence, communication, state machine, CRUDE. |
| **Activity & use cases (S44–S45)** | Activity: ● → actions → ◇ decision [guards] / merge; fork/join bars (AND); swimlanes = who; ◉ end. Use case = actor goal; description: trigger, pre/post, normal + alternate/exception flows. «include» always, base → part; «extend» sometimes, extension → base; generalization △. |
| **Class & object (S46)** | Nouns → classes/attributes, verbs → operations; CRC = knows/does/collaborators. Box: name · attributes · operations; + – # ~. Multiplicity 1, 0..1, 0..*, 1..*. Association —; aggregation ◇ (part can live alone); composition ◆ (part dies with whole); generalization △; association class (Enrolment). Object diagram = snapshot. |
| **Behavioral (S47–S48)** | Sequence: lifelines, activation, call (filled) / return (dashed), «create», alt/opt/loop. Communication: same messages numbered on links. CRUDE: use case × class (C R U D E). State machine: state, event [guard] / action, entry/do/exit. DFD → use case/activity; E-R → class; cardinality → multiplicity. |

---

# 📖 UNIT 8 — GLOSSARY
*Key terms — quick reference.*

| Term | Definition |
|---|---|
| **Object** | An instance of a class with its own attribute values and identity. |
| **Class** | A template defining the attributes and methods of similar objects. |
| **Attribute** | A data value an object holds; together they form its state. |
| **Method / operation** | An action an object can perform. |
| **Message** | A request to a receiver object to run one of its methods. |
| **Encapsulation** | Bundling data and the methods that use it in one unit. |
| **Information hiding** | Making internals private; access only via public methods. |
| **Inheritance** | A subclass acquires a superclass's attributes and methods (is-a). |
| **Abstract class** | A superclass with no direct objects (italic name). |
| **Polymorphism** | The same message produces different behaviour in different classes. |
| **Dynamic binding** | Choosing the method to run at run time from the object's class. |
| **OOSAD** | OO analysis & design: use-case driven, architecture-centric, iterative & incremental. |
| **Unified Process** | OO methodology: inception, elaboration, construction, transition × workflows. |
| **UML** | Standard OO modelling notation; 14 diagrams, structure and behavior. |
| **Activity diagram** | Functional model of a process: actions, decisions, forks, swimlanes. |
| **Swimlane** | Partition showing who performs each action. |
| **Use case** | A goal an actor achieves with the system. |
| **Actor** | A role or external system interacting with the system from outside. |
| **«include»** | Base use case always performs the included one. |
| **«extend»** | Optional use case adds behaviour to a base at an extension point. |
| **CRC card** | Class · responsibilities · collaborators. |
| **Multiplicity** | How many objects can be linked at an association end. |
| **Aggregation** | Whole–part; part can exist alone (hollow diamond). |
| **Composition** | Whole–part; part dies with the whole (filled diamond). |
| **Association class** | A class holding data about an association (Enrolment). |
| **Reflexive association** | An association from a class to itself (Course prerequisite). |
| **Object diagram** | Snapshot of objects and links at one moment. |
| **Sequence diagram** | Messages between lifelines in time order. |
| **Communication diagram** | Messages numbered along links between objects. |
| **CRUDE matrix** | Use cases × classes marked Create/Read/Update/Delete/Execute. |
| **State machine** | States, events, guards and actions in one object's life. |

---

# 📋 UNIT 8 — END-OF-UNIT QUIZ
*Use as a 15–20 min in-class quiz or a take-home review. Answer key at the end.*
*(Note: no IT 242 past paper was available — these are built from the syllabus and textbooks.)*

### Section A — Multiple Choice (1 mark each)
1. In UML, an underlined 'ram : Student' is:
   a) a class  b) an object (instance)  c) an attribute  d) an association
2. Keeping data private so it is reached only through public methods is called:
   a) inheritance  b) polymorphism  c) abstraction  d) information hiding
3. The same message producing different behaviour in objects of different classes is:
   a) polymorphism  b) overloading  c) aggregation  d) instantiation
4. The UP phase in which the architecture is fixed and the top risks are removed is:
   a) inception  b) construction  c) elaboration  d) transition
5. UML is best described as:
   a) a methodology  b) a standard notation, not a methodology  c) a programming language  d) a database design method
6. A fork bar in an activity diagram means:
   a) all outgoing flows run in parallel  b) exactly one outgoing flow is taken  c) the activity ends  d) the flow waits for a decision
7. The «extend» arrow points:
   a) from the base to the extension use case  b) from the actor to the use case  c) both ways  d) from the extension to the base use case
8. A part that is deleted together with its whole is shown by:
   a) aggregation (hollow diamond)  b) generalization (hollow triangle)  c) composition (filled diamond)  d) dependency (dashed arrow)
9. Data about the Student–Course link (semester, year) belongs in:
   a) an association class (Enrolment)  b) the Student class  c) the Course class  d) an object diagram
10. The diagram that shows message order from top to bottom is the:
    a) communication diagram  b) object diagram  c) sequence diagram  d) class diagram
11. The E in CRUDE stands for:
    a) Edit  b) Enter  c) Exception  d) Execute
12. In 'dayPassed [lateFee < 1,000] / lateFee += 50', the bracketed part is the:
    a) event  b) guard  c) action  d) state

### Section B — Short Answer (2 marks each)
13. Distinguish **class** and **object** with an SIS example.
14. Explain **encapsulation** and **information hiding.**
15. State the **three characteristics of OOSAD.**
16. Name the **four UP phases** with **one deliverable each.**
17. Distinguish **«include»** and **«extend».**
18. Distinguish **aggregation** and **composition.**

### Section C — Applied (3 marks each)
19. Draw a **use-case diagram** for a cooperative's online savings system with at least one «include» and one «extend».
20. Draw a **class diagram** for a hospital OPD (Patient, Doctor, Appointment, Bill) with multiplicities.
21. Draw a **sequence diagram** for 'Pay Fee via Khalti' and a **state machine** for a library book loan.

### Section D — Discussion (open-ended)
22. "**OO modelling makes DFDs and E-R diagrams useless.**" Argue for or against, using the SIS models.

---

### ✅ Answer Key (Section A)
1-b · 2-d · 3-a · 4-c · 5-b · 6-a · 7-d · 8-c · 9-a · 10-c · 11-d · 12-b

> **Sections B–D: grade on key terms.** **Q13** — class = template defining attributes and methods
> (Student); object = one instance with its own values and identity (Ram Gurung, MC1142); one class → many objects.
> **Q14** — encapsulation bundles data with the methods that use it; information hiding makes the data private so
> access is only through public methods; credit the FeeInvoice late-fee cap example. **Q15** — use-case driven,
> architecture-centric, iterative & incremental. **Q16** — Inception
> (vision, business case), Elaboration (use-case model, class diagram, architecture proven), Construction
> (working increments), Transition (training, data migration, go-live). **Q17** — «include»: always performed, arrow
> base → included (Submit Exam Form → Check Dues); «extend»: performed only under a condition at an extension point,
> arrow extension → base (Apply Late Fee → Pay Fee Online). **Q18** — both whole–part; aggregation (hollow ◇) part can
> exist alone (Programme ◇ Course); composition (filled ◆) part is destroyed with the whole (FeeInvoice ◆ Payment).
> **Q19** — actors outside a boundary (Member, Cashier, bank/eSewa «system»); verb–noun use cases; one correct
> «include» (e.g. Withdraw Savings → Verify Member) and one correct «extend» (e.g. Apply Penalty → Repay Loan) with
> arrows the right way. **Q20** — four classes with attributes/operations; Patient 1 — 0..* Appointment; Doctor 1 —
> 0..* Appointment; Appointment 1 — 0..1 Bill (or composition); multiplicities at both ends. **Q21** — lifelines incl.
> Khalti «system», numbered call/return messages, an alt [VERIFIED]/[FAILED] fragment; book-loan states such as Issued
> → Overdue → Returned with event [guard] / action labels and initial and final states. **Q22** — reward a balanced
> answer: the ideas carry over (E-R → class diagram, DFD → use cases/activities, class diagram → relations); OO adds
> operations, inheritance and behavioral models; many real projects use both.

---

## ✅ Unit 8 complete — and IT 242 complete (full lecturer-ready depth)
The deck is built: **IT242_Unit8.pptx** — self-contained and PDF-safe, carrying all **47 §7A depth
tables** (the running-case table plus comparison, concrete-example, scaffolding, notation, decision-aid
and recap tables) across 8 sessions and 25 concepts, **9 solved problems** (S44 exam-form activity
diagram; S45 SIS use-case diagram and Pay Fee Online description; S46 classes from the narrative and the
SIS class diagram; S47 Pay Fee via eSewa sequence diagram; S48 EXAM_FORM and FEE_INVOICE state machines
and the scholarship capstone), and **22 UML diagrams** in `images/` (s41_class_object, s41_encapsulation,
s42_inheritance, s42_polymorphism, s42_unified_process, s43_uml_families, s43_three_models,
s44_activity_notation, s44_exam_form_activity, s45_include_extend, s45_usecase_sis, s46_crc,
s46_class_notation, s46_sis_class_people, s46_sis_class_enrolment, s46_sis_class_fees,
s46_object_diagram, s47_sequence_esewa, s47_communication, s48_state_examform, s48_state_invoice,
s48_models_connect). This Markdown source carries those **same 47 depth tables inline,** in deck order,
and describes every diagram in words so it can be taught without the images. Regenerate with
`/usr/bin/python3 build_unit8_images.py` and `/usr/bin/python3 build_unit8_pptx.py` → `IT242_Unit8.pptx`
(imports `deckkit.py`). Built to **COURSE_MATERIAL_STANDARD.md**, Nepal-localised throughout; Model
College and its SIS are fictional. **This is the final unit of IT 242 — next: finish the lab analysis &
design report.**
