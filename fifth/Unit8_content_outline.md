# Unit 8 — Object-Oriented Development · Content Outline

**IT 242 Software Design and Development · 8 LHs → 8 sessions (S41–S48) · 50 min each · FINAL unit of the course**
This is the *content map* — what fills each slot of `build_unit8_pptx.py` → `IT242_Unit8.pptx`.
The **syllabus is the backbone** (`course.txt`: "Introduction to Object-Oriented Development; Unified Modeling
Language; Functional, Structural and Behavioral Models"). There are **no instructor lecture PDFs for IT 242**, so §0
maps each syllabus topic to the prescribed textbooks. Every example, solved problem, activity and diagram is built on
the running case **Model College SIS** (fictional — `CASE_BIBLE.md`), so the UML here matches the Unit 5 E-R model and
the Unit 6 relations.

> Template per session (from the standard): Opening hook (5m) → Content (35m) → Activity (5m) →
> Check for understanding (5m) → Real-life application (3m) → Summary (2m).
> Every concept → understand + apply pair; every confusable set → a §7A depth table.

> ⚠️ **Exam-alignment note:** no IT 242 past paper is in the repo. 🎯 answers are written from the syllabus wording +
> Dennis/Wixom/Tegarden (lead text for this unit). Replace with real-paper phrasing if a TU/BIM IT 242 paper surfaces.

---

## §0. SYLLABUS ↔ SOURCE MAPPING

Sources: **DWT** = Dennis/Wixom/Tegarden, *SAD — An OO Approach with UML* 5e (lead text for Unit 8) · **VG** =
Valacich & George, *Modern SAD* 9e (OO appendix) · **SOM** = Sommerville, *Software Engineering* 10e.

| # | Syllabus topic | Primary source | Secondary | Gap / decision |
|---|---|---|---|---|
| 1 | **Introduction to OO development** | DWT ch1 (basic characteristics of OO systems: classes & objects, methods & messages, encapsulation & information hiding, inheritance, polymorphism & dynamic binding) | VG OO appendix (objects, classes, OOSAD) | Contrast with the structured approach students used in Units 5–6 (DFD + E-R) |
| 2 | **OOSAD & the Unified Process** | DWT ch1 (use-case driven, architecture-centric, iterative & incremental; UP phases & workflows) | VG appendix; SOM ch2 (RUP) | Hump chart drawn; phases × milestone table; callback to Unit 1 iterative models |
| 3 | **Unified Modeling Language** | DWT ch1 (UML 2.x: structure vs behavior diagrams) | VG appendix (UML history) | Diagram-family tree; "which diagram answers which question" decision table |
| 4 | **Functional models** | DWT ch4 (business process/activity diagrams, use-case descriptions, use-case diagrams) | VG appendix (use cases) | Activity with swimlanes for exam-form submission; full use-case description for *Pay Fee Online*; SIS use-case diagram |
| 5 | **Structural models** | DWT ch5 (CRC cards, class diagrams, object diagrams; textual analysis) | VG appendix (class diagram, association, generalization, aggregation) | Classes identified from an SIS narrative; class diagram whose multiplicities match CASE_BIBLE entities |
| 6 | **Behavioral models** | DWT ch6 (sequence, communication, behavioral state machines, CRUDE analysis) | VG appendix (sequence diagram, state diagram) | Sequence + communication for *Pay Fee via eSewa*; state machines for EXAM_FORM and FEE_INVOICE; CRUDE matrix |

**➕ Course finale (S48):** DFD/E-R vs UML equivalents; the full SIS model set; recap of Units 1–8.

**DECISIONS (defaults chosen — tell me to change):**
- **8 sessions** (1 per LH), S41–S48, following the suggested split.
- **DWT is the lead text** for this unit (it is literally the OO SAD text); VG's appendix is used for cross-checks.
- **UML 2.x notation only**, drawn in matplotlib: stick-figure actors, «system» box for eSewa/Khalti (a non-human actor),
  ovals, dashed «include»/«extend», 3-compartment classes, hollow-triangle generalization, hollow/filled diamonds,
  lifelines + activation bars + `alt` fragment, rounded states.
- **Class diagram split in three images** (people/programmes/courses; enrolment & marks; fees/payments/exam forms) so
  labels stay legible on a projector.
- **Class diagram matches the E-R model locked by Unit 5b** (end of `CASE_BIBLE.md`): Teacher 1 — 1..* Course (teaches);
  Teacher 1 — 0..1 Programme (coordinates); Programme 1 ◇— 1..* Course (offers, drawn as aggregation); Programme 1 —
  0..* Student (enrols); Student 1 — 1..* Guardian; Enrolment = association class (semester, year) on Student–Course;
  Course reflexive "is prerequisite for" {minGrade}; new class ExamType(examType, name, weight) and Marks as a class
  linking Student + Course + ExamType (the ternary MARKS entity); Student 1 — 0..* FeeInvoice 1 ◆— 0..* Payment;
  Student 1 — 0..* ExamForm. Person → Student/Teacher generalization kept (teaching illustration, as in Unit 5b).
- **Payment subclasses** (Cash/eSewa/Khalti/Bank) appear only in S42 to teach polymorphism; the S46 class diagram keeps
  `method` as an attribute of PAYMENT so it matches the Unit 5 E-R and Unit 6 relations exactly. Flagged on the slide.
- **Student IDs** in object diagrams use the form `MC-0142` (Model College).
- **CRUDE analysis** is taught in S47 (it links use cases to classes, needed before state machines).

---

## Unit 8 learning outcomes
1. Explain the basic characteristics of OO systems — classes & objects, attributes, methods & messages, encapsulation & information hiding (S41).
2. Explain inheritance, polymorphism & dynamic binding, and describe OOSAD (use-case driven, architecture-centric, iterative & incremental) and the Unified Process (S42).
3. Describe UML 2.x, its diagram families, and the functional / structural / behavioral model views (S43).
4. Draw an activity diagram with swimlanes, decisions and fork/join for a business process (S44).
5. Write a use-case description and draw a use-case diagram with «include», «extend» and generalization (S45).
6. Build CRC cards, a class diagram (visibility, multiplicity, association, aggregation, composition, generalization, association class) and an object diagram (S46).
7. Draw sequence and communication diagrams for a scenario and build a CRUDE matrix (S47).
8. Draw a behavioral state machine, and connect all models — including DFD/E-R vs UML — into one system specification (S48).

---

## S41 — Introduction to OO Development & OO Concepts
**Hook:** "A Model College student is a row in a table in Unit 6. In OO, she is an object who can pay fees, enrol and submit forms."
**Concepts:** 1. OO development vs structured · 2. Classes & objects · 3. Attributes, methods & messages · 4. Encapsulation & information hiding.
**§7A:** structured vs OO; where objects appear (Nepal systems); class vs object; class → objects (≥6); SIS class → attributes/methods/message; with vs without encapsulation (≥6 + consequence).
**Visual:** class → objects; encapsulation capsule. · **Misconception:** "a class and an object are the same thing".

## S42 — Inheritance, Polymorphism, OOSAD & the Unified Process
**Hook:** "Student and Teacher both have a name, phone and login. Why write that twice?"
**Concepts:** 1. Inheritance (super/subclass, abstract class) · 2. Polymorphism & dynamic binding · 3. OOSAD's three characteristics · 4. UP phases & workflows.
**§7A:** inheritance examples (≥6, benefit); abstract vs concrete; one message → many behaviours (≥6); overloading vs overriding; static vs dynamic binding; OOSAD characteristics; UP phases × milestone × SIS; workflows; UP vs waterfall.
**Visual:** Person hierarchy; polymorphic process(); UP hump chart.

## S43 — UML Overview
**Hook:** "An architect's drawing reads the same in Pokhara and Paris. UML is that drawing standard for software."
**Concepts:** 1. What UML is (and is not) · 2. Functional / structural / behavioral models · 3. Picking the right diagram.
**§7A:** UML is / is not; 14 diagrams × family × purpose; three model views comparison; "which view answers this question" (≥6); decision aid (≥8).
**Visual:** UML family tree; three views of the SIS.

## S44 — Functional Models I: Activity Diagrams
**Hook:** "Exam-form week: who checks dues, who checks attendance, who prints the admit card? Draw it once."
**Concepts:** 1. Activity diagram & notation · 2. Swimlanes, decision vs fork, guidelines.
**§7A:** notation table; decision/merge vs fork/join; guidelines (rule → why → bad example); activity vs DFD vs flowchart.
**Solved:** exam-form submission activity diagram with 4 swimlanes (steps + image).

## S45 — Functional Models II: Use Cases
**Hook:** "Before any screen is designed, ask: who uses the SIS, and what do they want from it?"
**Concepts:** 1. Use-case description · 2. Use-case diagram elements & relationships · 3. Finding actors & use cases.
**§7A:** description template; include vs extend vs generalization; relationship classification (≥6); good vs bad use-case names (≥6).
**Solved:** SIS use-case diagram (actors: Student, Parent, Accountant, Exam Section, Admission Clerk, eSewa/Khalti); full use-case description for *Pay Fee Online*.

## S46 — Structural Models: CRC Cards, Class & Object Diagrams
**Hook:** "The SIS has to remember things. Which things — and how are they linked?"
**Concepts:** 1. CRC cards & textual analysis · 2. Class notation & visibility · 3. Relationships & multiplicity · 4. Object diagrams.
**§7A:** noun/verb analysis; CRC parts; visibility; association/aggregation/composition/generalization comparison; multiplicity examples (≥6); class vs object diagram.
**Solved:** classes/attributes/operations from the SIS narrative; SIS class diagram (three images) matching the locked Unit 5b E-R.

## S47 — Behavioral Models I: Sequence & Communication Diagrams, CRUDE
**Hook:** "You click Pay with eSewa. Ten messages fly between six objects in two seconds. Which ones, in what order?"
**Concepts:** 1. Sequence diagram & fragments · 2. Communication diagram · 3. CRUDE analysis.
**§7A:** sequence notation; fragments (alt/opt/loop/par); sequence vs communication; CRUDE matrix.
**Solved:** *Pay Fee via eSewa* sequence diagram (steps + image) + the same as a communication diagram.

## S48 — Behavioral State Machines + Course Finale
**Hook:** "An exam form is not just 'saved'. It is Draft, then Submitted, then checked, then Accepted or Rejected."
**Concepts:** 1. Behavioral state machine · 2. How all models connect; DFD/E-R vs UML; course recap.
**§7A:** state-machine notation; state machine vs activity; which objects need one (≥6); DFD/E-R vs UML; full SIS model set; Units 1–8 recap.
**Solved:** EXAM_FORM and FEE_INVOICE state machines; capstone — trace a new requirement (scholarship application) through every model.

---

## End-of-unit
Cheat sheet · glossary · consolidated quiz (Section A 12 MCQs + Sections B–D) · end-of-course title.
