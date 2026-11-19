# Unit 5 (Part B) — Analysis: Conceptual Data Modelling · Content Outline

**IT 242 Software Design and Development · Unit 5 = 12 LHs, split in two decks**
Part A (S16–S21, separate deck): requirements determination, DFDs, decision tables.
**Part B (this outline, S22–S27, 6 LHs → 6 sessions × 50 min):** conceptual data modelling with E-R.
Deck: `IT242_Unit5b.pptx` · builder `build_unit5b_pptx.py` · diagrams `build_unit5b_images.py` → `images/s22_*.png … s27_*.png`.
Running case everywhere: **Model College SIS** (fictional — `CASE_BIBLE.md`). Other Nepal examples only as secondary table rows.

> Template per session (standard §9): hook (5m) → concepts (35m) → activity (5m) → quiz with answers (5m) →
> real-life application (3m) → summary (2m). Every confusable set → a §7A comparison table; every
> X-vs-not-X idea → a concrete-example table (≥6 rows + consequence/benefit column).

> ⚠️ **Exam-alignment note:** no IT 242 past paper in the repo. 🎯 answers are written from the syllabus
> wording + Valacich & George 9e ch 8. Replace with real-paper phrasing if a TU/BIM IT 242 paper surfaces.

---

## §0. SYLLABUS ↔ SOURCE MAPPING

Sources: **VG** = Valacich & George, *Modern Systems Analysis and Design* 9e, ch 8 "Structuring System Data
Requirements" (lead text) · **DWR** = Dennis/Wixom/Roth *SAD* 7e (data modelling chapter) · **IT 220** =
our own DBMS course, `fourth/Unit2_material.md`, `fourth/Unit2b_material.md` (Chen notation — reused for framing only).

| # | Syllabus topic (part B) | Primary source | Secondary | Gap / decision |
|---|---|---|---|---|
| 1 | **Conceptual Data Modeling** | VG ch8 (definition; process; deliverables; data modelling across the SDLC) | DWR | Add conceptual → logical → physical ladder; DFD (process) vs E-R (data) contrast as a spaced callback to part A |
| 2 | **Gathering Information for Conceptual Data Modeling** | VG ch8 (top-down vs bottom-up; requirements questions table) | DWR (document analysis) | Turn VG's question list into a table of SIS questions; show real college documents (receipt, admission form, marksheet) as bottom-up sources |
| 3 | **Introduction to E-R Modeling** | VG ch8 (entity type vs instance; naming/defining; attributes; candidate keys & identifiers; multivalued & composite; derived) | IT 220 U2 (Chen) | Use VG crow's-foot box notation: identifier underlined, (composite), {multivalued}, [derived]; Chen only as a side-by-side equivalence |
| 4 | **Conceptual Data Modeling and the E-R Model** | VG ch8 (relationships; degree unary/binary/ternary; cardinality min/max; associative entities & when to use them) | IT 220 U2b | Six-relationship cardinality solved problem; M:N → ENROLMENT; unary prerequisite; ternary MARKS; full SIS walk-through |
| 5 | **Representing Supertypes and Subtypes** | VG ch8 (supertype/subtype; total vs partial specialisation; disjoint vs overlap; subtype discriminator) | IT 220 U2b (EER in Chen) | 2×2 constraint grid with college examples; PERSON → STUDENT/TEACHER/STAFF solved |
| 6 | **Business Rules** | VG ch8 (entity integrity, referential integrity, domains, triggering operations; characteristics of good rules) | — | FEE_INVOICE/PAYMENT domain table + triggering-operation table built from the case-bible rules |
| 7 | **Packaged Conceptual Data Models** | VG ch8 (universal vs industry-specific models; benefits; adapting) | — | Universal → higher-ed → Model College mapping; capstone SIS ERD |

**DECISIONS (defaults chosen — tell me to change):**
- **Notation:** crow's foot in VG style throughout. Inner end symbol = maximum, outer = minimum. Associative entity = teal box with rounded corners. Supertype/subtype: circle with **d**/**o**, **double line = total**. Chen shown once (S24) as an equivalence table + picture.
- **Conceptual model shows NO foreign keys and NO data types** (case-bible lists like `STUDENT(..., programme_code)` are the Unit 6 relational view). Said explicitly on slides.
- **GUARDIAN** kept as STUDENT 1:M GUARDIAN (`relation` lives on GUARDIAN, as in the case bible). Sibling-sharing (M:N) is raised as a trap/discussion, not modelled.
- **Ternary** = MARKS(student, course, exam_type, marks) — exactly the case-bible MARKS. This needs a small reference entity **EXAM_TYPE** (exam_type, name, weight) — an ADDITION to the case-bible entity list; Units 6/8 should adopt it.
- **TEACHER relationships** (not in the case bible): TEACHER teaches COURSE (1:M, one course teacher per course) and TEACHER coordinates PROGRAMME (1:1, optional for teacher). Flag for Units 6/8.
- **PROGRAMME offers COURSE** 1:M (each course code belongs to one programme's curriculum).
- **COURSE prerequisite** = unary M:N; stays a relationship in the capstone (no attributes); shown as associative entity PREREQUISITE(min_grade) when it gains an attribute.
- **PERSON supertype** (S26) is a teaching example of total + overlap; the capstone keeps STUDENT and TEACHER as separate entities (as in the case bible). PAYMENT → CASH/ONLINE/BANK subtypes (total, disjoint, discriminator `method`) is a second example.

**Final SIS model (capstone, S27)** — 11 entity types incl. 2 associative:
| Relationship | Cardinality (A side … B side) |
|---|---|
| TEACHER coordinates PROGRAMME | teacher 0..1 programme · programme exactly 1 teacher (1:1) |
| TEACHER teaches COURSE | teacher 0..many courses · course exactly 1 teacher |
| PROGRAMME offers COURSE | programme 1..many courses · course exactly 1 programme |
| PROGRAMME enrols STUDENT | programme 0..many students · student exactly 1 programme |
| STUDENT has GUARDIAN | student 1..many guardians · guardian exactly 1 student |
| STUDENT takes COURSE (via ENROLMENT) | student 0..many enrolments · course 0..many enrolments · each enrolment exactly 1 student & 1 course |
| COURSE is prerequisite for COURSE | 0..many each way (unary M:N) |
| STUDENT is billed FEE_INVOICE | student 0..many · invoice exactly 1 student |
| FEE_INVOICE settled by PAYMENT | invoice 0..many payments (instalments) · payment exactly 1 invoice |
| STUDENT submits EXAM_FORM | student 0..many · form exactly 1 student |
| MARKS (ternary STUDENT–COURSE–EXAM_TYPE) | each parent 0..many MARKS · each MARKS exactly 1 of each |

---

## Unit 5b learning outcomes
1. Explain what conceptual data modelling is, where it sits in the SDLC and what it delivers; gather data requirements top-down and bottom-up (S22).
2. Identify entity types vs instances, name/define them, and classify attributes (identifier, composite, multivalued, derived, optional) (S23).
3. Model relationships with the correct degree and min/max cardinality in crow's-foot notation, and read them both ways (S24).
4. Use associative entities to resolve M:N, unary and ternary relationships, and draw the SIS academic model (S25).
5. Model supertypes/subtypes with completeness & disjointness constraints and a discriminator; write business rules (integrity, domains, triggering operations) (S26).
6. Explain packaged (universal / industry) data models and produce a full conceptual E-R diagram for the SIS (S27).

---

## S22 — Conceptual data modelling & gathering information
**Hook:** the admission clerk, accountant and exam section each keep "the student" — three spellings of one girl's name, three phone numbers. Which one is the truth? A data model decides that BEFORE code.
**Concepts:** (1) conceptual data model — what & why (data vs process view, callback to part A DFDs) · (2) the modelling process & deliverables across the SDLC (enterprise model → conceptual E-R → logical → physical; E-R diagram + repository entries) · (3) top-down vs bottom-up gathering · (4) the requirements questions to ask.
**§7A:** conceptual vs logical vs physical · DFD vs E-R · SDLC phase × data-modelling deliverable · top-down vs bottom-up · college documents → what they reveal (≥6) · question category × SIS question × model element.
**Visual:** `s22_modeling_levels`, `s22_topdown_bottomup`. · **Misconception:** "the data model = the database tables".

## S23 — E-R basics: entities, attributes, identifiers
**Hook:** "Is 'eSewa' an entity? Is 'fee receipt'? Is 'Model College'?"
**Concepts:** (1) E-R model, entity type vs instance, naming/defining (+ what is NOT an entity) · (2) attributes & the kinds (required/optional, simple/composite, single/multivalued, stored/derived) · (3) candidate keys & choosing the identifier (stable, never null, not intelligent, surrogate for long composite) · (4) multivalued attribute vs separate entity.
**§7A:** type vs instance · "is it an entity?" (≥8 rows) · attribute kinds comparison · candidate identifiers for STUDENT evaluated · attribute-or-entity decision table.
**Solved:** classify attributes; narrative → entities/attributes/relationships (first-cut ERD `s23_narrative_erd`).
**Visual:** `s23_entity_instance`, `s23_attribute_kinds`.

## S24 — Relationships: degree & cardinality
**Hook:** "Can a student belong to two programmes? Can a course have no students? The answers are lines and symbols."
**Concepts:** (1) relationship type & instance, naming, reading both ways · (2) degree — unary/binary/ternary · (3) cardinality min & max; crow's-foot symbols; Chen equivalent · (4) from business sentence to cardinality.
**§7A:** degree comparison · min vs max · crow's foot vs Chen symbols · 1:1 / 1:M / M:N examples (≥6) · sentence → cardinality.
**Solved:** six college relationships (`s24_six_relationships`). **Visual:** `s24_crowsfoot_symbols`, `s24_degree`, `s24_cardinality_read`, `s24_chen_vs_crowsfoot`.

## S25 — Associative entities & the SIS walk-through
**Concepts:** (1) attributes on relationships → associative entity; when to convert (VG 4 conditions) · (2) cardinality flips when resolving M:N · (3) unary & ternary in practice (ternary ≠ three binaries).
**§7A:** relationship-with-attribute vs associative entity · when-to-use decision table (≥6) · ternary vs three binaries.
**Solved:** STUDENT–COURSE → ENROLMENT (`s25_mn_resolve`); unary prerequisite (`s25_unary_prereq`); ternary MARKS (`s25_ternary_marks`); SIS academic walk-through (`s25_sis_academic`).

## S26 — Supertypes/subtypes & business rules
**Concepts:** (1) supertype/subtype — when to use · (2) completeness (total/partial) & disjointness (disjoint/overlap), discriminator · (3) business rules & good-rule characteristics · (4) entity integrity, referential integrity, domains, triggering operations.
**§7A:** total vs partial · disjoint vs overlap · 2×2 examples (≥6) · rule types · FEE/PAYMENT domain table · triggering-operation table.
**Solved:** PERSON → STUDENT/TEACHER/STAFF (`s26_person_hierarchy`); business rules & domains for FEE_INVOICE/PAYMENT (`s26_integrity`).
**Visual:** `s26_payment_subtypes`, `s26_constraint_grid`.

## S27 — Packaged conceptual data models + capstone
**Concepts:** (1) packaged data models — universal vs industry-specific; benefits & cautions · (2) adapting a packaged model · (3) quality-checking an ERD.
**§7A:** universal vs industry · from-scratch vs packaged · universal → SIS mapping · ERD review checklist.
**Capstone solved problem:** full SIS E-R (`s27_sis_erd_overview`, `s27_sis_erd_finance`).

## End-of-unit
Cheat sheet · glossary · consolidated quiz (Section A 12 MCQs + B–D).
