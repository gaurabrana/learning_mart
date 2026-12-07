"""Build self-contained interactive teaching decks (one offline .html per session).

    python3 build_interactive.py            # builds every u*_s*.js found here
    python3 build_interactive.py u1_s1      # builds one
Every build makes TWO copies of each deck:
    IT242_U1_S1.html            teacher copy (scripts, P presenter, T panel, _cues.html) — for you only
    student/IT242_U1_S1.html    student copy (no scripts or teacher notes; P/T switched off)
and refreshes student/IT242_Unit<u>_interactive.zip with every student deck of that unit — share that zip.

Each session's content lives in <id>.js (window.DECK = {...}); engine.js + engine.css are shared.
Output: IT242_U<u>_S<s>.html in this folder. Open in Chrome/Edge/Firefox, press F for fullscreen.
Teacher cue sheet: open the same file with ?cues on the end (or the generated *_cues.html).
"""
import base64, pathlib, re, shutil, subprocess, sys, zipfile

HERE = pathlib.Path(__file__).resolve().parent
TPL = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>{css}</style></head>
<body><div id="viewport"><div id="stage">
<div id="foot"><span id="cnt"></span><span id="dots"></span></div><div id="prog"></div>
<div id="teacher"></div><div id="ov"></div>
</div></div>
<script>{content}</script>
<script>{engine}</script>
</body></html>
"""
CUES = """<!doctype html><html><head><meta charset="utf-8"><title>{title} — cues</title>
<script>location.replace('{target}?cues');</script></head><body></body></html>"""


STRIP = """const fs=require('fs'),vm=require('vm');const c={window:{}};vm.createContext(c);
vm.runInContext(fs.readFileSync(process.argv[1],'utf8'),c);const D=c.window.DECK;
D.slides.forEach(s=>{delete s.script;delete s.say;});
process.stdout.write('window.STUDENT=true;window.DECK='+JSON.stringify(D)+';');"""


def build(stem, student=False):
    content = (HERE / f"{stem}.js").read_text(encoding="utf-8")
    if student:  # evaluate the deck, drop teacher-only fields, so nothing for the teacher is left in the file
        content = subprocess.run(["node", "-e", STRIP, str(HERE / f"{stem}.js")], capture_output=True,
                                 text=True, encoding="utf-8", check=True).stdout
    m = re.match(r"u(\w+?)_s(\d+(?:-\d+)?)$", stem)  # u2_s7 or merged u2_s9-10
    def embed(mm):  # inline ../images/*.png so the deck stays one offline file
        k, q, path = mm.group("k"), mm.group("q"), mm.group("path")
        f = (HERE / path).resolve()
        if not f.exists():
            sys.exit(f"{stem}.js: image not found: {path}")
        data = base64.b64encode(f.read_bytes()).decode()
        return f"{k}src{k}:{q}data:image/{f.suffix[1:].replace('jpg', 'jpeg')};base64,{data}{q}"
    # src:'../images/x.png'  or  "src":"../images/x.png"
    content = re.sub(r"""(?P<k>['"]?)src(?P=k)\s*:\s*(?P<q>['"])(?P<path>[^'"]+\.(?:png|jpg|jpeg|gif|svg))(?P=q)""",
                     embed, content)
    out = (HERE / "student" if student else HERE) / f"IT242_U{m.group(1)}_S{m.group(2)}.html"
    out.parent.mkdir(exist_ok=True)
    tm = re.search(r"""['"]?title['"]?\s*:\s*(['"])(.+?)\1""", content)  # title: '…' or "title": "…"
    title = re.sub(r"<[^>]+>", "", tm.group(2)) if tm else stem
    out.write_text(TPL.format(title=title, css=(HERE / "engine.css").read_text(encoding="utf-8"),
                              content=content, engine=(HERE / "engine.js").read_text(encoding="utf-8")),
                   encoding="utf-8")
    if student:
        print(f"built student/{out.name} ({out.stat().st_size // 1024} KB) — no teacher notes")
        return out
    cues = HERE / f"IT242_U{m.group(1)}_S{m.group(2)}_cues.html"
    cues.write_text(CUES.format(title=title, target=out.name), encoding="utf-8")
    print(f"built {out.name} ({out.stat().st_size // 1024} KB) + {cues.name}")


stems = [a[:-3] if a.endswith(".js") else a for a in sys.argv[1:] if not a.startswith("--")] \
    or sorted(p.stem for p in HERE.glob("u*_s*.js"))
if shutil.which("node"):
    for s in stems:
        r = subprocess.run(["node", str(HERE / "tools" / "check_deck.js"), str(HERE / f"{s}.js")])
        if r.returncode:
            sys.exit(f"Fix the problems in {s}.js above, then build again.")
for s in stems:
    build(s)                     # teacher copy
    build(s, student=True)       # student copy
# one zip per unit with ALL student decks of that unit built so far (share this with the class)
for u in sorted({re.match(r"u(\w+?)_s", s).group(1) for s in stems}):
    decks = sorted((HERE / "student").glob(f"IT242_U{u}_S*.html"), key=lambda f: int(re.search(r"_S(\d+)", f.name).group(1)))
    z = HERE / "student" / f"IT242_Unit{u}_interactive.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in decks:
            zf.write(f, f.name)
    print(f"zipped {z.relative_to(HERE)}: {', '.join(f.stem.split('_', 2)[2] for f in decks)} ({z.stat().st_size // 1024} KB)")
