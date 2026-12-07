You are making an INTERACTIVE TEACHING DECK for one 50-minute university lecture (IT 242 Software Design
and Development, BIM 5th semester, Nepal). The output is ONE JavaScript file that a ready-made engine turns
into an animated, clickable classroom presentation. I will paste:
  (1) this instruction,  (2) an EXAMPLE file (u1_s1.js) that shows the exact format and style,
  (3) the SESSION MATERIAL — the source of truth for every fact.

## What the deck is for
The teacher projects it in class. Students must NOT read paragraphs. Every slide = ONE idea, very few words,
and something to look at or do. All the detail the teacher must say goes into each slide's `say` list (a
hidden teacher panel), NOT on the slide face.

## Hard rules
1. Facts, numbers, names, definitions and examples come ONLY from the session material. Do not invent
   statistics. The running case is the fictional "Model College" Student Information System (SIS).
2. On-screen text: headline ≤ 10 words; card/item text ≤ 12 words; speech bubbles ≤ 34 characters;
   scene captions ≤ 70 characters.
3. `say` must contain, across the slides, EVERY definition (word for word), every key point, every
   misconception + correction and every worked-example step from the material — the teacher reads these.
   2–6 short bullets per slide. Exam answers already on an `exam` card need not be repeated in `say`.
   This is how the teacher never misses information.
3a. SCRIPT — the teacher's spoken explanation (REQUIRED on every slide; this is the most important field).
   `script` is an array with EXACTLY one entry per click (see "Click counts"). Entry 1 is said when the
   slide appears; each next entry is said after the next click.
   ⚠ TIMING — the #1 mistake: each entry talks ONLY about what is ALREADY ON THE SCREEN at that moment,
   never about what the next click will show. The teacher reads entry k while the class looks at the
   thing that click k just revealed. Use the table "What is on screen at each entry" below.
   WRONG (one click early — entry 1 explains item 1 while the screen shows only the question):
     script:['First, the sequence is strict…', 'Second, documents are frozen…', …]
   RIGHT: script:['Ask: what makes waterfall more than a list of phases? Take two answers.',
                  'First — strict sequence: …', 'Second — frozen documents: …', …]
   ⚠ ONE ITEM PER ENTRY — the #2 mistake: never explain two rows/items/beats in one entry and then pad the
   end of the array to reach the click count. A table with 6 rows has 7 entries: an intro, then row 1, row 2 …
   row 6, each in its own entry. NEVER write filler such as "This row: … Explain how it supports the
   comparison", "TODO", "…", or the same sentence twice — the build REJECTS those. If you have more to say
   about a later item, say it in that item's own entry.
   The punch/note entry must not just repeat the slide text — add the WHY or an example in one sentence. The teacher reads it from a presenter
   window while teaching, so write it as natural spoken English to the class — the teacher should be able
   to teach the whole session from the scripts alone, without opening the material.
   Each entry must TEACH, not just say "ask" or "reveal":
   - When a concept appears: explain it in plain words (2–5 sentences): what it is, WHY it matters, and a
     Model College / Nepal example from the material. Include the definition the way you would say it aloud.
   - When students must answer (poll, sort, cards, myth): first the question to ask and how long to wait,
     then on the reveal click the answer AND the reason, plus the common wrong answer if the material gives one.
   - In scenes: narrate the story as a storyteller, then draw out the lesson on the last beat.
   - Link back to earlier slides or forward to later units where the material does.
   ⚠ The EXAMPLE FILE was written before scripts existed and has no `script` fields — you MUST still add a
   `script` to every slide.
   Example (a `reveal` slide with 3 items + punch = 5 clicks):
   ```js
   script:[
    'Model College bought a working SIS app. Three months later the fees are still in Excel. Why? Talk to your neighbour for 30 seconds.',
    'First reason: the accountant was never trained. That is the PEOPLE part of a system. Software nobody can use is just an expensive screen saver.',
    'Second: nobody decided the app — not Excel — is the official record. That is a PROCEDURE: a rule about how the work is done.',
    'Third: the old student data was never imported, so the app was empty. DATA is the third human-side component.',
    'So the software worked perfectly — but the information system did not exist yet. Remember: buying software is not the same as having a system.']
   ```

4. Structure (`min` values must add up to 48–50 — if the material's own timings add up to less, scale the
   concepts up proportionally):
   title → hook (1–3 stick-figure `scene`s or a `tally`/`poll`) → agenda (`reveal`, cols:4) →
   each concept (3–7 slides: a story or guess first, then the idea, then an interaction, then `myth`,
   then one `exam` card with the material's 🎯 exam-ready answer) → activity (`timer`) → 3 `poll`s from the
   material's quiz + 1 discussion (`big`) → real-life (`big`) → summary (`reveal` with `punch` = next session).
5. Build hook scenes from the material's "Deliver" story and local examples — that is expected.
   Vary the slide types. Every concept must have at least one of: scene, sort, cards, poll, tally.
   Use a stick-figure `scene` for any story, role, conversation, misunderstanding or before/after.
6. DIAGRAMS: prefer ANIMATED diagrams. When the material describes a cycle of phases → `cycle`. When it
   describes boxes and arrows (process loop, data flow, network, who-talks-to-whom) → `diagram`.
   Use a static `image` (`src:'../images/<file>.png'`, named in the material as `🖼️ Visual: …`) only for
   things too detailed to rebuild (Gantt charts, full E-R diagrams, screenshots, big tables).
7. Depth tables in the material → turn into `cards` (guess → flip), `sort`, `table` (≤ 7 rows,
   ≤ 3 columns, short cells) or `reveal`. Do not paste whole tables.
8. Output ONLY the JavaScript file, nothing before or after, in one code block (if your tool writes files,
   write the code without the fences). Escape apostrophes inside
   single-quoted strings as \' . Use **bold** or <b>bold</b> for emphasis.

## File skeleton (copy exactly)
```js
/* IT 242 · Unit <U> · S<N> — <session title> (50 min). Source: ../Unit<U>_material.md (S<N>). */
const C=window.COL||{navy:'#0C2B4A',blue:'#185FA5',teal:'#0F6E56',amber:'#854F0B',coral:'#993C1D',green:'#1E8E3E',purple:'#5B3FA0'};
window.DECK={meta:{id:'it242-u<U>-s<N>',title:'IT 242 · U<U> S<N> — <short catchy title>',
  short:'IT 242 · Unit <U> · S<N>',sub:'<session title> · 50 min'},
slides:[
  ...slides...
]};
```

## Slide types (every slide may have: title, chap (chip text), cc ('c1'..'c5' chip colour), min, say[])
- `title`  {kicker, title, sub, emoji}
- `big`    {emoji, lines:['text', {t:'smaller line', small:true}], reveal:true} — one big statement / question
- `reveal` {q, items:[{e:'emoji', t:'text', s:'subtext', c:C.coral}], cols:3, punch:'final line'} — one item per click
- `cards`  {cols:4, cards:[{e, f:'front (question/symptom)', b:'back (answer)', s:'small note'}], punch} — ≤ 8 cards; students guess, teacher flips
- `sort`   {q, ask:'WHAT or HOW? 🤔', bins:[{id:'a',t:'🔍 Bin name',c:'#854F0B'},{id:'b',...}], items:[{t:'thing', bin:'a', w:'why (optional)'}]} — 2–3 bins, 5–8 items; class shouts, click flies item into its bin
- `poll`   {q, opts:['A text','B text','C text','D text'], ans:0-3 (0 = A), why:'explanation'} — 2 to 4 options
- `tally`  {q, opts:[{e,t}]} — teacher counts raised hands
- `timer`  {secs:120, label, task:[{e,t},...]} — pair/group activity, ≤ 4 task lines
- `flow`   {steps:[{e,t,s}], hi:<index to highlight at end>, note:'line after', loop:'text for a return arrow'} — processes, phases, sequences (≤ 6 steps)
- `orbit`  {center, r:205, items:[{e,t,g:'groupId'}], groups:{groupId:{t:'label',c:'#185FA5'}}, final:'line'} — parts of a whole (4–8 items)
- `myth`   {myth:'wrong belief', fact:'correction'}
- `exam`   {q:'exam question', a:'model answer with **key words** bold'}
- `table`  {head:['A','B','C'], rows:[[...],...]} — rows revealed one by one; ≤ 7 rows, ≤ 3 columns
  (the 12-word limit is for cards/items/table cells; flow `s` sub-lines may be a little longer)
- `image`  {src:'../images/file.png', cap:'caption', points:['short point',...]} — only for complex pictures
- `cycle`  {items:[{t:'1 · Planning', s:'Why build it?'},...], center:'line shown at the end', open:false}
           — 3–6 phases in a ring; boxes appear one per click, arrows draw themselves, then a dot circles.
- `diagram` boxes + animated arrows. Area is 1480 wide × 700 high; x,y = CENTRE of each box.
    {nodes:[{id:'a', x:300, y:350, w:260, h:110, t:'Title', s:'subtitle', c:'#185FA5', shape:'box'}],
     edges:[{f:'a', t:'b', label:'short label', curve:0, c:'#55606B', dash:false, both:false}],
     steps:[['a'], ['a>b','b'], ...],      // what appears at each click; an edge id is 'from>to' (or give it id:'x')
     note:'line shown at the end'}
    shapes: box, pill, circle, store (DFD data store), ext (DFD external entity), person (stick figure), note (plain text)
    — keep boxes ≥ 40 px apart; curve:-150…150 bends an arrow (two arrows between the same boxes in opposite
      directions: give both the same negative curve so they form a loop); labels ≤ 40 characters; ≤ 8 nodes.
    — A node's `s` subtitle should be ≤ 4 words. Edges not listed in steps appear when both ends are shown.

## Click counts (the `script` array must have exactly this many lines)
title 1 · big: lines.length if reveal:true, else 1 · scene: beats.length · reveal: items+1 (+1 if punch) ·
cards: cards+1 (+1 if punch) · sort: 2×items+1 · poll 2 · tally 1 · timer 1 · flow: steps+1 (+1 if hi or note) ·
orbit: items+1 (+1 if groups) (+1 if final) · myth 2 · exam 2 · table: rows+1 · image: points+1 ·
cycle: items+2 · diagram: steps.length (+1 if note)

## What is on screen at each entry (write each script entry about THIS, and nothing later)
| type | entry 1 (slide just appeared) | entry k+1 (after k clicks) | extra last entry |
|---|---|---|---|
| title | the title | — | — |
| big | reveal:true → line 1 only; else all lines | line k+1 appears | — |
| scene | beat 1 has already happened | beat k+1 just happened (narrate THAT beat only) | — |
| reveal | title + `q` only — NO items yet (ask the question) | item k just appeared | punch line (if `punch`) |
| cards | all cards face-down (ask them to guess) | card k just flipped | punch line (if `punch`) |
| sort | empty bins + the game rules | odd k: item shown, class guesses · even k: item dropped in its bin (answer + why) | — |
| poll | question + options (hands up) | the answer is marked: say answer + why | — |
| flow | title only — NO steps yet | step k just appeared | `hi` highlight, or the `note` |
| orbit | centre only | item k just appeared | groups colour (if `groups`), then `final` |
| myth | the myth only | the fact (bust it) | — |
| exam | the question only | the model answer | — |
| table | header row only — NO rows yet | row k just appeared | — |
| image | the picture only | point k just appeared | — |
| cycle | title only — NO phases yet | phase k just appeared | the moving dot + centre text (close the loop) |
| diagram | steps[0] is ALREADY shown — explain it | steps[k] just appeared | the `note` (if `note`) |
- `scene`  stick-figure story — see below

## Scenes (the most engaging slide — use them)
```js
{type:'scene', title:'…', chap:'…', cc:'c2', min:1.5, say:[…],
 actors:{
   id1:{x:220, y:520, color:C.blue, mood:'happy', pose:'stand', label:'Accountant', acc:'tie'},
   id2:{kind:'emoji', e:'🖥️', x:1200, y:470, size:150, label:'Server', hidden:true},
   id3:{kind:'text', e:'❌ big red message', x:800, y:110, size:40, color:'#C62828', hidden:true}},
 beats:[  // one click = one beat; speech bubbles clear every beat; everything else carries forward
   {cap:'Caption under the scene', do:[['say','id1','Short line!'], ['fx','id2','shake']]},
   {cap:'…', do:[['show','id2'], ['mood','id1','shocked'], ['pose','id1','facepalm'], ['move','id1',700]]}]}
```

### Vocabulary — use ONLY these exact words
- `pose` (what the BODY does): stand, wave, up (celebrate), point, pointL, shrug, facepalm, think (hand on chin),
  type, hold (+ `hold:'📱'` emoji in hand), hands (explaining, palms out), sit
- `mood` (the FACE only): happy, big (very happy), sad, neutral, shocked, angry, confused, worried
  ⚠ "think" is a POSE, not a mood. A thinking person = `pose:'think', mood:'neutral'`.
- `acc` (accessory): tie (boss/principal), glasses (analyst), cap (student), bun
- actions: say, think (thought bubble), mood, pose, move (x[,y]), show, hide, hold (emoji), sweat (true/false),
  fx (shake | bounce | pulse | spin), label, emo (change an emoji actor's emoji)
- colours: C.blue, C.teal, C.amber, C.coral, C.navy, C.purple; red text '#C62828', green text '#0F6E56'
- Use Nepali names (Sita, Ram, Hari, Gita…). 3–7 beats per scene. `auto` (ms per beat) is optional.

### Layout — the stage is 1600 × 640; you cannot see it, so follow these numbers exactly
```
 y  70 ┌──────── TOP BAND: floating text row 1 ────────┐   ← only place for floating text
 y 125 ├──────── TOP BAND: floating text row 2 ────────┤
 y 150–250       (speech bubbles appear here, above heads)
 y 255–520       PEOPLE (head ≈ 255, feet = y 520)
 y 470–520       EMOJI / PROPS on the ground (y = bottom of the emoji)
       x: 150 ──────────────── 800 ──────────────── 1450
```
1. **People**: y 520, x between 150 and 1450, at least 220 apart. Max 4 people per scene.
2. **Emoji props**: y 470–480, at least 250 from a person's x, size 90–150. Keep x ≤ 1400 when the label is
   longer than 12 characters (labels are centred and get cut off at the right edge).
3. **Floating text** (`kind:'text'`): ONLY at y 70 or y 125 — never between 130 and 470 (it would cover
   heads and speech bubbles). Max 4 text actors per scene. Size 30–40.
   - One text → x 800.  Two texts on the same row → x 430 and x 1170.
   - Two rows: row 1 at y 70, row 2 at y 125 (e.g. a 2×2 grid at x 430/1170).
   - Width ≈ characters × size × 0.55 — two texts on the same row must not overlap.
   - Exception: a short label directly above an emoji prop (y 330) is fine only if no person stands within
     300 px sideways.
4. **Speech bubbles**: ≤ 40 characters (they wrap at ~560 px). Only one or two people speak per beat.
5. **Captions**: ≤ 80 characters, one sentence.
6. Start an actor at x:1900 (off-screen) to make it walk in with `move`. `show`/`hide` may be repeated.

## Before you answer — self-check every item (the build will reject mistakes)
- [ ] Every `mood` is one of the 8 moods; every `pose` one of the 12 poses (no "think" mood).
- [ ] Every action's actor id exists in that scene's `actors`.
- [ ] Every floating text is at y 70 or y 125; no two texts on the same row overlap.
- [ ] People ≥ 220 apart, x 150–1450; long-label emoji x ≤ 1400.
- [ ] Bubbles ≤ 40 chars, captions ≤ 80 chars, on-screen card/item text ≤ 12 words.
- [ ] `poll.ans` is 0–3 and points to the right option; `sort` items use existing bin ids;
      `orbit` items use existing group ids; `image` src files are ones named in the material.
- [ ] ONE ITEM PER ENTRY: no entry covers two rows/items; no filler or repeated entries at the end of an array.
- [ ] TIMING: no script entry mentions an item/row/phase/beat before the click that shows it (entry 1 of a
      reveal/table/flow/cycle slide must not explain item 1).
- [ ] Every slide has `min`, `say` and `script`; each `script` has exactly the click count of its slide, and
      every concept slide's script EXPLAINS the idea (what, why, example) — not just "ask" / "reveal".
- [ ] The `min` values add up to 48–50.
- [ ] Apostrophes inside '…' are written \' ; the file is valid JavaScript ending with `]};`
- [ ] Every number, name and definition is from the SESSION MATERIAL.

Now write the complete file for the SESSION MATERIAL below. Aim for 28–38 slides.
