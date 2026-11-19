# Unit 6 — Design · Content Outline

**IT 242 Software Design and Development · 8 LHs → 8 sessions (S28–S35) · 50 min each**
This is the *content map* — what fills each slot of the deck (`build_unit6_pptx.py` → `IT242_Unit6.pptx`).
The **syllabus is the backbone** (`course.txt`). There are **no instructor lecture PDFs for IT 242**, so §0 maps
each syllabus topic to the **prescribed textbooks**. Running case everywhere: **Model College SIS** (fictional,
`CASE_BIBLE.md`) — every 🌍 example, solved problem, activity and diagram uses it; other Nepal examples appear
only as secondary table rows.

> Template per session (from the standard): Opening hook (5m) → Content (35m) → Activity (5m) →
> Check for understanding (5m) → Real-life application (3m) → Summary (2m).
> Every concept → understand + apply pair; every confusable set → a §7A depth table.

> ⚠️ **Exam-alignment note:** no IT 242 past paper is in the repo. 🎯 answers are written from the
> syllabus wording + Valacich & George 9e (lead text).

---

## §0. SYLLABUS ↔ SOURCE MAPPING

Sources: **VG** = Valacich & George, *Modern Systems Analysis and Design* 9e (lead text) · **DWR** = Dennis/Wixom/Roth,
*SAD* 7e · **IT220** = this repo's DBMS course (`fourth/Unit4_material.md` normalization, `fourth/Unit2b_material.md`
ER mapping) — reused for framing only, re-angled to the systems designer.

| # | Syllabus topic | Primary source | Secondary | Gap / decision |
|---|---|---|---|---|
| 1 | **Database design** | VG ch9 (logical vs physical; 4 steps of logical design; relational model; well-structured relations) | DWR ch9 | Anomaly picture on a bad SIS relation; key-choice table |
| 2 | **Normalization** | VG ch9 (FDs, 1NF/2NF/3NF) | IT220 U4 | Two fully worked SIS problems (marksheet, fee receipt) with FD diagrams; stop at 3NF (BCNF named only) |
| 3 | **Transforming E-R diagrams into relations** | VG ch9 (regular, composite, multivalued, weak, 1:N, M:N, 1:1, unary, ternary, supertype/subtype) | IT220 U2b | One rules table (decision aid) + full SIS transformation as a solved problem |
| 4 | **Merging relations** | VG ch9 (view integration: synonyms, homonyms, transitive dependencies, supertype/subtype) | — | Solved merge of Admission vs Accounts views |
| 5 | **Physical file & database design** | VG ch9 (data types, calculated fields, coding/compression, integrity controls, denormalization, file organisations, indexes, RAID, backup) | DWR ch11 | Field-spec solved problem for STUDENT & PAYMENT |
| 6 | **Designing forms and reports** | VG ch10 (forms vs reports, report types, process, prototyping, design specification) | DWR ch10 | — |
| 7 | **Formatting forms and reports** | VG ch10 (titles, info, layout, navigation; highlighting; colour; text; tables & lists; charts; usability) | — | Before/after fee-entry redesign as solved problem |
| 8 | **Designing interfaces and dialogues; interaction methods and devices** | VG ch11 (command, menu, form, object-based, natural language; devices & their usability problems) | DWR ch10 | One-task-five-methods picture |
| 9 | **Designing interfaces** | VG ch11 (layout/form zones, structuring data entry, controlling input — validation tests, feedback, help) | — | — |
| 10 | **Designing dialogues** | VG ch11 (dialogue guidelines, dialogue diagrams, sequence) | — | Exam-form dialogue diagram (solved) |
| 11 | **Interfaces & dialogues in graphical environments** | VG ch11 (GUI windows, controls, GUI dialogue rules) | — | Labelled GUI exam-form window |

**DECISIONS (defaults chosen — tell me to change):**
- **8 sessions** (1 per LH), S28–S35. Images `s28_*` … `s35_*` in the shared `fifth/images/`.
- **Normalization stops at 3NF** (VG's scope); BCNF/4NF are named once as "beyond this course (see IT 220)".
- **SIS relation schema matches the E-R model locked by Unit 5b** (CASE_BIBLE.md, end) — 12 relations in 3NF:
  PROGRAMME(programme_code, name, years, coordinator_id→TEACHER, NULL + UNIQUE = optional 1:1) · TEACHER(teacher_id, name, department) ·
  STUDENT(student_id, name, dob, phone, address, programme_code→PROGRAMME) · GUARDIAN(guardian_id, name, phone, relation, student_id→STUDENT) ·
  COURSE(course_code, title, credit, semester, programme_code→PROGRAMME, teacher_id→TEACHER) · PREREQUISITE(course_code, prereq_code, min_grade) ·
  ENROLMENT(student_id, course_code, year, semester) · EXAM_TYPE(exam_type, name, weight) · MARKS(student_id, course_code, exam_type, marks) (ternary) ·
  FEE_INVOICE(invoice_no, student_id, semester, amount, due_date) · PAYMENT(payment_id, invoice_no, amount, method, paid_on) · EXAM_FORM(form_id, student_id, semester, status).
  **ENROLMENT key = (student_id, course_code, year)** so back-paper re-enrolment is possible (Unit 6 choice; flag if 5b differs).
- **Illustrative-only constructs** (taught, not in the core schema): PERSON → STUDENT/TEACHER/STAFF supertype mapping,
  multivalued guardian phones → GUARDIAN_PHONE, weak entity INSTALMENT of FEE_INVOICE, unary 1:N TEACHER supervises TEACHER.
  In-schema examples: unary M:N = PREREQUISITE; ternary = MARKS; 1:1 = coordinator.
- **Physical-design additions** (S31 solved problem only): PAYMENT.gateway_ref (UNIQUE eSewa/Khalti reference) and a
  PAYMENT_METHOD lookup for coded method values; RESULT_SUMMARY as a denormalization example. The fee-receipt view (S29)
  yields RECEIPT/RECEIPT_LINE/FEE_HEAD as a normalization exercise, not part of the 12-relation core.
- **Student IDs** use the form `MC1001` (Model College). Dates on receipts/forms are **BS**; stored as SQL DATE (AD)
  and converted for display.
- **Course codes** on marksheets (IT242, IT244, MGT241, ACC240) are illustrative.

---

## Unit 6 learning outcomes
1. Explain logical vs physical database design, the relational model, and what makes a relation well structured (S28).
2. Normalize a user view to 3NF by identifying functional, partial and transitive dependencies (S29).
3. Transform an E-R diagram — including M:N, multivalued, weak, unary, ternary and supertype/subtype — into relations (S30).
4. Merge normalized views (synonyms, homonyms, transitive dependencies) and make physical design choices: data types, integrity controls, file organisation, indexes, backup (S31).
5. Distinguish forms from reports, classify report types, and run the user-centred design process (S32).
6. Apply formatting and usability guidelines to forms and reports; redesign a poor form (S33).
7. Compare interaction methods and devices; lay out forms, structure data entry, validate input, give feedback & help (S34).
8. Design dialogues with dialogue diagrams and apply GUI design rules (S35).

---

## S28 — Database Design & the Relational Model
**Hook:** "Sita changes her mobile number at admission. Accounts still SMSes the old one, exam section a third. One fact, three tables, three answers."
**Concepts:** (1) Database design: conceptual → logical → physical; VG's 4 steps of logical design. (2) The relational model: relation, attribute, tuple, domain, PK, FK; 6 properties of a relation. (3) Well-structured relations & anomalies (insert/delete/update). (4) Choosing keys: candidate, primary, natural vs surrogate.
**§7A:** stage × [question · input · output · SIS]; 4 steps scaffold; term × formal/everyday/SIS; properties × violation × consequence; anomaly comparison; well-structured vs not (≥6); key-choice table.
**Visuals:** s28_db_design_flow · s28_relation_anatomy · s28_anomalies. **Misconception:** "One big table is simpler."

## S29 — Normalization (1NF → 2NF → 3NF)
**Hook:** "The marksheet is one sheet of paper. Why does the database need four tables to print it?"
**Concepts:** (1) Functional dependency & determinant. (2) 1NF — no repeating groups. (3) 2NF — no partial dependency. (4) 3NF — no transitive dependency.
**§7A:** FD examples (≥6, holds?/why); 1NF/2NF/3NF comparison; partial vs transitive comparison; "which NF is violated?" diagnosis (≥6).
**Visuals:** s29_marksheet_unf · s29_fd_diagram · s29_nf_ladder · s29_marksheet_3nf · s29_fee_receipt · s29_receipt_3nf.
**Solved problems:** (1) SIS marksheet → 3NF with FDs at each step; (2) fee receipt → 3NF.

## S30 — Transforming E-R Diagrams into Relations
**Hook:** "Unit 5 drew boxes and diamonds. MySQL only understands tables. Every shape needs a rule."
**Concepts:** (1) Regular entities & composite attributes. (2) Multivalued attributes & weak entities (illustrations). (3) Binary relationships 1:1 (coordinator), 1:N, M:N (ENROLMENT). (4) Unary (PREREQUISITE), ternary (MARKS), supertype/subtype (PERSON illustration).
**§7A:** master mapping-rules decision table (≥10 rows); 1:1/1:N/M:N comparison; unary/ternary/supertype examples.
**Visuals:** s30_sis_er · s30_patterns_a · s30_patterns_b · s30_sis_schema_a/b.
**Solved problem:** transform the full SIS E-R into relations with PKs/FKs.

## S31 — Merging Relations + Physical File & Database Design
**Hook:** "Admission calls it roll_no, Accounts calls it student_id — and both have a 'phone' that is not the same phone."
**Concepts:** (1) Merging relations (view integration): synonyms, homonyms, transitive dependencies, supertype/subtype. (2) Field design: data types, calculated fields, coding & compression. (3) Data-integrity controls: default, range, null, referential (+ input mask). (4) Physical tables & files: denormalization, sequential/indexed/hashed, indexes, RAID & backup.
**§7A:** synonym vs homonym (≥6 examples); 4 merge problems; data-type choices with consequences (≥6); integrity controls; denormalization payoff; file-organisation comparison; when-to-index; RAID/backup.
**Visuals:** s31_merge · s31_file_org. **Solved problems:** merge Admission + Accounts views; field specs, integrity & indexes for STUDENT and PAYMENT.

## S32 — Designing Forms & Reports
**Hook:** "The accountant enters 300 payments on admission day. A 5-second delay per form = 25 lost minutes."
**Concepts:** (1) Forms vs reports. (2) Report types: scheduled, key-indicator, exception, drill-down, ad hoc. (3) The design process (who/what/when/where/how) + prototyping. (4) Deliverable: design specification.
**§7A:** form vs report; SIS forms & reports catalogue (≥6); report types; 5-question scaffold; spec contents.
**Visuals:** s32_form_vs_report · s32_design_process.

## S33 — Formatting Forms & Reports (Usability)
**Hook:** "Same data, two screens: one gets 2% errors, the other 12%. The difference is formatting."
**Concepts:** (1) General guidelines: titles, meaningful info, balanced layout, navigation. (2) Highlighting & colour. (3) Text, tables & lists, charts. (4) Usability: speed, accuracy, consistency, ease (+ measures).
**§7A:** guideline × good/bad SIS; highlighting methods; colour benefits vs problems; text rules; table/list rules; table vs bar vs line; usability measures.
**Visuals:** s33_table_vs_charts · s33_fee_form_before · s33_fee_form_after. **Solved problem:** redesign the fee-entry form.

## S34 — Interaction Methods & Devices; Designing Interfaces
**Hook:** "A teacher at 9 pm entering 120 marks on a phone, and the exam chief at a desktop — same SIS, different needs."
**Concepts:** (1) Interaction methods: command, menu, form, object-based, natural language. (2) Devices & their usability problems. (3) Form layout zones. (4) Structuring data entry & controlling input (validation tests). (5) Feedback & help.
**§7A:** methods comparison; menu rules; devices table; device problems; data-entry rules; validation tests (≥8); good vs bad messages (≥6).
**Visuals:** s34_interaction_methods · s34_form_zones.

## S35 — Designing Dialogues & GUI Design (+ unit capstone)
**Hook:** "A student pays dues, comes back, and the exam form has forgotten her courses. That's a dialogue bug, not a database bug."
**Concepts:** (1) Dialogue design & guidelines. (2) Dialogue diagrams. (3) GUI design: windows, dialog boxes, controls.
**§7A:** dialogue guidelines × SIS; dialogue-diagram notation; control choice; GUI rules.
**Visuals:** s35_dialogue_diagram · s35_gui_window. **Solved problems:** dialogue diagram for exam-form submission; unit capstone (the exam-form feature end to end: tables, integrity rule, form, dialogue).

---

## End-of-unit
Cheat sheet · glossary · consolidated quiz (12 MCQs + short/applied/discussion).
