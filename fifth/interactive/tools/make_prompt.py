"""Make the full text to paste into a chatbot, and copy it to the clipboard (Mac).
   python3 tools/make_prompt.py S7             → one session:     prompts/prompt_S7.txt   → save reply as u2_s7.js
   python3 tools/make_prompt.py S9+S10         → MERGED into one 50-min class            → save reply as u2_s9-10.js
   python3 tools/make_prompt.py S9+S10 --min 100   → merged, double period (100 min)
   python3 tools/make_prompt.py S3 --upgrade   → existing deck: add/realign teacher scripts + animate diagrams
   Then paste into ChatGPT/Gemini/Claude.ai and save the reply under the name it prints."""
import pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent.parent          # fifth/interactive
args = [a for a in sys.argv[1:] if not a.startswith("--")]
if not args:
    sys.exit(__doc__)
nums = [x.upper().lstrip("S") for x in re.split(r"[+,]", args[0]) if x]
upgrade = "--upgrade" in sys.argv
mins = int(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 50

# find each session's material
parts, unit = [], None
for s in nums:
    for mat in sorted(HERE.parent.glob("Unit*_material.md")):
        m = re.search(rf"^# S{s} —.*?(?=^# S\d+ —|^# 📄|^## ✅|\Z)", mat.read_text(encoding="utf-8"), re.S | re.M)
        if m:
            u = re.match(r"Unit(\w+)_material", mat.stem).group(1)
            if unit and u != unit:
                sys.exit(f"S{s} is in Unit {u} but S{nums[0]} is in Unit {unit} — only merge sessions of the same unit")
            unit = u
            parts.append(m.group(0))
            break
    else:
        sys.exit(f"S{s} not found in any Unit*_material.md")
tag = nums[0] if len(nums) == 1 else f"{nums[0]}-{nums[-1]}"
stem = f"u{unit.lower()}_s{tag}"
material = "\n\n".join(parts)

prompt_text = (HERE / "PROMPT.md").read_text(encoding="utf-8")
example = next((HERE / f for f in ("u1_s5.js", "u1_s4.js", "u1_s1.js") if (HERE / f).exists()))
if "script:" in example.read_text(encoding="utf-8"):   # example already has scripts → drop the warning
    prompt_text = re.sub(r"   ⚠ The EXAMPLE FILE was written before scripts existed.*?every slide\.\n", "", prompt_text, flags=re.S)
prompt_text = prompt_text.replace("u1_s1.js", example.name)

merge = ""
if len(nums) > 1:
    sess = " + ".join(f"S{n}" for n in nums)
    merge = (f"\n\n=== MERGED CLASS: {sess} taught as ONE {mins}-minute class ===\n"
             f"The `min` values must add up to {mins - 2}–{mins}, and set\n"
             f"meta.min:{mins}. Use meta.id 'it242-u{unit.lower()}-s{tag}', meta.short 'IT 242 · Unit {unit} · {sess}', and\n"
             f"put '{sess}' in the title slide kicker.\n"
             + ("You have LESS time than the material plans, so CONDENSE: keep every definition, exam answer,\n"
                "comparison table and worked example the material marks as exam-relevant; keep ONE hook scene for the\n"
                "whole class (not one per session); keep the best 2–3 activities (polls, sorts, cards) and drop the rest;\n"
                "merge the recap/summary slides into one closing slide; add one short bridge slide where the second\n"
                "session's topic starts, showing how it follows from the first.\n"
                if mins < 50 * len(nums) else
                "This is a long double period: keep the full content of every session, add one short break/energiser\n"
                "slide (a timer or poll) in the middle, and one bridge slide where each new session's topic starts.\n"))

if upgrade:
    js = HERE / f"{stem}.js"
    if not js.exists():
        sys.exit(f"{js.name} does not exist yet — make it first without --upgrade")
    bundle = (prompt_text + merge
              + "\n\n=== UPGRADE TASK (do this instead of writing a new deck) ===\n"
              + "Below is an EXISTING deck file and its session material. Return the COMPLETE file again with:\n"
              + "1. a `script` array on EVERY slide — exactly one spoken line per click (see Click counts), each line\n"
              + "   about what is ON SCREEN at that click (see 'What is on screen at each entry'). If the file already has\n"
              + "   scripts, REWRITE any that run one click early (e.g. entry 1 explaining item 1 before it is revealed);\n"
              + "2. every `image` slide that shows a simple cycle or boxes-and-arrows picture replaced by an animated\n"
              + "   `cycle` or `diagram` slide (keep `image` for complex pictures such as Gantt charts or full E-R diagrams);\n"
              + "3. any rule from the self-check that the file breaks, fixed.\n"
              + "Keep everything else (slides, order, facts, say lists) unchanged.\n"
              + f"\nEXISTING FILE ({js.name}):\n```js\n" + js.read_text(encoding="utf-8") + "\n```\n"
              + f"\nSESSION MATERIAL (Unit {unit}, S{tag}):\n\n" + material)
else:
    bundle = (prompt_text + merge
              + f"\n\nEXAMPLE FILE ({example.name}):\n```js\n" + example.read_text(encoding="utf-8") + "\n```\n"
              + f"\n\nSESSION MATERIAL (Unit {unit}, S{tag}; save the reply as {stem}.js):\n\n" + material)

out = HERE / "prompts" / f"prompt_S{tag}{'_upgrade' if upgrade else ''}.txt"
out.parent.mkdir(exist_ok=True)
out.write_text(bundle, encoding="utf-8")
try:
    subprocess.run("pbcopy", input=bundle.encode(), check=True)
    copied = " and copied to clipboard"
except Exception:
    copied = ""
print(f"{out.relative_to(HERE)} written{copied} ({len(bundle)//1000}k chars) → save the chatbot reply as {stem}.js"
      + (" (replace the old one)" if upgrade else "") + f"  → then: python3 build_interactive.py {stem}")
