"""Make the full text to paste into a chatbot, and copy it to the clipboard (Mac).
   /usr/bin/python3 tools/make_prompt.py S7           → new deck:  prompts/prompt_S7.txt  (+ clipboard)
   /usr/bin/python3 tools/make_prompt.py S3 --upgrade → existing u1_s3.js: add teacher scripts + animate diagrams
   Then paste into ChatGPT/Gemini/Claude.ai and save the reply as u<unit>_s<N>.js"""
import pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent.parent          # fifth/interactive
s = sys.argv[1].upper().lstrip("S")
for mat in sorted(HERE.parent.glob("Unit*_material.md")):
    text = mat.read_text(encoding="utf-8")
    m = re.search(rf"^# S{s} —.*?(?=^# S\d+ —|^# 📄|\Z)", text, re.S | re.M)
    if m:
        break
else:
    sys.exit(f"S{s} not found in any Unit*_material.md")
unit = re.match(r"Unit(\w+)_material", mat.stem).group(1)
prompt_text = (HERE / "PROMPT.md").read_text(encoding="utf-8")
if "script:" in (HERE / "u1_s1.js").read_text(encoding="utf-8"):   # example already has scripts → drop the warning
    prompt_text = re.sub(r"   ⚠ The EXAMPLE FILE was written before scripts existed.*?every slide\.\n", "", prompt_text, flags=re.S)
bundle = (prompt_text
          + "\n\nEXAMPLE FILE (u1_s1.js):\n```js\n" + (HERE / "u1_s1.js").read_text(encoding="utf-8") + "\n```\n"
          + f"\n\nSESSION MATERIAL (Unit {unit}, S{s}; save the reply as u{unit.lower()}_s{s}.js):\n\n" + m.group(0))
upgrade = "--upgrade" in sys.argv
if upgrade:
    js = HERE / f"u{unit.lower()}_s{s}.js"
    if not js.exists():
        sys.exit(f"{js.name} does not exist yet — make it first without --upgrade")
    bundle = (prompt_text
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
              + f"\nSESSION MATERIAL (Unit {unit}, S{s}):\n\n" + m.group(0))
out = HERE / "prompts" / f"prompt_S{s}{'_upgrade' if upgrade else ''}.txt"
out.parent.mkdir(exist_ok=True)
out.write_text(bundle, encoding="utf-8")
try:
    subprocess.run("pbcopy", input=bundle.encode(), check=True)
    copied = " and copied to clipboard"
except Exception:
    copied = ""
print(f"{out.relative_to(HERE)} written{copied} ({len(bundle)//1000}k chars) → save the chatbot reply as u{unit.lower()}_s{s}.js" + (" (replace the old one)" if upgrade else ""))
