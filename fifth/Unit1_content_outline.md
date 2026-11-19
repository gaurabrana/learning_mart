# Unit 1 — Systems Development Environment · Content Outline

**IT 242 Software Design and Development · 6 LHs → 6 sessions (S1–S6) · 50 min each**
This is the *content map* — what fills each slot before the full material + slides are generated.
The **syllabus is the backbone** (`course.txt`). There are **no instructor lecture PDFs for IT 242**, so
§0 maps each syllabus topic to the **prescribed textbooks** instead of old slides.
Local examples use Nepal / South Asia.

> Template per session (from the standard): Opening hook (5m) → Content (35m) → Activity (5m) →
> Check for understanding (5m) → Real-life application (3m) → Summary (2m).
> Every concept → understand + apply pair; every confusable set → a §7A depth table.

> ⚠️ **Exam-alignment note:** no IT 242 past paper is in the repo. 🎯 answers are written from the
> syllabus wording + the textbooks (Valacich & George is the lead text). Replace with real-paper
> phrasing if a TU/BIM IT 242 paper surfaces.

---

## §0. SYLLABUS ↔ SOURCE MAPPING

Sources: **VG** = Valacich & George, *Modern Systems Analysis and Design* 9e (lead text) · **SOM** =
Sommerville, *Software Engineering* 10e · **DWT** = Dennis/Wixom/Tegarden, *SAD — An OO Approach with UML* 5e ·
**DWR** = Dennis/Wixom/Roth, *SAD* 7e.

| # | Syllabus topic | Primary source | Secondary | Gap / decision |
|---|---|---|---|---|
| 1 | **Introduction** | VG ch1 (IS, analysts, SAD) | SOM ch1 (software, professional SE, failures) | Add *why systematic development* — failure cases (global + Nepal-style) |
| 2 | **Modern approach to SAD** | VG ch1 (evolution; data- vs process-orientation; application independence) | DWR ch1 (structured / RAD / agile families) | Turn the "evolution" prose into a timeline + comparison table |
| 3 | **Developing IS and the SDLC** | VG ch1 (4-phase SDLC: Planning · Analysis · Design · Implementation & Maintenance) | DWR ch1 (deliverables) | Phase × activity × deliverable table; keep VG's 4-phase model as the course spine (Units 4–7 follow it) |
| 4 | **Heart of the systems development process** | VG ch1 (analysis ↔ design iterate; planning/implementation at the edges) | — | Diagram; explain "the heart" = analysis–design loop, not a straight line |
| 5 | **Waterfall SDLC** | VG ch1 (traditional waterfall + its problems) | SOM ch2.1.1 (plan-driven; when appropriate) | Cost-of-change table; "when waterfall is RIGHT" table (not just bashing it) |
| 6 | **Prototyping** | SOM ch2.3.1 | VG ch1/ch6 (prototyping as requirements method) | Throwaway vs evolutionary comparison |
| 7 | **Spiral development** | SOM ch2 (Boehm spiral, risk-driven) | DWR | 4-quadrant diagram + a worked loop-by-loop example |
| 8 | **Agile methodologies** | VG ch1 (agile, XP); SOM ch3 (manifesto, XP, Scrum) | DWT ch1 | Manifesto + Scrum + XP; master comparison of all models + a "pick the model" decision aid |

**➕ BONUS (beyond the literal syllabus, folded in because later units need it):**
- **Systems analyst role & skills** (VG ch1) — the course's "you".
- **CASE tools** (VG ch1) — previews Unit 2's PM software & the lab's drawing tools.
- **Running case:** *Model College — Student Information System (SIS)* (**fictional**). The lab
  asks students to write an analysis + design report for a real organisation; one running case across
  Units 1–8 models that report. Unit 1 uses it to show how each SDLC model would build the same system.

**DECISIONS (defaults chosen — tell me to change):**
- **6 sessions** (1 per LH), S1–S6. Unit numbering follows the official syllabus (1, 2, 4, 5, …; no Unit 3).
- **VG's 4-phase SDLC** is the course spine (Planning → Analysis → Design → Implementation & Maintenance)
  because Units 4–7 are literally named after those phases.
- **Agile depth:** manifesto + Scrum + XP basics only. No full Scrum certification-level detail.
- **Procedural content:** Unit 1 is conceptual, so solved problems are "choose and justify the model"
  scenarios (capstone in S6), not calculations.

---

## Unit 1 learning outcomes
1. Explain what an **information system** is, why software must be developed **systematically**, and the role of the **systems analyst** (S1).
2. Describe the **modern approach** to SAD — its evolution and **process- vs data-oriented** approaches (S2).
3. Name the **SDLC phases**, their activities and deliverables, and explain why **analysis ↔ design** is the heart of development (S3).
4. Explain the **waterfall** model, its strengths, its problems, and when it is still the right choice (S4).
5. Explain **prototyping** (throwaway vs evolutionary) and the risk-driven **spiral** model (S5).
6. Explain **agile** values and practices (Scrum, XP), compare all models, and **choose a model** for a given project (S6).

---

## S1 — Introduction: Information Systems, Software & the Systems Analyst
**Hook:** "The day SEE results come out, the results site crashes. A cooperative's new software loses a month of deposits. Nobody planned to fail — they just didn't develop systematically."
**Concepts:**
1. **Information system** — people, procedures, data, software, hardware, networks working together; IS vs IT.
2. **Software & why it's hard** — invisible, changeable, complex; the "software crisis"; failure causes (unclear requirements, poor planning, no testing). Why *systematic* development.
3. **Systems analysis & design (SAD)** — the organised process of understanding a business problem and designing an IS to solve it.
4. **The systems analyst** — the bridge between business and technical people; skills (analytical, technical, management, interpersonal).
**§7A:** IS components × [what · SIS example]; failure-cause table (≥6 cases: cause → consequence → which practice prevents it); analyst skills × example task.
**Visual:** IS components wheel. · **Misconception:** "Software development = coding."

## S2 — The Modern Approach to Systems Analysis & Design
**Hook:** "In the 1970s a bank wrote every program from scratch with its own copy of the customer list. Today it assembles cloud services that share one database. What changed?"
**Concepts:**
1. **Evolution** — 1950s efficiency/coding → 1970s structured methods → 1980s PCs/CASE → 1990s client/server, ERP, internet → 2000s+ web, cloud, mobile, agile, components/APIs.
2. **Process-oriented vs data-oriented approach** — focus on what the system does vs on the data it holds; **application independence** (one shared database, many programs).
3. **Modern practice** — component/service reuse, teams, CASE & modelling tools, buy-vs-build.
**§7A:** evolution timeline table; process- vs data-oriented comparison; "separate files vs shared database" consequence table (redundancy, inconsistency).
**Visual:** timeline; separate-files vs shared-database picture. · **Misconception:** "Modern = everything is coded new."

## S3 — Developing IS: the SDLC & the Heart of the Process
**Hook:** "Building a house: you don't pour concrete before the plan, or plan before you know who'll live there. Software has the same order — the SDLC."
**Concepts:**
1. **SDLC** — definition; VG's **4 phases**: Planning, Analysis, Design, Implementation & Maintenance; each with activities + a deliverable.
2. **Phase deliverables** — baseline project plan, system requirements/models, design specs, working system + docs.
3. **The heart of the process** — analysis and design iterate continuously (a loop, not a ladder); planning feeds in, implementation draws out.
4. **SDLC is a family** — waterfall, prototyping, spiral, agile are different *paths through the same phases*.
**§7A:** phase × [key question · activities · deliverable · SIS example]; "which phase is this?" classification (≥6 tasks).
**Visual:** SDLC cycle; heart-of-process loop. · **Misconception:** "Maintenance is a small final step" (it's most of a system's lifetime cost).

## S4 — The Waterfall SDLC
**Hook:** "TU's exam section asks for a results system. The team writes 80 pages of requirements, signs them, codes for 8 months — and on demo day the controller says 'where's re-totaling?'"
**Concepts:**
1. **Waterfall** — sequential phases, each finished & signed off before the next; documentation-driven.
2. **Problems** — requirements frozen early, late feedback, costly to change, users see nothing until the end.
3. **Cost of change** — an error found later costs far more to fix.
4. **When waterfall is right** — stable, well-understood, regulated, safety-critical, contract-bound projects.
**§7A:** stage × [input · output · sign-off]; cost-of-change table; "waterfall fits / doesn't fit" examples (≥6 Nepal projects + reason).
**Visual:** waterfall cascade; cost-of-change curve. · **Solved problem:** is waterfall right for these 3 projects? · **Misconception:** "Waterfall is always wrong."

## S5 — Prototyping & Spiral Development
**Hook:** "Ask a shopkeeper to describe the billing screen they want — they can't. Show them one — they instantly say what's wrong."
**Concepts:**
1. **Prototyping** — build a quick working model, get feedback, refine; uncovers real requirements.
2. **Throwaway vs evolutionary** prototyping.
3. **Spiral (Boehm)** — repeated loops through 4 quadrants: objectives → **risk analysis** → develop & test → plan next; risk drives each loop.
4. Risks & limits of both (prototype taken as final; spiral needs risk expertise, overhead).
**§7A:** throwaway vs evolutionary comparison; prototype-fits examples; spiral loop-by-loop worked table for the SIS; risk × mitigation table.
**Visual:** prototyping cycle; spiral 4-quadrant diagram. · **Misconception:** "A prototype is the first version of the product."

## S6 — Agile Methodologies (+ choosing a model)
**Hook:** "Khalti didn't ship one giant release — new features arrive every few weeks, shaped by what users did with the last one."
**Concepts:**
1. **Agile Manifesto** — 4 values (+ key principles): individuals & interactions, working software, customer collaboration, responding to change.
2. **Scrum** — roles (PO, Scrum Master, team), artifacts (product backlog, sprint backlog, increment), events (sprint, planning, daily scrum, review, retro).
3. **XP** — pair programming, TDD, continuous integration, small releases, refactoring, on-site customer.
4. **Plan-driven vs agile** and **choosing a model** — decision aid.
**§7A:** 4 values × [over · meaning · Nepal example]; Scrum roles/artifacts/events; XP practices × benefit; **master comparison** waterfall/prototyping/spiral/agile; plan-driven vs agile.
**Visual:** Scrum sprint cycle. · **Capstone solved problem:** pick & justify a model for 4 projects. · **Misconception:** "Agile = no planning, no documentation."

---

## End-of-unit
Cheat sheet · glossary · consolidated quiz (12 MCQs + short/applied/discussion).
