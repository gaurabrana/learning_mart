"""Build self-contained interactive teaching decks (one offline .html per session).

    /usr/bin/python3 build_interactive.py            # builds every u*_s*.js found here
    /usr/bin/python3 build_interactive.py u1_s1      # builds one

Each session's content lives in <id>.js (window.DECK = {...}); engine.js + engine.css are shared.
Output: IT242_U<u>_S<s>.html in this folder. Open in Chrome/Edge/Firefox, press F for fullscreen.
Teacher cue sheet: open the same file with ?cues on the end (or the generated *_cues.html).
"""
import base64, pathlib, re, sys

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


def build(stem):
    content = (HERE / f"{stem}.js").read_text(encoding="utf-8")
    m = re.match(r"u(\w+?)_s(\d+)", stem)
    def embed(mm):  # inline ../images/*.png so the deck stays one offline file
        f = (HERE / mm.group(2)).resolve()
        if not f.exists():
            sys.exit(f"{stem}.js: image not found: {mm.group(2)}")
        return f"src:{mm.group(1)}data:image/{f.suffix[1:].replace('jpg','jpeg')};base64,{base64.b64encode(f.read_bytes()).decode()}{mm.group(1)}"
    content = re.sub(r"src\s*:\s*(['\"])([^'\"]+\.(?:png|jpg|jpeg|gif|svg))\1", embed, content)
    out = HERE / f"IT242_U{m.group(1)}_S{m.group(2)}.html"
    tm = re.search(r"""['"]?title['"]?\s*:\s*(['"])(.+?)\1""", content)  # title: '…' or "title": "…"
    title = re.sub(r"<[^>]+>", "", tm.group(2)) if tm else stem
    out.write_text(TPL.format(title=title, css=(HERE / "engine.css").read_text(encoding="utf-8"),
                              content=content, engine=(HERE / "engine.js").read_text(encoding="utf-8")),
                   encoding="utf-8")
    cues = HERE / f"IT242_U{m.group(1)}_S{m.group(2)}_cues.html"
    cues.write_text(CUES.format(title=title, target=out.name), encoding="utf-8")
    print(f"built {out.name} ({out.stat().st_size // 1024} KB) + {cues.name}")


stems = [a[:-3] if a.endswith(".js") else a for a in sys.argv[1:]] or sorted(p.stem for p in HERE.glob("u*_s*.js"))
import shutil, subprocess
if shutil.which("node"):
    for s in stems:
        r = subprocess.run(["node", str(HERE / "tools" / "check_deck.js"), str(HERE / f"{s}.js")])
        if r.returncode:
            sys.exit(f"Fix the problems in {s}.js above, then build again.")
for s in stems:
    build(s)
