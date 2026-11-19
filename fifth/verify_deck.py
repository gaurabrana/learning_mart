#!/usr/bin/env python3
"""Structural + projector-legibility check for any fifth/ deck.
Usage: /usr/bin/python3 verify_deck.py IT242_Unit1.pptx [more.pptx ...]
Checks: page number on every slide · every 'apply (1/2)' slide has 🌍+⚠️ and is followed by an
'apply (2/2)' with 🎯+🔑 · no text run < 14 pt (page numbers & notes excluded) · speaker notes ≤ 400
chars · estimated text overflow (crude) for text boxes, cards and tables.
"""
import sys, math
from pptx import Presentation
from pptx.util import Emu

def lines(text,w_in,pt):
    cpl=max(1,int(w_in*72/(pt*0.53)))
    return sum(max(1,math.ceil(len(par)/cpl)) for par in text.split("\n"))

def check(path):
    p=Presentation(path); n=len(p.slides); issues=[]; tables=0; minpt=99
    slides=list(p.slides)
    for i,s in enumerate(slides,1):
        texts=[sh.text_frame.text for sh in s.shapes if sh.has_text_frame]
        if not any(t.strip()==f"{i} / {n}" for t in texts): issues.append(f"{i}: no page number")
        joined=" ".join(texts)
        if "APPLY (1/2)" in joined:
            if not ("🌍" in joined and "⚠️" in joined): issues.append(f"{i}: apply 1/2 missing 🌍/⚠️")
            nxt=" ".join(sh.text_frame.text for sh in slides[i].shapes if sh.has_text_frame) if i<n else ""
            if not ("APPLY (2/2)" in nxt and "🎯" in nxt and "🔑" in nxt): issues.append(f"{i}: apply 2/2 missing/incomplete")
        if s.has_notes_slide and len(s.notes_slide.notes_text_frame.text)>400: issues.append(f"{i}: note >400")
        for sh in s.shapes:
            if sh.has_table:
                tables+=1; t=sh.table; tot=0
                for r in t.rows:
                    hm=0
                    for j,c in enumerate(r.cells):
                        runs=[ru for pa in c.text_frame.paragraphs for ru in pa.runs]
                        pt=runs[0].font.size.pt if runs and runs[0].font.size else 15
                        minpt=min(minpt,pt)
                        hm=max(hm,lines(c.text_frame.text,t.columns[j].width/914400-0.16,pt)*pt*1.17/72+0.10)
                    tot+=hm
                if sh.top/914400+tot>7.2: issues.append(f"{i}: table may overflow ({sh.top/914400+tot:.2f}in)")
            if sh.has_text_frame:
                tf=sh.text_frame; h=0
                for pa in tf.paragraphs:
                    for ru in pa.runs:
                        if ru.font.size and ru.text.strip() and not (ru.text.strip().endswith(f"/ {n}")):
                            minpt=min(minpt,ru.font.size.pt)
                            if ru.font.size.pt<14: issues.append(f"{i}: {ru.font.size.pt}pt text '{ru.text[:30]}'")
                    pts=[ru.font.size.pt for ru in pa.runs if ru.font.size]
                    if pts: h+=lines(pa.text,max(0.5,sh.width/914400-0.45),max(pts))*max(pts)*1.18/72+0.08
                if sh.height and h>sh.height/914400*1.12+0.25 and len(tf.text)>40:
                    issues.append(f"{i}: text may overflow box ({h:.2f} vs {sh.height/914400:.2f}in): '{tf.text[:40]}'")
    print(f"{path}: {n} slides · {tables} table slides · min font {minpt}pt")
    for x in issues: print("   ",x)
    if not issues: print("    OK — no issues")
    return not issues

if __name__=="__main__":
    ok=all([check(a) for a in sys.argv[1:]])
    sys.exit(0 if ok else 1)
