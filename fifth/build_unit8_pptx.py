#!/usr/bin/env python3
"""IT242 (fifth) Unit 8 deck — Object-Oriented Development (S41–S48, FINAL unit), built to
COURSE_MATERIAL_STANDARD.md INCLUDING the §7A depth rule: every confusable set is a comparison
table, every 'X vs not-X' concept a concrete-example table, claims get scaffolding tables — each
table on its OWN slide, paginated. Self-contained & PDF-safe. Imports fifth/deckkit.py (projector edition).
UML diagrams in images/ (build_unit8_images.py). Running case = Model College Student Information
System (SIS) — FICTIONAL (CASE_BIBLE.md); classes match the Unit 5 E-R entities and Unit 6 relations.
Source: syllabus (course.txt) + textbooks (mapped in Unit8_content_outline.md §0). No lecture PDFs exist.
Run: /usr/bin/python3 build_unit8_pptx.py -> IT242_Unit8.pptx
"""
from deckkit import *

# ---- authoring guard: warn when text exceeds the projector content limits ----
_LIM=dict(definition=330,bullet=110,hook=100,example=420,trap=340,exam=560,divider=420)
def _w(kind,txt,where):
    if len(txt)>_LIM[kind]: print(f"  ! {kind} {len(txt)}>{_LIM[kind]} :: {where}")
_cu=concept_understand; _ca=concept_apply; _dv=add_divider
def concept_understand(kicker,heading,definition,mechanism,image,hook,timing=""):
    _w("definition",definition,heading); _w("hook",hook,heading)
    for m in mechanism: _w("bullet",m,heading)
    return _cu(kicker,heading,definition,mechanism,image,hook,timing)
def concept_apply(kicker,heading,example,trap,exam,keyterms):
    _w("example",example,heading); _w("trap",trap,heading); _w("exam",exam,heading)
    return _ca(kicker,heading,example,trap,exam,keyterms)
def add_divider(kicker,title,hook,timing=""):
    _w("divider",hook,title); return _dv(kicker,title,hook,timing)

# ============================================================
add_title("Unit 8 — Object-Oriented Development",
          "IT 242: Software Design and Development  ·  BIM 5th Semester  ·  Sessions S41–S48 (8 lecture hours)  ·  final unit",
          "Self-contained slides with depth: every concept grounded in comparison & concrete-example TABLES and drawn "
          "in correct UML 2.x notation. Running case: Model College Student Information System (fictional). "
          "Exports to PDF with no information lost.")

add_outcomes("Unit 8 — Learning Outcomes","object-oriented development  ·  s41–s48",
    "By the end of this unit, you will be able to:",
    ["Explain classes & objects, attributes, methods & messages, encapsulation & information hiding (S41)",
     "Explain inheritance, polymorphism & dynamic binding; describe OOSAD and the Unified Process (S42)",
     "Describe UML 2.x, its diagram families, and the functional / structural / behavioral views (S43)",
     "Draw an activity diagram with swimlanes, decisions and fork/join (S44)",
     "Write a use-case description and draw a use-case diagram with «include», «extend», generalization (S45)",
     "Build CRC cards, a class diagram with multiplicities, and an object diagram (S46)",
     "Draw sequence & communication diagrams and build a CRUDE matrix (S47)",
     "Draw a behavioral state machine and connect every model into one specification (S48)"],
    "Units 5–6 modelled the SIS the STRUCTURED way (DFDs for processes, E-R for data). Unit 8 models the SAME system "
    "the OBJECT-ORIENTED way with UML — and S48 shows exactly how the two map onto each other.")

add_roadmap("Unit 8 — Roadmap","Where each session fits (S41–S48)",
    ["S41  OO development: classes, objects, messages, encapsulation",
     "S42  Inheritance, polymorphism, OOSAD & the Unified Process",
     "S43  UML overview: diagram families & the three model views",
     "S44  Functional models I — activity diagrams",
     "S45  Functional models II — use-case descriptions & diagrams",
     "S46  Structural models — CRC cards, class & object diagrams",
     "S47  Behavioral models I — sequence, communication, CRUDE",
     "S48  Behavioral state machines + course finale"],
    ["None — Unit 8 is the LAST unit of IT 242.",
     "Earlier units you build on here:",
     "Unit 1  SDLC & iterative models (UP is iterative)",
     "Unit 5  Requirements, DFDs, E-R model",
     "Unit 6  Relations, forms & interfaces",
     "Lab: the analysis + design report — add UML models to it"],
    label="THIS UNIT  ·  S41–S48 (final)")

add_table_slide("Unit 8 · Running case","Our running case — Model College SIS (fictional), seen through OO eyes",
    ["Item","Detail"],
    [["Organisation","Model College, Lakeside Road, Pokhara — ~1,800 BIM/BBA/BBS students (fictional)"],
     ["System","Student Information System: admission, fees (cash + eSewa/Khalti), exam forms, marks & results, notices, parent portal"],
     ["People (→ actors)","Students, parents, admission clerk, accountant, exam section, teachers; eSewa/Khalti as external systems"],
     ["Data (→ classes)","Student, Programme, Course, Enrolment, Guardian, Teacher, FeeInvoice, Payment, ExamForm, Marks, ExamType"],
     ["Rules (→ constraints)","Dues must be 0 before an exam form is accepted; late fee NPR 50/day, max NPR 1,000; BS dates on receipts"],
     ["Why one case","Every UML diagram in this unit models THIS system, so you can see how all the models fit together"]],
    widths=[1.6,5.2],
    note="The class diagram in S46 uses exactly the entities of the Unit 5 E-R model and the Unit 6 relations.")

# ============================================================ S41
add_divider("Session 41 · Lecture hour 1 (of 8)","Introduction to Object-Oriented Development",
    "In Unit 6, a Model College student was a ROW in the STUDENT table, and separate programs did things TO that row. "
    "In object-oriented development, the student becomes an OBJECT that holds her own data AND knows how to enrol, "
    "report her dues and submit an exam form. What changes when data and behaviour live together?",
    "OPENING HOOK [~5 min]. Agenda: OO vs structured → classes & objects → attributes, methods, messages → encapsulation.")

concept_understand("S41 · Concept 1 · [THEORY]","What Is Object-Oriented Development?",
    "Object-oriented (OO) development builds a system as a set of interacting OBJECTS. Each object bundles data (what it "
    "knows) with behaviour (what it can do), and objects cooperate by sending each other messages. Analysis, design and "
    "code all use the same objects, so models flow straight into programs.",
    ["Structured approach (Units 5–6): processes (DFDs) and data (E-R) are modelled SEPARATELY.",
     "OO approach: one model of objects that hold their own data AND their own operations.",
     "The same Student class appears in analysis (UML), design, and code (a PHP/Java class).",
     "Change is local: alter how a FeeInvoice computes late fees, and only that class changes."],
    None,"Structured = data and processes apart. OO = data + behaviour packed into objects.",
    "~8 min. Ask: where does the late-fee rule live in a DFD model? In an OO model?")
add_comparison_table("S41 · Concept 1 · comparison","Structured vs object-oriented development",
    ["Dimension","Structured (Units 5–6)","Object-oriented (Unit 8)"],
    [["Basic building block","Process (function) + separate data store","Object = data + behaviour together"],
     ["Main models","DFD, E-R diagram, decision tables","UML: use case, activity, class, sequence, state"],
     ["How the system is split","Top-down into processes","Into collaborating classes of objects"],
     ["Where a rule lives","Inside a process box ('3.2 Compute fee')","Inside the class it belongs to (FeeInvoice)"],
     ["Analysis → design → code","Different notations at each step","Same classes all the way through"],
     ["Effect of a change","May touch many processes","Usually local to one class"],
     ["Typical languages","C, COBOL, plain SQL scripts","Java, C#, Python, PHP (Laravel), Kotlin"]],
    widths=[1.7,2.9,2.9])
add_examples_table("S41 · Concept 1 · examples","Objects are everywhere in systems you already use",
    ["System","Example objects","What one object knows","What it can do"],
    [["Model College SIS","Student, FeeInvoice, ExamForm","Ram's id, dob, phone","enrol(), getDues()"],
     ["eSewa","Wallet, Transaction, Merchant","Balance NPR 2,350","pay(), topUp()"],
     ["Daraz","Cart, Product, Order","3 items, total NPR 4,200","addItem(), checkout()"],
     ["NEA bill payment","Customer, Meter, Bill","Units used: 142","calculateBill()"],
     ["Nagarik App","Citizen, Document, Service","Citizenship no., PAN","showDocument()"],
     ["Pathao","Rider, Trip, Fare","Pickup Lakeside, drop Prithvi Chowk","estimateFare(), start()"],
     ["Hospital system","Patient, Appointment, Bill","OPD ticket no., doctor","book(), cancel()"]],
    widths=[1.6,2.2,2.4,2.0],
    note="Each row: the object holds its own data (column 3) AND the operations on that data (column 4).")
concept_apply("S41 · Concept 1 · [THEORY]","What Is Object-Oriented Development?",
    "In Unit 5 the late-fee rule sat inside DFD process '3.2 Compute dues', while invoice data sat in data store D3. In the "
    "OO model of the Model College SIS, a FeeInvoice object holds amount and dueDate AND owns applyLateFee(). When the "
    "college changes the cap from NPR 1,000 to NPR 1,500, only the FeeInvoice class changes.",
    "\"OO is just a programming style — analysts don't need it.\" OO is a way of ANALYSING and DESIGNING too: the classes "
    "found in analysis (UML) become the classes in code. Skipping OO modelling means programmers invent the objects "
    "themselves, inconsistently.",
    "Object-oriented development builds a system as a collection of interacting objects, each combining data (attributes) "
    "and behaviour (methods). Unlike the structured approach, which models processes (DFDs) and data (E-R) separately, OO "
    "uses one set of classes from analysis through design to code, so changes stay local and models map directly to programs.",
    "object · object-oriented development · structured approach · data + behaviour · UML")

concept_understand("S41 · Concept 2 · [THEORY]","Classes and Objects",
    "A CLASS is a template that defines the attributes and methods shared by a set of similar things (e.g. Student). An "
    "OBJECT (instance) is one specific thing created from that class, with its own values (e.g. Ram Gurung, MC1142). "
    "One class → many objects.",
    ["The class is written once; objects are created at run time (one per real student).",
     "Every object of a class has the SAME attributes but its OWN values.",
     "Every object has an identity — two students with the same name are still two objects.",
     "UML: class name in bold; object written 'name : Class' and underlined."],
    "s41_class_object.png","Class = cookie cutter. Object = each cookie.",
    "~8 min. Point at the picture: one Student class, three student objects.")
add_comparison_table("S41 · Concept 2 · comparison","Class vs object",
    ["Dimension","Class","Object (instance)"],
    [["What it is","Template / blueprint","One concrete thing made from the template"],
     ["How many","One per kind of thing","Many — one per real-world thing"],
     ["Attribute values","Declares names & types only","Holds actual values"],
     ["When it exists","Written at design / coding time","Created & destroyed at run time"],
     ["UML notation","Student (bold, 3 compartments)","ram : Student (underlined)"],
     ["SIS example","Student","Ram Gurung, MC1142, BIM 5th sem"],
     ["Database analogy","Table definition (CREATE TABLE)","One row in the table"]],
    widths=[1.7,2.8,3.0])
add_examples_table("S41 · Concept 2 · examples","One class → many objects (Model College + Nepal)",
    ["Class","Example objects","Shared attributes","Why model it as a class"],
    [["Student","Ram (MC1142), Sita (MC1143)","id, name, dob, phone","1,800 students, one structure"],
     ["Course","IT242, IT220, MGT201","code, title, credit","Same rules for every course"],
     ["FeeInvoice","INV-5521, INV-5522","invoiceNo, amount, dueDate","Late-fee rule written once"],
     ["ExamForm","Ram's 5th-sem form, Sita's form","formId, semester, status","Same approval steps"],
     ["Programme","BIM, BBA, BBS","code, name, years","Programme rules shared"],
     ["eSewa Transaction","Ref 0X7HQ2, 0X7HQ3","refId, amount, time","Every payment verified the same way"],
     ["NEA Bill","Bill for meter 012-345","units, amount, month","Tariff applied identically"]],
    widths=[1.5,2.4,2.2,2.2])
concept_apply("S41 · Concept 2 · [THEORY]","Classes and Objects",
    "The Model College SIS has ONE Student class. On admission day the admission clerk registers 450 new students — the "
    "system creates 450 Student objects, each with its own studentId, name and phone. The rule 'phone must be 10 digits' "
    "is written once in the class and applies to all 450 objects.",
    "\"Class and object mean the same thing.\" A class is the definition (like a blank admission form design); an object "
    "is one filled-in instance (Ram's form). Exam answers that use the words interchangeably lose marks.",
    "A class is a template that defines the common attributes and methods of a group of similar things, e.g. Student. An "
    "object is a single instance of a class with its own attribute values and identity, e.g. Ram Gurung with id MC1142. "
    "A class is defined once; many objects are created from it at run time.",
    "class · object · instance · instantiation · identity · template")

concept_understand("S41 · Concept 3 · [THEORY]","Attributes, Methods and Messages",
    "ATTRIBUTES are the data an object holds (studentId, phone). METHODS (operations) are what an object can do "
    "(getDues()). A MESSAGE is a request from one object to another to run one of its methods — objects never reach "
    "into each other; they ask.",
    ["Attribute = noun-like property; its current values form the object's STATE.",
     "Method = verb-like behaviour; it may read or change the object's attributes.",
     "Message = 'receiver.method(arguments)', e.g. inv5521.markPaid(45000).",
     "A whole use case is a chain of messages between objects (seen again in S47)."],
    None,"Attributes = what I know. Methods = what I do. Messages = how others ask me.",
    "~8 min. Act it out: one student is FeeController, another is FeeInvoice; pass a 'message' card.")
add_table_slide("S41 · Concept 3 · scaffolding","SIS classes — attributes, methods and a typical message",
    ["Class","Attributes (knows)","Methods (does)","Example message"],
    [["Student","studentId, name, dob, phone","enrol(), getDues()","ram.getDues()"],
     ["FeeInvoice","invoiceNo, amount, dueDate","applyLateFee(), markPaid()","inv5521.markPaid(45000)"],
     ["Payment","paymentId, amount, method, paidOn","process()","p901.process()"],
     ["ExamForm","formId, semester, status","submit(), accept(), reject()","form77.accept()"],
     ["Enrolment","semester, year","getGrade()","e1.getGrade()"],
     ["Course","courseCode, title, credit","getCredit()","it242.getCredit()"]],
    widths=[1.4,2.5,2.3,2.1],
    note="Attributes are named with nouns, methods with verbs. Messages always name a receiver object.")
concept_apply("S41 · Concept 3 · [THEORY]","Attributes, Methods and Messages",
    "Sita opens 'My Dues' in the parent portal. The FeePage object sends the message sita.getDues() to her Student "
    "object; Student sends getAmountDue() to each of her FeeInvoice objects and adds the answers: NPR 45,000 + NPR 450 "
    "late fee = NPR 45,450. No object read another's data directly.",
    "\"A method is just a function anywhere in the program.\" A method belongs to a class and works on THAT object's "
    "data; it is triggered by a message to a specific object. getDues() on Sita's object returns Sita's dues, not Ram's.",
    "Attributes are the data values an object holds, which together form its state (e.g. a FeeInvoice's amount and due "
    "date). Methods are the operations an object can perform on its data (e.g. applyLateFee()). Objects interact by "
    "sending messages — requests to a specific receiver object to execute one of its methods, e.g. inv5521.markPaid(45000).",
    "attribute · state · method / operation · message · receiver · argument")

concept_understand("S41 · Concept 4 · [THEORY]","Encapsulation and Information Hiding",
    "ENCAPSULATION packages an object's data and the methods that use it into one unit. INFORMATION HIDING makes the "
    "data private, so other objects can reach it only through public methods. Together they protect an object's rules "
    "from being bypassed.",
    ["Private attributes (–) are invisible outside the class; public methods (+) form its interface.",
     "The invoice itself enforces 'late fee ≤ NPR 1,000' — nobody can set lateFee = 5,000 directly.",
     "Internals can change (new formula) without breaking callers, if the interface stays the same.",
     "Callers know WHAT a method does, not HOW — the 'black box' idea."],
    "s41_encapsulation.png","Ask the object; never reach inside it.",
    "~8 min. Ask what could go wrong if any screen could write amount directly.")
add_comparison_table("S41 · Concept 4 · comparison","Encapsulation vs information hiding vs abstraction",
    ["Idea","What it means","SIS example","Benefit"],
    [["Encapsulation","Bundle data + methods in one unit","FeeInvoice holds amount AND applyLateFee()","Rules sit next to the data"],
     ["Information hiding","Make the internals private; expose methods","amount is private; use getAmountDue()","No one bypasses the rules"],
     ["Abstraction","Show only what matters for the purpose","Student shows id, name — not her hobbies","Simpler models"],
     ["Interface","The set of public methods others may call","+getAmountDue(), +markPaid()","Callers depend on a stable contract"]],
    widths=[1.6,2.6,2.8,2.0])
add_examples_table("S41 · Concept 4 · examples","Without vs with encapsulation — what goes wrong",
    ["Situation","Without encapsulation","With encapsulation","Consequence avoided"],
    [["Late fee","Any screen sets lateFee = 5000","applyLateFee() caps at NPR 1,000","Overcharging, complaints"],
     ["Exam form","Clerk sets status = 'accepted' with dues","accept() checks dues = 0 first","Rule broken silently"],
     ["eSewa payment","Code marks invoice paid before verifying","markPaid() only after verify()","Fake payments accepted"],
     ["Phone number","Saved as '98456' by one form","setPhone() validates 10 digits","SMS reminders fail"],
     ["Scholarship","Amount edited by hand in two places","applyScholarship(pct) one place","Inconsistent invoices"],
     ["Bank ATM (Nepal)","Card app edits balance directly","withdraw() checks balance & limit","Overdraft fraud"],
     ["Formula change","Every screen recalculates dues itself","Only getDues() changes","Weeks of rework"]],
    widths=[1.5,2.5,2.5,2.0])
concept_apply("S41 · Concept 4 · [THEORY]","Encapsulation and Information Hiding",
    "In the old Excel system an accountant once typed a late fee of NPR 4,500 by mistake. In the SIS, FeeInvoice keeps "
    "lateFee private. The only way to change it is applyLateFee(), which adds NPR 50 per day and stops at NPR 1,000. "
    "The mistake is now impossible, whichever screen or clerk triggers it.",
    "\"Encapsulation means the data is encrypted or secret.\" It is not security encryption. It means other objects must "
    "go through the object's methods; the data is private to the class so its own rules are always applied.",
    "Encapsulation combines an object's data and the methods that operate on it into a single unit. Information hiding "
    "keeps that data private so other objects can access it only through the object's public interface (methods). This "
    "protects business rules — e.g. a FeeInvoice's late fee never exceeds NPR 1,000 — and lets internals change without "
    "affecting other objects.",
    "encapsulation · information hiding · private (–) · public (+) · interface · black box")

add_activity("S41 — 'Find the objects'  ·  ~5 min",
    ["Read: 'A student logs in, views her fee invoice, pays it by Khalti, and downloads a receipt; the accountant sees the payment.'",
     "In pairs (3 min): list the CLASSES (nouns that hold data) and for each, 2 attributes and 1 method.",
     "Mark which are actors (people outside) and which are classes (inside the system).",
     "Share (2 min)."],
    "Classes: Student (id, name; getDues), FeeInvoice (amount, dueDate; markPaid), Payment (amount, method; process), "
    "Receipt (receiptNo, date; print). Actors: student, accountant, Khalti — outside the system, they USE it.",
    "ACTIVITY [~5 min].")
add_quiz("S41 — Quick Check  ·  ~5 min",
    [("Q1.  'ram : Student' (underlined) in UML is:","q"),
     ("a) a class   b) ✅ an object   c) an attribute   d) a message","a"),
     ("     Why: an underlined 'name : Class' is an instance (object) of the class Student.","o"),
     ("Q2.  inv5521.markPaid(45000) is an example of:","q"),
     ("a) an attribute   b) a class   c) ✅ a message   d) inheritance","a"),
     ("Q3.  Making amount private and exposing getAmountDue() is:","q"),
     ("a) polymorphism   b) ✅ information hiding   c) generalization   d) instantiation","a"),
     ("     Why: internals are hidden; others reach them only through public methods.","o"),
     ("Discussion: where does the late-fee rule live in Unit 5's DFD model, and where in the OO model?","o")],
    "QUIZ [~5 min].")
add_summary("S41 · Summary  ·  [~2 min]",
    ["OO development builds a system from objects that bundle data and behaviour; structured keeps them apart.",
     "Class = template; object = instance with its own values; attributes, methods and messages make them work.",
     "Encapsulation + information hiding: data private, methods public — rules can't be bypassed."],
    "Laravel, Django, Android, Spring — every framework Nepali software houses use is object-oriented. The SIS "
    "developers at Fewa Tech will literally write a Student class.",
    "S42 — inheritance, polymorphism, and how an OO project is run: OOSAD and the Unified Process.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S42
add_divider("Session 42 · Lecture hour 2 (of 8)","Inheritance, Polymorphism, OOSAD & the Unified Process",
    "Students and teachers at Model College both have a name, a phone number, an address and a login. Fees can be paid "
    "by cash, eSewa, Khalti or bank deposit — but the accountant just wants 'process the payment'. How does OO avoid "
    "writing the same thing twice, and handle many kinds with one command?",
    "OPENING HOOK [~5 min]. Agenda: inheritance → polymorphism & dynamic binding → OOSAD → Unified Process.")

concept_understand("S42 · Concept 1 · [THEORY]","Inheritance",
    "INHERITANCE lets a SUBCLASS reuse the attributes and methods of a more general SUPERCLASS and add its own. It models "
    "an 'is-a' relationship: a Student IS A Person. A superclass that never has objects of its own is ABSTRACT.",
    ["Superclass (general) holds what all share: Person → name, phone, address, login().",
     "Subclasses (specialised) add their own: Student → studentId, enrol(); Teacher → enterMarks().",
     "UML: a line with a HOLLOW triangle pointing to the superclass (generalization).",
     "Abstract class name in italics; no plain Person object is ever created."],
    "s42_inheritance.png","Write it once in the parent; every child gets it.",
    "~8 min. Callback: this is the supertype/subtype idea from Unit 5 E-R, now with behaviour.")
add_examples_table("S42 · Concept 1 · examples","Inheritance hierarchies — and what they save",
    ["Superclass","Subclasses","Inherited by all","Benefit"],
    [["Person (abstract)","Student, Teacher","name, phone, address, login()","Login code written once"],
     ["Payment (abstract)","CashPayment, ESewaPayment, KhaltiPayment","amount, paidOn, process()","New method = new subclass only"],
     ["Student","RegularStudent, BackPaperStudent","id, dob, enrol()","Back-paper fee rule isolated"],
     ["Notice","SMSNotice, PortalNotice","text, date, send()","One 'send to all' loop"],
     ["Account (bank)","SavingAccount, CurrentAccount","accNo, balance, deposit()","Interest rule per type only"],
     ["Vehicle (Pathao)","Bike, Car","plateNo, driver, fare()","Fare differs; trip logic shared"],
     ["Employee","Clerk, Accountant, ITOfficer","staffId, salary, logAttendance()","Payroll handles all staff"]],
    widths=[1.6,2.5,2.4,2.0])
add_comparison_table("S42 · Concept 1 · comparison","Abstract vs concrete class",
    ["Dimension","Abstract class","Concrete class"],
    [["Objects created?","Never directly","Yes"],
     ["Purpose","Collect what subclasses share","Represent real things in the system"],
     ["UML notation","Name in italics or «abstract»","Normal bold name"],
     ["May declare methods without code?","Yes (subclasses must provide them)","No — every method has code"],
     ["SIS example","Person, Payment","Student, Teacher, ESewaPayment"]],
    widths=[2.0,2.7,2.7])
concept_apply("S42 · Concept 1 · [THEORY]","Inheritance",
    "In the Model College SIS both Student and Teacher need name, phone, address and login(). The analyst creates an "
    "abstract Person class holding those once; Student adds studentId and enrol(), Teacher adds department and "
    "enterMarks(). When the college adds two-step OTP login, only Person.login() changes — both subclasses get it.",
    "\"Inheritance is for any two classes that are related.\" Only use it for 'is-a'. A Student HAS A Guardian — that is "
    "an association, not inheritance; 'Guardian is a Student' is false, so Guardian must not inherit from Student.",
    "Inheritance is a relationship in which a subclass acquires the attributes and methods of a more general superclass "
    "and adds or overrides its own. It models an 'is-a' relationship, e.g. Student is a Person, and is drawn in UML with "
    "a hollow triangle pointing to the superclass. It avoids duplication: shared features are written once in the superclass.",
    "inheritance · superclass · subclass · is-a · abstract class · generalization / specialization")

concept_understand("S42 · Concept 2 · [THEORY]","Polymorphism and Dynamic Binding",
    "POLYMORPHISM ('many forms') means the same message can produce different behaviour depending on which object "
    "receives it. DYNAMIC (late) BINDING means the system decides which method code to run at RUN TIME, from the "
    "actual object's class.",
    ["Each subclass OVERRIDES the inherited method with its own version of process().",
     "The sender just says payment.process(); it need not know the payment's real type.",
     "Run time: an ESewaPayment runs eSewa's process(); a CashPayment prints a counter receipt.",
     "New type (IMEPayPayment) = new subclass; the sender's code does not change."],
    "s42_polymorphism.png","Same message, many forms — the receiver decides.",
    "~8 min. Note: the S46 class diagram keeps 'method' as an attribute of Payment to match the E-R; subclasses here are a design refinement.")
add_examples_table("S42 · Concept 2 · examples","One message, different behaviour per receiver",
    ["Message","Receiver object","What actually happens","Why it helps"],
    [["process()","CashPayment","Print counter receipt, update cash book","Controller code stays the same"],
     ["process()","ESewaPayment","Redirect to eSewa, verify refId","Add gateways without rewrites"],
     ["process()","KhaltiPayment","Open Khalti widget, verify token","Same as above"],
     ["send()","SMSNotice","Send via SMS gateway to phone","One 'notify all' loop"],
     ["send()","PortalNotice","Post on student dashboard","Same loop, other channel"],
     ["calculateExamFee()","BackPaperStudent","Base fee + NPR 500 per back paper","Special rule in one class"],
     ["fare()","Bike vs Car (Pathao)","Different per-km rates","App calls fare() for any vehicle"]],
    widths=[1.7,1.8,2.8,2.1])
add_comparison_table("S42 · Concept 2 · comparison","Overriding vs overloading · static vs dynamic binding",
    ["Term","Meaning","SIS example","Decided when"],
    [["Overriding","Subclass redefines an inherited method (same name & parameters)","ESewaPayment.process() replaces Payment.process()","Run time (dynamic)"],
     ["Overloading","Same name, different parameter lists in one class","pay(amount) vs pay(amount, method)","Compile time (static)"],
     ["Static binding","Method chosen from the declared type","A non-overridable helper method","Compile time"],
     ["Dynamic binding","Method chosen from the actual object's class","payment.process() on an ESewaPayment","Run time"]],
    widths=[1.5,2.8,2.8,1.5])
concept_apply("S42 · Concept 2 · [THEORY]","Polymorphism and Dynamic Binding",
    "The SIS FeeController holds a list of today's payments and calls process() on each. For Ram's ESewaPayment it "
    "verifies with eSewa; for Sita's father's CashPayment it prints a counter receipt. Next year the college adds "
    "IMEPay: Fewa Tech writes one IMEPayPayment subclass and the controller is untouched.",
    "\"Polymorphism means one class with many methods.\" No — it means ONE message understood differently by objects of "
    "DIFFERENT classes (usually subclasses sharing a superclass). Many methods in one class is just a bigger class.",
    "Polymorphism means the same message can be interpreted differently by objects of different classes, e.g. process() "
    "behaves differently for CashPayment and ESewaPayment. Dynamic binding is the mechanism that makes this work: the "
    "method to execute is selected at run time according to the actual class of the receiving object, not at compile time.",
    "polymorphism · dynamic (late) binding · static binding · overriding · overloading")

concept_understand("S42 · Concept 3 · [THEORY]","OOSAD — Object-Oriented Systems Analysis & Design",
    "OOSAD is analysis and design with objects and UML. Dennis, Wixom & Tegarden give it three characteristics: it is "
    "USE-CASE DRIVEN, ARCHITECTURE-CENTRIC, and ITERATIVE & INCREMENTAL.",
    ["Use-case driven: use cases (what users want) drive every model, from analysis to testing.",
     "Architecture-centric: functional, static and dynamic views of one architecture are kept consistent.",
     "Iterative & incremental: repeat analysis–design–build in cycles, each adding a working piece.",
     "Callback to Unit 1: this is the 'heart of the process' loop, made formal."],
    None,"Driven by use cases · built around an architecture · grown in increments.",
    "~6 min. Link each characteristic to a model students will draw this unit.")
add_table_slide("S42 · Concept 3 · scaffolding","OOSAD's three characteristics — in the SIS project",
    ["Characteristic","Meaning","SIS example","Benefit"],
    [["Use-case driven","Use cases are the primary model; all others trace to them","'Pay Fee Online' drives the classes, messages, tests","Nothing built that no user needs"],
     ["Architecture-centric","Functional, structural & behavioral views of one architecture","Use cases, class diagram & sequences agree","Consistent, stable design"],
     ["Iterative","Analysis–design–build repeated in cycles","Fee module modelled, built, refined over 3 cycles","Errors found early"],
     ["Incremental","Each cycle adds a usable piece","Increment 1 fees; 2 exam forms; 3 results","Users get value early"]],
    widths=[1.6,2.6,2.8,1.9])
concept_apply("S42 · Concept 3 · [THEORY]","OOSAD",
    "Fewa Tech starts the SIS from use cases (Register Student, Pay Fee Online, Submit Exam Form). Each use case is "
    "modelled as an activity, classes and sequences, built in a two-week increment, and shown to the IT coordinator. "
    "Increment 1 delivers fees with eSewa; increment 2 exam forms; increment 3 results.",
    "\"Iterative means we can skip analysis and just keep coding.\" Every iteration still does analysis, design, build and "
    "test — on a smaller slice. Iterating without models gives the same chaos Unit 1 warned about, only faster.",
    "OOSAD (object-oriented systems analysis and design) models a system as collaborating objects using UML. It is use-case "
    "driven (use cases are the primary model that all others trace to), architecture-centric (functional, static and "
    "dynamic views of one architecture), and iterative & incremental (repeated cycles, each delivering a working increment).",
    "OOSAD · use-case driven · architecture-centric · iterative · incremental")

concept_understand("S42 · Concept 4 · [THEORY]","The Unified Process (UP)",
    "The Unified Process is a specific OOSAD methodology. TIME is split into four PHASES — Inception, Elaboration, "
    "Construction, Transition — each made of iterations. EFFORT is split into WORKFLOWS (requirements, analysis & "
    "design, implementation, test, deployment…) that run in every phase.",
    ["Inception: business case & scope; is the project feasible? (≈ Unit 4 planning)",
     "Elaboration: most requirements & the architecture; biggest risks removed.",
     "Construction: build & test the remaining features in increments.",
     "Transition: beta test, train users, deploy, switch over (≈ Unit 7)."],
    "s42_unified_process.png","Phases = WHEN. Workflows = WHAT kind of work. Every workflow runs in every phase.",
    "~8 min. Read the hump chart across rows and down columns.")
add_table_slide("S42 · Concept 4 · phases","The four UP phases — goal, milestone, SIS deliverable",
    ["Phase","Main goal","Ends with (milestone)","SIS deliverable"],
    [["Inception","Business case, scope, feasibility","Lifecycle objectives agreed","Vision; NPR 28 lakh business case; key use cases"],
     ["Elaboration","Requirements & architecture; kill top risks","Lifecycle architecture stable","Use-case model; class diagram; eSewa link proven"],
     ["Construction","Build & test all features in increments","Initial operational capability","Fees, exam forms, results modules working"],
     ["Transition","Deliver to users","Product release","Training, data migration, go-live before admission"]],
    widths=[1.4,2.4,2.3,2.9])
add_table_slide("S42 · Concept 4 · workflows","UP workflows — engineering and supporting",
    ["Workflow","Type","What is done","Peaks in"],
    [["Business modelling","Engineering","Understand the college's processes","Inception"],
     ["Requirements","Engineering","Use cases, descriptions","Inception–Elaboration"],
     ["Analysis & design","Engineering","Class, sequence, state models","Elaboration"],
     ["Implementation","Engineering","Write code for each increment","Construction"],
     ["Testing","Engineering","Test increments & the release","Construction–Transition"],
     ["Deployment","Engineering","Install, migrate data, go live","Transition"],
     ["Project management","Supporting","Plan iterations, manage risk","All phases"],
     ["Configuration & change mgmt","Supporting","Version control, change requests","Construction–Transition"],
     ["Environment","Supporting","Tools & standards for the team","Inception–Elaboration"]],
    widths=[2.0,1.3,2.8,2.0])
add_comparison_table("S42 · Concept 4 · comparison","Unified Process vs waterfall (Unit 1)",
    ["Dimension","Waterfall","Unified Process"],
    [["Structure","Phases = activities, done once","Phases = time periods; all workflows in each"],
     ["Iterations","None","Several per phase"],
     ["Working software","At the end","After each construction iteration"],
     ["Risk handling","Late (found in testing)","Early (elaboration removes top risks)"],
     ["Models","Mostly structured (DFD, E-R)","UML, use-case driven"],
     ["SIS fit","Rules partly unclear → poor fit","Good fit: increments shown to the PO"]],
    widths=[1.7,2.8,3.0])
concept_apply("S42 · Concept 4 · [THEORY]","The Unified Process",
    "For the Model College SIS: Inception (2 weeks) — vision, business case, 12 key use cases. Elaboration (6 weeks) — "
    "use-case descriptions, class diagram, and a working eSewa test payment to kill the biggest risk. Construction (5 "
    "months) — 4 increments. Transition (1 month) — training, data migration, go-live before admission season.",
    "\"Each UP phase does only one activity — inception = requirements, construction = coding.\" No: every workflow runs "
    "in every phase; only the AMOUNT changes (the humps). Elaboration already writes code (architecture prototype); "
    "construction still refines requirements.",
    "The Unified Process is an iterative, incremental, use-case driven OO methodology. Its four phases — Inception "
    "(business case, scope), Elaboration (requirements, architecture, risk), Construction (building increments) and "
    "Transition (delivery to users) — each contain iterations. Engineering workflows (business modelling, requirements, "
    "analysis & design, implementation, test, deployment) and supporting workflows run across all phases.",
    "Unified Process · inception · elaboration · construction · transition · workflow · iteration")

add_activity("S42 — 'Is-a or has-a?'  ·  ~5 min",
    ["For each pair decide: inheritance (is-a), association (has-a / uses), or neither.",
     "(a) Student–Person  (b) Student–Guardian  (c) ESewaPayment–Payment  (d) FeeInvoice–Payment",
     "(e) Teacher–Course  (f) SMSNotice–Notice  (g) Course–Programme",
     "Compare with a neighbour; justify with one sentence each."],
    "Inheritance: (a), (c), (f). Association: (b) student has guardians; (d) invoice has payments (composition); "
    "(e) teacher teaches course; (g) programme offers courses (aggregation). Test: 'X is a kind of Y' must be true.",
    "ACTIVITY [~5 min].")
add_quiz("S42 — Quick Check  ·  ~5 min",
    [("Q1.  The hollow triangle in a class diagram shows:","q"),
     ("a) aggregation   b) ✅ generalization (inheritance)   c) composition   d) dependency","a"),
     ("Q2.  payment.process() runs eSewa code for an ESewaPayment object. The run-time choice is:","q"),
     ("a) static binding   b) overloading   c) ✅ dynamic binding   d) encapsulation","a"),
     ("Q3.  In which UP phase are the biggest risks removed and the architecture fixed?","q"),
     ("a) inception   b) ✅ elaboration   c) construction   d) transition","a"),
     ("     Why: elaboration's milestone is a stable lifecycle architecture.","o"),
     ("Q4.  'Use-case driven' means:","q"),
     ("a) ✅ use cases are the primary model every other model traces to   b) users write the code   c) no class diagram","a"),
     ("Discussion: why is a Payment superclass better than one big if-else for cash/eSewa/Khalti/bank?","o")],
    "QUIZ [~5 min].")
add_summary("S42 · Summary  ·  [~2 min]",
    ["Inheritance (is-a): subclasses reuse a superclass; abstract classes have no objects; hollow triangle in UML.",
     "Polymorphism: one message, behaviour chosen by the receiver at run time (dynamic binding, overriding).",
     "OOSAD is use-case driven, architecture-centric, iterative & incremental; UP = 4 phases × workflows."],
    "When eSewa, Khalti and IMEPay all need support, polymorphism is what lets a Nepali software house add a gateway in "
    "a day instead of rewriting the fee module.",
    "S43 — UML itself: the diagram families and the three model views (functional, structural, behavioral).",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S43
add_divider("Session 43 · Lecture hour 3 (of 8)","The Unified Modeling Language (UML)",
    "A building drawing made by an architect in Pokhara can be read by an engineer in Kathmandu or in Japan, because "
    "everyone uses the same symbols. Before UML, each OO method had its own symbols — so models could not be shared. "
    "UML is the common drawing language for software.",
    "OPENING HOOK [~5 min]. Agenda: what UML is → the diagram families → functional / structural / behavioral views → picking a diagram.")

concept_understand("S43 · Concept 1 · [THEORY]","What UML Is — and Is Not",
    "The Unified Modeling Language (UML) is a standard graphical notation for specifying, visualising and documenting "
    "object-oriented systems. It merged the methods of Booch, Rumbaugh and Jacobson and is maintained by the OMG. UML "
    "2.x defines 14 diagram types in two families: structure and behavior.",
    ["Structure diagrams show what the system IS: classes, objects, components, deployment.",
     "Behavior diagrams show what it DOES: activities, use cases, states, interactions.",
     "UML is a NOTATION (a language), not a method — UP is a method that uses UML.",
     "This course uses 7: activity, use case, class, object, sequence, communication, state machine."],
    "s43_uml_families.png","UML = the shared drawing language; UP = one way of using it.",
    "~8 min. Stress: we use 7 of 14 diagrams; the starred boxes.")
add_comparison_table("S43 · Concept 1 · comparison","UML is … / UML is not …",
    ["UML IS","UML is NOT"],
    [["A standard notation (OMG) for OO models","A methodology telling you which steps to follow"],
     ["Language-independent (Java, PHP, Python…)","Tied to one programming language"],
     ["Used in analysis, design AND documentation","Only for programmers"],
     ["14 diagram types; use only those you need","A rule that every project draws all 14"],
     ["Readable by users (use cases, activities)","Unreadable to non-technical staff"]],
    widths=[3.6,3.6])
add_table_slide("S43 · Concept 1 · reference","The 14 UML 2.x diagrams — family and purpose (★ used in this unit)",
    ["Diagram","Family","Shows","Session"],
    [["★ Class","Structure","Classes, attributes, operations, relationships","S46"],
     ["★ Object","Structure","Objects & links at one moment","S46"],
     ["Package / component / deployment","Structure","Grouping, software parts, hardware nodes","—"],
     ["Composite structure / profile","Structure","Internal parts; UML extensions","—"],
     ["★ Activity","Behavior","Flow of actions, decisions, parallel work","S44"],
     ["★ Use case","Behavior","Actors and the goals they achieve","S45"],
     ["★ State machine","Behavior","States of one object and transitions","S48"],
     ["★ Sequence","Behavior · interaction","Messages ordered in time","S47"],
     ["★ Communication","Behavior · interaction","Messages over object links","S47"],
     ["Timing / interaction overview","Behavior · interaction","Timing constraints; flow of interactions","—"]],
    widths=[2.6,1.9,3.2,0.9])
concept_apply("S43 · Concept 1 · [THEORY]","What UML Is",
    "Fewa Tech's analyst draws the SIS class diagram in StarUML. The Model College IT coordinator, a tester in Pokhara, "
    "and a freelance Laravel developer in Kathmandu all read the same diagram the same way: hollow triangle = "
    "inheritance, filled diamond = composition. No one needs Fewa Tech's private conventions.",
    "\"UML tells us how to run the project.\" UML is only the notation. HOW and WHEN to draw which diagram comes from a "
    "methodology such as the Unified Process. You can even use UML inside Scrum.",
    "UML (Unified Modeling Language) is a standard, language-independent graphical notation, maintained by the OMG, for "
    "specifying, visualising and documenting object-oriented systems. UML 2.x has 14 diagrams in two families: structure "
    "diagrams (e.g. class, object) and behavior diagrams (e.g. activity, use case, state machine, sequence, communication). "
    "It is a notation, not a methodology.",
    "UML · OMG · structure diagram · behavior diagram · interaction diagram · notation vs methodology")

concept_understand("S43 · Concept 2 · [THEORY]","Functional, Structural and Behavioral Models",
    "Dennis, Wixom & Tegarden group the UML models by the question they answer. FUNCTIONAL models: what the system does "
    "for users. STRUCTURAL models: what things it knows about and how they relate. BEHAVIORAL models: how objects "
    "interact and change over time.",
    ["Functional: activity diagrams, use-case descriptions, use-case diagrams (S44–S45).",
     "Structural: CRC cards, class diagrams, object diagrams (S46).",
     "Behavioral: sequence, communication, state machines + CRUDE analysis (S47–S48).",
     "Order: functional → structural → behavioral, then iterate and cross-check."],
    "s43_three_models.png","Function = what it does · Structure = what it is · Behaviour = how it acts.",
    "~8 min. Map each column to the sessions ahead.")
add_comparison_table("S43 · Concept 2 · comparison","Functional vs structural vs behavioral models",
    ["Dimension","Functional","Structural","Behavioral"],
    [["Question","What does the system do for users?","What does it know about?","How do objects collaborate & change?"],
     ["UML models","Activity, use-case description & diagram","CRC cards, class, object diagram","Sequence, communication, state machine"],
     ["Viewpoint","External (user's view)","Internal, static","Internal, dynamic"],
     ["Structured cousin","DFD (Unit 5)","E-R diagram (Unit 5)","(no direct DFD/E-R equivalent)"],
     ["SIS example","Pay Fee Online","FeeInvoice ◆— Payment","Issued → Paid states"]],
    widths=[1.5,2.3,2.2,2.5])
add_examples_table("S43 · Concept 2 · examples","Which view answers this SIS question?",
    ["Question about the SIS","View","Diagram to draw","Why"],
    [["What can a parent do in the portal?","Functional","Use-case diagram","Actors & goals"],
     ["What steps happen in exam-form week, and who does each?","Functional","Activity (swimlanes)","Flow + responsibility"],
     ["What does the system store about a fee invoice?","Structural","Class diagram","Attributes & links"],
     ["Can one student have two guardians?","Structural","Class diagram (multiplicity)","1..* at Guardian end"],
     ["Which objects talk when Ram pays by eSewa?","Behavioral","Sequence diagram","Messages in time order"],
     ["When can an exam form be edited again?","Behavioral","State machine","States & transitions"],
     ["What does Ram's record look like right now?","Structural","Object diagram","A snapshot of values"]],
    widths=[3.2,1.3,2.0,1.6])
concept_apply("S43 · Concept 2 · [THEORY]","Three Model Views",
    "The IT coordinator asks three things: 'What will parents be able to do?' (functional — use cases), 'Will it remember "
    "both of Ram's guardians?' (structural — class diagram multiplicity), and 'What happens if eSewa says FAILED?' "
    "(behavioral — the alt fragment in a sequence diagram). Each question is answered by a different view.",
    "\"Behavioral and functional are the same — both are about what the system does.\" Functional is the users' outside "
    "view (goals, steps). Behavioral is the inside view: which objects send which messages and how one object's state "
    "changes.",
    "OO systems are modelled in three complementary views. Functional models (activity diagrams, use-case descriptions and "
    "diagrams) describe what the system does for its users. Structural models (CRC cards, class and object diagrams) "
    "describe the things the system knows about and their relationships. Behavioral models (sequence, communication and "
    "state machine diagrams, CRUDE analysis) describe how objects interact and change over time.",
    "functional model · structural model · behavioral model · static vs dynamic view")

concept_understand("S43 · Concept 3 · [THEORY]","Picking the Right Diagram",
    "No project draws every diagram. Choose a diagram by the question you need answered and the audience who will read "
    "it. Users read use cases and activity diagrams; developers need class, sequence and state diagrams.",
    ["Talking to users → use-case diagram + description, activity diagram.",
     "Designing the database & code → class diagram (check against the E-R).",
     "Designing one scenario's logic → sequence diagram.",
     "An object with a status field and rules about it → state machine."],
    None,"Pick the diagram by the question, not by habit.",
    "~6 min. Decision aid table does the work.")
add_table_slide("S43 · Concept 3 · decision aid","If you need to show this… → draw this UML diagram",
    ["If you need to show…","…draw","SIS example"],
    [["Who uses the system and for which goals","Use-case diagram","Student, Parent, Accountant, eSewa"],
     ["One goal's steps, alternatives and rules","Use-case description","Pay Fee Online (normal + alternate flows)"],
     ["A business process with several departments","Activity diagram with swimlanes","Exam-form week"],
     ["Responsibilities of classes, quickly, with users","CRC cards","Student, FeeInvoice cards"],
     ["Classes, attributes, links, multiplicities","Class diagram","Student 1..* — 1 Programme"],
     ["Example data to test the class diagram","Object diagram","ram : Student linked to bim : Programme"],
     ["Message order in one scenario","Sequence diagram","Pay Fee via eSewa"],
     ["Which objects are linked in a scenario","Communication diagram","Same scenario as a network"],
     ["Life of one object with a status","State machine","ExamForm, FeeInvoice"]],
    widths=[3.2,2.2,2.8])
concept_apply("S43 · Concept 3 · [THEORY]","Picking the Right Diagram",
    "For the principal's sign-off meeting the analyst brings only the use-case diagram and two activity diagrams — the "
    "principal can read them. For Fewa Tech's developers she adds the class diagram, three sequence diagrams and the "
    "ExamForm state machine. Same system, different audiences, different diagrams.",
    "\"A good analysis report contains all 14 UML diagrams.\" Drawing unneeded diagrams wastes time and creates models "
    "that drift out of date. Draw the ones that answer real questions for real readers.",
    "The diagram is chosen by the question and the audience: use-case diagrams and descriptions for users' goals; activity "
    "diagrams for business processes; CRC cards and class diagrams for structure; object diagrams for example snapshots; "
    "sequence and communication diagrams for message flow in a scenario; and state machines for objects whose status "
    "changes under rules.",
    "diagram selection · audience · model purpose")

add_activity("S43 — 'Match the question to the diagram'  ·  ~5 min",
    ["In pairs, name the best UML diagram for each question:",
     "(a) Which staff do what during admission?  (b) What happens to a fee invoice after its due date?",
     "(c) Which classes does Pay Fee Online need?  (d) In what order do objects talk during login?",
     "(e) What can an accountant do in the SIS?"],
    "(a) activity diagram with swimlanes; (b) state machine (Issued → Overdue); (c) CRC cards / class diagram; "
    "(d) sequence diagram; (e) use-case diagram. Draw out that (a) and (e) are functional, (c) structural, (b) and (d) behavioral.",
    "ACTIVITY [~5 min].")
add_quiz("S43 — Quick Check  ·  ~5 min",
    [("Q1.  UML is best described as:","q"),
     ("a) a methodology   b) ✅ a standard modelling notation   c) a programming language   d) a CASE tool","a"),
     ("Q2.  Which is a STRUCTURAL model?","q"),
     ("a) sequence diagram   b) activity diagram   c) ✅ class diagram   d) state machine","a"),
     ("Q3.  Sequence and communication diagrams belong to the sub-family:","q"),
     ("a) structure   b) ✅ interaction (behavior)   c) functional only   d) deployment","a"),
     ("     Why: both show objects exchanging messages — UML calls them interaction diagrams.","o"),
     ("Discussion: which UML diagrams would you show the Model College principal, and which only to developers?","o")],
    "QUIZ [~5 min].")
add_summary("S43 · Summary  ·  [~2 min]",
    ["UML = standard OO notation (OMG); 14 diagrams in structure & behavior families; a notation, not a method.",
     "Three views: functional (what it does), structural (what it knows), behavioral (how objects act & change).",
     "Pick diagrams by question and audience — users read use cases & activities; developers need class, sequence, state."],
    "Job ads from Nepali software houses list 'UML' next to 'SRS' and 'ERD'. Being able to draw the right diagram for the "
    "right reader is the analyst's daily work.",
    "S44 — the first functional model: activity diagrams with swimlanes.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S44
add_divider("Session 44 · Lecture hour 4 (of 8)","Functional Models I — Activity Diagrams",
    "Exam-form week at Model College: students tick subjects, the system works out dues, some students pay, accounts "
    "clears them, the exam section checks attendance, admit cards are printed. Four parties, two decisions, work running "
    "in parallel. One picture can show all of it.",
    "OPENING HOOK [~5 min]. Agenda: activity diagram & notation → swimlanes, decisions, fork/join, guidelines → solved problem.")

concept_understand("S44 · Concept 1 · [THEORY]","Activity Diagrams and Their Notation",
    "An activity diagram models the flow of a business process or use case: actions in order, decisions, parallel work, "
    "and objects passed along. Dennis et al. use it as the first functional model, to understand HOW the business works "
    "before writing use cases.",
    ["Starts at a solid black initial node; ends at an activity final (bull's-eye).",
     "Actions = rounded rectangles named with verb phrases ('Calculate dues').",
     "Decision diamond splits on [guards]; a merge diamond joins the branches again.",
     "Fork bar splits into parallel flows; a join bar waits for all of them."],
    "s44_activity_notation.png","Rounded box = do something · diamond = choose · bar = do in parallel.",
    "~8 min. Walk the legend top to bottom.")
add_table_slide("S44 · Concept 1 · notation","Activity diagram notation — with SIS examples",
    ["Element","Symbol","Meaning","SIS example"],
    [["Initial node","● solid circle","Where the flow starts","Student opens exam-form page"],
     ["Action","Rounded rectangle","One step of work (verb phrase)","Calculate dues"],
     ["Control flow","Arrow","Order of actions","Submit → Calculate dues"],
     ["Decision / merge","◇ diamond + [guards]","Branch on a condition / rejoin","[dues > 0] / [dues = 0]"],
     ["Fork / join","Thick bar","Start / synchronise parallel flows","Admit card AND exam roll"],
     ["Object node","Rectangle","A document or data that flows","Receipt, admit card"],
     ["Swimlane","Vertical column","Who performs the actions","Student · SIS · Accounts · Exam section"],
     ["Activity final / flow final","◉ bull's-eye / ⊗","Whole activity ends / one branch ends","Admit card issued / SMS sent"]],
    widths=[1.7,1.9,2.5,2.4])
concept_apply("S44 · Concept 1 · [THEORY]","Activity Diagrams",
    "Before writing any use case, the analyst sits with Model College's exam section chief and draws exam-form week as an "
    "activity diagram on the whiteboard. The chief immediately spots a missing step — 'we also check attendance ≥ 80% "
    "before accepting'. That becomes the 'Verify eligibility' action.",
    "\"An activity diagram is just a flowchart.\" It looks similar but adds swimlanes (who), fork/join (parallel work), "
    "object nodes (documents) and guards from UML — and it models business processes and use cases, not program code "
    "line by line.",
    "An activity diagram is a UML behavior diagram used as a functional model to show the flow of a business process or "
    "use case. It uses an initial node, actions (rounded rectangles), control flows, decision and merge nodes with guard "
    "conditions, fork and join bars for parallel flows, object nodes, swimlanes for responsibility, and activity/flow "
    "final nodes.",
    "activity diagram · action · control flow · decision / merge · guard · fork / join · object node · final node")

concept_understand("S44 · Concept 2 · [THEORY]","Swimlanes, Decisions vs Forks, and Guidelines",
    "SWIMLANES (partitions) divide the diagram into columns, one per actor or department, so each action shows WHO does "
    "it. A DECISION chooses ONE path; a FORK starts ALL paths at once. Following a few drawing rules keeps diagrams "
    "readable.",
    ["Flows may cross lanes — that crossing is a hand-off between departments.",
     "Decision: exactly one outgoing branch is taken; guards must not overlap ([dues > 0] / [dues = 0]).",
     "Fork: every outgoing branch runs; a join waits until all are finished.",
     "Keep one level of detail; name actions with verbs; flow top-to-bottom, left-to-right."],
    None,"Diamond = OR (one path). Bar = AND (all paths).",
    "~8 min. The comparison table is the exam point.")
add_comparison_table("S44 · Concept 2 · comparison","Decision/merge vs fork/join",
    ["Dimension","Decision / merge","Fork / join"],
    [["Symbol","◇ diamond","Thick bar"],
     ["Outgoing paths taken","Exactly ONE","ALL of them"],
     ["Needs guards?","Yes — [conditions] on each branch","No"],
     ["Closing node","Merge — continues when ANY branch arrives","Join — continues when ALL branches arrive"],
     ["Logic word","OR","AND (in parallel)"],
     ["SIS example","[dues > 0] pay / [dues = 0] continue","Generate admit card AND add to exam roll"]],
    widths=[1.8,2.9,2.9])
add_table_slide("S44 · Concept 2 · guidelines","Activity-diagram guidelines — rule, reason, bad example",
    ["Guideline","Why","Bad example (SIS)"],
    [["Name actions with a verb phrase","Shows work being done","'Dues' instead of 'Calculate dues'"],
     ["One initial node; clear final node(s)","Reader knows start and end","Two black dots, no end"],
     ["Guards on every decision branch, no overlap","Exactly one path is taken","[dues ≥ 0] and [dues ≤ 0]"],
     ["Every fork has a matching join (if flows rejoin)","Avoids hanging parallel work","Admit card branch never ends"],
     ["Use swimlanes when ≥ 2 parties are involved","Shows responsibility & hand-offs","No idea who verifies attendance"],
     ["Keep one level of detail per diagram","Readable; detail goes in sub-activities","'Click button' next to 'Run exams'"],
     ["Avoid crossing lines; flow top→bottom","Easy to follow","Arrows going back and forth"]],
    widths=[2.8,2.3,2.6])
add_comparison_table("S44 · Concept 2 · comparison","Activity diagram vs DFD vs flowchart",
    ["Dimension","Activity diagram (UML)","DFD (Unit 5)","Program flowchart"],
    [["Shows","Flow of CONTROL between actions","Flow of DATA between processes","Steps of one program"],
     ["Order / sequence?","Yes","No — DFDs show no order","Yes"],
     ["Who does it?","Swimlanes","External entities only","No"],
     ["Parallel work?","Fork / join","Not shown","Not standard"],
     ["Data stores?","Object nodes (optional)","Yes — central","No"],
     ["Used for","Business processes, use cases","Process modelling (structured)","Algorithm design"]],
    widths=[1.6,2.3,2.3,2.0])
concept_apply("S44 · Concept 2 · [THEORY]","Swimlanes, Decisions and Forks",
    "In the exam-form diagram, the 'Calculate dues' action sits in the SIS lane, 'Record payment' in the Accounts lane and "
    "'Verify eligibility' in the Exam section lane. After eligibility is confirmed, a fork starts 'Generate admit card' "
    "and 'Add to exam roll' together; a join waits for both before the activity ends.",
    "\"A fork is just a decision with two arrows.\" A decision takes ONE branch based on a guard; a fork takes ALL "
    "branches at once, in parallel. Drawing a fork where you mean 'either-or' says both things happen.",
    "Swimlanes partition an activity diagram by actor or department to show who performs each action. A decision node "
    "selects exactly one outgoing flow according to mutually exclusive guard conditions and is closed by a merge; a fork "
    "node splits the flow into concurrent flows that all execute, and a join synchronises them, continuing only when all "
    "have completed.",
    "swimlane / partition · decision · merge · fork · join · guard condition · concurrency")

add_solved_problem("S44 · Solved problem · [EXAMPLE]","Activity diagram — exam-form submission with swimlanes",
    "Draw an activity diagram for Model College's exam-form submission. Parties: Student, SIS, Accounts section, Exam "
    "section. Rule: dues must be zero before the form is accepted; if eligible, an admit card is generated AND the "
    "student is added to the exam roll.",
    ["Identify the parties → four swimlanes: Accounts section, Student, SIS (system), Exam section.",
     "List the actions in order with verbs: log in → tick subjects → submit → calculate dues → … → admit card.",
     "Place each action in the lane of whoever does it (calculate dues = SIS; record payment = Accounts).",
     "First decision after 'Calculate dues': [dues > 0] → Student pays → Accounts records → loop back to a MERGE before calculation.",
     "[dues = 0] → Exam section 'Verify eligibility'; second decision: [eligible] / [not eligible] → 'Reject with reason' → end.",
     "[eligible] → FORK: 'Generate admit card & SMS' (SIS) and 'Add to exam roll' (Exam) run in parallel → JOIN → final node.",
     "Check: one initial node; every decision has non-overlapping guards; the fork has a matching join; no crossing lines."],
    "The finished diagram is on the next slide: 4 swimlanes, 10 actions, 2 decisions + 1 merge (the payment loop), 1 fork "
    "+ 1 join, and two final nodes (accepted path, rejected path). The loop back through the merge enforces the rule "
    "'dues must be zero before acceptance'.",
    "~6 min. Build it on the board step by step before showing the image.")
add_image_slide("S44 · Solved problem · the diagram","Exam-form submission — activity diagram with swimlanes",
    "s44_exam_form_activity.png",
    "Merge + loop enforces 'dues = 0 first'; fork/join shows admit card and exam roll happening in parallel.")

add_activity("S44 — 'Draw admission day'  ·  ~5 min",
    ["In pairs, draw an activity diagram for admission: Applicant, Admission Clerk, Accountant, SIS.",
     "Applicant submits documents → clerk checks → [incomplete] return documents / [complete] register student.",
     "Then accountant collects admission fee AND SIS creates the student login (in parallel).",
     "Use swimlanes, one decision, one fork/join."],
    "Lanes: Applicant · Clerk · Accountant · SIS. Decision after 'Check documents' with [incomplete]/[complete]; fork after "
    "'Register student' into 'Collect admission fee' (Accountant) and 'Create login & send SMS' (SIS); join → final node.",
    "ACTIVITY [~5 min].")
add_quiz("S44 — Quick Check  ·  ~5 min",
    [("Q1.  Which node lets ALL outgoing flows run in parallel?","q"),
     ("a) decision   b) merge   c) ✅ fork   d) final","a"),
     ("Q2.  Swimlanes show:","q"),
     ("a) data stores   b) ✅ who performs each action   c) class attributes   d) time order of messages","a"),
     ("Q3.  Guards [dues ≥ 0] and [dues ≤ 0] on one decision are wrong because:","q"),
     ("a) guards need verbs   b) ✅ they overlap — both can be true when dues = 0   c) decisions take no guards","a"),
     ("Discussion: what does an activity diagram show that a DFD cannot?","o")],
    "QUIZ [~5 min].")
add_summary("S44 · Summary  ·  [~2 min]",
    ["Activity diagram = functional model of a process: initial node, actions, flows, decision/merge, fork/join, final.",
     "Swimlanes show who does what; decision = one path (OR); fork = all paths (AND), closed by a join.",
     "Unlike a DFD it shows ORDER, responsibility and parallel work."],
    "Process diagrams with swimlanes are what banks and colleges in Nepal sign off before automation — they reveal "
    "hand-offs where files used to sit for days.",
    "S45 — use cases: the use-case description and the use-case diagram with «include» and «extend».",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S45
add_divider("Session 45 · Lecture hour 5 (of 8)","Functional Models II — Use-Case Descriptions & Use-Case Diagrams",
    "Before a single SIS screen is designed, Fewa Tech asks Model College two questions: WHO will use the system, and "
    "WHAT does each of them want to achieve with it? A student wants to pay fees online; the accountant wants to record "
    "counter cash; eSewa must confirm payments. Those goals are use cases.",
    "OPENING HOOK [~5 min]. Agenda: use-case description → diagram elements & relationships → finding use cases → two solved problems.")

concept_understand("S45 · Concept 1 · [THEORY]","Use Cases and Use-Case Descriptions",
    "A USE CASE describes one goal an actor achieves with the system, as a set of steps (normal flow) plus the variations "
    "(alternate and exceptional flows). The USE-CASE DESCRIPTION is the text form — the most important functional model, "
    "because every later model traces back to it.",
    ["Overview: name (verb–noun), ID, importance, primary actor, stakeholders & interests.",
     "Trigger and preconditions: what starts it and what must already be true.",
     "Normal flow: numbered steps of the main success scenario; sub-flows for detail.",
     "Alternate / exceptional flows and postconditions: what can differ and what is true at the end."],
    None,"One use case = one actor goal, written as steps + what-ifs.",
    "~8 min. The template table follows; the full Pay Fee Online example is the solved problem.")
add_table_slide("S45 · Concept 1 · template","Use-case description template (Dennis/Wixom/Tegarden style)",
    ["Section","What to write","Pay Fee Online (short)"],
    [["Name · ID · importance","Verb–noun goal; unique ID; High/Med/Low","Pay Fee Online · UC-07 · High"],
     ["Primary actor","Who starts it to reach a goal","Student (or Parent)"],
     ["Stakeholders & interests","Who cares, and what they want","Accountant: accurate ledger; College: no leakage"],
     ["Trigger · type","Event that starts it; external/temporal","Student clicks 'Pay now' · external"],
     ["Preconditions","Must be true before","Logged in; an unpaid invoice exists"],
     ["Normal flow","Numbered main success steps","1 select invoice … 7 receipt shown"],
     ["Alternate / exceptional flows","Variations and errors","3a late fee added · 5a eSewa fails"],
     ["Postconditions","True after success","Payment saved; invoice balance 0; SMS sent"],
     ["Relationships","Include / extend / generalization","«include» Verify Payment; «extend» Apply Late Fee"]],
    widths=[2.2,2.7,3.3])
concept_apply("S45 · Concept 1 · [THEORY]","Use-Case Descriptions",
    "While writing 'Pay Fee Online' with Model College's accountant, the analyst reaches the alternate flows and asks "
    "'what if eSewa deducts the money but the callback never arrives?' The accountant says this happened twice with the "
    "old Excel process. It becomes exceptional flow 5b — and later an alt fragment in the sequence diagram.",
    "\"A use case is a screen or a menu item.\" A use case is a GOAL with all its steps and variations, independent of "
    "screens. 'Pay Fee Online' may use three screens; one screen may serve several use cases.",
    "A use case represents a goal an actor achieves through the system. A use-case description documents it: overview "
    "(name, ID, importance, primary actor, stakeholders & interests), trigger, preconditions, normal flow of events, "
    "sub-flows, alternate/exceptional flows, postconditions and relationships. It is the primary functional model from "
    "which the other models are derived in a use-case-driven approach.",
    "use case · use-case description · primary actor · trigger · precondition · normal flow · alternate flow · postcondition")

concept_understand("S45 · Concept 2 · [THEORY]","Use-Case Diagrams: Elements and Relationships",
    "A use-case diagram is a one-picture summary of the system's functions: ACTORS (stick figures, outside) linked to USE "
    "CASES (ovals, inside a system boundary). Use cases can be related by «include», «extend» and generalization; actors "
    "by generalization.",
    ["Actor = a ROLE (Student, Accountant) or external system (eSewa/Khalti), always outside the boundary.",
     "Association = plain line: the actor takes part in that use case.",
     "Dashed arrows: «include» = always runs (base → included); «extend» = sometimes (extension → base).",
     "Generalization (hollow triangle): a special actor/use case inherits from a general one."],
    "s45_include_extend.png","Include = always (points to the part). Extend = sometimes (points to the base).",
    "~8 min. Arrow direction is the most-tested exam point.")
add_comparison_table("S45 · Concept 2 · comparison","«include» vs «extend» vs generalization",
    ["Dimension","«include»","«extend»","Generalization"],
    [["Meaning","Base ALWAYS uses the included steps","Extension SOMETIMES adds steps","Specialised version of a general one"],
     ["Arrow direction","Base → included","Extension → base","Child → parent (triangle at parent)"],
     ["Line style","Dashed, open arrow","Dashed, open arrow","Solid, hollow triangle"],
     ["Condition?","No — mandatory","Yes — at an extension point","No"],
     ["Typical reason","Reuse common steps","Optional / exceptional behaviour","Variants of one goal or actor"],
     ["SIS example","Submit Exam Form → Check Dues","Apply Late Fee → Pay Fee Online","Pay Fee Online → Pay Fee"]],
    widths=[1.5,2.2,2.2,2.3])
add_examples_table("S45 · Concept 2 · examples","Classify the relationship (Model College + Nepal)",
    ["Pair of use cases / actors","Relationship","Why"],
    [["Submit Exam Form — Check Dues","«include»","Dues are ALWAYS checked"],
     ["Approve Exam Form — Check Dues","«include»","Same sub-goal reused by another use case"],
     ["Pay Fee Online — Apply Late Fee","«extend»","Only IF paid after due date"],
     ["Pay Fee Online — Verify Payment with Gateway","«include»","Every online payment is verified"],
     ["Pay Fee Online / Record Counter Payment — Pay Fee","Generalization","Two ways to achieve one goal"],
     ["Student / Parent — Portal User","Actor generalization","Both inherit View Dues & Results"],
     ["Withdraw Cash (ATM) — Print Mini-statement","«extend»","Only if the customer asks"],
     ["Book Ticket (bus app) — Make Payment","«include»","No booking without payment"]],
    widths=[3.6,1.8,2.8])
concept_apply("S45 · Concept 2 · [THEORY]","Use-Case Diagram Relationships",
    "In the SIS diagram, Submit Exam Form «include»s Check Dues — every submission checks dues. Apply Late Fee «extend»s "
    "Pay Fee Online at the extension point 'after due date' — it runs only for late payers. Student and Parent both "
    "specialise Portal User, so both inherit the association with View Dues & Results.",
    "\"Include and extend arrows both point from the main use case.\" No: «include» points FROM the base TO the included "
    "use case; «extend» points FROM the extension TO the base. Reversing the extend arrow is the classic exam mistake.",
    "A use-case diagram shows actors (roles or external systems) outside a system boundary associated with use cases "
    "(ovals) inside it. «include» is a dashed arrow from a base use case to a use case it always performs; «extend» is a "
    "dashed arrow from an optional use case to the base it extends under a condition (extension point); generalization "
    "(hollow triangle) relates a specialised actor or use case to a general one.",
    "actor · use case · system boundary · association · «include» · «extend» · extension point · generalization")

concept_understand("S45 · Concept 3 · [THEORY]","Finding Actors and Use Cases",
    "Find ACTORS by asking who or what interacts with the system from outside. Find USE CASES by asking what goal each "
    "actor wants to achieve. Name use cases with a verb + noun at the level of one complete goal — not a single click, "
    "not the whole business.",
    ["Actor = role, not a person: 'Accountant', not 'Mr Shrestha'. One person may play several roles.",
     "External systems that exchange data (eSewa, Khalti, SMS gateway) are actors too.",
     "Granularity test: does the actor walk away satisfied after this use case? If yes, right size.",
     "DWT guideline: a manageable diagram has roughly 3–9 use cases per actor group."],
    None,"Actor = role outside. Use case = one complete goal, verb + noun.",
    "~6 min. Good-vs-bad names table.")
add_examples_table("S45 · Concept 3 · examples","Good vs bad use-case names — and the fix",
    ["Bad name","Problem","Better name"],
    [["Fee","Not a goal, no verb","Pay Fee Online"],
     ["Click Pay button","A UI step, too small","Pay Fee Online"],
     ["Manage College","Whole business, too big","Register Student / Publish Results …"],
     ["Database update","Technical, not a user goal","Record Counter Payment"],
     ["Mr Shrestha prints invoice","Names a person, not a role","Generate Fee Invoice (Accountant)"],
     ["Exam","Ambiguous","Submit Exam Form / Approve Exam Form"],
     ["Send data to eSewa","System-internal step","Part of Verify Payment with Gateway"]],
    widths=[2.6,2.6,3.0])
concept_apply("S45 · Concept 3 · [THEORY]","Finding Actors and Use Cases",
    "At Model College the IT coordinator, Mr Gurung, also teaches. In the SIS he is two actors: Teacher (enter marks) "
    "and — through the admin role — he is not an actor at all for students' fees. The analyst lists roles (Student, "
    "Parent, Admission Clerk, Accountant, Exam Section) plus eSewa/Khalti as external systems.",
    "\"Every person in the organisation is an actor, and the system itself is an actor.\" Actors are ROLES OUTSIDE the "
    "system that interact with it. The SIS is the boundary, never an actor; a person who never touches the SIS is not one.",
    "Actors are found by identifying the roles of people and the external systems that interact with the system from "
    "outside its boundary. Use cases are found by asking what goal each actor wants to achieve. Each use case should be "
    "named verb + noun and represent one complete goal that delivers value to the actor — neither a single UI step nor "
    "the whole business.",
    "actor identification · role · external system · goal · granularity · verb-noun naming")

add_solved_problem("S45 · Solved problem 1 · [EXAMPLE]","Use-case diagram for the Model College SIS",
    "Draw the use-case diagram. Actors: Student, Parent, Admission Clerk, Accountant, Exam Section, eSewa/Khalti. Goals: "
    "register students, view dues & results, pay fees online or at the counter, apply late fee when late, verify online "
    "payments, submit/approve exam forms (dues must be checked), generate invoices, publish results.",
    ["Draw the system boundary 'Model College SIS'; actors outside it (eSewa/Khalti as a «system» actor).",
     "Student and Parent share portal goals → general actor 'Portal User' with actor generalization.",
     "One oval per goal, verb + noun: Register Student, View Dues & Results, Pay Fee Online, Record Counter Payment, …",
     "Associations: Clerk–Register Student; Portal User–View Dues, Pay Fee Online; Student–Submit Exam Form; "
     "Accountant–Generate Fee Invoice, Record Counter Payment; Exam Section–Approve Exam Form, Publish Results; eSewa/Khalti–Verify Payment.",
     "Two ways to pay → general use case 'Pay Fee' with Pay Fee Online and Record Counter Payment as children.",
     "Always-steps → «include»: Pay Fee Online → Verify Payment; Submit/Approve Exam Form → Check Dues.",
     "Conditional step → «extend»: Apply Late Fee → Pay Fee Online [paid after due date]."],
    "The diagram (next slide) has 6 actors, 12 use cases, 3 «include», 1 «extend», 1 use-case generalization and 1 actor "
    "generalization. Check: every use case has an actor or is included/extended; arrows point the right way.",
    "~6 min.")
add_image_slide("S45 · Solved problem 1 · the diagram","Model College SIS — use-case diagram",
    "s45_usecase_sis.png",
    "Include = always (base → part); extend = sometimes (extension → base); triangles = generalization.")

add_solved_problem("S45 · Solved problem 2 · [EXAMPLE]","Use-case description — 'Pay Fee Online'",
    "Write a full use-case description for Pay Fee Online in the Model College SIS (primary actor Student; eSewa/Khalti "
    "as supporting actors). Include stakeholders, trigger, preconditions, normal flow, alternate/exceptional flows and "
    "postconditions. Rule: late fee NPR 50/day after due date, max NPR 1,000; receipts show BS dates.",
    ["Overview: name, ID, importance, primary actor, stakeholders & what each wants (next slide's table).",
     "Trigger: student clicks 'Pay now' on an unpaid invoice (external). Preconditions: logged in; invoice unpaid.",
     "Normal flow: list each user action and system response as numbered steps, ending with the receipt.",
     "Alternate flows: 3a paid after due date → «extend» Apply Late Fee; 2a Khalti chosen instead of eSewa.",
     "Exceptional flows: 5a gateway reports FAILED; 5b no callback in 15 min → status 'pending', accountant alerted.",
     "Postconditions: Payment saved; invoice balance updated (0 if full); BS-dated receipt & SMS sent."],
    "See the two description slides that follow. The normal flow's steps 4–6 become the «include» Verify Payment with "
    "Gateway; 3a is the «extend» Apply Late Fee — so the description and the diagram agree.",
    "~6 min.")
add_table_slide("S45 · Solved problem 2 · overview","Pay Fee Online — overview, trigger, conditions",
    ["Field","Entry"],
    [["Use case · ID · importance","Pay Fee Online · UC-07 · High"],
     ["Primary actor / supporting","Student (or Parent) / eSewa or Khalti (external system)"],
     ["Stakeholders & interests","Student: quick, safe payment + receipt · Accountant: ledger matches gateway · College: no fee leakage"],
     ["Brief description","A student pays an outstanding fee invoice online and receives a BS-dated receipt"],
     ["Trigger · type","Student clicks 'Pay now' on an unpaid invoice · external"],
     ["Preconditions","Student is logged in; at least one invoice has balance > 0"],
     ["Postconditions","Payment recorded; invoice balance reduced (0 if full); receipt + SMS sent"],
     ["Relationships","«include» Verify Payment with Gateway · «extend» Apply Late Fee · child of Pay Fee"]],
    widths=[2.3,5.6])
add_table_slide("S45 · Solved problem 2 · flows","Pay Fee Online — normal, alternate and exceptional flows",
    ["Step","Actor action / system response"],
    [["1","Student opens 'My Dues'; system lists unpaid invoices with amounts and due dates"],
     ["2","Student selects invoice INV-5521 and chooses eSewa (2a: chooses Khalti → same steps with Khalti)"],
     ["3","System calculates amount due (3a: after due date → «extend» Apply Late Fee, NPR 50/day, max 1,000)"],
     ["4","System redirects to eSewa with amount and invoice no."],
     ["5","Student confirms on eSewa with ID + MPIN; eSewa returns a reference id"],
     ["6","System verifies the reference with eSewa («include» Verify Payment with Gateway)"],
     ["7","System records Payment, updates invoice balance, shows BS-dated receipt, sends SMS"],
     ["5a","Exception: eSewa reports FAILED → show error, invoice unchanged, student may retry"],
     ["5b","Exception: no callback within 15 min → mark 'pending', alert accountant to reconcile"]],
    widths=[0.8,7.1])

add_activity("S45 — 'Write one use case'  ·  ~5 min",
    ["In pairs write a SHORT description for 'Submit Exam Form': primary actor, trigger, 2 preconditions,",
     "a 5-step normal flow, one alternate flow, one exceptional flow, postcondition.",
     "Mark where Check Dues is «include»d.",
     "Swap with another pair and check: is every step a user action or a system response?"],
    "Trigger: student clicks 'Fill exam form'. Pre: logged in; exam-form window open. Flow: open form → tick subjects → "
    "submit → system checks dues («include» Check Dues) → form queued for exam section. Alt: back-paper subjects added. "
    "Exception: dues > 0 → form held, student told to pay. Post: form status Submitted.",
    "ACTIVITY [~5 min].")
add_quiz("S45 — Quick Check  ·  ~5 min",
    [("Q1.  'Apply Late Fee' runs only if payment is after the due date. Its relationship to Pay Fee Online is:","q"),
     ("a) «include»   b) ✅ «extend»   c) generalization   d) association","a"),
     ("Q2.  The «extend» arrow points:","q"),
     ("a) from base to extension   b) ✅ from extension to base   c) both ways   d) to the actor","a"),
     ("Q3.  eSewa in the SIS use-case diagram is:","q"),
     ("a) a use case   b) ✅ an actor (external system)   c) the system boundary   d) a class","a"),
     ("     Why: it is outside the SIS and exchanges data with it.","o"),
     ("Q4.  Which section says what must be true BEFORE the use case starts?","q"),
     ("a) trigger   b) ✅ preconditions   c) postconditions   d) normal flow","a"),
     ("Discussion: is 'Log In' a use case on its own? When would you model it with «include»?","o")],
    "QUIZ [~5 min].")
add_summary("S45 · Summary  ·  [~2 min]",
    ["Use case = one actor goal; its description holds trigger, pre/postconditions, normal + alternate/exceptional flows.",
     "Diagram: actors outside, ovals inside a boundary; «include» always (base → part), «extend» sometimes (ext → base).",
     "Actors are roles or external systems; use cases are verb + noun, one complete goal."],
    "Every SRS that Nepali software houses sign with clients — banks, colleges, government — has a use-case section. It "
    "is the contract of WHAT the system will do.",
    "S46 — structural models: CRC cards, class diagrams and object diagrams for the SIS.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S46
add_divider("Session 46 · Lecture hour 6 (of 8)","Structural Models — CRC Cards, Class Diagrams & Object Diagrams",
    "The SIS must remember thousands of students, courses, invoices and payments — and how they are linked. Can one "
    "student have two guardians? Does a payment survive if its invoice is deleted? The structural model answers these "
    "questions before any table is created.",
    "OPENING HOOK [~5 min]. Agenda: CRC cards & textual analysis → class notation → relationships & multiplicity → object diagrams → solved problems.")

concept_understand("S46 · Concept 1 · [THEORY]","Finding Classes: Textual Analysis and CRC Cards",
    "Candidate classes are found by TEXTUAL ANALYSIS of use cases: nouns suggest classes or attributes, verbs suggest "
    "operations. A CRC card (Class–Responsibilities–Collaborators) then records, for each class, what it KNOWS and DOES "
    "and which other classes it needs.",
    ["Common noun ('invoice') → class; noun describing another noun ('due date') → attribute.",
     "Doing verb ('pays', 'submits') → operation; 'has / consists of' → relationship.",
     "Knowing responsibilities → attributes; doing responsibilities → operations.",
     "Collaborators → associations on the class diagram; role-play cards against use cases."],
    "s46_crc.png","Nouns → classes, verbs → operations; CRC = knows / does / needs.",
    "~8 min. Run the textual-analysis table on the SIS narrative.")
add_table_slide("S46 · Concept 1 · textual analysis","Textual analysis guidelines — applied to the SIS narrative",
    ["Word in the text","Usually becomes","SIS example"],
    [["Common noun","Class","student, course, invoice, payment, exam form"],
     ["Proper noun / specific thing","Object (instance)","Ram Gurung, IT242, INV-5521"],
     ["Noun describing another noun","Attribute","due date, phone, credit, semester"],
     ["Doing verb","Operation","pays, submits, enrols, publishes"],
     ["'has', 'consists of', 'belongs to'","Association / aggregation / composition","programme has courses; invoice has payments"],
     ["'is a kind of'","Generalization","a student is a person"],
     ["Adjective / rule","Constraint or state","'overdue' invoice, 'accepted' form"]],
    widths=[2.6,2.5,3.2])
add_table_slide("S46 · Concept 1 · CRC","Parts of a CRC card — with the Student card",
    ["Part","Meaning","Student card"],
    [["Class","Name of the class","Student"],
     ["Responsibilities — knowing","What the class must remember","studentId, name, dob, phone, programme"],
     ["Responsibilities — doing","What the class must do","enrol in courses, report dues, submit exam form"],
     ["Collaborators","Other classes it works with","Programme, Enrolment/Course, FeeInvoice, ExamForm"],
     ["Back of card (DWT)","Attributes & relationships detail","Associations, aggregation, generalization"]],
    widths=[2.3,2.6,3.6])
concept_apply("S46 · Concept 1 · [THEORY]","Textual Analysis and CRC Cards",
    "From 'A student pays an invoice; the system records the payment and updates the balance', the analyst underlines "
    "student, invoice, payment, balance (nouns) and pays, records, updates (verbs). Balance describes invoice → attribute. "
    "The FeeInvoice CRC card gets 'know balance', 'mark itself paid' and collaborator Payment.",
    "\"Every noun becomes a class.\" Many nouns are attributes (due date), actors outside the system (accountant), or "
    "synonyms (fee, bill, invoice = one class). Textual analysis gives CANDIDATES that must be filtered.",
    "Textual analysis examines use-case descriptions: common nouns suggest classes, descriptive nouns suggest attributes, "
    "and verbs suggest operations. A CRC card records a class's responsibilities — knowing (→ attributes) and doing "
    "(→ operations) — and its collaborators (→ associations). Cards are role-played against use cases to check that each "
    "scenario can be carried out.",
    "textual analysis · candidate class · CRC card · responsibility · collaborator · role-play")

concept_understand("S46 · Concept 2 · [THEORY]","Class Diagram Notation and Visibility",
    "A CLASS DIAGRAM shows the classes of the system, their attributes and operations, and the relationships between "
    "them. Each class is a box with three compartments: name, attributes, operations. A VISIBILITY sign before each "
    "member shows who may use it.",
    ["Attribute: visibility name : type, e.g. – dueDate : Date. Derived attribute starts with '/'.",
     "Operation: visibility name(parameters) : returnType, e.g. + getAmountDue() : Money.",
     "Visibility: + public · – private · # protected (subclasses) · ~ package.",
     "Usual rule: attributes private (–), operations public (+) — encapsulation from S41."],
    "s46_class_notation.png","Three boxes: who · what it knows · what it does.",
    "~6 min. The right side of the image previews the relationships (Concept 3).")
add_table_slide("S46 · Concept 2 · visibility","Visibility markers — who can see the member",
    ["Marker","Name","Accessible from","SIS example"],
    [["+","Public","Any class","+ getAmountDue() : Money"],
     ["–","Private","Only the class itself","– amount : Money"],
     ["#","Protected","The class and its subclasses","# name : String (in Person)"],
     ["~","Package","Classes in the same package","~ recalcLedger()"],
     ["/","Derived (not visibility)","Value computed from others","/ balance = amount – paid"]],
    widths=[1.0,1.8,2.8,3.0])
concept_apply("S46 · Concept 2 · [THEORY]","Class Notation and Visibility",
    "The FeeInvoice box lists – invoiceNo, – amount, – dueDate (private), # balance (protected, so a future "
    "InstalmentInvoice subclass can use it), and + getAmountDue(), + applyLateFee(), + markPaid(amt) (public). "
    "– recalcBalance() is private: only the invoice itself calls it.",
    "\"Visibility is about which users can see the data on screen.\" It is about which CLASSES can access a member in "
    "the design/code. A private attribute can still be shown on a screen — through a public method.",
    "A class diagram is a structural model showing classes, their attributes and operations, and the relationships among "
    "them. Each class is drawn as a rectangle with name, attribute and operation compartments. Attributes are written "
    "'visibility name : type' and operations 'visibility name(parameters) : return type', where visibility is + public, "
    "– private, # protected or ~ package.",
    "class diagram · compartment · attribute · operation · visibility · derived attribute")

concept_understand("S46 · Concept 3 · [THEORY]","Relationships and Multiplicity",
    "Classes are linked by ASSOCIATIONS (structural links), two special 'whole–part' associations — AGGREGATION and "
    "COMPOSITION — and GENERALIZATION (is-a). MULTIPLICITY at each end says how many objects may be linked.",
    ["Association: plain line, often named ('belongs to ▸'); association class holds data about the link itself.",
     "Aggregation (hollow ◇ at whole): part may exist alone — Programme ◇— Course (offers).",
     "Composition (filled ◆ at whole): part dies with the whole — FeeInvoice ◆— Payment.",
     "Multiplicity: 1 · 0..1 · 0..* · 1..* — read from the far end ('a student has 1..* guardians')."],
    None,"Hollow diamond = can leave. Filled diamond = dies together. Triangle = is-a.",
    "~8 min. Callback: multiplicity = E-R cardinality from Unit 5.")
add_comparison_table("S46 · Concept 3 · comparison","Association vs aggregation vs composition vs generalization",
    ["Dimension","Association","Aggregation","Composition","Generalization"],
    [["Meaning","Objects are linked","Whole–part (shared)","Whole–part (owned)","Is-a kind of"],
     ["Symbol","Plain line","Hollow ◇ at whole","Filled ◆ at whole","Hollow △ at parent"],
     ["Part lives alone?","—","Yes","No — deleted with whole","—"],
     ["Multiplicity?","Yes","Yes","Whole end is 1","No"],
     ["SIS example","Student — Programme","Programme ◇— Course","FeeInvoice ◆— Payment","Student —▷ Person"],
     ["Test sentence","'is linked to'","'has, can share'","'is made of, owns'","'is a'"]],
    widths=[1.5,1.6,1.7,1.8,1.8])
add_examples_table("S46 · Concept 3 · examples","Reading multiplicities in the SIS (match the Unit 5 E-R)",
    ["Association","Multiplicity","Read as","Consequence in the system"],
    [["Student — Programme","0..* — 1","Each student in exactly 1 programme; a programme has 0..* students","programme_code is mandatory"],
     ["Student — Guardian","1 — 1..*","A student has ≥1 guardian; each guardian record belongs to 1 student","Admission can't finish without a guardian"],
     ["Student — Course (Enrolment)","0..* — 1..*","A student enrols in ≥1 course; a course has 0..* students","Enrolment holds semester & year"],
     ["Student — FeeInvoice","1 — 0..*","An invoice belongs to 1 student; a student has 0..* invoices","No invoice without a student"],
     ["FeeInvoice ◆— Payment","1 — 0..*","An invoice has 0..* payments (instalments)","Payments deleted with the invoice"],
     ["Student — ExamForm","1 — 0..*","One form per student per semester (many over time)","Form needs a student"],
     ["Teacher — Course","1 — 1..*","Each course has exactly 1 teacher; a teacher teaches ≥1 course","No course without a teacher"],
     ["Teacher — Programme","1 — 0..1","A programme has 1 coordinator; a teacher coordinates ≤1","Clear owner for each programme"],
     ["Course — Course (prerequisite)","0..* — 0..*","A course may need several; may be needed by several","Enrol only after passing (minGrade)"],
     ["Marks — Student / Course / ExamType","0..* — 1 each","One mark = 1 student × 1 course × 1 exam type","Internal & final marks kept apart"]],
    widths=[2.0,1.4,3.2,2.3])
concept_apply("S46 · Concept 3 · [THEORY]","Relationships and Multiplicity",
    "Model College's rule 'a student may have more than one guardian' becomes 1..* at the Guardian end. ENROLMENT has its "
    "own data (semester, year), so it is an ASSOCIATION CLASS on the Student–Course many-to-many link — exactly the "
    "ENROLMENT relation of Unit 6. Payment is composed into FeeInvoice: no orphan payments.",
    "\"Aggregation and composition are the same — both are diamonds.\" Composition (filled) means the part cannot exist "
    "without the whole and is deleted with it. Aggregation (hollow) means the part can exist alone — a course record "
    "survives if a programme closes.",
    "Associations are structural links between classes, labelled with multiplicities (1, 0..1, 0..*, 1..*) at each end. "
    "Aggregation (hollow diamond) is a whole–part relationship where parts can exist independently; composition (filled "
    "diamond) is a stronger whole–part where parts are owned and destroyed with the whole. Generalization (hollow "
    "triangle) shows inheritance. An association class stores attributes of a link; a reflexive association links a "
    "class to itself (Course prerequisite).",
    "association · multiplicity · aggregation · composition · generalization · association class")

concept_understand("S46 · Concept 4 · [THEORY]","Object Diagrams",
    "An OBJECT DIAGRAM shows actual objects and the links between them at one moment — a snapshot of the class diagram "
    "with real values. Analysts use it to test a class diagram against concrete examples.",
    ["Objects drawn as 'name : Class', underlined, with attribute VALUES (amount = 45000).",
     "Links are plain lines between objects; no multiplicities (each link joins exactly two objects).",
     "If a real example can't be drawn, the class diagram is wrong — e.g. a missing link.",
     "Useful for explaining a complex class diagram to users."],
    "s46_object_diagram.png","Class diagram = all possible worlds. Object diagram = one real moment.",
    "~5 min. Have students check the snapshot against the multiplicities.")
add_comparison_table("S46 · Concept 4 · comparison","Class diagram vs object diagram",
    ["Dimension","Class diagram","Object diagram"],
    [["Shows","Classes & relationships (types)","Objects & links (instances)"],
     ["Values","Attribute names and types","Actual attribute values"],
     ["Names","Student (bold)","ram : Student (underlined)"],
     ["Lines","Associations with multiplicities","Links, no multiplicities"],
     ["Time","Always true","True at one moment (Shrawan 2083)"],
     ["Purpose","Design the structure","Test / explain it with real data"]],
    widths=[1.7,2.9,2.9])
concept_apply("S46 · Concept 4 · [THEORY]","Object Diagrams",
    "The analyst draws ram : Student linked to bim : Programme, e1 : Enrolment (semester 5, year 2083) → it242 : Course, "
    "and inv5521 : FeeInvoice (NPR 45,000) → p901 : Payment (eSewa). The accountant asks 'where does Ram's second, "
    "partial payment go?' — a second Payment object on the same invoice: the 0..* holds.",
    "\"An object diagram is a class diagram drawn more neatly.\" It contains no classes at all — only specific objects "
    "with values. It is a test case for the class diagram, not a replacement for it.",
    "An object diagram is a structural UML diagram showing a set of objects (instances, written 'name : Class' and "
    "underlined, with attribute values) and the links between them at a particular moment. It is a snapshot of the class "
    "diagram used to validate it with real examples and to explain it to users.",
    "object diagram · instance · link · snapshot · attribute value")

add_solved_problem("S46 · Solved problem 1 · [EXAMPLE]","Identify classes, attributes and operations from the SIS narrative",
    "Narrative: 'Each student, identified by student ID, belongs to one programme and enrols in courses each semester. A "
    "student may have several guardians. The accountant issues a fee invoice per semester with an amount and due date; "
    "the student pays it in one or more payments by cash, eSewa, Khalti or bank. Students submit an exam form each "
    "semester, accepted only if dues are zero. A teacher teaches each course and enters marks per exam type (internal, final).'",
    ["Underline common nouns: student, programme, course, semester, guardian, accountant, invoice, payment, exam form, teacher, marks.",
     "Remove actors outside the system (accountant) and attribute-nouns (semester, amount, due date, ID) → candidate classes.",
     "Classes: Student, Programme, Course, Guardian, FeeInvoice, Payment, ExamForm, Teacher, Marks, ExamType, + Enrolment (data about enrol).",
     "Attributes from describing nouns: Student(studentId, name, dob, phone); FeeInvoice(invoiceNo, semester, amount, dueDate); "
     "Payment(paymentId, amount, method, paidOn); ExamForm(formId, semester, status).",
     "Operations from verbs: enrol(), getDues(), submitExamForm(); applyLateFee(), markPaid(); process(); accept(), reject(); enterMarks().",
     "Relationships from phrases: 'belongs to one' → 0..*—1; 'several guardians' → 1..*; 'one or more payments' → composition 1—0..*."],
    "11 classes — Student, Programme, Course, Enrolment, Guardian, Teacher, FeeInvoice, Payment, ExamForm, Marks, ExamType — "
    "the same entities as the Unit 5 E-R model, now with operations. Person is added as an abstract superclass of Student and "
    "Teacher (shared name, phone, address, login).",
    "~6 min.")
add_solved_problem("S46 · Solved problem 2 · [EXAMPLE]","Class diagram for the Model College SIS",
    "Draw the class diagram for the classes found in Solved problem 1, with visibility, multiplicities matching the "
    "CASE_BIBLE rules, generalization, aggregation/composition and an association class.",
    ["Generalization: abstract Person (italic) ← Student, Teacher (hollow triangles).",
     "Programme 1 — 0..* Student ('enrols'); Programme 1 ◇— 1..* Course ('offers', aggregation); Teacher 1 — 0..1 Programme ('coordinates').",
     "Teacher 1 — 1..* Course ('teaches'); Course 0..* — 0..* Course reflexive 'is prerequisite for' {minGrade}; Student 1 — 1..* Guardian.",
     "Student 0..* — 1..* Course is many-to-many WITH data (semester, year) → association class Enrolment (dashed line).",
     "Marks links Student, Course and ExamType (1 each, 0..* marks) — the ternary MARKS entity; Student 1 — 0..* FeeInvoice, 0..* ExamForm.",
     "FeeInvoice 1 ◆— 0..* Payment (composition); add constraint note {accept() only if getDues() = 0}.",
     "Check against an object diagram (Ram, INV-5521, p901) — every link fits a multiplicity."],
    "The diagram is split over the next three slides for legibility: (1) people, programmes, courses; (2) enrolment and "
    "marks; (3) fees, payments, exam forms. Together they match the Unit 5 E-R model and the Unit 6 relations one-to-one.",
    "~6 min.")
add_image_slide("S46 · Solved problem 2 · diagram 1 of 3","SIS class diagram — people, programmes, courses",
    "s46_sis_class_people.png",
    "Person generalizes Student & Teacher; Programme ◇ Course aggregation; reflexive prerequisite on Course.")
add_image_slide("S46 · Solved problem 2 · diagram 2 of 3","SIS class diagram — enrolment and marks",
    "s46_sis_class_enrolment.png",
    "Enrolment = association class; Marks links Student, Course and ExamType (the ternary MARKS entity).")
add_image_slide("S46 · Solved problem 2 · diagram 3 of 3","SIS class diagram — fees, payments, exam forms",
    "s46_sis_class_fees.png",
    "Payment is composed into FeeInvoice; the business rule is shown as a UML constraint note.")

add_activity("S46 — 'Check the multiplicity'  ·  ~5 min",
    ["For each rule, write the multiplicity at BOTH ends:",
     "(a) each course is taught by exactly one teacher; a teacher teaches one or more courses",
     "(b) each exam form belongs to exactly one student  (c) a scholarship may apply to an invoice or not",
     "(d) diamond or no diamond? Programme–Course; FeeInvoice–Payment; Student–Guardian"],
    "(a) Teacher 1 — 1..* Course; (b) Student 1 — 0..* ExamForm; (c) Scholarship 0..1 at the invoice's end; "
    "(d) Programme ◇ Course (aggregation, course record can outlive a programme), FeeInvoice ◆ Payment (composition), Student — Guardian "
    "plain association (a guardian is not part of a student).",
    "ACTIVITY [~5 min].")
add_quiz("S46 — Quick Check  ·  ~5 min",
    [("Q1.  A filled diamond at FeeInvoice on the FeeInvoice–Payment line means:","q"),
     ("a) aggregation   b) ✅ composition — payments are deleted with the invoice   c) inheritance   d) dependency","a"),
     ("Q2.  '– amount : Money' means amount is:","q"),
     ("a) public   b) ✅ private   c) protected   d) derived","a"),
     ("Q3.  Data about the Student–Course link (semester, year) belongs in:","q"),
     ("a) Student   b) Course   c) ✅ an association class (Enrolment)   d) an object diagram","a"),
     ("     Why: the values describe the link, not either class alone — like the Unit 6 ENROLMENT relation.","o"),
     ("Q4.  In textual analysis, a doing verb usually becomes:","q"),
     ("a) a class   b) an attribute   c) ✅ an operation   d) an actor","a"),
     ("Discussion: should Guardian inherit from Person? What would change in the diagram?","o")],
    "QUIZ [~5 min].")
add_summary("S46 · Summary  ·  [~2 min]",
    ["Find classes by textual analysis (nouns → classes/attributes, verbs → operations) and record them on CRC cards.",
     "Class box = name · attributes · operations with visibility (+ – # ~); multiplicities 1, 0..1, 0..*, 1..*.",
     "Association, aggregation (◇), composition (◆), generalization (△), association class; object diagram = snapshot."],
    "The SIS class diagram is what Fewa Tech's Laravel developers turn into Eloquent models — and what the Unit 6 "
    "relations already store. Get the multiplicities wrong and the database is wrong.",
    "S47 — behavioral models: sequence and communication diagrams for 'Pay Fee via eSewa', and CRUDE analysis.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S47
add_divider("Session 47 · Lecture hour 7 (of 8)","Behavioral Models I — Sequence & Communication Diagrams, CRUDE Analysis",
    "Ram clicks 'Pay with eSewa'. In two seconds the fee page, a controller, his invoice, eSewa's servers and a new "
    "payment object exchange about a dozen messages — and if eSewa says FAILED, a different set. Which objects talk, in "
    "what order, and what happens on failure?",
    "OPENING HOOK [~5 min]. Agenda: sequence diagrams & fragments → solved problem → communication diagrams → CRUDE matrix.")

concept_understand("S47 · Concept 1 · [THEORY]","Sequence Diagrams",
    "A SEQUENCE DIAGRAM shows the objects taking part in ONE scenario of a use case and the messages they exchange, in "
    "time order from top to bottom. It turns a use-case description's steps into concrete messages — and each message "
    "must be an operation of the receiving class.",
    ["Lifeline = object box (or actor) with a dashed line down; time runs down the page.",
     "Activation bar = thin rectangle while the object is busy executing.",
     "Synchronous message = solid line, filled arrowhead; return = dashed line, open arrowhead.",
     "«create» message makes a new object; combined fragments (alt, opt, loop) show branches and repeats."],
    None,"Across = who. Down = when. Arrows = messages (each one is an operation).",
    "~8 min. Notation table, then the worked eSewa diagram.")
add_table_slide("S47 · Concept 1 · notation","Sequence diagram notation",
    ["Element","Drawn as","Meaning","SIS example"],
    [["Actor","Stick figure + lifeline","Human or system starting the scenario",":Student"],
     ["Object lifeline","Box 'name : Class' + dashed line","An object taking part",":FeeController"],
     ["Activation bar","Thin rectangle on lifeline","Object is executing","FeeInvoice during getAmountDue()"],
     ["Synchronous message","Solid line, filled arrow","Call; sender waits","3: getAmountDue()"],
     ["Return message","Dashed line, open arrow","Reply / result","NPR 45,450"],
     ["Create message","Dashed «create» arrow to a new box","New object made","9: «create» Payment"],
     ["Combined fragment","Frame with operator (alt, opt, loop)","Branch / option / repeat","alt [VERIFIED] / [FAILED]"]],
    widths=[1.8,2.4,2.2,2.2])
add_table_slide("S47 · Concept 1 · fragments","Combined fragments — operators you need",
    ["Operator","Meaning","SIS example","Use-case link"],
    [["alt","Alternatives: exactly one guarded region runs","[VERIFIED] record payment / [FAILED] show error","Normal vs exceptional flow"],
     ["opt","Optional: region runs only if guard true","[after due date] applyLateFee()","«extend» Apply Late Fee"],
     ["loop","Repeat while guard true","loop [for each unpaid invoice] getAmountDue()","'For each…' step"],
     ["par","Regions run in parallel","Send SMS ∥ update ledger","Fork/join in activity"],
     ["ref","Refers to another sequence diagram","ref: Verify Payment with Gateway","«include»"]],
    widths=[1.0,2.7,3.0,1.9])
concept_apply("S47 · Concept 1 · [THEORY]","Sequence Diagrams",
    "While drawing 'Pay Fee via eSewa', the analyst writes message 10: markPaid(amt) from FeeController to FeeInvoice. She "
    "checks the class diagram: FeeInvoice already has + markPaid(amt). Message 8: verify(refId, amt) needs an eSewa "
    "gateway class — missing, so an ESewaGateway class is added. The sequence diagram corrected the class diagram.",
    "\"A sequence diagram shows the whole system's behaviour.\" One sequence diagram shows ONE scenario of ONE use case. "
    "Pay Fee Online needs a diagram for the normal flow and fragments (or extra diagrams) for its exceptions.",
    "A sequence diagram is a behavioral (interaction) diagram that shows the objects participating in a scenario and the "
    "messages exchanged between them in time order. It uses actors and object lifelines, activation bars, synchronous, "
    "return and create messages, and combined fragments such as alt, opt and loop. Every message must correspond to an "
    "operation of the receiving class.",
    "sequence diagram · lifeline · activation · synchronous message · return · «create» · combined fragment · alt / opt / loop")

add_solved_problem("S47 · Solved problem · [EXAMPLE]","Sequence diagram — 'Pay Fee via eSewa'",
    "Draw the sequence diagram for the normal flow of Pay Fee Online when the student pays invoice INV-5521 by eSewa, "
    "including what happens if eSewa verification fails. Use the classes from S46.",
    ["Pick participants from the use case + classes: :Student (actor), :FeePage, :FeeController, inv5521 : FeeInvoice, eSewa «system».",
     "Order from the description: 1 selectInvoice → 2 startPayment → 3 getAmountDue (return NPR 45,450 incl. late fee).",
     "4 redirect(amt, pid) to eSewa → 5 eSewa shows its login page → 6 student confirms with ID + MPIN.",
     "7 eSewa callback(refId, status) → 8 controller verify(refId, amt) → return VERIFIED / FAILED.",
     "alt [VERIFIED]: 9 «create» p901 : Payment → 10 markPaid(amt) → 11 showReceipt(BS date) → receipt to student.",
     "alt [FAILED]: 12 showError('not verified'); invoice untouched.",
     "Check: every message is an operation on the receiver's class (add missing ones); activation bars where busy."],
    "The diagram (next slide) has 6 lifelines, 12 numbered messages, 3 returns, one «create» and one alt fragment. "
    "Messages 3 and 10 confirm FeeInvoice's getAmountDue() and markPaid(); message 9 confirms the FeeInvoice ◆ Payment composition.",
    "~6 min.")
add_image_slide("S47 · Solved problem · the diagram","Pay Fee via eSewa — sequence diagram",
    "s47_sequence_esewa.png",
    "Solid filled arrows = calls; dashed open arrows = returns / «create»; the alt frame = normal vs exceptional flow.")

concept_understand("S47 · Concept 2 · [THEORY]","Communication Diagrams",
    "A COMMUNICATION DIAGRAM shows the same messages as a sequence diagram, but laid out as a network: objects connected "
    "by LINKS, with numbered messages written along the links. It emphasises WHO collaborates with whom; sequence "
    "diagrams emphasise WHEN.",
    ["Objects placed freely; a link = the two objects can send messages (an association instance).",
     "Messages numbered (1, 2, 3 … or 1.1, 1.2 for nesting) with a small arrow showing direction.",
     "Time order is only in the numbers — harder to read for long scenarios.",
     "Good for spotting objects with too many links (a 'god class')."],
    None,"Sequence = timeline. Communication = network map of the same calls.",
    "~6 min. Compare the two pictures side by side.")
add_image_slide("S47 · Concept 2 · the diagram","Pay Fee via eSewa — communication diagram",
    "s47_communication.png",
    "Same 12 messages, same numbers — arranged by links between objects instead of by time.")
add_comparison_table("S47 · Concept 2 · comparison","Sequence vs communication diagram",
    ["Dimension","Sequence diagram","Communication diagram"],
    [["Emphasis","Time order of messages","Links between objects"],
     ["Layout","Lifelines across the top, time downward","Objects anywhere, joined by links"],
     ["Message order shown by","Vertical position (+ numbers)","Numbers only"],
     ["Fragments (alt, loop)","Yes, as frames","Not drawn — use guards on messages"],
     ["Best for","Long or branching scenarios","Seeing collaboration structure"],
     ["Same information?","Yes — UML tools convert one to the other","Yes"]],
    widths=[1.9,2.8,2.8])
concept_apply("S47 · Concept 2 · [THEORY]","Communication Diagrams",
    "Drawn as a communication diagram, Pay Fee via eSewa shows :FeeController linked to five objects — the FeePage, the "
    "invoice, eSewa, the new Payment and (indirectly) the student. The analyst sees the controller is the hub; that is "
    "fine for a controller, but if FeeInvoice had five links it would signal a badly split class.",
    "\"A communication diagram shows data flow like a DFD.\" It shows MESSAGES (operation calls) between OBJECTS over "
    "links, with an order. A DFD shows data moving between processes and stores with no order and no objects.",
    "A communication diagram is a UML interaction diagram showing the objects that participate in a scenario, the links "
    "between them, and the numbered messages sent along those links. It carries the same information as a sequence "
    "diagram but emphasises the structural organisation of collaborating objects rather than time ordering.",
    "communication diagram · link · message numbering · collaboration · interaction diagram")

concept_understand("S47 · Concept 3 · [THEORY]","CRUDE Analysis",
    "CRUDE analysis builds a matrix of USE CASES against CLASSES and marks how each use case uses each class: C = Create, "
    "R = Read, U = Update, D = Delete, E = Execute (runs an operation). It checks that the behavioral and structural "
    "models agree.",
    ["A class nobody Creates is suspicious — where do its objects come from?",
     "A use case that touches no class probably has missing steps or messages.",
     "Many C/U/D letters in one cell → candidate for a state machine (S48).",
     "Also reveals which classes collaborate — useful for sequence diagrams."],
    None,"CRUDE = who Creates, Reads, Updates, Deletes, Executes what.",
    "~6 min. Walk the matrix row by row.")
add_table_slide("S47 · Concept 3 · CRUDE matrix","CRUDE matrix — SIS use cases × classes",
    ["Use case","Student","FeeInvoice","Payment","ExamForm"],
    [["Register Student","C","—","—","—"],
     ["Generate Fee Invoice","R","C","—","—"],
     ["Pay Fee Online","R","R U E","C","—"],
     ["Record Counter Payment","R","R U E","C","—"],
     ["Apply Late Fee","—","U E","—","—"],
     ["Submit Exam Form","R E","R","—","C"],
     ["Approve Exam Form","R","R","—","R U E"],
     ["View Dues & Results","R","R","R","R"]],
    widths=[2.6,1.4,1.5,1.4,1.5],
    note="FeeInvoice and ExamForm are Updated by several use cases → each gets a state machine in S48.")
concept_apply("S47 · Concept 3 · [THEORY]","CRUDE Analysis",
    "Filling the SIS matrix, the analyst finds that no use case ever Deletes a Payment and no use case Creates a Guardian. "
    "The second is a gap: Register Student must also create Guardian objects. The FeeInvoice row has U in three use "
    "cases — a clear hint that the invoice has a life cycle worth a state machine.",
    "\"CRUDE is a database checklist only.\" It cross-checks the WHOLE OO model: use cases (functional), classes "
    "(structural) and messages (behavioral). The E for Execute has no database meaning at all.",
    "CRUDE analysis is a behavioral-modelling technique that builds a matrix of use cases (or classes) against classes, "
    "marking whether each use case Creates, Reads, Updates, Deletes or Executes operations of each class. It identifies "
    "collaborations, finds missing or unused classes and operations, and highlights classes with complex life cycles "
    "that need state machines.",
    "CRUDE matrix · create · read · update · delete · execute · model cross-check")

add_activity("S47 — 'Sequence a use case'  ·  ~5 min",
    ["In pairs, draw a sequence diagram for 'Submit Exam Form' (normal flow).",
     "Participants: :Student, :ExamFormPage, :ExamController, ram : Student, f77 : ExamForm.",
     "Include: «create» ExamForm, a call to getDues(), and alt [dues = 0] / [dues > 0].",
     "Check every message against the class diagram's operations."],
    "1 open() → 2 submit(subjects) → 3 ram.getDues() → return amount → 4 «create» f77 : ExamForm → alt [dues = 0]: "
    "5 f77.submit() → status Submitted, confirmation shown; [dues > 0]: 6 showMessage('clear NPR … first'). Ops needed: "
    "Student.getDues(), ExamForm.submit() — both exist.",
    "ACTIVITY [~5 min].")
add_quiz("S47 — Quick Check  ·  ~5 min",
    [("Q1.  In a sequence diagram, time runs:","q"),
     ("a) left to right   b) ✅ top to bottom   c) along links   d) not shown","a"),
     ("Q2.  The frame showing [VERIFIED] vs [FAILED] is the operator:","q"),
     ("a) loop   b) opt   c) ✅ alt   d) par","a"),
     ("Q3.  A diagram showing objects joined by links with numbered messages is a:","q"),
     ("a) sequence diagram   b) ✅ communication diagram   c) object diagram   d) activity diagram","a"),
     ("Q4.  In CRUDE, the letter E stands for:","q"),
     ("a) Edit   b) Enter   c) ✅ Execute (runs an operation)   d) Exception","a"),
     ("Discussion: a message in your sequence diagram has no matching operation in the class diagram. Which model is wrong?","o")],
    "QUIZ [~5 min].")
add_summary("S47 · Summary  ·  [~2 min]",
    ["Sequence diagram: lifelines, activation bars, call/return/create messages, alt/opt/loop — one scenario, time downward.",
     "Communication diagram: same messages, numbered on links between objects — collaboration, not time.",
     "CRUDE matrix: use cases × classes (C R U D E) — cross-checks functional, structural and behavioral models."],
    "Payment-gateway integration (eSewa, Khalti, Fonepay, ConnectIPS) is documented by the gateways themselves as sequence "
    "diagrams — reading and drawing them is a real job skill in Nepal's fintech boom.",
    "S48 — behavioral state machines for EXAM_FORM and FEE_INVOICE, and the course finale: how every model connects.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============================================================ S48
add_divider("Session 48 · Lecture hour 8 (of 8) · course finale","Behavioral State Machines + How All the Models Connect",
    "Ram's exam form is not just 'saved'. It starts as a Draft, becomes Submitted, is checked for dues, and ends Accepted "
    "or Rejected — and a rejected form may go back to Draft before the deadline. His fee invoice is Issued, may become "
    "Overdue, PartiallyPaid, then Paid. Objects have lives. Today we draw them — and then join every model of the course.",
    "OPENING HOOK [~5 min]. Agenda: state machines → two solved problems → models connect (DFD/E-R vs UML) → course recap.")

concept_understand("S48 · Concept 1 · [THEORY]","Behavioral State Machines",
    "A BEHAVIORAL STATE MACHINE shows the different STATES one object passes through during its life, the EVENTS that "
    "cause TRANSITIONS between states, and the GUARDS and ACTIONS on those transitions. Draw one for each class whose "
    "objects follow rules that depend on their current status.",
    ["State = rounded rectangle (Draft, Submitted); may list entry / do / exit activities.",
     "Transition = arrow labelled  event [guard] / action, e.g. submit() [form complete].",
     "Initial pseudo-state ● and final state ◉; a self-transition stays in the same state.",
     "Good candidates: classes with a status attribute and many U's in the CRUDE matrix."],
    None,"State = where it is · event = what happens · guard = only if · action = what it does.",
    "~8 min. Notation table, then the two worked machines.")
add_table_slide("S48 · Concept 1 · notation","State machine notation — with EXAM_FORM examples",
    ["Element","Drawn as","Meaning","EXAM_FORM example"],
    [["State","Rounded rectangle","A condition the object is in","Submitted"],
     ["Initial / final","● / ◉","Start / end of the object's life","● → Draft;  Accepted → ◉"],
     ["Event","Name on the arrow","Something that happens","submit()"],
     ["Guard","[condition]","Transition fires only if true","[dues = 0]"],
     ["Action","/ action","Done during the transition","/ notify exam section"],
     ["Entry / do / exit","Inside the state box","Activity on entering / while in / leaving","entry / issue admit card"],
     ["Self-transition","Arrow back to the same state","Event handled without leaving","dayPassed / lateFee += 50"]],
    widths=[1.7,2.1,2.6,2.3])
add_comparison_table("S48 · Concept 1 · comparison","State machine vs activity diagram",
    ["Dimension","State machine","Activity diagram"],
    [["Focus","Life of ONE object","Flow of a whole process / use case"],
     ["Boxes are","States (conditions the object is in)","Actions (work being done)"],
     ["Arrows are","Transitions triggered by events","Control flow when an action ends"],
     ["Who is involved","One class's objects","Many actors (swimlanes)"],
     ["Model family","Behavioral","Functional"],
     ["SIS example","EXAM_FORM: Draft → … → Accepted","Exam-form week across 4 departments"]],
    widths=[1.7,2.9,2.9])
add_examples_table("S48 · Concept 1 · examples","Which objects deserve a state machine?",
    ["Object","States (example)","Needs one?","Why / consequence if missing"],
    [["ExamForm (SIS)","Draft, Submitted, FeeCheck, Accepted, Rejected","Yes","Edits after acceptance must be blocked"],
     ["FeeInvoice (SIS)","Issued, PartiallyPaid, Overdue, Paid","Yes","Late fee must stop at Paid"],
     ["Course (SIS)","(just exists)","No","No status rules — class diagram is enough"],
     ["eSewa transaction","Initiated, Pending, Completed, Failed, Refunded","Yes","Double-crediting if states unclear"],
     ["Daraz order","Placed, Packed, Shipped, Delivered, Returned","Yes","Return allowed only after delivery"],
     ["Programme (SIS)","(just exists)","No","Rarely changes; no lifecycle rules"],
     ["Citizenship application","Submitted, Verified, Approved, Issued","Yes","Each office acts only in its state"]],
    widths=[1.8,2.9,1.1,2.8])
concept_apply("S48 · Concept 1 · [THEORY]","Behavioral State Machines",
    "The exam section asks: 'Can a student edit a form after we accept it?' The ExamForm state machine answers: edit() "
    "is a valid event only in Draft (and from Rejected back to Draft before the deadline). In Accepted there is no edit "
    "transition — so the developers disable the Edit button for accepted forms.",
    "\"Every class needs a state machine.\" Only classes whose behaviour depends on their status. Course or Programme "
    "objects just exist; a state machine for them adds work and no information.",
    "A behavioral state machine models the dynamic behaviour of a single class's objects over their lifetime: the states "
    "an object can be in (rounded rectangles, with entry/do/exit activities), the events that trigger transitions between "
    "them, the guard conditions that must be true, and the actions performed, from an initial to a final state. It is "
    "drawn for classes with complex, status-dependent behaviour.",
    "state machine · state · event · transition · guard · action · entry/do/exit · initial / final state")

add_solved_problem("S48 · Solved problem 1 · [EXAMPLE]","State machine — EXAM_FORM",
    "Draw the state machine for an EXAM_FORM object in the Model College SIS: a student drafts the form and submits it; "
    "the SIS checks dues; with zero dues the form is accepted and an admit card issued; otherwise it is rejected with an "
    "SMS. A rejected form may be edited and resubmitted before the deadline; after the deadline it is closed.",
    ["List the statuses the form can have → states: Draft, Submitted, FeeCheck, Accepted, Rejected.",
     "Initial → Draft (do / edit subjects). Event submit() → Submitted (entry / timestamp).",
     "Submitted → FeeCheck automatically when [form complete] (do / compute dues).",
     "FeeCheck → Accepted on [dues = 0] / notify exam section; Accepted: entry / issue admit card.",
     "FeeCheck → Rejected on [dues > 0]; Rejected: entry / SMS reason.",
     "Rejected → Draft on edit() [before deadline]; Rejected → final on 'deadline passed'; Accepted → final.",
     "Check: guards on FeeCheck's two exits don't overlap; no edit transition out of Accepted."],
    "Five states, eight transitions, two guarded exits from FeeCheck. The guard [dues = 0] is exactly the CASE_BIBLE rule "
    "'dues must be zero before an exam form is accepted' — the same rule as the activity diagram's decision and the "
    "class diagram's constraint note.",
    "~5 min.")
add_image_slide("S48 · Solved problem 1 · the diagram","EXAM_FORM — behavioral state machine",
    "s48_state_examform.png",
    "Transitions read  event [guard] / action.  Accepted has no 'edit' exit — the rule the developers must enforce.")
add_solved_problem("S48 · Solved problem 2 · [EXAMPLE]","State machine — FEE_INVOICE",
    "Draw the state machine for a FEE_INVOICE: issued with a due date (SMS sent); scholarships can reduce it while "
    "issued; it may be paid in full, or in parts; after the due date it becomes overdue and gains NPR 50/day late fee up "
    "to NPR 1,000; once the balance is zero it is paid and a BS-dated receipt is issued.",
    ["States: Issued, PartiallyPaid, Overdue, Paid (+ initial and final).",
     "Issued: entry / SMS due date; self-transition applyScholarship(pct) / reduce amount.",
     "Issued → PartiallyPaid on pay(part); Issued → Paid on pay(full) [balance = 0].",
     "Issued → Overdue and PartiallyPaid → Overdue on 'dueDate passed'.",
     "Overdue self-transition: dayPassed [lateFee < 1,000] / lateFee += 50 — the guard enforces the cap.",
     "PartiallyPaid → Paid on pay(rest) [balance = 0]; Overdue → Paid on pay(all incl. late fee); Paid: entry / issue BS receipt → final."],
    "Four states, nine transitions including two self-transitions. The late-fee rule (NPR 50/day, max 1,000) lives in "
    "one guarded self-transition — the same rule encapsulated in FeeInvoice.applyLateFee() in S41.",
    "~5 min.")
add_image_slide("S48 · Solved problem 2 · the diagram","FEE_INVOICE — behavioral state machine",
    "s48_state_invoice.png",
    "The guard [lateFee < 1,000] stops the daily self-loop at the cap.")

concept_understand("S48 · Concept 2 · [THEORY]","How All the Models Connect — Structured vs OO",
    "The models of this course are not separate drawings; they are views of ONE system that must agree. In OO, use cases "
    "drive activities, classes, sequences and state machines. Each structured model of Units 5–6 has a UML counterpart.",
    ["Use case → description → activity diagram → CRC cards → class diagram → sequence → state machine → code.",
     "Cross-checks: every message is an operation; every use case has an actor; every status class has a machine.",
     "DFD (process) ↔ use cases + activity diagrams; E-R (data) ↔ class diagram (+ operations).",
     "Relations (Unit 6) are generated from the class diagram exactly as from the E-R model."],
    "s48_models_connect.png","One system, many views — they must all tell the same story.",
    "~6 min. Then the mapping and recap tables.")
add_comparison_table("S48 · Concept 2 · comparison","Structured (DFD / E-R) vs UML equivalents",
    ["Structured model (Units 5–6)","Closest UML model (Unit 8)","What UML adds"],
    [["Context diagram / DFD level 0","Use-case diagram","Goals per actor; include/extend"],
     ["DFD lower levels (processes)","Activity diagrams; use-case descriptions","Order, swimlanes, parallel flows"],
     ["Decision table / structured English","Guards in activity & state diagrams; use-case alternate flows","Rules attached to flows/states"],
     ["E-R diagram (entities, relationships)","Class diagram","Operations, visibility, generalization with behaviour"],
     ["Cardinality (1:N, M:N)","Multiplicity (1, 0..*, 1..*)","Same idea, different symbols"],
     ["Associative entity (ENROLMENT)","Association class (Enrolment)","Can have operations"],
     ["Supertype / subtype","Generalization (inheritance)","Inherited operations, polymorphism"],
     ["Unary M:N (PREREQUISITE)","Reflexive association (+ {minGrade})","Role names on one class"],
     ["Ternary entity (MARKS)","Class linking three classes","Operations such as isPass()"],
     ["(no equivalent)","Sequence, communication, state machine","Object interaction & life cycles"]],
    widths=[2.6,2.8,2.4])
add_table_slide("S48 · Concept 2 · the full model set","The complete SIS model set built in this course",
    ["Model","Unit / session","What it fixes for the SIS"],
    [["Feasibility & baseline plan (NPR 28 lakh, 5 years)","Unit 4","Whether and why to build it"],
     ["Gantt chart & network diagram","Unit 2","When and by whom"],
     ["DFDs & decision tables","Unit 5","Processes and fee/late-fee rules (structured)"],
     ["E-R model","Unit 5","Data: Student, Course, Enrolment, FeeInvoice, Payment …"],
     ["Normalised relations, forms & interfaces","Unit 6","Database tables, screens, dialogues"],
     ["Test plan, installation, training","Unit 7","Going live safely"],
     ["Use-case diagram & descriptions; activity diagrams","S44–S45","Functional view (OO)"],
     ["CRC cards, class & object diagrams","S46","Structural view (OO)"],
     ["Sequence, communication, CRUDE, state machines","S47–S48","Behavioral view (OO)"]],
    widths=[3.6,1.6,3.0])
add_table_slide("S48 · Concept 2 · course recap","IT 242 in one table — Units 1–8",
    ["Unit","Big idea","One thing to remember"],
    [["1 Systems development environment","SDLC & models (waterfall, prototyping, spiral, agile)","Pick the model by stability, risk & customer"],
     ["2 Project management","Plan, schedule, control","Critical path = longest path"],
     ["4 Planning","Select & justify projects","Feasibility: economic, technical, operational, schedule…"],
     ["5 Analysis","Requirements, DFDs, E-R","Model processes AND data"],
     ["6 Design","Normalisation, relations, forms, interfaces","Design for the database AND the user"],
     ["7 Implementation & maintenance","Test, install, document, train, maintain","Maintenance is most of the lifetime cost"],
     ["8 OO development","Objects, UML: functional, structural, behavioral","Use cases drive every other model"]],
    widths=[2.4,3.0,3.1])
concept_apply("S48 · Concept 2 · [THEORY]","How the Models Connect",
    "Trace 'Pay Fee Online': use-case diagram (Student, eSewa) → description (flows 1–7, 5a, 5b) → activity diagram → "
    "FeeInvoice and Payment classes → sequence diagram messages 1–12 → FeeInvoice state machine (Issued → Paid) → a "
    "Laravel PaymentController and an acceptance test. The rule 'dues = 0' appears in four models — and agrees in all four.",
    "\"OO replaces everything we learnt in Units 5–6.\" The ideas carry over: E-R becomes the class diagram, DFD "
    "processes become use cases and activities, and the class diagram still becomes normalised relations. OO adds "
    "behaviour and one consistent set of objects.",
    "The UML models form one integrated specification: use cases (functional) drive activity diagrams; CRC cards and class "
    "diagrams (structural) supply the objects; sequence/communication diagrams and state machines (behavioral) show how "
    "they interact and change, and must use only operations defined on the classes. Structured models map onto UML: DFDs "
    "→ use cases/activities, E-R → class diagram, cardinality → multiplicity, supertype/subtype → generalization.",
    "model integration · traceability · cross-checking · DFD ↔ use case · E-R ↔ class diagram")

add_solved_problem("S48 · Capstone solved problem · [EXAMPLE]","One new requirement through every model",
    "Model College introduces online SCHOLARSHIP APPLICATIONS: a student applies with documents; the scholarship "
    "committee approves or rejects; an approved scholarship reduces the student's next fee invoice by a percentage. "
    "Which models change, and how?",
    ["Use-case diagram: new actor Scholarship Committee; new use cases Apply for Scholarship (Student) and Decide Scholarship (Committee).",
     "Use-case description for Apply for Scholarship: trigger, preconditions (enrolled, no dues), flows, exception 'documents missing'.",
     "Activity diagram with swimlanes Student · SIS · Committee · Accounts: decision [approved]/[rejected]; Accounts applies reduction.",
     "Class diagram: new class ScholarshipApplication(appId, percentage, status); Student 1 — 0..* ScholarshipApplication; "
     "ScholarshipApplication 0..1 — 0..1 FeeInvoice ('reduces').",
     "Sequence diagram for Decide Scholarship: committee → controller → application.approve() → invoice.applyScholarship(pct).",
     "State machine for ScholarshipApplication: Submitted → UnderReview → Approved / Rejected; CRUDE row added for both use cases."],
    "Changed: use-case diagram (+1 actor, +2 use cases), 2 descriptions, 1 activity diagram, class diagram (+1 class, 2 "
    "associations), 1 sequence diagram, 1 new state machine, CRUDE matrix. Unchanged: FeeInvoice's state machine — "
    "applyScholarship already exists as a self-transition in Issued. That is use-case-driven, model-consistent OO.",
    "~6 min. Good revision of the whole unit.")

add_activity("S48 — 'Draw a life'  ·  ~5 min",
    ["In pairs, draw a state machine for an eSewa transaction OR a Daraz order.",
     "At least 4 states, one guard, one action, an initial and a final state.",
     "Name each transition as  event [guard] / action.",
     "Swap with another pair: can you find an impossible transition they allowed?"],
    "Daraz order: ● → Placed —pack()→ Packed —ship() / SMS tracking no.→ Shipped —deliver()→ Delivered —return() "
    "[within 7 days]→ Returned; Placed —cancel()→ Cancelled; finals after Delivered (7 days) / Returned / Cancelled. "
    "Impossible: Shipped → Placed.",
    "ACTIVITY [~5 min].")
add_quiz("S48 — Quick Check  ·  ~5 min",
    [("Q1.  'dayPassed [lateFee < 1,000] / lateFee += 50' — the part in brackets is the:","q"),
     ("a) event   b) ✅ guard   c) action   d) state","a"),
     ("Q2.  A state machine describes:","q"),
     ("a) many objects interacting   b) ✅ the life of one object of a class   c) a business process   d) the database","a"),
     ("Q3.  The UML counterpart of an E-R associative entity is:","q"),
     ("a) aggregation   b) a use case   c) ✅ an association class   d) a lifeline","a"),
     ("Q4.  Which class most needs a state machine?","q"),
     ("a) Programme   b) Course   c) ✅ ExamForm   d) Guardian","a"),
     ("     Why: its behaviour depends on its status (Draft, Submitted, Accepted…).","o"),
     ("Discussion: name one rule of the SIS and list every model in which it appears.","o")],
    "QUIZ [~5 min].")
add_summary("S48 · Summary  ·  [~2 min]",
    ["State machine: states, events, transitions  event [guard] / action, entry/do/exit — for status-driven classes.",
     "All models are views of one system: use cases drive activities, classes, sequences and state machines.",
     "DFD → use cases/activities; E-R → class diagram; cardinality → multiplicity; subtype → generalization."],
    "You can now take a real organisation — a college, cooperative or hospital in Nepal — from feasibility to a full "
    "structured AND object-oriented specification. That is exactly what the lab report asks for.",
    "Course complete. Revise with the cheat sheet, glossary and consolidated quiz that follow; finish the lab report.",
    "REAL-LIFE APPLICATION [~3 min] + SUMMARY [~2 min].")

# ============= END-OF-UNIT REVISION AIDS =============
add_cheatsheet("Unit 8 · Cheat Sheet","Revision reference",
    [("OO concepts (S41–S42)","Class = template; object = instance (name : Class, underlined). Attributes = knows; methods = does; message = "
      "receiver.method(args). Encapsulation + information hiding: private data (–), public methods (+). Inheritance (is-a, △, abstract "
      "class in italics). Polymorphism = one message, many behaviours; dynamic binding chooses at run time (overriding)."),
     ("OOSAD & UP (S42)","Use-case driven · architecture-centric · iterative & incremental. UP phases: Inception (business case) → "
      "Elaboration (architecture, risks) → Construction (increments) → Transition (deliver). Workflows: business modelling, "
      "requirements, analysis & design, implementation, test, deployment + supporting (PM, config, environment)."),
     ("UML views (S43)","UML 2.x: 14 diagrams, structure vs behavior; notation not method. FUNCTIONAL: activity, use-case description "
      "& diagram. STRUCTURAL: CRC, class, object. BEHAVIORAL: sequence, communication, state machine, CRUDE."),
     ("Activity & use cases (S44–S45)","Activity: ● → actions → ◇ decision [guards] / merge; fork/join bars (AND); swimlanes = who; ◉ end. "
      "Use case = actor goal; description: trigger, pre/post, normal + alternate/exception flows. «include» always, base → part; "
      "«extend» sometimes, extension → base; generalization △."),
     ("Class & object (S46)","Nouns → classes/attributes, verbs → operations; CRC = knows/does/collaborators. Box: name · attributes · "
      "operations; + – # ~. Multiplicity 1, 0..1, 0..*, 1..*. Association —; aggregation ◇ (part can live alone); composition ◆ "
      "(part dies with whole); generalization △; association class (Enrolment). Object diagram = snapshot."),
     ("Behavioral (S47–S48)","Sequence: lifelines, activation, call (filled) / return (dashed), «create», alt/opt/loop. Communication: "
      "same messages numbered on links. CRUDE: use case × class (C R U D E). State machine: state, event [guard] / action, "
      "entry/do/exit. DFD → use case/activity; E-R → class; cardinality → multiplicity.")])

add_glossary("Unit 8 · Glossary","Key terms — quick reference",
    [("Object","an instance of a class with its own attribute values and identity."),
     ("Class","a template defining the attributes and methods of similar objects."),
     ("Attribute","a data value an object holds; together they form its state."),
     ("Method / operation","an action an object can perform."),
     ("Message","a request to a receiver object to run one of its methods."),
     ("Encapsulation","bundling data and the methods that use it in one unit."),
     ("Information hiding","making internals private; access only via public methods."),
     ("Inheritance","a subclass acquires a superclass's attributes and methods (is-a)."),
     ("Abstract class","a superclass with no direct objects (italic name)."),
     ("Polymorphism","the same message produces different behaviour in different classes."),
     ("Dynamic binding","choosing the method to run at run time from the object's class."),
     ("OOSAD","OO analysis & design: use-case driven, architecture-centric, iterative & incremental."),
     ("Unified Process","OO methodology: inception, elaboration, construction, transition × workflows."),
     ("UML","standard OO modelling notation; 14 diagrams, structure and behavior."),
     ("Activity diagram","functional model of a process: actions, decisions, forks, swimlanes."),
     ("Swimlane","partition showing who performs each action."),
     ("Use case","a goal an actor achieves with the system."),
     ("Actor","a role or external system interacting with the system from outside."),
     ("«include»","base use case always performs the included one."),
     ("«extend»","optional use case adds behaviour to a base at an extension point."),
     ("CRC card","class · responsibilities · collaborators."),
     ("Multiplicity","how many objects can be linked at an association end."),
     ("Aggregation","whole–part; part can exist alone (hollow diamond)."),
     ("Composition","whole–part; part dies with the whole (filled diamond)."),
     ("Association class","a class holding data about an association (Enrolment)."),
     ("Reflexive association","an association from a class to itself (Course prerequisite)."),
     ("Object diagram","snapshot of objects and links at one moment."),
     ("Sequence diagram","messages between lifelines in time order."),
     ("Communication diagram","messages numbered along links between objects."),
     ("CRUDE matrix","use cases × classes marked Create/Read/Update/Delete/Execute."),
     ("State machine","states, events, guards and actions in one object's life.")])

add_divider("Unit 8 · Revision","Consolidated end-of-unit quiz",
    "Twelve MCQs across the whole unit (answers shown), then short-answer, applied and discussion questions to work from "
    "the concept slides, the solved problems and the Model College SIS diagrams.",
    "15–20 min in-class quiz or take-home review. No IT 242 past paper was available — questions are built from the syllabus and textbooks.")
add_quiz("Section A — Multiple choice (answers shown)",
    [("1.  An underlined 'ram : Student' is   →  ✅ an object (instance)","a"),
     ("2.  Private data reached only through public methods   →  ✅ information hiding","a"),
     ("3.  Same message, different behaviour per class   →  ✅ polymorphism","a"),
     ("4.  UP phase where the architecture is fixed and top risks removed   →  ✅ elaboration","a"),
     ("5.  UML is   →  ✅ a standard notation, not a methodology","a"),
     ("6.  Fork bar in an activity diagram means   →  ✅ all outgoing flows run in parallel","a"),
     ("7.  «extend» arrow points   →  ✅ from the extension to the base use case","a"),
     ("8.  Part deleted with its whole   →  ✅ composition (filled diamond)","a"),
     ("9.  Data about the Student–Course link goes in   →  ✅ an association class (Enrolment)","a"),
     ("10.  Message order shown top to bottom   →  ✅ sequence diagram","a"),
     ("11.  The E in CRUDE   →  ✅ Execute","a"),
     ("12.  'dayPassed [lateFee < 1,000] / lateFee += 50' — the bracket part   →  ✅ guard","a")],
    "Consolidated quiz Section A.",compact=True)
add_quiz("Sections B–D — short answer, applied & discussion",
    [("Section B — Short answer","q"),
     ("13. Distinguish class and object with an SIS example.   14. Explain encapsulation and information hiding.   15. State the three characteristics of OOSAD.","o"),
     ("16. Name the four UP phases with one deliverable each.   17. Distinguish «include» and «extend».   18. Distinguish aggregation and composition.","o"),
     ("Section C — Applied","q"),
     ("19. Draw a use-case diagram for a cooperative's online savings system with at least one «include» and one «extend».","o"),
     ("20. Draw a class diagram for a hospital OPD (Patient, Doctor, Appointment, Bill) with multiplicities.","o"),
     ("21. Draw a sequence diagram for 'Pay Fee via Khalti' and a state machine for a library book loan.","o"),
     ("Section D — Discussion","q"),
     ("22. 'OO modelling makes DFDs and E-R diagrams useless.' Argue for or against, using the SIS models.","o")],
    "Consolidated quiz Sections B–D. Model answers on the concept slides and solved problems.",compact=True)

add_title("End of Unit 8  ·  End of IT 242",
          "S41–S48 complete: OO concepts · OOSAD & the Unified Process · UML families · activity diagrams · use cases · "
          "CRC, class & object diagrams · sequence, communication & CRUDE · state machines · how every model connects",
          "Built to COURSE_MATERIAL_STANDARD.md incl. the §7A depth rule · comparison & concrete-example tables throughout · "
          "self-contained, PDF-safe · Model College SIS end to end · Next: finish the lab analysis & design report.")

_add_page_numbers()
save("IT242_Unit8.pptx")
