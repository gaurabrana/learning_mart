# Unit 5 (Part A) — Analysis: Requirements & Process Modelling · Content Outline

**IT 242 Software Design and Development · Unit 5 = 12 LHs, split into two decks**
- **Part A (this file): S16–S21** — requirements determination, traditional/contemporary/radical methods, process
  modelling, DFD mechanics, DFD guidelines, decision tables → `build_unit5_images.py`, `build_unit5_pptx.py` → `IT242_Unit5.pptx`.
- **Part B: S22–S27** — conceptual data modelling & E-R (supertypes/subtypes, business rules, packaged data models) →
  see `Unit5b_content_outline.md` (built separately). **E-R is not covered in Part A.**

Running case everywhere: **Model College Student Information System (SIS)** (fictional) — facts from `CASE_BIBLE.md`.
There are **no instructor lecture PDFs for IT 242**, so §0 maps the syllabus to the prescribed textbooks.

> Template per session (from the standard): Opening hook (5m) → Content (35m) → Activity (5m) →
> Check for understanding (5m) → Real-life application (3m) → Summary (2m).
> Every concept → understand + apply pair; every confusable set → a §7A depth table.

> ⚠️ **Exam-alignment note:** no IT 242 past paper is in the repo. 🎯 answers follow the syllabus wording + Valacich &
> George 9e ch6–7. Replace with real-paper phrasing if a TU/BIM IT 242 paper surfaces.

---

## §0. SYLLABUS ↔ SOURCE MAPPING (Part A topics only)

Sources: **VG** = Valacich & George, *Modern Systems Analysis and Design* 9e (lead text) · **DWR** = Dennis/Wixom/Roth,
*SAD* 7e · **SOM** = Sommerville, *Software Engineering* 10e.

| # | Syllabus topic | Primary source | Secondary | Gap / decision |
|---|---|---|---|---|
| 1 | **Performing requirements determination** | VG ch6 (process; analyst characteristics: impertinence, impartiality, relax constraints, attention to details, reframing; deliverables & outcomes) | DWR ch3 (functional vs non-functional) | Added functional vs non-functional + good/bad requirement table (exam staple, not explicit in VG ch6) |
| 2 | **Traditional methods** | VG ch6 (interviewing individuals & groups, open/closed questions, guidelines, NGT; observation; analysing procedures & documents; formal vs informal system) | DWR ch3 (questionnaires) | VG 9e de-emphasises questionnaires; kept because the brief & older syllabi list them |
| 3 | **Contemporary methods** | VG ch6 (JAD — participants, room, CASE tools; prototyping during requirements determination) | — | Spaced callback to Unit 1 S5 prototyping |
| 4 | **Radical methods** | VG ch6 (BPR — key business processes, disruptive technologies table) | — | Disruptive-technology table localised (eSewa/Khalti, Nagarik App, SMS) |
| 4a | **Agile requirements** (bonus, in VG ch6) | VG ch6 (continual user involvement, agile usage-centred design, Planning Game) | SOM ch3 | Callback to Unit 1 S6 Scrum/XP |
| 5 | **Process modeling** | VG ch7 (process modelling, deliverables; logical vs physical) | DWR ch5 | Classic 4-DFD set (current/new × physical/logical) shown as a table |
| 6 | **Data flow diagramming mechanics** | VG ch7 (symbols, Gane & Sarson vs DeMarco & Yourdon, rules, context diagram, level-0, decomposition, balancing) | DWR ch5 | **Gane & Sarson** is the course notation (rounded process, open-ended store, square entity) |
| 7 | **Guidelines for drawing DFDs** | VG ch7 (completeness, consistency, timing, iterative development, primitive DFDs; black holes, miracles, gray holes) | — | Spot-the-errors solved problem |
| 8 | **Modeling logic with decision tables** | VG ch7 (conditions, actions, rules, indifferent conditions, building & reducing) | DWR | Built on CASE_BIBLE rules; 2ⁿ count; reduction 16 → 5; extended-entry late-fee table |

**DECISIONS (defaults chosen — tell me to change):**
- **6 sessions S16–S21** (1 per LH). Images `s16_*.png … s21_*.png` (session numbers never reused).
- **Notation = Gane & Sarson** for every DFD; DeMarco & Yourdon taught only by comparison (symbols slide + table).
- **DFD scope:** the full-SIS context diagram has 6 entities (Student, Teacher, Exam Section, Principal, Guardian,
  Payment Gateway). Level-0/level-1 are drawn for the **fee & exam-form subsystem** only (its own context diagram is
  shown first so balancing is checkable). Drawing all 6 SIS modules at level-0 would be unreadable on a projector.
- **Level-0 (fee & exam-form subsystem):** 1.0 Generate Fee Invoices · 2.0 Record Payment · 3.0 Send Dues Reminders ·
  4.0 Process Exam Form; stores D1 Students · D2 Invoices & Payments · D3 Exam Forms. 7 boundary flows.
- **Level-1:** 4.0 → 4.1 Check Dues · 4.2 Compute Exam Fee · 4.3 Record Exam Form · 4.4 Notify Outcome.
- **Decision table:** conditions C1 dues zero? C2 late? C3 back-paper? C4 scholarship holder? → 2⁴ = 16 rules;
  actions accept / reject + dues SMS / late fee / back-paper fee. Reduces to **5 rules**. C4 is indifferent because
  scholarships already reduced the invoice (CASE_BIBLE rule) — a deliberate teaching point.
- **Late fee:** NPR 50/day, cap NPR 1,000 ⇒ cap reached at 20 days. Extended entry: 0 / 1–19 / ≥20 days.
  Back-paper fee **amount** is not in CASE_BIBLE, so no number is invented.
- **No material.md** for this unit (per brief); the deck + this outline are the content source.

---

## Unit 5 (Part A) learning outcomes
1. Explain requirements determination, the traits of a good analyst, its deliverables, and functional vs non-functional requirements (S16).
2. Plan and use interviews (open & closed questions), questionnaires/group interviews, observation and document analysis (S17).
3. Explain JAD, prototyping, BPR and agile requirements techniques, and choose a method for a situation (S18).
4. Explain process modelling, draw DFD symbols in two notations, apply the symbol rules, and draw a context diagram (S19).
5. Decompose to level-0 and level-1, check balancing, apply the guidelines and find black holes, miracles and gray holes (S20).
6. Build a decision table, count its rules (2ⁿ / product of values), and reduce it with indifferent conditions (S21).

---

## S16 — Performing Requirements Determination
**Hook:** accountant, exam chief and principal each give a different "requirement" — none mentions back-paper students.
**Concepts:** (1) requirements determination & the 3 sub-steps of analysis · (2) characteristics of a good analyst ·
(3) deliverables · (4) functional vs non-functional requirements.
**§7A:** analysis sub-steps; what-to-collect (+ consequence if missed); 5 traits × SIS × without-it; deliverables by source;
functional vs non-functional; bad vs good requirement (+ cost).
**Visual:** `s16_analysis_phase.png`. · **Activity:** "Be impertinent". · **Misconception:** "just ask users and write it down".

## S17 — Traditional Methods
**Hook:** "2 minutes" said vs 9 minutes observed vs 3 different late fees in the receipts.
**Concepts:** (1) interviewing & guidelines · (2) open vs closed questions · (3) questionnaires & group interviews/NGT ·
(4) observation (Hawthorne effect) · (5) document analysis; formal vs informal system.
**§7A:** interview guidelines; open vs closed; question bank (open/closed/leading); interview vs group vs questionnaire;
bad vs fixed questionnaire items; said-vs-saw; documents → what they reveal; formal vs informal; **master comparison** of the 4 methods.
**Visual:** `s17_methods_map.png` (depth vs reach). · **Solved problem:** interview guide for the accountant (4 open + 4 closed).

## S18 — Contemporary & Radical Methods
**Hook:** two weeks of disagreeing interviews vs one day in one room; "why have an exam-form queue at all?"
**Concepts:** (1) JAD · (2) prototyping for requirements · (3) BPR — key business processes, disruptive technologies ·
(4) agile requirements (continual involvement, usage-centred design, Planning Game).
**§7A:** JAD participants; prototype fits / doesn't; old rule → disruptive tech → new way; key processes automate vs re-engineer;
agile techniques; traditional vs contemporary vs radical; JAD vs prototyping vs BPR.
**Visual:** `s18_jad_room.png`, `s18_spectrum.png`. · **Solved problem:** choose a method for 4 SIS situations.

## S19 — Process Modelling & DFD Mechanics
**Hook:** a folder of notes vs one diagram with four shapes.
**Concepts:** (1) process modelling; logical vs physical · (2) DFD symbols, Gane & Sarson vs DeMarco & Yourdon ·
(3) symbol rules · (4) context diagram.
**§7A:** logical vs physical; the four classic DFDs; G&S vs DeMarco; which symbol?; allowed vs not-allowed flows;
context vs level-0 vs level-1.
**Visual:** `s19_dfd_symbols.png`, `s19_context_sis.png`. · **Solved problem 1:** context diagram for the SIS.

## S20 — Decomposition, Balancing, Guidelines & Errors
**Hook:** you can't build "process 0" — open the box without leaking data.
**Concepts:** (1) level-0 & functional decomposition · (2) balancing · (3) five guidelines · (4) black hole / miracle / gray hole.
**§7A:** level-0 process I/O; balancing checklist; guidelines; primitive or not; error comparison; error-or-not cases.
**Visuals:** `s20_decomposition.png`, `s20_context_fee_exam.png`, `s20_level0.png`, `s20_level1_exam.png`,
`s20_unbalanced.png`, `s20_dfd_errors.png`, `s20_spot_errors.png`, `s20_spot_errors_marked.png`.
**Solved problems 2–5:** level-0 DFD · level-1 of 4.0 · balancing check (missing approved list + extra ID-card input) ·
spot 5 errors (entity→entity, entity→store, store→store, black hole, miracle).

## S21 — Modelling Logic with Decision Tables
**Hook:** 4 yes/no questions = 16 combinations — miss one and a student is wrongly blocked.
**Concepts:** (1) why model logic (narrative / structured English / table / tree) · (2) parts & counting rules ·
(3) building (5 steps) · (4) reducing.
**§7A:** logic techniques comparison; rule-count table (2ⁿ, 3×2); merge-or-not pairs.
**Visuals:** `s21_dt_anatomy.png`, `s21_dt_full.png`, `s21_dt_reduced.png`.
**Solved problems 6–8 + capstone:** build 16-rule table · reduce to 5 · extended-entry late fee (0/7/19/20/35 days) ·
capstone: interview note → DFD elements → decision-table logic.

---

## End of Part A
Cheat sheet · glossary · consolidated quiz (Section A 12 MCQs + B–D short/applied/discussion) · end title → Part B next.
