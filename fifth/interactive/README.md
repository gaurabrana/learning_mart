# IT 242 — interactive teaching decks

One offline HTML file per 50-minute session: few words, stick-figure stories, guess-then-reveal, polls,
sorting games, timers, and a hidden **teacher panel** with everything you must say. The full `.pptx` /
`UnitN_material.md` stays the students' **handout**.

## Teaching with a deck
Double-click e.g. `IT242_U1_S1.html` (Chrome/Edge/Firefox, works offline) → press **F**.

| Key | Does |
|---|---|
| → / Space / click / clicker | next step (each click reveals one thing) |
| ← | back |
| **P** | **presenter window** for your laptop: the script for this click, next click, must-cover checklist, clock, back/next buttons. Drag the slides window to the projector and press F there |
| **T** | teacher panel: must-say points (tap to tick) + planned vs actual time; last slide lists unticked points |
| G | overview — jump to any slide |
| A | autoplay the current story scene |
| F | fullscreen |

Polls/tallies: tap an option once per raised hand (Shift-tap undoes). Printable teacher script (every click) + checklist: `IT242_U1_S1_cues.html`.

**Upgrade an existing deck** (add teacher scripts + animated diagrams): `python3 tools/make_prompt.py S2 --upgrade`,
paste into the chatbot, save the reply over `u1_s2.js`, build. Do **S1 first** — it is the example the chatbot copies for every new session.

---

## Making a new session yourself (no Claude needed — any free chatbot works)

**1. Make the prompt** (one command — it finds the session, adds the instructions + example, and copies
everything to the clipboard). In Terminal:
```
cd ~/Documents/2083_SEM/fifth/interactive
python3 tools/make_prompt.py S7
```
(Sessions are numbered S1–S48 across the course — see the table below. The same text is saved in
`prompts/prompt_S7.txt` if the clipboard doesn't work, e.g. on Windows.)

**Merging sessions into one class** — join them with `+` (same unit only):
```
python3 tools/make_prompt.py S9+S10              # both in ONE 50-min class (condensed) → u2_s9-10.js
python3 tools/make_prompt.py S9+S10 --min 100    # double period, full content        → u2_s9-10.js
```
The command prints the file name to save as; the deck builds as `IT242_U2_S9-10.html`.

**2. Ask a chatbot** (ChatGPT, Gemini, Claude.ai free — use its best/"thinking" model): paste (Cmd-V) and send.
   If the reply is cut off, say *"continue exactly where you stopped"* and join the pieces.

**3. Save the reply** as `u2_s7.js` in this folder (name = `u<unit>_s<session>.js`; Unit 5b → `u5b_s22.js`;
merged → `u2_s9-10.js` — step 1 prints the exact name).

**4. Build:**
```
python3 build_interactive.py u2_s7
```
The checker runs first. `✖` lines are errors — paste them back to the chatbot ("fix these errors and
send the whole file again") or fix them by hand. `⚠` lines are advice; the deck still builds.
Two script errors keep the presenter window in step with the slides: *"script has X lines but the slide
has Y clicks"* and *"script runs ONE CLICK EARLY"* (a line explains something before the click that shows
it). Fix: `python3 tools/make_prompt.py S7 --upgrade` → chatbot → save → build again.
Output — two copies every time:
- **Teacher (you):** `IT242_U2_S7.html` + `IT242_U2_S7_cues.html` — scripts, P presenter, T panel.
- **Students:** `student/IT242_U2_S7.html` — same slides, but the scripts and must-say notes are removed from
  the file and P/T do nothing. `student/IT242_Unit2_interactive.zip` is refreshed with every student deck of
  the unit so far — **share that zip**, never the teacher files.

**5. Check it:** open the HTML, click through every slide once, and read the T panel against the
material. Chatbots sometimes invent numbers — the material file is always right. Small fixes: edit the
`.js` in VS Code (text is between quotes) and run step 4 again.

**Tips for better results:** ask the chatbot for "more scenes" or "fewer words" in a follow-up; if a
scene's people overlap, spread their `x` values ≥ 200 apart; long bubbles → shorten to ≤ 34 characters.

### Videos (optional)
One-time setup: `cd tools && npm install` (needs Node.js; ffmpeg: `brew install ffmpeg`).
```
cd tools
node record_video.js ../IT242_U1_S1.html 24            # one scene  → videos/IT242_U1_S1_slide24.mp4
node record_video.js ../IT242_U1_S1.html 2 4 hook      # slides 2–4 → videos/IT242_U1_S1_hook.mp4
```
Silent, captioned, ~30 s, < 1 MB — good for the class group.

### Session map (file name → material)
| Unit | Sessions | Material file |
|---|---|---|
| 1 | S1–S6 | `Unit1_material.md` |
| 2 | S7–S10 | `Unit2_material.md` |
| 4 | S11–S15 | `Unit4_material.md` |
| 5 | S16–S21 | `Unit5_material.md` |
| 5b | S22–S27 | `Unit5b_material.md` |
| 6 | S28–S35 | `Unit6_material.md` |
| 7 | S36–S40 | `Unit7_material.md` |
| 8 | S41–S48 | `Unit8_material.md` |

Diagrams for `image` slides are in `../images/` (built into the deck automatically).

### Files
`engine.js` / `engine.css` = the shared player (change once → rebuild all with `build_interactive.py`) ·
`u*_s*.js` = one session's content · `PROMPT.md` = chatbot instructions · `tools/` = checker, extractor,
video recorder. Slide types: title, big, scene, reveal, cards, sort, poll, tally, timer, flow, orbit,
myth, exam, table, image (full field list in `PROMPT.md`).
