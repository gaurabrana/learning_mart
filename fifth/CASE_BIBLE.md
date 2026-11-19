# IT 242 running case — Model College SIS (FICTIONAL) · the "model college"

**User instruction (2026-11-19): use the model college EVERYWHERE.** Every unit's concepts, 🌍 examples,
solved problems, activities and diagrams are built on this one case wherever it fits. Other Nepal examples
(eSewa, Khalti, NRB, banks, cooperatives, hospitals, Daraz…) may appear as secondary rows in tables.
Keep these facts consistent across all units:

## Organisation
- **Name: "Model College"** (user instruction 2026-11-19 — never "Gandaki Valley College"). Lakeside Road, Pokhara (fictional). TU-affiliated. ~1,800 students in BIM, BBA, BBS.
- People: Principal (sponsor), IT coordinator (Product Owner / main contact), admission clerk, accountant,
  exam section chief, teachers, students, parents/guardians. Campus IT officer.
- Today (as-is): admission in a paper register; fees in Excel; marks in separate Excel sheets per department;
  notices on a board + Facebook page. Pain: same student typed 3×, dues found only at exam-form time, result-day chaos.

## The system (to-be): Student Information System (SIS)
- Modules: Admission · Fees (cash + eSewa/Khalti) · Exam forms · Marks & Results · Notices/SMS · Parent portal.
- Built (outsourced) by a Pokhara software firm, "Fewa Tech" (fictional), with Scrum: IT coordinator = Product
  Owner, senior dev = Scrum Master, 4 developers + 1 tester. Web app (Laravel/PHP) + MySQL.
- Money (use these numbers in Unit 4 economic feasibility; Unit 2 budgets must agree):
  development cost NPR 28,00,000 (one-time); annual operating cost NPR 4,00,000; annual tangible benefit
  NPR 12,00,000 (clerk overtime saved, fee leakage recovered, printing/paper saved); 5-year life; discount rate 10%.
- Schedule: ~9 months, start Shrawan 2083 (mid-July 2026), go-live before next admission season.

## Data (entities — Unit 5b E-R, Unit 6 normalization/relations, Unit 8 classes)
STUDENT(student_id, name, dob, phone, address, programme_code) · PROGRAMME(programme_code, name, years) ·
COURSE(course_code, title, credit, semester) · ENROLMENT(student_id, course_code, semester, year) ·
GUARDIAN(guardian_id, name, phone, relation) — a student may have more than one guardian ·
TEACHER(teacher_id, name, department) · FEE_INVOICE(invoice_no, student_id, semester, amount, due_date) ·
PAYMENT(payment_id, invoice_no, amount, method[cash/eSewa/Khalti/bank], paid_on) ·
EXAM_FORM(form_id, student_id, semester, status) · MARKS(student_id, course_code, exam_type, marks).
Rules: dues must be zero before an exam form is accepted; scholarships reduce invoice amounts; back-paper
students pay a separate fee; late fee NPR 50/day after due date, max NPR 1,000; receipts show BS dates.

## Session numbering (images are named s{N}_*.png in the shared fifth/images/ — never reuse a number)
U1 S1–S6 · U2 S7–S10 · U4 S11–S15 · U5 (deck 5) S16–S21 · U5 (deck 5b) S22–S27 · U6 S28–S35 · U7 S36–S40 · U8 S41–S48
(Official syllabus has no Unit 3; units total 48 LHs.)

## Data-model decisions locked by Unit 5b (E-R) — Units 6 and 8 must match
- NEW entity EXAM_TYPE(exam_type, name, weight); MARKS is a ternary associative entity of STUDENT + COURSE + EXAM_TYPE (attribute: marks).
- TEACHER teaches COURSE (1:M — one teacher per course); TEACHER coordinates PROGRAMME (1:1, optional).
- PROGRAMME offers COURSE (1:M); PROGRAMME enrols STUDENT (1:M); STUDENT has GUARDIAN (1:M, mandatory ≥1).
- STUDENT–COURSE M:N resolved by associative ENROLMENT(semester, year).
- COURSE prerequisite = unary M:N → PREREQUISITE(min_grade).
- STUDENT 1:M FEE_INVOICE 1:M PAYMENT; STUDENT 1:M EXAM_FORM.
- Supertypes PERSON→STUDENT/TEACHER/STAFF and PAYMENT→CASH/ONLINE/BANK are teaching illustrations; the base SIS model keeps STUDENT/TEACHER as plain entities.
