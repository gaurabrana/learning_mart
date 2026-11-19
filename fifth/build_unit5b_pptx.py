#!/usr/bin/env python3
"""IT242 (fifth) Unit 5 PART B deck — Analysis: Conceptual Data Modelling (S22–S27), built to
COURSE_MATERIAL_STANDARD.md including the §7A depth rule (comparison + concrete-example tables on the
slide face, each on its own paginated slide). Self-contained & PDF-safe. Imports fifth/deckkit.py.
Diagrams: build_unit5b_images.py -> images/s22_*.png … s27_*.png (crow's-foot, Valacich & George style).
Running case = Model College SIS (FICTIONAL) — entities from CASE_BIBLE.md.
Source: syllabus (course.txt) + Valacich & George 9e ch 8 (mapped in Unit5b_content_outline.md §0).
Part A of Unit 5 (S16–S21: requirements, DFDs, decision tables) is a separate deck.
Run: /usr/bin/python3 build_unit5b_pptx.py -> IT242_Unit5b.pptx
"""
from deckkit import *
import deckkit as _dk

# ---- content-limit guard (projector edition): warn, never silently cram ----
_LIM=dict(definition=330,bullet=110,hook=100,example=420,trap=340,exam=560,divhook=420,notes=400)
def _chk(kind,text,where):
    if text and len(text)>_LIM[kind]: print(f"  !! {kind} {len(text)}>{_LIM[kind]} :: {where}")
def CU(kicker,heading,definition,mechanism,image,hook,timing=""):
    _chk("definition",definition,heading); _chk("hook",hook,heading); _chk("notes",timing,heading)
    for m in mechanism: _chk("bullet",m,heading)
    return concept_understand(kicker,heading,definition,mechanism,image,hook,timing)
def CA(kicker,heading,example,trap,exam,keyterms):
    _chk("example",example,heading); _chk("trap",trap,heading); _chk("exam",exam,heading)
    return concept_apply(kicker,heading,example,trap,exam,keyterms)
def DIV(kicker,title,hook,timing=""):
    _chk("divhook",hook,title); _chk("notes",timing,title); return add_divider(kicker,title,hook,timing)
def TB(kicker,title,headers,rows,widths=None,note=""):
    assert len(headers)<=5, title
    for r in rows:
        assert len(r)==len(headers), (title,r)
        for c in r:
            if len(str(c))>64: print(f"  !! cell {len(str(c))} :: {title} :: {c[:40]}")
    return add_table_slide(kicker,title,headers,rows,widths=widths,note=note)

# ============================================================
add_title("Unit 5 (Part B) — Analysis: Conceptual Data Modelling",
          "IT 242: Software Design and Development  ·  BIM 5th Semester  ·  Sessions S22–S27 (6 of Unit 5's 12 lecture hours)",
          "Crow's-foot E-R notation (Valacich & George) with the Chen equivalent noted · every concept grounded in comparison & "
          "concrete-example TABLES · running case: Model College Student Information System (fictional) · exports to PDF with nothing lost.")

add_outcomes("Unit 5 (Part B) — Learning Outcomes","conceptual data modelling  ·  s22–s27",
    "By the end of this deck, you will be able to:",
    ["Explain conceptual data modelling, its place in the SDLC and its deliverables; gather data needs top-down and bottom-up (S22)",
     "Tell entity types from instances and classify attributes — identifier, composite, multivalued, derived, optional (S23)",
     "Draw relationships with the right degree and min/max cardinality in crow's foot, and read them both ways (S24)",
     "Resolve M:N, unary and ternary relationships with associative entities; walk through the SIS academic model (S25)",
     "Model supertypes/subtypes (total/partial, disjoint/overlap, discriminator) and write business rules & domains (S26)",
     "Use packaged data models and produce a complete conceptual E-R diagram of the college SIS (S27)"],
    "Part A drew the PROCESSES (DFDs) — what the SIS does. Part B draws the DATA (E-R) — what the SIS must remember. "
    "Unit 6 turns this E-R diagram into normalised relations and a MySQL database; Unit 8 turns the same entities into UML classes.")

add_roadmap("Unit 5 — Roadmap","Where this deck fits (S16–S27)",
    ["✔ S16–S21  Part A (separate deck): requirements",
     "     determination, DFDs, decision tables",
     "▶ S22  Conceptual data modelling & gathering information",
     "▶ S23  E-R basics: entities, attributes, identifiers",
     "▶ S24  Relationships: degree & cardinality",
     "▶ S25  Associative entities & the SIS walk-through",
     "▶ S26  Supertypes/subtypes & business rules",
     "▶ S27  Packaged data models + unit capstone"],
    ["Unit 6  Design: database design, normalisation,",
     "     E-R → relations, forms & interfaces",
     "Unit 7  Implementation & maintenance",
     "Unit 8  Object-oriented development (UML class",
     "     diagrams reuse these entities)",
     "(The official syllabus has no Unit 3.)"],
    label="UNIT 5  ·  PART A ✔  +  THIS DECK S22–S27")

TB("Unit 5b · Running case","Model College SIS — the data we will model in this deck",
    ["Area","What the college must remember","Entity types we will find"],
    [["Admission","Who the student is, which programme, who the guardians are","STUDENT, PROGRAMME, GUARDIAN"],
     ["Curriculum","Courses per programme, credits, semester, prerequisites","COURSE (+ prerequisite)"],
     ["Teaching","Which teacher teaches which course; programme coordinator","TEACHER"],
     ["Registration","Which student takes which course in which semester","ENROLMENT"],
     ["Fees","Invoices each semester; payments by cash/eSewa/Khalti/bank","FEE_INVOICE, PAYMENT"],
     ["Exams","Exam forms; marks per course per exam type","EXAM_FORM, MARKS, EXAM_TYPE"]],
    widths=[1.4,3.8,2.6],
    note="Fictional case (CASE_BIBLE.md). The same entities return in Unit 6 (relations) and Unit 8 (UML classes), so we keep the names fixed.")

# ============================================================ S22
DIV("Session 22 · Unit 5 lecture hour 7 (of 12)","Conceptual Data Modelling & Gathering Information",
    "At Model College the admission clerk has 'Sita Gurung, 98460-12345', the accountant has 'Sita Gurung (BIM)', and the exam section has 'Sita Grg, 98560-…'. Three files, three versions of one student — and nobody knows which is true. Before anyone builds a database, someone must decide WHAT the college needs to remember and how those things relate. That decision is the conceptual data model.",
    "OPENING HOOK [~5 min]. Ask: which record is right? Agenda: what a conceptual data model is → process & deliverables → top-down vs bottom-up → questions to ask.")

CU("S22 · Concept 1 · [THEORY]","What Is Conceptual Data Modelling?",
    "Conceptual data modelling is building a picture of the data an organisation needs — the things it keeps track of, their facts, and how they relate — independent of any database or software. Its output is an E-R diagram plus definitions of every entity and attribute.",
    ["It answers WHAT data, not HOW it is stored: no tables, data types or MySQL yet.",
     "It complements part A: DFDs show processes; the E-R model shows the data those processes use.",
     "Each DFD data store (D1 Students, D2 Fees…) should map to entities in the E-R model.",
     "It is the first of three levels: conceptual → logical (Unit 6) → physical (Unit 6/7)."],
    "s22_modeling_levels.png","A data model is the college's memory plan — drawn before the cupboards are built.",
    "~8 min. Walk down the three levels with STUDENT at each. Callback to S18–S19 DFD data stores.")
TB("S22 · Concept 1 · comparison","Conceptual vs logical vs physical data model",
    ["Dimension","Conceptual","Logical","Physical"],
    [["Main question","What things & facts must we keep?","How is the data structured?","How is it stored in this DBMS?"],
     ["SDLC phase","Analysis (this deck)","Design (Unit 6)","Design → implementation"],
     ["Notation","E-R diagram (crow's foot)","Relations with PK/FK, 3NF","CREATE TABLE, types, indexes"],
     ["Technology?","None","DBMS type (relational), no product","A specific product (MySQL)"],
     ["Audience","Users + analysts","Analysts + designers","Developers + DBAs"],
     ["SIS example","STUDENT belongs to PROGRAMME","STUDENT(student_id, …, programme_code FK)","student_id INT PRIMARY KEY"]],
    widths=[1.5,2.3,2.4,2.3])
TB("S22 · Concept 1 · comparison","Process model (DFD, part A) vs data model (E-R, part B)",
    ["Dimension","Process model — DFD","Data model — E-R diagram"],
    [["Shows","What the system DOES (processes, flows)","What the system REMEMBERS (entities, relationships)"],
     ["Main symbols","Process, data flow, data store, external entity","Entity, attribute, relationship, cardinality"],
     ["Time","Shows movement of data","Static — a snapshot of structure"],
     ["SIS example","1.0 Collect fee → D2 Fees","FEE_INVOICE is settled by PAYMENT"],
     ["Changes when…","Procedures change (new approval step)","Business facts change (new kind of fee)"],
     ["Stability","Changes often","More stable over years"],
     ["Link between them","Each data store …","… = one or more entities in the E-R model"]],
    widths=[1.6,3.0,3.2],
    note="Data is usually MORE stable than processes: the college may change how it collects fees many times, but it will always need students, invoices and payments.")
CA("S22 · Concept 1 · [THEORY]","What Is Conceptual Data Modelling?",
    "Model College's DFD from part A has data stores D1 Students, D2 Fees and D3 Marks. The conceptual model opens each store up: D2 Fees is really two things — FEE_INVOICE (what is owed each semester) and PAYMENT (what was paid, by cash, eSewa, Khalti or bank). The E-R diagram shows that one invoice can be settled by several payments (instalments).",
    "\"The conceptual data model is the list of database tables.\" Tables, keys, foreign keys and data types belong to the logical/physical design (Unit 6). The conceptual model only names the things, their facts and how they relate, in business language the accountant can check.",
    "Conceptual data modelling is the analysis activity of representing an organisation's data — the entities it keeps track of, their attributes, and the relationships among them — independent of any DBMS or technology. It is drawn as an E-R diagram supported by definitions of each entity and attribute. It complements process models (DFDs), and is later transformed into logical (relational) and physical database designs.",
    "conceptual data model · E-R diagram · logical model · physical model · data store · technology-independent")

CU("S22 · Concept 2 · [THEORY]","The Modelling Process & Its Deliverables",
    "Data modelling runs through the whole SDLC. In planning, a high-level enterprise model lists the main entities. In analysis, the conceptual E-R model adds attributes, identifiers and rules. In design it becomes the logical and physical database. The analysis deliverable is an E-R diagram plus repository entries.",
    ["Planning: enterprise data model — just the big entities (STUDENT, FEE, COURSE) and links.",
     "Analysis: full conceptual E-R — every attribute, identifier, cardinality and business rule.",
     "Repository / data dictionary: a written definition for each entity, attribute and relationship.",
     "Check it against the DFDs: every data store and data flow must be covered by the E-R model."],
    None,"Planning sketches the map; analysis fills in every street name.",
    "~7 min. Stress deliverables = diagram + definitions; a diagram alone is not enough.")
TB("S22 · Concept 2 · scaffolding","Data modelling across the SDLC — Model College SIS",
    ["SDLC phase","Data-modelling activity","Deliverable","SIS example"],
    [["Planning (Unit 4)","Name the main entities","Enterprise data model","STUDENT, PROGRAMME, FEE, EXAM"],
     ["Analysis (this deck)","Detail entities, attributes, rules","Conceptual E-R + repository","STUDENT has 1..many GUARDIANs"],
     ["Design (Unit 6)","Transform to relations; normalise","Logical model (3NF relations)","GUARDIAN(…, student_id FK)"],
     ["Design (Unit 6)","Choose types, indexes, storage","Physical database design","phone VARCHAR(15)"],
     ["Implementation (Unit 7)","Create & load the database","Working MySQL database","Import 1,800 student rows"],
     ["Maintenance (Unit 7)","Change model as rules change","Updated E-R + migration","Add SCHOLARSHIP entity"]],
    widths=[1.7,2.4,2.3,2.4])
TB("S22 · Concept 2 · examples","What a repository (data dictionary) entry looks like",
    ["Item","Name","Definition (business language)","Rule / note"],
    [["Entity","STUDENT","A person admitted to a programme of the college","One row per admitted person"],
     ["Entity","FEE_INVOICE","A bill issued to one student for one semester","Scholarship reduces amount"],
     ["Attribute","student_id","College-issued number identifying a student","Never changes, never empty"],
     ["Attribute","due_date","Last day to pay without a late fee (BS date)","Late fee NPR 50/day after"],
     ["Attribute","method","How a payment was made","cash · eSewa · Khalti · bank"],
     ["Relationship","enrols","A programme enrols students; a student is in one","Student must have a programme"],
     ["Relationship","is settled by","Payments that settle an invoice","Instalments allowed"]],
    widths=[1.3,1.6,3.3,2.4],
    note="Without definitions, 'student' can mean 'applied', 'admitted' or 'currently studying' — three different counts. The repository settles it.")
CA("S22 · Concept 2 · [THEORY]","The Modelling Process & Its Deliverables",
    "During planning, Fewa Tech's analyst sketched just five boxes for the college: STUDENT, PROGRAMME, COURSE, FEE, EXAM. In analysis that sketch became 11 entity types with identifiers and cardinalities, and a 3-page repository where 'dues' is defined as 'unpaid invoice balance after scholarship, including late fee'. The accountant signed it off.",
    "\"The E-R diagram is the whole deliverable.\" A diagram without definitions is ambiguous — 'amount' on an invoice could be before or after scholarship. VG's deliverable is the diagram PLUS repository entries for every entity, attribute and relationship.",
    "Conceptual data modelling is carried out across the SDLC: an enterprise data model in planning; a detailed conceptual E-R model in analysis; logical and physical database designs in design; and changes during maintenance. The analysis-phase deliverables are the E-R diagram and repository (data dictionary) entries defining each entity, attribute and relationship, checked for consistency with the process models (DFDs).",
    "enterprise data model · repository · data dictionary · deliverable · consistency with DFD")

CU("S22 · Concept 3 · [THEORY]","Gathering Information: Top-Down vs Bottom-Up",
    "Data requirements are gathered in two directions. Top-down starts from the business — its mission, rules and interviews — to find the general entities and relationships. Bottom-up starts from real documents — forms, receipts, reports, screens — to find detailed attributes. Good analysts do both and meet in the middle.",
    ["Top-down: 'What does the college keep track of?' → STUDENT, PROGRAMME, FEE, EXAM.",
     "Bottom-up: read the admission form field by field → dob, ward, municipality, guardian phone…",
     "Top-down finds the big picture; bottom-up finds the details top-down misses.",
     "Each document you study is a 'user view'; the model must support every one of them."],
    "s22_topdown_bottomup.png","Top-down = ask the principal. Bottom-up = read the receipt.",
    "~8 min. Pass around (or show) a real fee receipt; students list the fields.")
TB("S22 · Concept 3 · comparison","Top-down vs bottom-up information gathering",
    ["Dimension","Top-down","Bottom-up"],
    [["Starts from","Business understanding: mission, rules, policies","Existing documents: forms, reports, screens"],
     ["Main method","Interviews, JAD sessions, business plans","Document & screen analysis"],
     ["Finds mainly","Entities and relationships","Attributes, identifiers, formats"],
     ["Risk if used alone","Misses detailed fields","Misses data no form shows yet"],
     ["SIS question","'Can a student be in two programmes?'","'What fields does the fee receipt print?'"],
     ["Who you talk to","Principal, IT coordinator, section heads","Clerks, accountant — the document users"]],
    widths=[1.6,3.1,3.1])
TB("S22 · Concept 3 · examples","Bottom-up sources at Model College — what each document reveals",
    ["Document","Fields seen","Reveals for the model","Benefit"],
    [["Admission form","name, dob, address, guardians, photo","STUDENT, GUARDIAN; composite address","No field forgotten at go-live"],
     ["Fee receipt","receipt no, student, amount, method, date","PAYMENT; method domain","eSewa/Khalti values captured"],
     ["Fee notice (invoice)","semester, amount, due date, scholarship","FEE_INVOICE; late-fee rule","Dues computed correctly"],
     ["Exam form","student, semester, courses, status","EXAM_FORM; dues-clear rule","Blocked forms explained"],
     ["Marksheet","student, course, internal, final marks","MARKS; EXAM_TYPE; ternary","Results by exam type"],
     ["Course catalogue","code, title, credit, semester","COURSE; prerequisite link","Registration checks"],
     ["Teacher roster","name, department, courses taught","TEACHER; teaches relationship","Workload reports"]],
    widths=[1.7,2.6,2.5,2.0],
    note="Other Nepal examples of bottom-up sources: a cooperative's passbook, a hospital OPD ticket, a Daraz order invoice.")
CA("S22 · Concept 3 · [THEORY]","Top-Down vs Bottom-Up",
    "Top-down, the principal says: 'every student belongs to one programme and pays fees each semester' — that gives STUDENT, PROGRAMME, FEE_INVOICE and two relationships. Bottom-up, the analyst reads a fee receipt: receipt no, student ID, amount, 'via eSewa', BS date — that adds PAYMENT with method and paid_on, and the rule that dates are in BS.",
    "\"Reading the forms is enough — every piece of data is on some form.\" Forms show today's data only. New needs (eSewa transaction reference, parent-portal login) appear on no current form; only top-down interviews about the to-be system reveal them.",
    "Information for conceptual data modelling is gathered top-down — from an understanding of the business (mission, rules, interviews, JAD) to identify entities and relationships — and bottom-up — from existing forms, reports, screens and documents to identify attributes and identifiers. The two are combined so the model supports every user view and the new system's needs.",
    "top-down · bottom-up · user view · document analysis · JAD · interview")

CU("S22 · Concept 4 · [THEORY]","The Questions to Ask Users",
    "Valacich & George list the questions an analyst asks to build a data model: what the subjects (entities) are, what identifies each, what describes it, what data is sensitive, how data changes over time, how subjects relate, and what rules keep the data correct.",
    ["Subjects → entities; 'unique characteristic' → identifier; 'descriptors' → attributes.",
     "Security → who may see/change it; time → do we keep history (old addresses, past fees)?",
     "'How many / must it have…' questions → cardinality.",
     "'What must never happen?' → business rules and integrity constraints."],
    None,"Ask like a journalist: who, what, how many, since when, what must never happen.",
    "~6 min. Turn each category into a question for the accountant or exam chief.")
TB("S22 · Concept 4 · scaffolding","Requirements questions → what they give the model",
    ["Category","Question to ask (SIS)","Gives the model"],
    [["Entities","What things does the exam section keep track of?","Entity types: EXAM_FORM, MARKS"],
     ["Identifier","What single number identifies one invoice?","invoice_no as identifier"],
     ["Attributes","What do you need to know about a guardian?","name, phone, relation"],
     ["Security","Who may change marks after publication?","Access rules (exam chief only)"],
     ["Time / history","Do we keep a student's old addresses?","History attributes or entity"],
     ["Relationships","Can one invoice be paid in parts?","FEE_INVOICE 1:M PAYMENT"],
     ["Cardinality","Can a programme exist with no students?","Minimum 0 on STUDENT side"],
     ["Integrity rules","What must be true before an exam form?","Dues = 0 (triggering rule)"]],
    widths=[1.5,3.6,2.8])
CA("S22 · Concept 4 · [THEORY]","The Questions to Ask Users",
    "Asked 'Can one invoice be paid in parts?', the accountant at Model College answers 'yes — many BBS students pay in two instalments'. That single answer changes the model: FEE_INVOICE to PAYMENT becomes one-to-MANY, not one-to-one, and 'balance' becomes derived (invoice amount minus all payments).",
    "\"Ask users 'what data do you need?' and write down what they say.\" Users answer with today's habits. Ask precise how-many / must / ever / history questions — they expose cardinalities and rules users would never mention unprompted.",
    "To build a conceptual data model the analyst asks questions about: the subjects/objects of the business (entities); what uniquely identifies each (identifiers); what describes them (attributes); data security and access; how data changes over time (history); how subjects relate and how many of each (relationships and cardinality); and the rules that keep data valid (integrity constraints and business rules).",
    "requirements questions · identifier · descriptor · cardinality · history · integrity rule")

add_activity("S22 — 'Read the fee receipt'  ·  ~5 min",
    ["In pairs (3 min): look at the fee receipt on the S22 top-down/bottom-up slide (or your own college receipt).",
     "List every field and say: is it about the STUDENT, the INVOICE, or the PAYMENT?",
     "Write ONE top-down question you would still ask the accountant.",
     "Share (2 min)."],
    "Receipt no, amount, method, date → PAYMENT; student ID → links to STUDENT; semester → FEE_INVOICE. Good top-down questions: 'Can one invoice be paid in parts?', 'Do scholarships change the invoice or create a refund?'",
    "ACTIVITY [~5 min].")
add_quiz("S22 — Quick Check  ·  ~5 min",
    [("Q1.  A conceptual data model includes:","q"),
     ("a) MySQL data types   b) foreign keys   c) ✅ entities, attributes & relationships   d) indexes","a"),
     ("     Why: types, FKs and indexes are logical/physical design (Unit 6).","o"),
     ("Q2.  Reading the admission form field by field is:","q"),
     ("a) top-down   b) ✅ bottom-up   c) normalisation   d) prototyping","a"),
     ("Q3.  'Can one invoice be paid in parts?' mainly reveals:","q"),
     ("a) an identifier   b) ✅ a cardinality   c) a data type   d) a security rule","a"),
     ("     Why: 'how many payments per invoice' = the maximum on the PAYMENT side.","o"),
     ("Discussion: which is more stable at Model College over 10 years — its processes or its data? Why?","o")],
    "QUIZ [~5 min].")
add_summary("S22 · Summary  ·  [~2 min]",
    ["A conceptual data model shows WHAT data the college keeps (entities, attributes, relationships) — no technology.",
     "Deliverables = E-R diagram + repository definitions, checked against the DFDs; refined across the SDLC.",
     "Gather top-down (interviews → entities) and bottom-up (documents → attributes) with precise questions."],
    "Every Nepali bank, cooperative and hospital that struggles with 'three versions of the customer' skipped this step. Getting the data model right is cheaper than any later fix.",
    "S23 — E-R basics: entity types vs instances, the kinds of attributes, and choosing identifiers.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S23
DIV("Session 23 · Unit 5 lecture hour 8 (of 12)","E-R Basics: Entities, Attributes & Identifiers",
    "Quick poll for Model College's SIS: Is 'eSewa' an entity? Is the 'fee receipt'? Is 'Model College' itself? Is 'total dues'? Most first-time modellers say yes to all four — and every one is wrong. Today we learn the test that tells a real entity from an attribute, a value, a report or a single object.",
    "OPENING HOOK [~5 min]. Take the poll; reveal answers on the 'Is it an entity?' table. Agenda: entity type vs instance → attributes → identifiers → attribute or entity?")

CU("S23 · Concept 1 · [THEORY]","Entity Types vs Entity Instances",
    "An entity is a person, place, object, event or concept the organisation wants to keep data about. An entity TYPE is the category (STUDENT) drawn as one box; an entity INSTANCE is one occurrence (Sita Gurung, ID 10234) — one row. An E-R diagram shows types, never instances.",
    ["Name the type with a singular noun in capitals: STUDENT, not STUDENTS or 'Student details'.",
     "It must have many instances worth storing — 'Model College' itself has only one, so it is not an entity.",
     "System users and outputs are not entities: the clerk using the SIS, the printed receipt (a report).",
     "Define each type precisely: is a STUDENT 'applied', 'admitted' or 'currently enrolled'?"],
    "s23_entity_instance.png","Type = the cookie cutter; instances = the cookies.",
    "~8 min. Point at the box, then the rows. Then run the 'Is it an entity?' table as a quick-fire quiz.")
TB("S23 · Concept 1 · comparison","Entity type vs entity instance",
    ["Dimension","Entity type","Entity instance"],
    [["What it is","A category of things","One particular thing"],
     ["In the ERD","One box","Never drawn"],
     ["In the database (Unit 6)","A table","A row"],
     ["How many","About 10–12 in the SIS","About 1,800 students, 30,000 marks…"],
     ["Changes","Rarely (new kind of thing)","Constantly (admissions, payments)"],
     ["SIS example","STUDENT, PAYMENT","Sita Gurung; payment P-9001 via eSewa"]],
    widths=[1.9,2.8,3.1])
TB("S23 · Concept 1 · examples","Is it an entity? — candidate nouns from the college",
    ["Candidate","Entity?","Why","If modelled wrongly…"],
    [["STUDENT","Yes","Many instances, many facts each","—"],
     ["GUARDIAN","Yes","Many, with own name/phone/relation","—"],
     ["Model College","No","Only one instance in its own SIS","A one-row table nobody needs"],
     ["eSewa","No — a value","A value of PAYMENT.method","Pointless table of 4 names"],
     ["Fee receipt","No — an output","Printed from PAYMENT data","Data stored twice, drifts"],
     ["Total dues","No — derived","Computed from invoices & payments","Stored total goes stale"],
     ["Admission clerk (user)","No — a user","Uses the SIS; not data about the business","Confuses users with data"],
     ["EXAM_FORM","Yes — an event","Many forms, each with status","—"]],
    widths=[1.9,1.4,2.9,2.4],
    note="Test: does the college need to store MANY of these, each with its own facts? If not, it is probably an attribute, a value, a report or a user.")
CA("S23 · Concept 1 · [THEORY]","Entity Types vs Instances",
    "In the SIS, STUDENT is one entity type drawn as one box. Its instances are the 1,800 real students: 10234 Sita Gurung (Pokhara), 10235 Bikash Thapa (Syangja)… When a new batch is admitted in Shrawan, the diagram does not change at all — only the number of instances grows.",
    "\"Each student is an entity, so draw a box for Sita and a box for Bikash.\" The ERD shows TYPES only. One STUDENT box stands for every student, past and future; individual students are instances (rows), never boxes.",
    "An entity is a person, place, object, event or concept about which the organisation keeps data. An entity type is a collection of entities sharing common properties (drawn as one rectangle in an E-R diagram, e.g. STUDENT); an entity instance is a single occurrence of that type (e.g. student 10234). Entity types are named with singular nouns and precisely defined; one-of-a-kind objects, system users, outputs and derived totals are not entity types.",
    "entity · entity type · entity instance · singular naming · event entity")

CU("S23 · Concept 2 · [THEORY]","Attributes & Their Kinds",
    "An attribute is a named property of an entity type that the organisation needs, such as a student's name or dob. Attributes differ by kind: required or optional, simple or composite (made of parts), single-valued or multivalued (several values), stored or derived (computed from others).",
    ["Composite — address (ward, municipality, district): keep parts if we sort or search by them.",
     "Multivalued — {phone}: a student may give 2–3 numbers; written in braces in VG notation.",
     "Derived — [age] from dob, [balance] from invoice − payments; written in square brackets.",
     "Optional — email may be empty; required — name may never be empty."],
    "s23_attribute_kinds.png","( ) parts · { } many · [ ] computed · underline = identifier.",
    "~8 min. Use the diagram's callouts; then the comparison table.")
TB("S23 · Concept 2 · comparison","Kinds of attribute — meaning, notation and later treatment",
    ["Kind","Meaning","VG notation","SIS example","What happens in design (Unit 6)"],
    [["Simple","Cannot be split usefully","name","credit","One column"],
     ["Composite","Made of meaningful parts","address (ward, …)","address (ward, municipality, district)","One column per part"],
     ["Single-valued","One value per instance","dob","dob","One column"],
     ["Multivalued","Several values per instance","{phone}","{phone}","Separate table / entity"],
     ["Stored","Kept as data","dob","paid_on","Column"],
     ["Derived","Computed from other data","[age]","[age], [balance]","Usually computed, not stored"],
     ["Required","Must have a value","name","name","NOT NULL"],
     ["Optional","May be empty","email (optional)","email","NULL allowed"]],
    widths=[1.4,2.0,1.7,2.4,2.2])
TB("S23 · Concept 2 · examples","Required vs optional — what goes wrong when we choose badly",
    ["Attribute","Our choice","Reason","Consequence if wrong"],
    [["STUDENT.name","Required","Every record must name a person","Ghost students with no name"],
     ["STUDENT.email","Optional","Some rural students have none","Admission blocked for a missing email"],
     ["GUARDIAN.phone","Required","SMS for dues & results","Parents never reached"],
     ["PAYMENT.method","Required","Needed to reconcile eSewa/Khalti","Cash vs online can't be matched"],
     ["FEE_INVOICE.due_date","Required","Late fee depends on it","Late fee can't be computed"],
     ["COURSE.prerequisite","Optional (relationship)","Most courses have none","Every course forced to fake one"],
     ["STUDENT.citizenship_no","Optional","Under-16 students may lack one","Freshers can't be admitted"]],
    widths=[2.0,1.6,2.6,2.6],
    note="Other Nepal example: a bank making 'PAN number' required for every savings account would block students and minors from opening one.")
CA("S23 · Concept 2 · [THEORY]","Attributes & Their Kinds",
    "Model College's admission form asks for 'Phone 1' and 'Phone 2' and one address line. The analyst models {phone} as multivalued (some students give three numbers), address as composite (ward, municipality, district — the college reports students per district), and [age] as derived from dob so it never goes stale.",
    "\"Store age — it's on the form.\" A stored age is wrong a year later. Age is derived from dob; store dob and compute age. The same goes for [balance] on an invoice: compute it from amount minus payments instead of keeping a number that drifts.",
    "An attribute is a property of an entity type that is of interest to the organisation. Attributes may be required or optional; simple or composite (made of component attributes, e.g. address = ward, municipality, district); single-valued or multivalued (several values per instance, e.g. {phone}); and stored or derived (calculated from other attributes, e.g. [age] from dob). In VG notation composite parts appear in parentheses, multivalued in braces and derived in brackets.",
    "attribute · required / optional · composite · multivalued { } · derived [ ] · stored")

CU("S23 · Concept 3 · [THEORY]","Candidate Keys & Choosing the Identifier",
    "A candidate key is an attribute, or combination, that uniquely identifies every instance of an entity type. The identifier (primary key) is the candidate key chosen to do the job. It is underlined in the diagram. A good identifier never changes, is never empty, and carries no hidden meaning.",
    ["Will not change over the instance's life (a phone number changes; student_id does not).",
     "Is never null — every instance has one from the moment it is created.",
     "Avoid 'intelligent' keys with meaning built in (BIM-2083-POK-17): when meaning changes, the key breaks.",
     "Replace a long composite key with a simple surrogate if it is used a lot."],
    None,"A good key is like a citizenship number: permanent, always there, meaningless on its own.",
    "~7 min. Run the candidate-key table: students vote keep/reject before each verdict.")
TB("S23 · Concept 3 · examples","Candidate identifiers for STUDENT — keep or reject?",
    ["Candidate","Unique?","Stable & never null?","Verdict & consequence"],
    [["student_id (10234)","Yes","Yes — issued at admission","✅ Identifier"],
     ["name","No — two 'Sita Gurung's","Can change (marriage)","✗ Mixed-up records"],
     ["phone","Mostly","Changes often; may be empty","✗ History lost on new SIM"],
     ["citizenship_no","Yes","Minors may not have one","✗ Freshers can't be admitted"],
     ["TU registration no","Yes","Issued months after admission","✗ Null in first semester"],
     ["name + dob","Almost","Name can change","✗ Long, fragile"],
     ["BIM-2083-017 (coded)","Yes","Breaks if student changes programme","✗ Intelligent key — avoid"]],
    widths=[2.1,1.6,2.4,2.6],
    note="Nepal parallel: banks identify customers by a CIF number, not by name or phone, for exactly these reasons.")
TB("S23 · Concept 3 · comparison","Candidate key vs identifier vs composite identifier",
    ["Term","Meaning","SIS example"],
    [["Candidate key","Any attribute(s) that could uniquely identify an instance","student_id; citizenship_no"],
     ["Identifier (primary key)","The candidate key chosen; underlined","student_id"],
     ["Composite identifier","An identifier made of two or more attributes","ENROLMENT: student + course + semester + year"],
     ["Surrogate identifier","A meaningless system number used instead","enrolment_id replacing the 4-part key"],
     ["Intelligent identifier","A key with meaning built in — avoid","BIM-2083-017"]],
    widths=[2.0,3.6,2.6])
CA("S23 · Concept 3 · [THEORY]","Candidate Keys & Identifiers",
    "Model College first proposed identifying students as BIM-2083-017 (programme-year-serial). The analyst objected: when a BBS student shifts to BIM, the 'key' would have to change, breaking every invoice and mark linked to it. The SIS uses a plain student_id (10234) issued at admission; the programme is a separate relationship.",
    "\"Use the TU registration number — it's official and unique.\" It is unique but arrives months after admission, so first-semester students would have no identifier (null). An identifier must exist from the moment the instance is created.",
    "A candidate key is an attribute or combination of attributes that uniquely identifies each instance of an entity type. The identifier (primary key) is the candidate key selected and is underlined in the E-R diagram. It should not change in value over the instance's life, should never be null, should avoid intelligent (meaning-bearing) codes, and a long composite identifier may be replaced by a simple surrogate.",
    "candidate key · identifier · primary key · composite identifier · surrogate · intelligent key")

CU("S23 · Concept 4 · [THEORY]","Multivalued Attribute — or a Separate Entity?",
    "A multivalued attribute holds several values for one instance. If those values are simple (just phone numbers), keep {phone}. If each value has its own facts — a guardian with a name, phone and relation — it is really a separate entity linked by a relationship.",
    ["Ask: does each repeated value have facts of its own? Yes → new entity.",
     "Ask: will other entities relate to it, or will we search/report on it? Yes → new entity.",
     "Guardian started as 'guardian name 1, 2' on the form; it became the GUARDIAN entity.",
     "In design (Unit 6) every multivalued attribute becomes its own table anyway."],
    None,"If the repeating thing has its own details, it deserves its own box.",
    "~5 min. Use the decision table; ask students to argue the 'subject' row.")
TB("S23 · Concept 4 · examples","Keep as an attribute, or promote to an entity?",
    ["Repeating data","Has its own facts?","Decision","Benefit"],
    [["Student phones","No — just numbers","{phone} multivalued attribute","Simple model"],
     ["Guardians","Yes — name, phone, relation","GUARDIAN entity","SMS to each guardian"],
     ["Student's previous schools","Yes — school, board, GPA","PREVIOUS_SCHOOL entity","Admission merit lists"],
     ["Course textbooks","Title only (this college)","{textbook} attribute","No extra entity needed"],
     ["Payments of an invoice","Yes — amount, method, date","PAYMENT entity","Instalments tracked"],
     ["Exam marks","Yes — course, exam type, marks","MARKS (associative)","Results by exam type"]],
    widths=[2.2,2.3,2.4,1.9])
CA("S23 · Concept 4 · [THEORY]","Multivalued Attribute or Entity?",
    "The old admission register had 'Guardian 1 name/phone' and 'Guardian 2 name/phone' columns. Some students have three (father working in Qatar, mother, local guardian uncle). The analyst makes GUARDIAN its own entity: a student has one or more guardians, each with name, phone and relation — so the SIS can SMS every guardian about dues.",
    "\"Guardian1, Guardian2, Guardian3 columns solve it.\" Repeating columns cap the number (what about a 4th?), waste space, and make 'find every guardian with this phone' painful. A multivalued value with its own facts is an entity.",
    "A multivalued attribute may take several values for one entity instance (e.g. {phone}). When each value has attributes of its own, participates in relationships, or must be searched and reported on, it should be modelled as a separate entity type related to the original — e.g. GUARDIAN (name, phone, relation) related to STUDENT — rather than as a repeating group.",
    "multivalued attribute · repeating group · promote to entity · GUARDIAN")

add_solved_problem("S23 · Solved problem 1 · [EXAMPLE]","Classify the attributes",
    "Classify each STUDENT/FEE attribute as identifier, composite, multivalued, derived, optional or simple: student_id · name (first, last) · dob · {phone} · address (ward, municipality, district) · [age] · email · invoice_no · [balance] · due_date.",
    ["Find the identifier first: student_id (unique, permanent, never null) and invoice_no for FEE_INVOICE.",
     "Look for parts: name splits into first/last; address into ward, municipality, district → composite.",
     "Look for several values per student: phone → multivalued {phone}.",
     "Look for values computed from others: age from dob; balance from amount − payments → derived [ ].",
     "Ask 'may it be empty?': email → optional. Everything else (dob, due_date) → simple, single-valued, stored, required."],
    "Identifier: student_id, invoice_no · Composite: name, address · Multivalued: {phone} · Derived: [age], [balance] · Optional: email · Simple/stored/required: dob, due_date. Note one attribute can be two kinds (address is composite AND required).",
    "~5 min.")
add_solved_problem("S23 · Solved problem 2 · [EXAMPLE]","From narrative to a first-cut E-R model",
    "Model College runs programmes (BIM, BBA, BBS), each with a code, name and number of years. Each student (ID, name, dob, phone numbers, address) is admitted into one programme and lists one or more guardians (ID, name, phone, relation). Programmes offer courses (code, title, credit, semester). Teachers (ID, name, department) teach courses. Students take courses. Each semester a student is billed a fee invoice (number, semester, amount, due date), settled by payments (ID, amount, method, date).",
    ["Underline the NOUNS: programme, student, guardian, course, teacher, invoice, payment, code, name, dob, phone…",
     "Nouns with many instances and their own facts → entities: PROGRAMME, STUDENT, GUARDIAN, COURSE, TEACHER, FEE_INVOICE, PAYMENT.",
     "Nouns that describe another noun → attributes (dob describes STUDENT; method describes PAYMENT).",
     "Pick identifiers: programme_code, student_id, guardian_id, course_code, teacher_id, invoice_no, payment_id.",
     "Circle the VERBS linking entities → relationships: admits, has, offers, teaches, takes, is billed, settles.",
     "Mark special attributes: 'phone numbers' (plural) → {phone}. Leave cardinality for S24."],
    "7 entities, 7 relationships (see the next slide's diagram): PROGRAMME offers COURSE · PROGRAMME admits STUDENT · STUDENT has GUARDIAN · TEACHER teaches COURSE · STUDENT takes COURSE · STUDENT is billed FEE_INVOICE · PAYMENT settles FEE_INVOICE. No foreign keys are drawn — relationships carry the links.",
    "~7 min. Students do steps 1–2 themselves first.")
add_image_slide("S23 · Solved problem 2 · diagram","First-cut E-R diagram from the narrative","s23_narrative_erd.png",
    "Entities with identifiers underlined; relationship lines named with verbs. Cardinality symbols are added in S24.")

add_activity("S23 — 'Entity, attribute, value or report?'  ·  ~5 min",
    ["In pairs (3 min) classify: scholarship · Khalti · semester · notice board post · result sheet (printed) · department · library card.",
     "For each 'entity', name its identifier and two attributes.",
     "Share (2 min)."],
    "Scholarship: entity if each has type, amount, sponsor (else an attribute of FEE_INVOICE). Khalti: a value of method. Semester: attribute. Notice: entity (NOTICE: id, title, date) if the SIS stores them. Printed result sheet: report (output). Department: attribute now; entity if it has head, phone. Library card: entity if the library module is in scope.",
    "ACTIVITY [~5 min].")
add_quiz("S23 — Quick Check  ·  ~5 min",
    [("Q1.  In VG notation {phone} means phone is:","q"),
     ("a) derived   b) composite   c) ✅ multivalued   d) the identifier","a"),
     ("Q2.  Which is the best identifier for STUDENT?","q"),
     ("a) name + dob   b) phone   c) ✅ college-issued student_id   d) BIM-2083-017","a"),
     ("     Why: stable, never null, no built-in meaning.","o"),
     ("Q3.  'Model College' is not an entity type in its own SIS because:","q"),
     ("a) it has no attributes   b) ✅ it has only one instance   c) it is a value   d) it is derived","a"),
     ("Q4.  [age] is shown in brackets because it is:","q"),
     ("a) optional   b) ✅ derived from dob   c) multivalued   d) composite","a"),
     ("Discussion: when should SCHOLARSHIP be an attribute and when an entity?","o")],
    "QUIZ [~5 min].")
add_summary("S23 · Summary  ·  [~2 min]",
    ["Entity TYPE = one box (STUDENT); instances = rows (Sita, Bikash). Name types with singular nouns; values, reports and users are not entities.",
     "Attributes: required/optional · simple/composite ( ) · single/multivalued { } · stored/derived [ ].",
     "Identifier = chosen candidate key, underlined: stable, never null, no hidden meaning; promote repeating groups with own facts to entities."],
    "Wrong identifiers and missing entities are the most expensive mistakes in Nepali software projects — every invoice, mark and SMS hangs off them.",
    "S24 — relationships: degree (unary, binary, ternary) and cardinality in crow's-foot notation.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S24
DIV("Session 24 · Unit 5 lecture hour 9 (of 12)","Relationships: Degree & Cardinality",
    "Can a Model College student belong to two programmes at once? Can a new elective course have no students yet? Must every invoice already have a payment? Each of these is a business question — and each answer becomes one small symbol on the end of a line. Get the symbol wrong and the SIS will either reject real cases or allow impossible ones.",
    "OPENING HOOK [~5 min]. Take the three questions as a show of hands; return to them on the cardinality slides.")

CU("S24 · Concept 1 · [THEORY]","Relationships — What They Are & How to Name Them",
    "A relationship is a meaningful association between instances of one or more entity types, such as 'PROGRAMME enrols STUDENT'. In crow's foot it is a line between the boxes, labelled with a verb phrase. Like entities, there are relationship types (the line) and instances (Sita–BIM).",
    ["Name with an active verb phrase that reads in a direction: 'enrols', 'is billed', 'teaches'.",
     "Read it both ways: PROGRAMME enrols STUDENT; STUDENT belongs to PROGRAMME.",
     "A relationship replaces 'foreign key' thinking: in the conceptual model, links are lines, not columns.",
     "Relationships can have attributes of their own (S25: semester on 'takes')."],
    None,"Entities are nouns; relationships are the verbs between them.",
    "~6 min. Contrast with the habit of drawing programme_code inside STUDENT.")
TB("S24 · Concept 1 · comparison","Entity vs attribute vs relationship — how to tell them apart",
    ["Construct","Grammar clue","Drawn as","SIS example"],
    [["Entity type","Noun with many instances & own facts","Box","STUDENT, PAYMENT"],
     ["Attribute","Noun describing another noun","Line inside a box","dob, amount"],
     ["Relationship","Verb linking two nouns","Named line between boxes","STUDENT is billed FEE_INVOICE"],
     ["Relationship attribute","Fact about the link, not either end","On an associative entity (S25)","semester a student took a course"],
     ["Value","A permitted content of an attribute","Not drawn (domain, S26)","'eSewa' in method"]],
    widths=[2.0,2.6,2.2,2.6])
CA("S24 · Concept 1 · [THEORY]","Relationships",
    "In the first-cut SIS model, STUDENT has no programme_code inside it. Instead a line labelled 'enrols' connects PROGRAMME and STUDENT. Reading left to right: 'PROGRAMME enrols STUDENT'; right to left: 'STUDENT belongs to PROGRAMME'. The foreign key appears only in Unit 6 when the line is transformed into a relation.",
    "\"Put programme_code inside STUDENT to show the link.\" That is a logical-design foreign key. In a conceptual E-R diagram the link IS the relationship line; drawing both duplicates the fact and hides the cardinality.",
    "A relationship is an association between the instances of one or more entity types that is of interest to the organisation. It is drawn as a line between entity boxes and named with a verb phrase (e.g. PROGRAMME enrols STUDENT), readable in both directions. A relationship type is the general association; a relationship instance links specific entity instances (BIM enrols Sita).",
    "relationship · relationship type · relationship instance · verb phrase · read both ways")

CU("S24 · Concept 2 · [THEORY]","Degree: Unary, Binary, Ternary",
    "The degree of a relationship is the number of entity types that take part in it. Unary (degree 1) relates an entity type to itself; binary (degree 2) relates two types — the most common; ternary (degree 3) relates three types at the same time in one fact.",
    ["Unary: COURSE 'is prerequisite for' COURSE — IT 220 before IT 242.",
     "Binary: STUDENT 'belongs to' PROGRAMME; FEE_INVOICE 'is settled by' PAYMENT.",
     "Ternary: 'Sita scored 68 in IT 242 in the board exam' needs STUDENT, COURSE and EXAM_TYPE together.",
     "A ternary is NOT the same as three binaries (S25 shows why)."],
    "s24_degree.png","Degree = how many different boxes the one fact needs.",
    "~7 min. Use the picture; ask for one more unary from college life (TEACHER supervises TEACHER).")
TB("S24 · Concept 2 · comparison","Unary vs binary vs ternary relationships",
    ["Degree","Entity types","Model College example","Other Nepal example"],
    [["Unary (1)","One, related to itself","COURSE is prerequisite for COURSE","EMPLOYEE supervises EMPLOYEE (bank)"],
     ["Unary (1)","One, related to itself","TEACHER mentors TEACHER (new staff)","MEMBER refers MEMBER (cooperative)"],
     ["Binary (2)","Two","PROGRAMME enrols STUDENT","DOCTOR treats PATIENT"],
     ["Binary (2)","Two","FEE_INVOICE is settled by PAYMENT","CUSTOMER places ORDER (Daraz)"],
     ["Ternary (3)","Three at once","STUDENT–COURSE–EXAM_TYPE → marks","DOCTOR prescribes DRUG to PATIENT"],
     ["Ternary (3)","Three at once","TEACHER–COURSE–ROOM → timetable slot","VENDOR supplies PART to WAREHOUSE"]],
    widths=[1.3,1.8,3.0,2.8])
CA("S24 · Concept 2 · [THEORY]","Degree of a Relationship",
    "The SIS needs all three degrees. Unary: the curriculum says IT 220 (DBMS) is a prerequisite for IT 242 — both are COURSEs. Binary: every STUDENT belongs to a PROGRAMME. Ternary: a mark only makes sense with a student, a course AND an exam type — '68 in IT 242' is incomplete until you know it was the board exam, not the first internal.",
    "\"Unary means one-to-one.\" No — unary is about DEGREE (how many entity types: one), not cardinality. A unary relationship can be 1:1, 1:M or M:N; the prerequisite relationship is unary AND many-to-many.",
    "The degree of a relationship is the number of entity types participating in it. A unary (recursive) relationship links instances of one entity type (COURSE is prerequisite for COURSE); a binary relationship links two entity types and is the most common (PROGRAMME enrols STUDENT); a ternary relationship links three entity types simultaneously (STUDENT, COURSE, EXAM_TYPE for marks) and is not equivalent to three binary relationships.",
    "degree · unary / recursive · binary · ternary · n-ary")

CU("S24 · Concept 3 · [THEORY]","Cardinality: Minimum & Maximum",
    "Cardinality is the number of instances of one entity that can (or must) be associated with each instance of another. Each end of a line carries a MINIMUM (0 = optional, 1 = mandatory) and a MAXIMUM (1 or many). In crow's foot the inner symbol is the maximum, the outer the minimum.",
    ["Symbols: circle = 0, bar = 1, crow's foot = many. Pairs: ||, o|, |<, o<.",
     "Read the symbols at the FAR end: 'each STUDENT belongs to exactly one (||) PROGRAMME'.",
     "Minimum = participation (must it have one?); maximum = 'one or many?'.",
     "Chen writes the same as (min,max) or 1:N with double lines for mandatory."],
    "s24_crowsfoot_symbols.png","Inside = most, outside = least. Circle = may, bar = must.",
    "~8 min. Drill the four symbols until students say them aloud.")
TB("S24 · Concept 3 · comparison","Minimum vs maximum cardinality",
    ["Dimension","Minimum cardinality","Maximum cardinality"],
    [["Question it answers","MUST an instance be related? (0 or 1)","HOW MANY can it be related to? (1 or many)"],
     ["Also called","Participation / optionality","Connectivity"],
     ["Crow's-foot position","Outer symbol (further from box)","Inner symbol (touching box)"],
     ["Symbols","Circle = 0; bar = 1","Bar = 1; crow's foot = many"],
     ["SIS example","Invoice may have 0 payments (unpaid)","Invoice may have MANY payments (instalments)"],
     ["Wrong choice causes","Real cases rejected / impossible ones allowed","Data can't be stored / duplicated"]],
    widths=[1.8,3.0,3.0])
TB("S24 · Concept 3 · comparison","Crow's-foot symbols and their Chen equivalents",
    ["Crow's foot","Reads as","Chen (min,max)","Chen line","SIS example (at this end)"],
    [["||","exactly one","(1,1)","double line + 1","PROGRAMME end of enrols"],
     ["o|","zero or one","(0,1)","single line + 1","PROGRAMME end of coordinates"],
     ["|<","one or many","(1,N)","double line + N","GUARDIAN end of has"],
     ["o<","zero or many","(0,N)","single line + N","PAYMENT end of is settled by"]],
    widths=[1.4,1.6,1.6,1.9,2.9],
    note="In Chen (IT 220) a double line means total = mandatory participation; crow's foot shows the same with a bar instead of a circle.")
add_image_slide("S24 · Concept 3 · notation","The same relationship in crow's foot and in Chen","s24_chen_vs_crowsfoot.png",
    "Same meaning: a programme enrols 0..many students; each student belongs to exactly one programme.")
CA("S24 · Concept 3 · [THEORY]","Cardinality",
    "PROGRAMME ||——o< STUDENT. At the STUDENT end, o< says a programme enrols ZERO or MANY students (a newly approved MBA may have none yet). At the PROGRAMME end, || says a student belongs to EXACTLY ONE programme (min 1: no student without a programme; max 1: no double programmes at Model College).",
    "\"Read the symbol next to the entity you start from.\" It is the opposite: to say how many PROGRAMMEs one STUDENT has, read the symbol at the PROGRAMME end — the far end. Reading the near end reverses the meaning.",
    "Cardinality is the number of instances of entity B that can or must be associated with each instance of entity A. Minimum cardinality (0 optional, 1 mandatory) and maximum cardinality (1 or many) are both shown at each end of the relationship line; in crow's-foot notation the symbol next to an entity is the maximum and the outer symbol the minimum (circle 0, bar 1, crow's foot many). Chen shows the same as (min,max) or 1:N labels.",
    "cardinality · minimum (optional/mandatory) · maximum (one/many) · crow's foot · (min,max)")

CU("S24 · Concept 4 · [EXAMPLE]","From a Business Sentence to Cardinality",
    "Cardinality comes from business rules, not from guessing. For each relationship ask four questions — two in each direction: Can it have none? Can it have more than one? The answers are the min and max at each end. Then read the whole line back to a user to confirm it.",
    ["Direction A→B: 'Can one A have no B?' (min) · 'more than one B?' (max) — write at the B end.",
     "Direction B→A: same two questions — write at the A end.",
     "Overall type: 1:1, 1:M or M:N comes from the two maximums.",
     "Read it back: 'Each invoice is settled by zero or many payments' — does the accountant agree?"],
    "s24_cardinality_read.png","Four questions, two directions, one confirmation.",
    "~6 min. Then the six-relationship solved problem.")
TB("S24 · Concept 4 · examples","1:1, 1:M and M:N — examples from the college and beyond",
    ["Type","Relationship","Why this maximum","Consequence if modelled wrongly"],
    [["1:1","TEACHER coordinates PROGRAMME","One coordinator per programme","Two coordinators sign conflicting notices"],
     ["1:1","STUDENT has LIBRARY_CARD","One active card each","Fines charged to wrong card"],
     ["1:M","PROGRAMME enrols STUDENT","Student is in one programme","Double-counted students in reports"],
     ["1:M","FEE_INVOICE is settled by PAYMENT","Instalments allowed","2nd instalment can't be recorded"],
     ["1:M","STUDENT submits EXAM_FORM","One form per exam per student","Back-paper forms rejected"],
     ["M:N","STUDENT takes COURSE","Many each way","Only one course per student storable"],
     ["M:N","COURSE is prerequisite for COURSE","Many each way","Only one prerequisite storable"],
     ["M:N","CUSTOMER buys PRODUCT (Daraz)","Many each way","Order history lost"]],
    widths=[0.9,2.9,2.2,2.9])
TB("S24 · Concept 4 · scaffolding","Business sentence → cardinality symbols",
    ["Business sentence (from users)","Min","Max","Symbol at that end"],
    [["'A new programme may have no students yet'","0","many","o< at STUDENT"],
     ["'Every student must be in exactly one programme'","1","1","|| at PROGRAMME"],
     ["'Every student gives at least one guardian'","1","many","|< at GUARDIAN"],
     ["'A teacher may coordinate one programme or none'","0","1","o| at PROGRAMME"],
     ["'An unpaid invoice has no payments; some have 2–3'","0","many","o< at PAYMENT"],
     ["'Each payment is for exactly one invoice'","1","1","|| at FEE_INVOICE"]],
    widths=[4.0,0.8,0.9,2.3])
CA("S24 · Concept 4 · [EXAMPLE]","From Business Sentence to Cardinality",
    "The analyst asks Model College's accountant four questions about FEE_INVOICE and PAYMENT. 'Can an invoice have no payment?' — yes, until paid (min 0). 'More than one?' — yes, instalments (max many). 'Can a payment exist without an invoice?' — never (min 1). 'Pay two invoices at once?' — no, one receipt per invoice (max 1). Result: FEE_INVOICE ||——o< PAYMENT.",
    "\"Most relationships are 1:M, so default every line to ||——o<.\" Defaults hide real rules: making GUARDIAN optional (o<) lets students be admitted with no emergency contact. Ask all four questions for every line.",
    "Cardinalities are derived from business rules by asking, in each direction, whether an instance may have none (minimum 0 or 1) and whether it may have more than one (maximum 1 or many). The answers are written at the far end of the line, the overall type (1:1, 1:M, M:N) follows from the two maximums, and the relationship is read back to users in sentences to confirm it.",
    "1:1 · 1:M · M:N · business rule · read-back · four questions")

add_solved_problem("S24 · Solved problem · [EXAMPLE]","Cardinalities for six college relationships",
    "Give min/max at both ends, the crow's-foot symbols and the type (1:1, 1:M, M:N) for: (a) PROGRAMME–STUDENT (b) STUDENT–GUARDIAN (c) STUDENT–COURSE (d) FEE_INVOICE–PAYMENT (e) TEACHER–PROGRAMME 'coordinates' (f) STUDENT–EXAM_FORM. Use Model College's rules.",
    ["(a) Programme may have 0 students, many max → o< at STUDENT. Student in exactly 1 programme → || at PROGRAMME. 1:M.",
     "(b) Student lists ≥1 guardian → |< at GUARDIAN. Guardian record belongs to exactly 1 student → ||. 1:M (mandatory both sides).",
     "(c) Fresher may have 0 courses yet, many later → o< at COURSE; new elective 0 students → o< at STUDENT. M:N.",
     "(d) Unpaid invoice 0 payments, instalments many → o< at PAYMENT; payment for exactly 1 invoice → ||. 1:M.",
     "(e) Each PROGRAMME has exactly 1 coordinator → || at the TEACHER end. A teacher coordinates 0 or 1 programme → o| at the PROGRAMME end. 1:1.",
     "(f) Student submits 0 forms before the first exam, many later → o< at EXAM_FORM; form from exactly 1 student → ||. 1:M."],
    "(a) PROGRAMME ||——o< STUDENT, 1:M · (b) STUDENT ||——|< GUARDIAN, 1:M · (c) STUDENT >o——o< COURSE, M:N · (d) FEE_INVOICE ||——o< PAYMENT, 1:M · (e) TEACHER ||——o| PROGRAMME, 1:1 (each programme exactly one coordinator; a teacher coordinates zero or one) · (f) STUDENT ||——o< EXAM_FORM, 1:M.",
    "~8 min.")
add_image_slide("S24 · Solved problem · diagram","The six relationships drawn in crow's foot","s24_six_relationships.png",
    "Read each symbol at the FAR end: e.g. (e) each PROGRAMME has exactly one (||) coordinating TEACHER; a TEACHER coordinates zero or one (o|) PROGRAMME.")

add_activity("S24 — 'Four questions'  ·  ~5 min",
    ["In pairs (3 min), ask the four cardinality questions for: TEACHER teaches COURSE, and COURSE belongs to PROGRAMME.",
     "Draw each with crow's-foot symbols and read it back in two sentences.",
     "Share (2 min)."],
    "TEACHER ||——o< COURSE: a teacher teaches 0..many courses (a new teacher may have none); each course has exactly 1 course teacher (college rule). PROGRAMME ||——|< COURSE: a programme offers 1..many courses; each course belongs to exactly 1 programme. Accept M:N for teaches if students argue that several teachers share a course — then it needs ENROLMENT-style resolution (S25).",
    "ACTIVITY [~5 min].")
add_quiz("S24 — Quick Check  ·  ~5 min",
    [("Q1.  In crow's foot, the symbol touching the entity box shows the:","q"),
     ("a) minimum   b) ✅ maximum   c) degree   d) identifier","a"),
     ("Q2.  'o<' at the PAYMENT end of FEE_INVOICE–PAYMENT means each invoice has:","q"),
     ("a) exactly one payment   b) one or many   c) ✅ zero or many payments   d) zero or one","a"),
     ("Q3.  COURSE is prerequisite for COURSE is:","q"),
     ("a) binary 1:1   b) ✅ unary M:N   c) ternary   d) unary 1:1","a"),
     ("     Why: one entity type (unary); a course can have many prerequisites and be one for many.","o"),
     ("Q4.  Chen's (1,N) equals which crow's-foot pair?","q"),
     ("a) o<   b) ||   c) ✅ |<   d) o|","a"),
     ("Discussion: should STUDENT–GUARDIAN be o< or |< at the guardian end? Who decides?","o")],
    "QUIZ [~5 min].")
add_summary("S24 · Summary  ·  [~2 min]",
    ["A relationship is a named verb line between entity types; read it in both directions.",
     "Degree = number of entity types: unary (COURSE–COURSE), binary (PROGRAMME–STUDENT), ternary (STUDENT–COURSE–EXAM_TYPE).",
     "Cardinality = min (circle 0 / bar 1, outer) + max (bar 1 / crow's foot many, inner), read at the FAR end; from four business questions."],
    "Cardinality becomes NOT NULL, foreign keys and validation in the real SIS. One wrong circle lets a student enrol with no programme — or blocks a real instalment payment.",
    "S25 — associative entities: resolving M:N, attributes on relationships, unary and ternary in practice, and the SIS walk-through.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S25
DIV("Session 25 · Unit 5 lecture hour 10 (of 12)","Associative Entities & the SIS Walk-through",
    "Sita took IT 242 in the 5th semester of 2083 — and failed, so she takes it again in 2084. Where do 'semester' and 'year' live? Not in STUDENT (she has many), not in COURSE (it has many students). They belong to the RELATIONSHIP itself. Today that relationship grows into an entity of its own: ENROLMENT.",
    "OPENING HOOK [~5 min]. Let students try to place 'semester' before revealing.")

CU("S25 · Concept 1 · [THEORY]","Associative Entities",
    "An associative entity (gerund) is a relationship that the modeller turns into an entity type because it has attributes of its own or takes part in other relationships. It links the original entities through two (or three) 1:M relationships. ENROLMENT is the associative entity for STUDENT takes COURSE.",
    ["Attributes that describe the LINK (semester, year, grade) can't sit in either end entity.",
     "Drawn as a box (VG: rounded corners) with crow's feet pointing AT it from both sides.",
     "Its identifier is usually the parents' identifiers plus any extras, or a surrogate (enrolment_id).",
     "Unit 6 preview: every M:N relationship becomes a separate table anyway."],
    "s25_mn_resolve.png","Facts about the pairing live in the pairing.",
    "~9 min. Build the 'after' picture live from the 'before'.")
TB("S25 · Concept 1 · comparison","M:N relationship vs associative entity",
    ["Dimension","Plain M:N relationship","Associative entity"],
    [["Drawn as","One line, crow's feet at both ends","Box with two 1:M lines pointing at it"],
     ["Can hold attributes?","Not in VG crow's foot","Yes (semester, year, grade)"],
     ["Can relate to others?","No","Yes (e.g. MARKS could link to ENROLMENT)"],
     ["Cardinality","many — many","each parent 1 — many associative"],
     ["When enough","No facts about the pairing","Facts about the pairing exist"],
     ["SIS example","COURSE is prerequisite for COURSE","ENROLMENT (student, course, semester, year)"]],
    widths=[1.8,3.0,3.0])
TB("S25 · Concept 1 · decision aid","When to convert a relationship to an associative entity (VG's four tests)",
    ["Test","Question","ENROLMENT","PREREQUISITE (no min grade)"],
    [["1 Many–many","Are the relationship's ends all 'many'?","Yes","Yes"],
     ["2 Own meaning","Do users talk about it as a thing?","Yes — 'my enrolment'","Not really"],
     ["3 Own attributes","Does it have attributes besides the link?","Yes — semester, year","No"],
     ["4 Own relationships","Does it relate to other entities?","Could (marks, attendance)","No"],
     ["Decision","","➜ Associative entity","➜ Keep as relationship"]],
    widths=[1.7,3.0,2.0,2.2],
    note="One 'yes' to tests 3 or 4 is usually enough to convert. If later the college adds 'minimum grade required', PREREQUISITE becomes an associative entity too.")
TB("S25 · Concept 1 · examples","Associative entities in the college and beyond",
    ["Pairing (M:N)","Associative entity","Its own attributes","Benefit"],
    [["STUDENT – COURSE","ENROLMENT","semester, year, grade","Repeat attempts tracked"],
     ["COURSE – COURSE","PREREQUISITE","min_grade","Registration blocks unready students"],
     ["TEACHER – COURSE (if shared)","TEACHING_ASSIGNMENT","semester, section, hours","Workload per semester"],
     ["STUDENT – SCHOLARSHIP","AWARD","amount, year, approved_by","Who got how much, when"],
     ["CUSTOMER – PRODUCT (Daraz)","ORDER_LINE","quantity, price","Correct invoices"],
     ["PATIENT – DOCTOR (hospital)","APPOINTMENT","date, time, fee","No double bookings"],
     ["MEMBER – LOAN SCHEME (cooperative)","LOAN_ACCOUNT","principal, rate, start","Interest computed per loan"]],
    widths=[2.6,2.0,2.3,2.0])
CA("S25 · Concept 1 · [THEORY]","Associative Entities",
    "In the SIS, STUDENT >o——o< COURSE becomes STUDENT ||——o< ENROLMENT >o——|| COURSE. Each ENROLMENT row is one student in one course in one semester-year: 10234 · IT 242 · 5 · 2083 · grade F, then 10234 · IT 242 · 5 · 2084 · grade B. Both attempts are kept — impossible with a plain M:N line.",
    "\"Just add semester to STUDENT.\" A student takes many courses over many semesters, so STUDENT would need semester1, semester2… — a repeating group. The fact describes the pairing, so it belongs on the associative entity.",
    "An associative entity (gerund) is an entity type that associates the instances of one or more entity types and contains attributes peculiar to that association. A many-to-many relationship is converted into one when it has its own attributes, its own meaning to users, or participates in other relationships. The M:N becomes two 1:M relationships with the 'many' ends at the associative entity, e.g. STUDENT ||——o< ENROLMENT >o——|| COURSE.",
    "associative entity · gerund · M:N resolution · relationship attribute · composite identifier")

CU("S25 · Concept 2 · [EXAMPLE]","How Cardinalities Move When You Resolve M:N",
    "When an M:N line becomes an associative entity, the 'many' ends move to point at the new entity, and each parent end becomes exactly-one (||): each enrolment belongs to one student and one course. The old minimums stay on the associative side: a student may still have zero enrolments.",
    ["Before: STUDENT >o——o< COURSE (each side 0..many).",
     "After, STUDENT side: STUDENT ||——o< ENROLMENT (a student has 0..many enrolments).",
     "After, COURSE side: ENROLMENT >o——|| COURSE (each enrolment is for exactly one course).",
     "Check: every instance of the associative entity needs ALL its parents — mandatory one on each."],
    None,"Crow's feet point INTO the associative entity; bars stay on the parents.",
    "~5 min. Do the before/after table on the board.")
TB("S25 · Concept 2 · scaffolding","Before and after resolving STUDENT takes COURSE",
    ["End","Before (M:N)","After (via ENROLMENT)","Reads as"],
    [["At COURSE (from STUDENT)","o< courses","o< enrolments at ENROLMENT","A student has 0..many enrolments"],
     ["At STUDENT (from COURSE)","o< students","o< enrolments at ENROLMENT","A course has 0..many enrolments"],
     ["At STUDENT (from ENROLMENT)","—","|| at STUDENT","Each enrolment is for exactly 1 student"],
     ["At COURSE (from ENROLMENT)","—","|| at COURSE","Each enrolment is for exactly 1 course"]],
    widths=[2.4,1.7,2.4,3.0])
CA("S25 · Concept 2 · [EXAMPLE]","Moving Cardinalities",
    "Bikash (10235) has registered for nothing yet in his first week, so he has zero ENROLMENT rows — the o< minimum survives on the associative side. But an ENROLMENT row like '10235 · IT 105 · 1 · 2083' can never exist without both Bikash and IT 105 — hence || at both parents.",
    "\"Keep the circles at the parent ends after resolving.\" An enrolment for no student, or for no course, is meaningless. The parent ends of an associative entity are always mandatory-one (||); optionality moves to the crow's-foot ends.",
    "To resolve an M:N relationship, the relationship becomes an associative entity linked to each original entity by a one-to-many relationship. The maximum 'many' and the original minimum (0 or 1) are placed at the associative-entity end of each new line, while each original entity end becomes mandatory one (||), because every associative instance must relate to exactly one instance of each parent.",
    "resolve M:N · associative entity · mandatory one · cardinality transfer")

CU("S25 · Concept 3 · [THEORY]","Unary and Ternary Relationships in Practice",
    "A unary relationship links an entity type to itself; draw the line looping back to the same box. A ternary relationship records one fact that needs three entity types at once; draw it as an associative entity with three 1:M lines. A ternary cannot be replaced by three binaries without losing meaning.",
    ["Unary 1:M: TEACHER mentors TEACHER (one senior mentors many juniors).",
     "Unary M:N: COURSE is prerequisite for COURSE — becomes PREREQUISITE if it gains min_grade.",
     "Ternary: MARKS = (student, course, exam_type, marks) — exactly the case-bible MARKS.",
     "Three binaries (student–course, course–exam, student–exam) can't say WHICH mark belongs to which combination."],
    "s25_ternary_marks.png","One fact, three parents → one associative entity.",
    "~8 min. Show the three-binary failure with the table.")
TB("S25 · Concept 3 · comparison","Ternary relationship vs three binary relationships",
    ["Question","Ternary MARKS (student, course, exam_type)","Three separate binaries"],
    [["Can we store 'Sita, IT 242, board, 68'?","Yes — one row","Only as three disconnected pairs"],
     ["Which exam was 68 for?","Known","Lost — Sita took IT 242 in 3 exams"],
     ["Which course was 68 in?","Known","Lost — board exam has 6 courses"],
     ["Can we list all board-exam marks of a course?","Yes","Only by guessing"],
     ["Identifier","student + course + exam_type","No single row holds the fact"],
     ["Verdict","✅ Correct","✗ Information loss"]],
    widths=[3.0,3.0,2.6])
CA("S25 · Concept 3 · [THEORY]","Unary & Ternary",
    "Model College records marks for each course in 1st internal, 2nd internal, pre-board and board exams. 'Sita · IT 242 · board · 68' is ONE fact needing all three. Modelled as three binaries, the SIS would know Sita took IT 242 and Sita sat the board exam — but not that 68 was her board mark in IT 242 rather than in IT 230.",
    "\"A ternary is just three binary relationships drawn together.\" Splitting it loses which combination a value belongs to. Use a ternary (associative entity with three parents) whenever one attribute (marks) depends on all three entities at once.",
    "A unary relationship associates instances of a single entity type (e.g. COURSE is prerequisite for COURSE) and may be 1:1, 1:M or M:N. A ternary relationship is a simultaneous association among instances of three entity types (STUDENT, COURSE, EXAM_TYPE for marks); it is best drawn as an associative entity with three one-to-many relationships, and it is not equivalent to three binary relationships, which would lose information.",
    "unary · recursive · ternary · associative entity · information loss")

add_solved_problem("S25 · Solved problem 1 · [EXAMPLE]","Resolve STUDENT–COURSE with ENROLMENT",
    "Model College needs to record which semester and year each student took each course, including repeats after failing, and later the grade. Model STUDENT takes COURSE correctly.",
    ["Check the maximums: a student takes many courses; a course has many students → M:N.",
     "Ask where 'semester', 'year', 'grade' belong: not STUDENT, not COURSE → the relationship.",
     "Apply VG's tests: own attributes (yes), own meaning ('my enrolment', yes) → associative entity ENROLMENT.",
     "Draw STUDENT ||——o< ENROLMENT >o——|| COURSE; parent ends mandatory one.",
     "Identifier: student + course + semester + year (repeats differ by year), or surrogate enrolment_id."],
    "ENROLMENT (semester, year, grade-optional), identified by student_id + course_code + semester + year. STUDENT ||——o< ENROLMENT: a student has 0..many enrolments. ENROLMENT >o——|| COURSE: a course has 0..many enrolments; each enrolment is for exactly one course. Sita's two IT 242 attempts are two rows.",
    "~5 min.")
add_solved_problem("S25 · Solved problem 2 · [EXAMPLE]","A unary relationship — course prerequisites",
    "The BIM curriculum says some courses need others first, e.g. IT 220 DBMS before IT 242 (illustrative). A course may need several earlier courses, and one course may be needed by several later ones. Later the college wants a minimum grade (e.g. C). Model it.",
    ["Only one entity type is involved (COURSE) → unary.",
     "A course can have many prerequisites, and be a prerequisite for many → M:N, both minimums 0 (most courses have none).",
     "Draw COURSE >o——o< COURSE as a loop labelled 'is prerequisite for'.",
     "When min_grade is added it is a fact about the PAIR → convert to associative entity PREREQUISITE.",
     "PREREQUISITE has two 1:M lines to COURSE: 'requires' and 'is required by'; identifier = course + required course."],
    "Without attributes: unary M:N loop on COURSE (o< both ends). With min_grade: PREREQUISITE(min_grade) linked twice to COURSE — COURSE ||——o< PREREQUISITE (requires) and COURSE ||——o< PREREQUISITE (is required by). Row: IT 242 requires IT 220, min_grade C.",
    "~4 min.")
add_image_slide("S25 · Solved problem 2 · diagram","Unary prerequisite — as a relationship and as an associative entity","s25_unary_prereq.png",
    "Left: enough while there are no facts about the pair. Right: needed once min_grade is recorded.")
add_solved_problem("S25 · Solved problem 3 · [EXAMPLE]","A ternary relationship — MARKS",
    "Model College keeps marks for every student, in every course, in every exam type (internal 1, internal 2, pre-board, board). Exam types have a name and a weight. Model it so 'Sita scored 68 in IT 242 in the board exam' is stored once and unambiguously.",
    ["Find the entity types the fact needs: STUDENT, COURSE and the kind of exam → add EXAM_TYPE (exam_type, name, weight).",
     "The mark depends on all three at once → ternary, degree 3.",
     "Test with three binaries: they lose which course/exam a mark belongs to → reject.",
     "Draw MARKS as an associative entity with attribute marks and three 1:M lines; each parent end ||, MARKS end o<.",
     "Identifier = student + course + exam_type (matches MARKS in the case bible)."],
    "MARKS (marks) associates STUDENT, COURSE and EXAM_TYPE: STUDENT ||——o< MARKS, COURSE ||——o< MARKS, EXAM_TYPE ||——o< MARKS. Identifier student_id + course_code + exam_type. Business rule (S26) still needed: a mark is accepted only if the student is enrolled in that course.",
    "~5 min.")
add_image_slide("S25 · Solved problem 3 · diagram","Ternary MARKS — diamond view and associative-entity view","s25_ternary_marks.png",
    "Crow's foot normally draws a ternary as an associative entity (right); the diamond (left) is the general E-R idea.")
add_image_slide("S25 · SIS walk-through · [EXAMPLE]","SIS walk-through (1/2) — the academic side","s25_sis_academic.png",
    "TEACHER coordinates PROGRAMME (1:1) and teaches COURSE (1:M); PROGRAMME offers COURSE and enrols STUDENT; STUDENT has GUARDIAN; ENROLMENT resolves STUDENT–COURSE; COURSE prerequisite loop.")
TB("S25 · SIS walk-through · reading","Reading the academic model aloud — every line, both ways",
    ["Relationship","Forward reading","Backward reading"],
    [["TEACHER coordinates PROGRAMME","A teacher coordinates 0 or 1 programme","A programme has exactly 1 coordinator"],
     ["TEACHER teaches COURSE","A teacher teaches 0..many courses","A course is taught by exactly 1 teacher"],
     ["PROGRAMME offers COURSE","A programme offers 1..many courses","A course belongs to exactly 1 programme"],
     ["PROGRAMME enrols STUDENT","A programme enrols 0..many students","A student is in exactly 1 programme"],
     ["STUDENT has GUARDIAN","A student has 1..many guardians","A guardian record is for exactly 1 student"],
     ["STUDENT–ENROLMENT–COURSE","A student has 0..many enrolments","A course has 0..many enrolments"],
     ["COURSE prerequisite COURSE","A course requires 0..many courses","A course is required by 0..many"]],
    widths=[2.6,3.0,3.0])

add_activity("S25 — 'Find the hidden associative entity'  ·  ~5 min",
    ["In pairs (3 min): a student can receive several scholarships (merit, Dalit, sports) over the years; each scholarship type is given to many students; the college records amount and year of each award.",
     "Is it M:N? Which attributes belong to the pairing? Draw the associative entity with cardinalities.",
     "Share (2 min)."],
    "STUDENT >o——o< SCHOLARSHIP is M:N with attributes amount and year on the pairing → associative entity AWARD: STUDENT ||——o< AWARD >o——|| SCHOLARSHIP. Identifier: student + scholarship + year (or award_id).",
    "ACTIVITY [~5 min].")
add_quiz("S25 — Quick Check  ·  ~5 min",
    [("Q1.  'semester' and 'year' in STUDENT takes COURSE belong to:","q"),
     ("a) STUDENT   b) COURSE   c) ✅ the associative entity ENROLMENT   d) PROGRAMME","a"),
     ("Q2.  After resolving M:N, the parent ends of the new lines are:","q"),
     ("a) o<   b) ✅ || (exactly one)   c) o|   d) |<","a"),
     ("Q3.  Why can't three binaries replace the ternary MARKS?","q"),
     ("a) too many lines   b) ✅ they lose which student-course-exam combination a mark belongs to   c) Chen forbids it   d) they can","a"),
     ("Discussion: should MARKS link to ENROLMENT instead of directly to STUDENT and COURSE? What would that guarantee?","o")],
    "QUIZ [~5 min].")
add_summary("S25 · Summary  ·  [~2 min]",
    ["An associative entity turns a relationship with its own facts into a box; crow's feet point at it, parents get ||.",
     "Convert when the relationship has attributes, its own meaning, or its own relationships (ENROLMENT yes, bare prerequisite no).",
     "Unary = loop on one box; ternary = one fact needing three parents (MARKS) — never three binaries."],
    "Every Nepali system that tracks 'who did what, when' — appointments, orders, loan accounts, enrolments — is built on associative entities.",
    "S26 — supertypes and subtypes, and business rules: integrity, domains and triggering operations.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S26
DIV("Session 26 · Unit 5 lecture hour 11 (of 12)","Supertypes, Subtypes & Business Rules",
    "Model College's payments come in three kinds: cash (receipt book number, who received it), eSewa/Khalti (wallet transaction reference), and bank deposit (bank, voucher number). One PAYMENT box with every column leaves two-thirds empty on every row. And what stops someone entering a payment for invoice INV-999 that does not exist? Today: subtypes and rules.",
    "OPENING HOOK [~5 min]. Agenda: supertype/subtype → completeness & disjointness → business rules → integrity, domains, triggers.")

CU("S26 · Concept 1 · [THEORY]","Supertypes & Subtypes",
    "A subtype is a subgroup of an entity type that has attributes or relationships of its own; the general entity type is the supertype. Shared attributes stay in the supertype; each subtype holds only what is unique to it, and inherits everything from the supertype.",
    ["Use subtypes when some instances have extra attributes or relationships others don't.",
     "PAYMENT (amount, paid_on, method) → CASH_PAYMENT, ONLINE_PAYMENT, BANK_DEPOSIT.",
     "Generalisation = spot common features and create the supertype (bottom-up).",
     "Specialisation = split a supertype into subtypes (top-down)."],
    "s26_payment_subtypes.png","Common stuff goes up; special stuff goes down.",
    "~8 min. Ask: what attribute would be empty on a cash payment in one big table?")
TB("S26 · Concept 1 · comparison","Generalisation vs specialisation",
    ["Dimension","Generalisation","Specialisation"],
    [["Direction","Bottom-up: many types → one supertype","Top-down: one type → subtypes"],
     ["Trigger","Several entity types share attributes","Some instances have unique attributes"],
     ["SIS example","STUDENT, TEACHER, STAFF all have name, dob, phone → PERSON","PAYMENT → CASH / ONLINE / BANK_DEPOSIT"],
     ["Other Nepal example","SAVINGS, FIXED accounts → ACCOUNT","VEHICLE → BUS / TRUCK / BIKE (DoTM)"],
     ["Result","Supertype with shared attributes","Subtypes with unique attributes"]],
    widths=[1.7,3.1,3.1])
TB("S26 · Concept 1 · examples","When is a subtype worth drawing?",
    ["Candidate","Unique attributes or relationships?","Decision","Benefit / cost avoided"],
    [["PAYMENT → CASH / ONLINE / BANK","Yes: receipt book vs txn_ref vs voucher","Subtypes","No empty columns; right checks"],
     ["PERSON → STUDENT / TEACHER / STAFF","Yes: programme vs department vs post","Subtypes","Shared contact data once"],
     ["COURSE → LAB / THEORY","Lab: lab room, practical marks","Subtypes","Lab scheduling possible"],
     ["STUDENT → MALE / FEMALE","No unique attributes","✗ Just an attribute (gender)","Avoid pointless boxes"],
     ["FEE_INVOICE → REGULAR / BACK-PAPER","Back-paper: course list, separate fee","Subtypes","Back-paper fee rule enforced"],
     ["PROGRAMME → BIM / BBA / BBS","No unique attributes","✗ Just instances","Avoid confusing types with rows"]],
    widths=[2.6,2.6,1.9,2.0])
CA("S26 · Concept 1 · [THEORY]","Supertypes & Subtypes",
    "The SIS stores every payment in PAYMENT (payment_id, amount, paid_on, method). A cash payment also has receipt_book_no and received_by; an eSewa or Khalti payment has wallet and txn_ref; a bank deposit has bank_name and voucher_no. These go into CASH_PAYMENT, ONLINE_PAYMENT and BANK_DEPOSIT, each inheriting payment_id and amount.",
    "\"Make a subtype for every category value.\" Subtypes are only worth it when the groups have DIFFERENT attributes or relationships. BIM/BBA/BBS are instances of PROGRAMME, and male/female is just an attribute value.",
    "A supertype is a generic entity type that has a relationship with one or more subtypes; a subtype is a subgrouping of the entities in an entity type that is meaningful to the organisation and has attributes or relationships distinct from other subgroups. Subtypes inherit all attributes and relationships of the supertype. Generalisation creates a supertype from similar entity types; specialisation creates subtypes from a supertype.",
    "supertype · subtype · inheritance · generalisation · specialisation")

CU("S26 · Concept 2 · [THEORY]","Completeness, Disjointness & the Discriminator",
    "Two constraints describe a supertype/subtype hierarchy. Completeness: must every supertype instance be in some subtype (total — double line) or not (partial — single line)? Disjointness: can an instance be in only one subtype (disjoint — d) or several (overlap — o)? A subtype discriminator attribute says which.",
    ["Total: every PAYMENT is cash, online or bank. Partial: a peon is STAFF but neither ACCOUNTANT nor LIBRARIAN.",
     "Disjoint: a payment can't be cash AND online. Overlap: the accountant can also be a STUDENT.",
     "Disjoint discriminator: one attribute with one value (method = 'cash').",
     "Overlap discriminator: a set of yes/no flags (is_student, is_teacher, is_staff)."],
    "s26_constraint_grid.png","Double line = everyone must belong; d = only one; o = may be several.",
    "~8 min. Walk all four quadrants of the grid.")
TB("S26 · Concept 2 · comparison","Total vs partial specialisation",
    ["Dimension","Total specialisation","Partial specialisation"],
    [["Rule","Every supertype instance is in ≥1 subtype","Some instances belong to no subtype"],
     ["Notation (VG)","Double line from supertype to circle","Single line"],
     ["SIS example","PAYMENT → cash / online / bank","STAFF → ACCOUNTANT / LIBRARIAN (peon: neither)"],
     ["Other example","VEHICLE → private / public (DoTM)","CUSTOMER → VIP (most are not VIP)"],
     ["If wrongly total","—","Peon can't be stored as staff"],
     ["If wrongly partial","Payments with no kind slip in","—"]],
    widths=[1.7,3.0,3.1])
TB("S26 · Concept 2 · comparison","Disjoint vs overlap",
    ["Dimension","Disjoint (d)","Overlap (o)"],
    [["Rule","An instance is in at most ONE subtype","An instance may be in SEVERAL subtypes"],
     ["Discriminator","Single attribute, one value","Composite of yes/no flags"],
     ["SIS example","PAYMENT: method = cash | eSewa/Khalti | bank","PERSON: is_student, is_teacher, is_staff"],
     ["Real case","One receipt is either cash or online","Accountant who studies evening BBS"],
     ["If wrongly disjoint","—","Staff-student must be entered twice"],
     ["If wrongly overlap","Payment counted as both cash and eSewa","—"]],
    widths=[1.8,3.0,3.0])
TB("S26 · Concept 2 · examples","The four combinations — with consequences",
    ["Supertype → subtypes","Completeness","Disjointness","Why / consequence"],
    [["PAYMENT → CASH / ONLINE / BANK","Total","Disjoint","Every payment exactly one kind — reconciliation works"],
     ["PERSON → STUDENT / TEACHER / STAFF","Total","Overlap","Teacher doing MBA stored once"],
     ["STAFF → ACCOUNTANT / LIBRARIAN","Partial","Disjoint","Peon, guard: neither — still staff"],
     ["COURSE → LAB_COURSE / ONLINE_COURSE","Partial","Overlap","Some courses both, many neither"],
     ["FEE_INVOICE → REGULAR / BACK_PAPER","Total","Disjoint","Back-paper fee rule applies cleanly"],
     ["ACCOUNT → SAVINGS / CURRENT (bank)","Total","Disjoint","Interest rules by account type"],
     ["PATIENT → INPATIENT / OUTPATIENT","Total","Overlap","OPD patient later admitted"]],
    widths=[2.8,1.3,1.3,3.4])
CA("S26 · Concept 2 · [THEORY]","Completeness, Disjointness & Discriminator",
    "For PAYMENT the accountant confirms: every payment is cash, online (eSewa/Khalti) or bank (TOTAL — double line), and never two at once (DISJOINT — d). The discriminator is method: 'cash' → CASH_PAYMENT, 'eSewa' or 'Khalti' → ONLINE_PAYMENT, 'bank' → BANK_DEPOSIT. A new value 'cheque' would be rejected until the model changes.",
    "\"Total means disjoint\" (or \"partial means overlap\"). They are independent: completeness asks 'must it belong to a subtype?', disjointness asks 'may it belong to more than one?'. All four combinations occur (see the grid).",
    "The completeness constraint states whether a supertype instance must also be an instance of at least one subtype (total specialisation, double line) or need not be (partial specialisation, single line). The disjointness constraint states whether an instance may be in only one subtype (disjoint rule, d) or in more than one (overlap rule, o). A subtype discriminator is an attribute of the supertype whose values determine the subtype(s): a single attribute for disjoint, a composite of flags for overlap.",
    "completeness · total / partial specialisation · disjointness · disjoint / overlap · subtype discriminator")

add_solved_problem("S26 · Solved problem 1 · [EXAMPLE]","PERSON → STUDENT / TEACHER / STAFF",
    "The SIS stores students, teachers and non-teaching staff. All have name, dob, phone, address. Students have a programme and TU registration; teachers a department and qualification; staff a post and section. The accountant studies evening BBS; two teachers do an MBA at the college. Guardians are kept in their own GUARDIAN entity. Draw the hierarchy with constraints and discriminator.",
    ["Shared attributes (name, dob, phone, address) → supertype PERSON with identifier person_id.",
     "Unique attributes → subtypes STUDENT (programme via relationship, TU reg.), TEACHER (department, qualification), STAFF (post, section).",
     "Completeness: is every PERSON stored at least one of the three? Guardians live in GUARDIAN, so yes → TOTAL (double line).",
     "Disjointness: the accountant is STAFF and STUDENT; MBA teachers are TEACHER and STUDENT → OVERLAP (o).",
     "Overlap needs a composite discriminator: is_student, is_teacher, is_staff (Y/N each)."],
    "PERSON (person_id, name, dob, phone, address) → STUDENT, TEACHER, STAFF with total specialisation (double line) and overlap rule (o). Discriminator: flags is_student, is_teacher, is_staff. Contact details are stored once even for the staff-student. (The capstone keeps STUDENT and TEACHER as plain entities to match the case bible — this hierarchy is the refinement.)",
    "~6 min.")
add_image_slide("S26 · Solved problem 1 · diagram","PERSON supertype — total specialisation, overlap rule","s26_person_hierarchy.png",
    "Double line = total; o = overlap; the flags on each subtype line are the discriminator values.")

CU("S26 · Concept 3 · [THEORY]","Business Rules",
    "A business rule is a statement that defines or constrains some aspect of the business — how data may be created, changed or related. Many rules are drawn in the E-R diagram (cardinality, identifiers); the rest are written beside it so the database and programs can enforce them.",
    ["Rules come from policies, laws, procedures and the people who run them (accountant, exam chief).",
     "Good rules: declarative, precise, atomic, consistent, expressible, distinct, in business words.",
     "Cardinality IS a rule: 'every student is in exactly one programme'.",
     "Rules the ERD can't draw: 'dues = 0 before an exam form'; 'late fee NPR 50/day, max 1,000'."],
    None,"The ERD draws the skeleton; business rules are the laws it must obey.",
    "~6 min. Rewrite one vague rule into a good one with the class.")
TB("S26 · Concept 3 · examples","Bad vs good business rules — Model College",
    ["Weak rule (as users say it)","Problem","Good rule (declarative, precise, atomic)"],
    [["'Fees should be paid on time'","Vague","An invoice is overdue the day after its due_date"],
     ["'Charge a late fee'","Not precise","Late fee = NPR 50 per overdue day, maximum NPR 1,000"],
     ["'Check dues and marks before exams'","Not atomic (2 rules)","An exam form is accepted only if dues = 0"],
     ["'The system loops through invoices…'","Procedural, not declarative","Dues = sum of unpaid invoice balances"],
     ["'Scholarships are handled'","Not expressible","A scholarship reduces the invoice amount"],
     ["'Back-paper students pay more'","Not precise","A back-paper invoice has a separate per-course fee"]],
    widths=[2.9,1.9,3.8])
CA("S26 · Concept 3 · [THEORY]","Business Rules",
    "The exam chief says 'we check fees before exams'. The analyst rewrites it as two atomic, declarative rules: (1) 'Dues = total of unpaid invoice balances, including late fees'; (2) 'An EXAM_FORM may be accepted only if the student's dues = 0'. Now Fewa Tech's developers can enforce rule 2 exactly — no more result-day arguments.",
    "\"Business rules are the programmer's job.\" Rules are owned by the business and captured in analysis. If the analyst leaves them vague, each developer guesses differently, and the same student is blocked in one screen and accepted in another.",
    "A business rule is a statement that defines or constrains some aspect of the business, intended to assert business structure or control its behaviour. Many rules are expressed in the E-R diagram (identifiers, cardinalities, subtype constraints); others are documented alongside it. Good rules are declarative, precise, atomic, consistent, expressible, distinct and business-oriented.",
    "business rule · declarative · atomic · precise · constraint · policy")

CU("S26 · Concept 4 · [THEORY]","Integrity Rules: Entity, Referential, Domains & Triggers",
    "Valacich & George name four kinds of rule a data model must enforce: entity integrity (a unique, non-null identifier), referential integrity (a link must point to an instance that exists), domains (allowed values of an attribute) and triggering operations (rules fired by an insert, update or delete).",
    ["Entity integrity: no FEE_INVOICE without an invoice_no; no two with the same one.",
     "Referential integrity: a PAYMENT for INV-999 is rejected if INV-999 does not exist.",
     "Domain: method ∈ {cash, eSewa, Khalti, bank}; amount > 0; due_date is a valid BS date.",
     "Triggering operation: on insert EXAM_FORM, if dues > 0 then reject the form."],
    "s26_integrity.png","Key present · link real · value allowed · event checked.",
    "~8 min. Point at each red cell in the picture and name the rule it breaks.")
TB("S26 · Concept 4 · comparison","The four kinds of integrity rule",
    ["Rule type","Protects","SIS example","Violation looks like"],
    [["Entity integrity","Every instance identifiable","invoice_no unique, never null","Invoice with blank number"],
     ["Referential integrity","Links point to real instances","PAYMENT's invoice must exist","Payment for INV-999 (no such invoice)"],
     ["Domain","Attribute values are valid","amount > 0; method in list","Amount −500; method 'cheque'"],
     ["Triggering operation","Event-driven business logic","Insert EXAM_FORM → check dues","Form accepted with NPR 8,000 due"]],
    widths=[1.9,2.2,2.4,2.3])
TB("S26 · Concept 4 · domains","Domain definitions for FEE_INVOICE and PAYMENT",
    ["Attribute","Data type (business)","Allowed values / format","Required?","Example"],
    [["invoice_no","Text code","'INV-' + number, unique","Yes","INV-501"],
     ["semester","Whole number","1–8","Yes","5"],
     ["amount (invoice)","Money, NPR","> 0, after scholarship","Yes","32,500"],
     ["due_date","Date (BS)","Valid BS date within semester","Yes","2083-08-15"],
     ["payment_id","Text code","'P-' + number, unique","Yes","P-9001"],
     ["amount (payment)","Money, NPR","> 0 and ≤ invoice balance","Yes","15,000"],
     ["method","Category","cash · eSewa · Khalti · bank","Yes","eSewa"],
     ["paid_on","Date (BS)","Valid BS date, not in future","Yes","2083-08-12"]],
    widths=[1.7,1.7,2.6,1.1,1.4])
TB("S26 · Concept 4 · triggers","Triggering operations for fees and exams (VG's five parts)",
    ["User rule","Event","Entity","Condition","Action"],
    [["Dues must be zero before exam form","Insert","EXAM_FORM","Student's dues > 0","Reject form; show dues"],
     ["Late fee NPR 50/day, max 1,000","Update (daily)","FEE_INVOICE","Today > due_date and unpaid","Add 50, cap at 1,000"],
     ["Payment can't exceed balance","Insert","PAYMENT","amount > invoice balance","Reject payment"],
     ["Scholarship reduces invoice","Insert","AWARD / invoice","Scholarship approved","Reduce invoice amount"],
     ["Marks only for enrolled courses","Insert","MARKS","No ENROLMENT for that pair","Reject the mark"],
     ["Receipt after every payment","Insert","PAYMENT","Always","Print receipt with BS date"]],
    widths=[2.5,1.3,1.5,2.0,1.9])
CA("S26 · Concept 4 · [THEORY]","Integrity Rules, Domains & Triggers",
    "A clerk keys a Khalti payment for INV-999 — referential integrity rejects it because no such invoice exists. Another types −500 as an amount — the domain rejects it. In Mangsir, Sita submits her exam form with NPR 8,000 still due — the triggering operation on EXAM_FORM insert checks her dues and refuses the form, showing the amount.",
    "\"Validation is something we add in the screens later.\" If a rule lives only in one screen, the mobile app, an import script or a second screen can bypass it. Rules captured in the data model are enforced by the database for every route in.",
    "Business rules in data modelling include: entity integrity — each instance has a unique, non-null identifier; referential integrity — a relationship instance must refer to an existing instance of the related entity; domains — the set of data types and values an attribute may take; and triggering operations — assertions that fire on an insert, update or delete, specified by user rule, event, entity, condition and action.",
    "entity integrity · referential integrity · domain · triggering operation · event · condition · action")

add_solved_problem("S26 · Solved problem 2 · [EXAMPLE]","Business rules and domains for FEE_INVOICE and PAYMENT",
    "From the case bible: dues must be zero before an exam form is accepted; scholarships reduce invoice amounts; back-paper students pay a separate fee; late fee NPR 50/day after due date, max NPR 1,000; receipts show BS dates; payment methods are cash, eSewa, Khalti, bank. Write the integrity rules, domains and triggering operations.",
    ["Entity integrity: invoice_no and payment_id unique and never null.",
     "Referential integrity: every PAYMENT refers to an existing FEE_INVOICE; every FEE_INVOICE to an existing STUDENT.",
     "Domains: amount > 0 (NPR); method ∈ {cash, eSewa, Khalti, bank}; due_date, paid_on valid BS dates; semester 1–8.",
     "Derived: balance = invoice amount − scholarship − payments + late fee; late fee = min(50 × overdue days, 1,000).",
     "Triggers: on EXAM_FORM insert, reject if dues > 0; on PAYMENT insert, reject if amount > balance; daily, apply late fee.",
     "Structure: back-paper as subtype BACK_PAPER_INVOICE (or invoice type) with its own fee rule."],
    "2 entity-integrity rules, 2 referential rules, 5 domains, 1 derived formula, 3 triggering operations and 1 subtype decision — all in the domain and trigger tables on the previous slides. Example: 30 days late → min(50 × 30, 1,000) = NPR 1,000; 12 days late → NPR 600.",
    "~6 min.")

add_activity("S26 — 'Break the rule'  ·  ~5 min",
    ["In pairs (3 min): invent one bad data entry that each rule type would stop — entity integrity, referential integrity, domain, trigger — using GUARDIAN or EXAM_FORM.",
     "Then decide: STAFF → ACCOUNTANT / LIBRARIAN / PEON — total or partial? disjoint or overlap?",
     "Share (2 min)."],
    "E.g. guardian with no guardian_id (entity); guardian for student 99999 (referential); phone 'abc' (domain); exam form with dues (trigger). If PEON is added and every staff member fits one of the three → total; nobody holds two posts → disjoint.",
    "ACTIVITY [~5 min].")
add_quiz("S26 — Quick Check  ·  ~5 min",
    [("Q1.  A double line from supertype to the circle means:","q"),
     ("a) overlap   b) ✅ total specialisation   c) disjoint   d) mandatory attribute","a"),
     ("Q2.  The accountant who studies evening BBS shows that PERSON's subtypes are:","q"),
     ("a) disjoint   b) ✅ overlapping   c) partial   d) derived","a"),
     ("Q3.  A payment for invoice INV-999 that doesn't exist breaks:","q"),
     ("a) entity integrity   b) a domain   c) ✅ referential integrity   d) disjointness","a"),
     ("Q4.  'method ∈ {cash, eSewa, Khalti, bank}' is a:","q"),
     ("a) trigger   b) ✅ domain   c) subtype   d) identifier","a"),
     ("Discussion: should 'dues = 0 before exam form' live in the database or only in the exam-form screen?","o")],
    "QUIZ [~5 min].")
add_summary("S26 · Summary  ·  [~2 min]",
    ["Supertype holds shared attributes; subtypes hold unique ones and inherit the rest (PAYMENT → CASH / ONLINE / BANK).",
     "Completeness: total (double line) vs partial. Disjointness: d vs o. Discriminator: one value (disjoint) or flags (overlap).",
     "Business rules: entity & referential integrity, domains, triggering operations (rule · event · entity · condition · action)."],
    "Result-day chaos at many Nepali colleges comes from rules enforced in some places and not others. Rules written into the model are enforced everywhere.",
    "S27 — packaged conceptual data models, and the capstone: the complete Model College SIS E-R diagram.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S27
DIV("Session 27 · Unit 5 lecture hour 12 (of 12)","Packaged Conceptual Data Models + Unit Capstone",
    "Thousands of colleges worldwide store students, programmes, courses, enrolments and fees. Why should Fewa Tech's analyst start Model College's data model from a blank page? Packaged data models give you a tested starting point — if you know how to adapt them. Then we put the whole SIS model together.",
    "OPENING HOOK [~5 min]. Agenda: packaged models → adapting them → ERD quality check → capstone.")

CU("S27 · Concept 1 · [THEORY]","Packaged Conceptual Data Models",
    "A packaged data model is a generic, pre-built conceptual data model bought or reused as a starting point. Universal models cover patterns every organisation has (party, role, product, agreement, invoice). Industry-specific models cover one sector (higher education, banking, health).",
    ["Universal: PARTY (person or organisation) plays PARTY_ROLEs (student, employee, supplier).",
     "Industry (higher-ed): LEARNER, ACADEMIC_PROGRAM, COURSE_OFFERING, ENROLLMENT, STUDENT_ACCOUNT.",
     "They come with entities, attributes, relationships and definitions already worked out.",
     "Often shipped inside packages/ERPs (e.g. a campus-management system)."],
    "s27_packaged_flow.png","Don't reinvent the wheel — but do resize it for your cart.",
    "~8 min. Map PARTY/ROLE to the S26 PERSON hierarchy — it is the same idea.")
TB("S27 · Concept 1 · comparison","Universal vs industry-specific packaged models",
    ["Dimension","Universal data model","Industry-specific data model"],
    [["Scope","Patterns common to all organisations","One industry's typical data"],
     ["Example entities","PARTY, ROLE, PRODUCT, AGREEMENT","LEARNER, COURSE_OFFERING, ENROLLMENT"],
     ["Fit out of the box","Low — very generic","Higher — speaks the sector's language"],
     ["Customisation needed","A lot (rename, specialise)","Less (rename, prune, extend)"],
     ["College use","Base for PERSON / FEE / PAYMENT","Base for the academic side of the SIS"],
     ["Nepal example","Accounting package's party/ledger model","Core-banking model in a bank's CBS"]],
    widths=[1.9,3.0,3.0])
TB("S27 · Concept 1 · comparison","Starting from scratch vs starting from a packaged model",
    ["Dimension","From scratch","Packaged model"],
    [["Time to first model","Weeks of interviews","Days — then adapt"],
     ["Completeness","Risk of forgotten entities","Proven coverage of the domain"],
     ["Quality of definitions","Written by us","Tested across many organisations"],
     ["Fit to local rules","Exact","Must be adapted (BS dates, eSewa, TU rules)"],
     ["Cost","Analyst time","Licence + adaptation time"],
     ["Main risk","Gaps and inconsistencies","Forcing the college into a foreign model"]],
    widths=[2.0,2.9,3.0])
CA("S27 · Concept 1 · [THEORY]","Packaged Data Models",
    "Fewa Tech starts from a higher-education model: LEARNER, ACADEMIC_PROGRAM, COURSE_OFFERING, ENROLLMENT, STUDENT_ACCOUNT. In two days the analyst has 80% of the academic side; the remaining work is local — eSewa/Khalti payment methods, BS dates, TU back-paper rules and the 'dues before exam form' trigger.",
    "\"A packaged model means no analysis is needed.\" It saves drawing, not thinking. Every entity, attribute and rule must still be checked with users: a foreign model may assume credit-hour billing, semesters in Gregorian dates, or card payments Model College doesn't use.",
    "A packaged conceptual data model is a generic, pre-built data model purchased or reused as the starting point for an organisation's model. Universal data models capture patterns common to most organisations (party, role, product, agreement, transaction); industry-specific models capture the data of a particular sector. They speed up modelling and improve quality but must be adapted — renamed, pruned and extended — and validated with users.",
    "packaged data model · universal data model · industry-specific model · party / role · adaptation")

CU("S27 · Concept 2 · [EXAMPLE]","Adapting a Packaged Model",
    "Using a packaged model is a mapping job: match its entities to the organisation's, rename to local terms, delete what is out of scope, add what is missing, and adjust cardinalities and rules. The result must still pass the same user review as a model built from scratch.",
    ["Map: PARTY → PERSON; PARTY_ROLE → STUDENT / TEACHER / STAFF subtypes.",
     "Rename to users' words: ACADEMIC_PROGRAM → PROGRAMME, STUDENT_ACCOUNT → FEE_INVOICE.",
     "Prune: housing, alumni donations, research grants — out of scope for Model College.",
     "Extend: GUARDIAN, EXAM_FORM, EXAM_TYPE, eSewa/Khalti method domain, BS dates, late-fee trigger."],
    None,"Map · rename · prune · extend · validate.",
    "~6 min. Use the mapping table.")
TB("S27 · Concept 2 · scaffolding","Mapping the packaged higher-education model to the SIS",
    ["Packaged entity","Action","Model College SIS entity","Reason"],
    [["PARTY / PERSON","Keep + specialise","PERSON → STUDENT / TEACHER / STAFF","Shared contact data"],
     ["ACADEMIC_PROGRAM","Rename","PROGRAMME","College's own word"],
     ["COURSE_OFFERING","Simplify","COURSE (+ ENROLMENT semester/year)","One offering per semester"],
     ["ENROLLMENT","Rename (spelling)","ENROLMENT","British/Nepal spelling"],
     ["STUDENT_ACCOUNT","Split","FEE_INVOICE + PAYMENT","Instalments & methods"],
     ["HOUSING_ASSIGNMENT","Prune","—","No hostel module"],
     ["(none)","Extend","GUARDIAN, EXAM_FORM, EXAM_TYPE, MARKS","Local needs"]],
    widths=[2.2,1.7,3.0,1.9])
CA("S27 · Concept 2 · [EXAMPLE]","Adapting a Packaged Model",
    "The packaged STUDENT_ACCOUNT treats fees as one running balance. Model College needs semester invoices, scholarships that reduce them, instalments and a late fee — so the analyst splits it into FEE_INVOICE and PAYMENT with the triggers from S26. The packaged model had no guardians at all (adult learners); GUARDIAN is added because parents receive the dues SMS.",
    "\"Keep every packaged entity — we might need it someday.\" Unused entities add screens, tests and confusion. Prune what is out of scope now; the model can be extended later when a hostel or alumni module is approved.",
    "Adapting a packaged data model involves mapping its entities to the organisation's, renaming them to business terms, removing out-of-scope parts, adding missing entities, attributes and rules, and adjusting cardinalities — then validating the adapted model with users exactly as for a model built from scratch.",
    "map · rename · prune · extend · validate")

CU("S27 · Concept 3 · [EXAMPLE]","Quality-Checking an E-R Diagram",
    "Before an E-R model goes to design, the analyst reviews it against a checklist: every entity is a real type with an identifier; every attribute is in the right place; every relationship is named and has min/max at both ends; M:N with facts are resolved; rules not drawable are written down.",
    ["Every DFD data store (part A) maps to at least one entity.",
     "No foreign keys, no data types, no derived values stored without reason.",
     "Read every line aloud both ways and get a user to agree.",
     "Check against real cases: repeat attempts, instalments, staff-students, siblings."],
    None,"If you can't read it aloud to the accountant, it isn't finished.",
    "~5 min. Then the capstone.")
TB("S27 · Concept 3 · checklist","ERD review checklist — with the mistake each check catches",
    ["Check","Question","Mistake it catches (SIS)"],
    [["Entities","Singular noun, many instances, defined?","'Fee receipt' drawn as an entity"],
     ["Identifiers","Underlined, stable, never null?","Student identified by phone"],
     ["Attributes","In the right box? Kinds marked?","'semester' put inside STUDENT"],
     ["No design detail","FKs or data types drawn?","programme_code inside STUDENT"],
     ["Relationships","Named verb, read both ways?","Unlabelled line STUDENT–FEE"],
     ["Cardinality","Min and max at BOTH ends?","Missing circle lets guardian-less students in"],
     ["M:N","Facts on the pairing → associative?","Repeat attempts impossible"],
     ["Rules","Integrity, domains, triggers written?","Exam form accepted with dues"],
     ["Coverage","Every DFD data store covered?","D3 Marks has no entity"]],
    widths=[1.7,3.1,3.6])

add_solved_problem("S27 · Capstone solved problem · [EXAMPLE]","The complete Model College SIS conceptual E-R diagram",
    "Using every case-bible entity — STUDENT, PROGRAMME, COURSE, ENROLMENT, GUARDIAN, TEACHER, FEE_INVOICE, PAYMENT, EXAM_FORM, MARKS — draw the full conceptual E-R diagram in crow's foot with identifiers, relationship names, cardinalities, associative entities and the rules the diagram cannot show.",
    ["Entities & identifiers: student_id, programme_code, course_code, guardian_id, teacher_id, invoice_no, payment_id, form_id; add EXAM_TYPE (exam_type) for marks.",
     "Academic side: PROGRAMME ||—o< STUDENT (enrols); PROGRAMME ||—|< COURSE (offers); STUDENT ||—|< GUARDIAN (has).",
     "Teaching: TEACHER ||—o< COURSE (teaches); TEACHER ||—o| PROGRAMME (coordinates, 1:1).",
     "M:N resolved: STUDENT ||—o< ENROLMENT >o—|| COURSE; unary COURSE >o—o< COURSE (is prerequisite for).",
     "Money: STUDENT ||—o< FEE_INVOICE (is billed); FEE_INVOICE ||—o< PAYMENT (settles).",
     "Exams: STUDENT ||—o< EXAM_FORM (submits); ternary MARKS with STUDENT, COURSE, EXAM_TYPE, each ||—o< MARKS.",
     "Rules beside the diagram: dues = 0 before exam form; late fee 50/day max 1,000; marks only for enrolled courses; method domain; BS dates.",
     "Review with the S27 checklist; read every line aloud to the coordinator."],
    "11 entity types (9 regular + ENROLMENT and MARKS associative), 11 relationships (incl. 1 unary and 1 ternary) drawn as 14 lines, every end with min/max — see the next two slides. Foreign keys are NOT drawn; Unit 6 will derive them from these lines when transforming the diagram into relations.",
    "~12 min. Groups draw first, then compare with the diagrams.")
add_image_slide("S27 · Capstone · diagram (1/2)","Model College SIS — full conceptual E-R diagram (identifiers only)","s27_sis_erd_overview.png",
    "Read every line both ways. Blue = entity; teal rounded = associative entity.")
add_image_slide("S27 · Capstone · diagram (2/2)","Fees, exam forms and marks — with attributes","s27_sis_erd_finance.png",
    "The academic half with attributes is the S25 walk-through diagram. Rules beside the diagram are part of the deliverable.")
TB("S27 · Capstone · answer key","Capstone answer key — every relationship with its cardinality",
    ["Relationship","Type","One side reads","Other side reads"],
    [["TEACHER coordinates PROGRAMME","1:1","Teacher: 0 or 1 programme","Programme: exactly 1 teacher"],
     ["TEACHER teaches COURSE","1:M","Teacher: 0..many courses","Course: exactly 1 teacher"],
     ["PROGRAMME offers COURSE","1:M","Programme: 1..many courses","Course: exactly 1 programme"],
     ["PROGRAMME enrols STUDENT","1:M","Programme: 0..many students","Student: exactly 1 programme"],
     ["STUDENT has GUARDIAN","1:M","Student: 1..many guardians","Guardian: exactly 1 student"],
     ["STUDENT–ENROLMENT–COURSE","M:N","Student: 0..many enrolments","Course: 0..many enrolments"],
     ["COURSE prerequisite COURSE","M:N unary","Requires 0..many","Required by 0..many"],
     ["STUDENT is billed FEE_INVOICE","1:M","Student: 0..many invoices","Invoice: exactly 1 student"],
     ["FEE_INVOICE settled by PAYMENT","1:M","Invoice: 0..many payments","Payment: exactly 1 invoice"],
     ["STUDENT submits EXAM_FORM","1:M","Student: 0..many forms","Form: exactly 1 student"],
     ["MARKS (STUDENT–COURSE–EXAM_TYPE)","ternary","Each parent: 0..many marks","Each mark: exactly 1 of each"]],
    widths=[3.0,1.1,2.4,2.4],
    note="11 relationships, drawn as 14 lines: ENROLMENT adds 2 lines (to STUDENT and COURSE) and MARKS adds 3 (to STUDENT, COURSE, EXAM_TYPE).")

add_activity("S27 — 'Review a classmate's ERD'  ·  ~5 min",
    ["Swap your capstone drawing with the next pair (1 min).",
     "Run the 9-row review checklist; mark each failed check on their diagram (3 min).",
     "Return it with the ONE most important fix (1 min)."],
    "Most common findings: foreign keys drawn inside boxes; missing minimums (only one symbol per end); 'semester' inside STUDENT instead of ENROLMENT; MARKS linked only to STUDENT; fee receipt drawn as an entity.",
    "ACTIVITY [~5 min].")
add_quiz("S27 — Quick Check  ·  ~5 min",
    [("Q1.  PARTY, ROLE, AGREEMENT are typical of a:","q"),
     ("a) physical model   b) ✅ universal packaged data model   c) DFD   d) industry-specific model","a"),
     ("Q2.  Removing HOUSING_ASSIGNMENT from a packaged model is called:","q"),
     ("a) renaming   b) extending   c) ✅ pruning   d) normalising","a"),
     ("Q3.  In the capstone, how many associative entities are there?","q"),
     ("a) 0   b) 1   c) ✅ 2 (ENROLMENT, MARKS)   d) 4","a"),
     ("Discussion: what is ONE risk of adopting a foreign higher-education model unchanged at a TU-affiliated college?","o")],
    "QUIZ [~5 min].")
add_summary("S27 · Summary  ·  [~2 min]",
    ["Packaged models (universal or industry-specific) are tested starting points — map, rename, prune, extend, validate.",
     "Review every ERD: real entities, good identifiers, both cardinalities, M:N resolved, rules written, DFD stores covered.",
     "The SIS capstone: 11 entity types, 2 associative, 1 unary, 1 ternary, rules beside the diagram."],
    "This diagram is the contract between Model College and Fewa Tech: every screen, report and table in the real SIS will trace back to a box or a line on it.",
    "Unit 6 — Design: transform this E-R diagram into relations, normalise to 3NF, merge relations and design the physical database.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============= END-OF-UNIT REVISION AIDS =============
add_cheatsheet("Unit 5b · Cheat Sheet","One-page revision reference",
    [("Conceptual modelling (S22)","WHAT data, no technology. Conceptual (E-R) → logical (relations, Unit 6) → physical (MySQL). Deliverable = E-R diagram + repository definitions, checked against DFD stores. Gather top-down (interviews → entities) + bottom-up (forms → attributes)."),
     ("Entities & attributes (S23)","Entity type = box (STUDENT), instance = row. Not entities: one-of-a-kind, users, reports, values, derived totals. Attributes: required/optional · composite ( ) · multivalued { } · derived [ ]. Identifier underlined: stable, never null, not intelligent; surrogate for long composite."),
     ("Relationships (S24)","Named verb line, read both ways. Degree: unary (COURSE–COURSE), binary, ternary (STUDENT–COURSE–EXAM_TYPE). Crow's foot: inner = max (bar 1 / foot many), outer = min (circle 0 / bar 1); read at FAR end. || (1,1) · o| (0,1) · |< (1,N) · o< (0,N)."),
     ("Associative entities (S25)","Convert M:N when it has own attributes/meaning/relationships. Crow's feet point AT it; parents get ||. ENROLMENT (semester, year); MARKS ternary (student+course+exam_type). Ternary ≠ three binaries."),
     ("Subtypes & rules (S26)","Supertype = shared attrs; subtypes = unique, inherit. Total = double line / partial = single. d = disjoint (one value discriminator) / o = overlap (flags). Rules: entity integrity, referential integrity, domains, triggers (rule·event·entity·condition·action)."),
     ("Packaged models (S27)","Universal (PARTY, ROLE, AGREEMENT) vs industry (higher-ed). Map · rename · prune · extend · validate. Review checklist before design.")])

add_glossary("Unit 5b · Glossary","Key terms — quick reference",
    [("Conceptual data model","technology-independent picture of an organisation's data."),
     ("E-R diagram","diagram of entity types, attributes and relationships."),
     ("Repository / data dictionary","written definitions of every entity, attribute, relationship."),
     ("Top-down","gathering from business understanding and interviews."),
     ("Bottom-up","gathering from existing forms, reports and screens."),
     ("Entity type","category of things the business keeps data about (one box)."),
     ("Entity instance","one occurrence of an entity type (one row)."),
     ("Attribute","named property of an entity type."),
     ("Composite attribute","made of parts, e.g. address (ward, municipality, district)."),
     ("Multivalued attribute","several values per instance, e.g. {phone}."),
     ("Derived attribute","computed from others, e.g. [age]."),
     ("Candidate key","attribute(s) that could uniquely identify an instance."),
     ("Identifier","chosen candidate key; underlined; stable, never null."),
     ("Relationship","named association between entity instances."),
     ("Degree","number of entity types in a relationship (unary, binary, ternary)."),
     ("Cardinality","min and max number of related instances."),
     ("Associative entity","relationship turned into an entity because it has its own facts."),
     ("Supertype / subtype","general entity type / subgroup with unique attributes."),
     ("Total specialisation","every supertype instance is in some subtype (double line)."),
     ("Disjoint / overlap","instance in at most one subtype (d) / in several (o)."),
     ("Subtype discriminator","attribute whose value(s) say which subtype(s) apply."),
     ("Business rule","statement that defines or constrains the business."),
     ("Entity integrity","every instance has a unique, non-null identifier."),
     ("Referential integrity","a link must refer to an existing instance."),
     ("Domain","the allowed data type and values of an attribute."),
     ("Triggering operation","rule fired by insert/update/delete: event, condition, action."),
     ("Packaged data model","generic pre-built model (universal or industry-specific).")])

DIV("Unit 5b · Revision","Consolidated end-of-unit quiz",
    "Twelve MCQs across S22–S27 (answers shown), then short-answer, applied and discussion questions to work from the concept slides and the solved problems.",
    "15–20 min in-class quiz or take-home review. No IT 242 past paper available — questions built from the syllabus and Valacich & George ch 8.")
add_quiz("Section A — Multiple choice (answers shown)",
    [("1.  A conceptual data model contains   →  ✅ entities, attributes & relationships — no data types","a"),
     ("2.  Reading the fee receipt field by field is   →  ✅ bottom-up information gathering","a"),
     ("3.  One box in an ERD represents   →  ✅ an entity type (instances are rows)","a"),
     ("4.  {phone} in VG notation is   →  ✅ a multivalued attribute","a"),
     ("5.  The best STUDENT identifier   →  ✅ a college-issued student_id (stable, never null)","a"),
     ("6.  The crow's-foot symbol touching the box shows   →  ✅ the maximum cardinality","a"),
     ("7.  COURSE is prerequisite for COURSE is   →  ✅ unary, many-to-many","a"),
     ("8.  'semester' of STUDENT takes COURSE belongs on   →  ✅ the associative entity ENROLMENT","a"),
     ("9.  MARKS (student, course, exam_type) is a   →  ✅ ternary relationship","a"),
     ("10.  Double line from supertype to circle   →  ✅ total specialisation","a"),
     ("11.  A payment for a non-existent invoice breaks   →  ✅ referential integrity","a"),
     ("12.  PARTY / ROLE / AGREEMENT belong to a   →  ✅ universal packaged data model","a")],
    "Consolidated quiz Section A.",compact=True)
add_quiz("Sections B–D — short answer, applied & discussion",
    [("Section B — Short answer","q"),
     ("13. Distinguish conceptual, logical and physical data models.   14. Compare top-down and bottom-up information gathering.   15. Define composite, multivalued and derived attributes with SIS examples.","o"),
     ("16. State four criteria for a good identifier.   17. Explain min and max cardinality in crow's foot.   18. Distinguish total/partial specialisation and disjoint/overlap rules.","o"),
     ("Section C — Applied","q"),
     ("19. Draw a crow's-foot ERD for: a hospital has doctors; patients book appointments with doctors on a date and time; each patient has one or more phone numbers. Resolve any M:N.","o"),
     ("20. Model PAYMENT → CASH / ONLINE / BANK with completeness, disjointness and discriminator; write three domains and one triggering operation.","o"),
     ("21. Show why a ternary STUDENT–COURSE–EXAM_TYPE relationship cannot be replaced by three binaries.","o"),
     ("Section D — Discussion","q"),
     ("22. 'Starting from a packaged data model is always better than building from scratch.' Argue for and against using Model College as the case.","o")],
    "Consolidated quiz Sections B–D. Model answers on the concept slides and solved problems.",compact=True)

add_title("End of Unit 5 (Part B)  ·  IT 242",
          "S22–S27 complete: conceptual data modelling & gathering information · entities, attributes & identifiers · relationships, degree & cardinality · "
          "associative entities, unary & ternary · supertypes/subtypes & business rules · packaged data models & the full SIS E-R diagram",
          "Built to COURSE_MATERIAL_STANDARD.md incl. the §7A depth rule · crow's-foot notation (Chen equivalent noted) · self-contained, PDF-safe · "
          "Next: Unit 6 — Design (E-R → relations, normalisation, database, forms & interfaces).")

_add_page_numbers()
save("IT242_Unit5b.pptx")
