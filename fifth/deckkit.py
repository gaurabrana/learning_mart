#!/usr/bin/env python3
"""deckkit (fifth / IT 242) — PROJECTOR EDITION of the shared slide toolkit.

Same visual system and same function signatures as sixth/ & eighth/ deckkit (palette, slide types,
COURSE_MATERIAL_STANDARD.md §5–§7A), but every text size is set for a classroom PROJECTOR
(user request 2026-11-19: "fonts are fine on screen but on the projector I have to enlarge them"):

    body ≥ 17 pt (most 18–21) · tables 15 pt (floor 14) · headings 30 pt · kicker 14 pt · page no. 12 pt

Because bigger text holds fewer words, every helper ESTIMATES text height and, instead of shrinking
below the floor, SPLITS onto continuation slides:
  * concept_understand → if the definition + bullets don't fit beside the image, the bullets move
    to a second "understand (cont.)" slide.
  * concept_apply      → always two slides: (1/2) 🌍 example + ⚠️ trap, (2/2) 🎯 exam answer + 🔑 key terms.
  * add_table_slide    → paginates by estimated ROW HEIGHT (per_page/fs args are accepted but the
    projector font and height decide), header row repeated, "(cont.)" titles.
  * add_quiz / add_glossary / add_cheatsheet / add_solved_problem / add_activity / add_summary /
    add_outcomes → paginate or split when needed.

Use: `from deckkit import *`, build, then `_add_page_numbers(); save("IT242_UnitN.pptx")`.
Run builds with /usr/bin/python3 (has python-pptx + matplotlib on this machine).
Images resolve from images/ next to THIS file.
"""
import os, math
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")
NAVY=RGBColor(0x0C,0x2B,0x4A); BLUE=RGBColor(0x18,0x5F,0xA5); TEAL=RGBColor(0x0F,0x6E,0x56)
AMBER=RGBColor(0x85,0x4F,0x0B); CORAL=RGBColor(0x99,0x3C,0x1D); LIGHT=RGBColor(0xF2,0xF5,0xF8)
PALET=RGBColor(0xE1,0xF5,0xEE); WHITE=RGBColor(0xFF,0xFF,0xFF); DARK=RGBColor(0x1A,0x1A,0x1A)
GREY=RGBColor(0x55,0x60,0x6B); ROWALT=RGBColor(0xEE,0xF3,0xF8)
BLUE_T=RGBColor(0xE6,0xF1,0xFB); CORAL_T=RGBColor(0xFA,0xEC,0xE7)
TEAL_T=RGBColor(0xE1,0xF5,0xEE); AMBER_T=RGBColor(0xFA,0xEE,0xDA)

prs=Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
BLANK=prs.slide_layouts[6]; SW,SH=prs.slide_width,prs.slide_height

# ---------------- projector type scale ----------------
KICK=14; HEAD=30; BODY=20; DEF=21; CARD=18; LABEL=15; TBL=15; TBL_H=16; FLOOR=17; TFLOOR=14
CONTENT_TOP=1.78; CONTENT_BOTTOM=7.05

# ---------------- text-height estimator ----------------
def _lines(text,w_in,pt):
    """Crude wrapped-line count for Calibri-ish text in a box w_in wide."""
    cpl=max(1,int(w_in*72/(pt*0.53)))
    return sum(max(1,math.ceil(len(par)/cpl)) for par in str(text).split("\n"))
def _th(paras,w_in,pt,space_after=6):
    """Estimated height (in) of a list of paragraphs."""
    return sum(_lines(p,w_in,pt)*pt*1.18/72+space_after/72 for p in paras)
def _card_h(label,body,w_in,body_pt):
    inner=w_in-0.45
    return 0.20+_th([label],inner,LABEL,3)+_th([body],inner,body_pt,0)+0.10

# ---------------- primitives ----------------
def _bg(s,c): s.background.fill.solid(); s.background.fill.fore_color.rgb=c
def _box(s,l,t,w,h): return s.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h)).text_frame
def _bar(s,c,l,t,w,h):
    sp=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(l),Inches(t),Inches(w),Inches(h))
    sp.fill.solid(); sp.fill.fore_color.rgb=c; sp.line.fill.background(); sp.shadow.inherit=False
def _notes(s,t):
    if t: s.notes_slide.notes_text_frame.text=t
def _header(s,kicker,header,kc=BLUE):
    _bar(s,kc,0,0,SW.inches,0.18)
    tk=_box(s,0.6,0.28,11.6,0.42); r=tk.paragraphs[0].add_run(); r.text=kicker.upper()
    r.font.size=Pt(KICK); r.font.bold=True; r.font.color.rgb=kc
    hp=HEAD if _lines(header,12.1,HEAD)<=1 else 26
    th=_box(s,0.6,0.68,12.1,1.05); th.word_wrap=True; r=th.paragraphs[0].add_run(); r.text=header
    r.font.size=Pt(hp); r.font.bold=True; r.font.color.rgb=NAVY
def _card(s,l,t,w,h,accent,fill,label,body,body_sz=CARD):
    sp=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,Inches(l),Inches(t),Inches(w),Inches(h))
    sp.adjustments[0]=0.06
    sp.fill.solid(); sp.fill.fore_color.rgb=fill
    sp.line.color.rgb=accent; sp.line.width=Pt(1.25); sp.shadow.inherit=False
    tf=sp.text_frame; tf.word_wrap=True; tf.vertical_anchor=MSO_ANCHOR.TOP
    tf.margin_left=Inches(0.22); tf.margin_right=Inches(0.20); tf.margin_top=Inches(0.10); tf.margin_bottom=Inches(0.08)
    p=tf.paragraphs[0]; r=p.add_run(); r.text=label; r.font.size=Pt(LABEL); r.font.bold=True; r.font.color.rgb=accent
    p2=tf.add_paragraph(); p2.space_before=Pt(3); r2=p2.add_run(); r2.text=body; r2.font.size=Pt(body_sz); r2.font.color.rgb=DARK
    return sp
def _fit_pt(fn,start,floor):
    """Largest pt in [floor,start] for which fn(pt) is True; None if even floor fails."""
    pt=start
    while pt>=floor:
        if fn(pt): return pt
        pt-=0.5
    return None
def _stack_cards(s,cards,top,bottom,start=CARD+4,floor=FLOOR-1,gap=0.14):
    """Lay cards (accent,fill,label,body) vertically between top and bottom at the largest common size."""
    w=12.1
    def fits(pt): return sum(_card_h(c[2],c[3],w,pt) for c in cards)+gap*(len(cards)-1)<=bottom-top
    pt=_fit_pt(fits,start,floor) or floor
    hs=[_card_h(c[2],c[3],w,pt) for c in cards]; extra=(bottom-top-sum(hs)-gap*(len(cards)-1))
    hs=[h+max(0,extra)/len(cards) for h in hs]; y=top
    for (a,f,lab,b),h in zip(cards,hs):
        _card(s,0.6,y,w,h,a,f,lab,b,body_sz=pt); y+=h+gap
    return pt

# ---------------- slide types ----------------
def add_title(title,subtitle,footer):
    s=prs.slides.add_slide(BLANK); _bg(s,NAVY); _bar(s,AMBER,0.9,3.15,1.6,0.10)
    tp=40 if _lines(title,11.6,40)<=1 else 34
    tf=_box(s,0.9,1.75,11.6,1.3); tf.word_wrap=True
    r=tf.paragraphs[0].add_run(); r.text=title; r.font.size=Pt(tp); r.font.bold=True; r.font.color.rgb=WHITE
    sp=_fit_pt(lambda pt:_th([subtitle],11.6,pt)<=2.3,22,17) or 17
    t2=_box(s,0.9,3.4,11.6,2.4); t2.word_wrap=True
    r=t2.paragraphs[0].add_run(); r.text=subtitle; r.font.size=Pt(sp); r.font.color.rgb=RGBColor(0xCF,0xDD,0xEA)
    fp=_fit_pt(lambda pt:_th([footer],11.6,pt)<=1.2,16,13) or 13
    t3=_box(s,0.9,5.95,11.6,1.3); t3.word_wrap=True; r=t3.paragraphs[0].add_run(); r.text=footer
    r.font.size=Pt(fp); r.font.color.rgb=RGBColor(0x9A,0xB2,0xC6); return s

def add_outcomes(header,kicker,intro,items,nxt):
    w=12.1; card_h=_card_h("➡️ Course context",nxt,w,17)
    avail=CONTENT_BOTTOM-card_h-0.15-CONTENT_TOP
    pages=[]; cur=[]
    for it in items:
        if cur and _th([intro]+["•  "+x for x in cur+[it]],w,19,8)>avail: pages.append(cur); cur=[]
        cur.append(it)
    pages.append(cur)
    for pi,chunk in enumerate(pages):
        s=prs.slides.add_slide(BLANK); _bg(s,WHITE); _header(s,kicker,header+("  (cont.)" if pi else ""))
        tf=_box(s,0.6,CONTENT_TOP,w,avail); tf.word_wrap=True
        p=tf.paragraphs[0]; r=p.add_run(); r.text=intro; r.font.size=Pt(20); r.font.bold=True; r.font.color.rgb=NAVY; p.space_after=Pt(8)
        for it in chunk:
            p=tf.add_paragraph(); r=p.add_run(); r.text="•  "+it; r.font.size=Pt(19); r.font.color.rgb=DARK; p.space_after=Pt(8)
        if pi==len(pages)-1: _card(s,0.6,CONTENT_BOTTOM-card_h,w,card_h,BLUE,BLUE_T,"➡️ Course context",nxt,body_sz=17)
    return s

def add_roadmap(kicker,title,done,todo,label="THIS UNIT"):
    s=prs.slides.add_slide(BLANK); _bg(s,WHITE); _header(s,kicker,title)
    h=CONTENT_BOTTOM-CONTENT_TOP-0.1
    pt=_fit_pt(lambda pt:max(_card_h("x","\n".join(done),5.9,pt),_card_h("x","\n".join(todo),5.9,pt))<=h,19,15) or 15
    _card(s,0.6,CONTENT_TOP,5.95,h,TEAL,TEAL_T,"✅  "+label,"\n".join(done),body_sz=pt)
    _card(s,6.75,CONTENT_TOP,5.95,h,GREY,LIGHT,"⏭️  LATER UNITS","\n".join(todo),body_sz=pt)
    return s

def add_divider(kicker,title,hook,timing=""):
    s=prs.slides.add_slide(BLANK); _bg(s,BLUE)
    tk=_box(s,0.9,1.45,11.5,0.6); r=tk.paragraphs[0].add_run(); r.text=kicker.upper()
    r.font.size=Pt(17); r.font.bold=True; r.font.color.rgb=RGBColor(0xBF,0xDC,0xF2)
    tp=36 if _lines(title,11.5,36)<=1 else 31
    tt=_box(s,0.9,2.0,11.5,1.5); tt.word_wrap=True; r=tt.paragraphs[0].add_run(); r.text=title
    r.font.size=Pt(tp); r.font.bold=True; r.font.color.rgb=WHITE
    _bar(s,AMBER,0.9,3.62,1.4,0.09)
    hp=_fit_pt(lambda pt:_th(["🎣  "+hook],11.5,pt)<=3.35,23,18) or 18
    th=_box(s,0.9,3.85,11.5,3.4); th.word_wrap=True; p=th.paragraphs[0]; r=p.add_run(); r.text="🎣  "+hook
    r.font.size=Pt(hp); r.font.color.rgb=RGBColor(0xE8,0xF1,0xF9); r.font.italic=True
    _notes(s,timing); return s

def _hook_band(s,hook):
    txt="🧠  Memory hook:  "+hook
    pt=_fit_pt(lambda pt:_lines(txt,12.1,pt)<=2,18,15) or 15
    n=_lines(txt,12.1,pt); bh=0.22+n*pt*1.2/72
    _bar(s,TEAL,0,7.5-bh,SW.inches,bh)
    ft=_box(s,0.6,7.5-bh+0.06,12.1,bh-0.08); ft.word_wrap=True; p=ft.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
    r=p.add_run(); r.text=txt; r.font.size=Pt(pt); r.font.bold=True; r.font.color.rgb=WHITE
    return 7.5-bh

def _understand_text(s,tw,avail,definition,mechanism,dp,bp,with_def=True,with_mech=True):
    tf=_box(s,0.6,CONTENT_TOP,tw,avail); tf.word_wrap=True; first=True
    if with_def:
        p=tf.paragraphs[0]; first=False; r=p.add_run(); r.text=definition; r.font.size=Pt(dp); r.font.bold=True; r.font.color.rgb=NAVY; p.space_after=Pt(10)
    if with_mech:
        p=tf.paragraphs[0] if first else tf.add_paragraph(); first=False
        r=p.add_run(); r.text="HOW IT WORKS"; r.font.size=Pt(15); r.font.bold=True; r.font.color.rgb=BLUE; p.space_after=Pt(5)
        for m in mechanism:
            p=tf.add_paragraph(); r=p.add_run(); r.text="•  "+m; r.font.size=Pt(bp); r.font.color.rgb=DARK; p.space_after=Pt(7)

def _place_image(s,image,left,top,width,height):
    path=os.path.join(IMG,image)
    if not os.path.exists(path): return
    pic=s.shapes.add_picture(path,Inches(left),Inches(top),width=Inches(width))
    h_in=pic.height/914400.0
    if h_in>height:
        pic.height=Inches(height); pic.width=int(pic.width*height/h_in)
        pic.left=Inches(left+(width-pic.width/914400.0)/2.0); h_in=height
    pic.top=Inches(top+max(0.0,(height-h_in)/2.0))

def concept_understand(kicker,heading,definition,mechanism,image,hook,timing=""):
    def one(img_on,with_def,with_mech,suffix):
        s=prs.slides.add_slide(BLANK); _bg(s,WHITE); _header(s,kicker+"  ·  understand"+suffix,heading)
        band_top=_hook_band(s,hook); avail=band_top-0.12-CONTENT_TOP
        tw=6.15 if img_on else 12.1
        def fits(pt):
            paras=([definition] if with_def else [])+((["HOW IT WORKS"]+["•  "+m for m in mechanism]) if with_mech else [])
            return _th(paras,tw,pt,8)<=avail
        bp=_fit_pt(fits,BODY,FLOOR)
        _understand_text(s,tw,avail,definition,mechanism,(bp or FLOOR)+1,bp or FLOOR,with_def,with_mech)
        if img_on: _place_image(s,image,6.95,CONTENT_TOP,5.95,avail)
        _notes(s,timing); return s
    # decide layout
    band_guess=7.5-(0.22+2*18*1.2/72); avail=band_guess-0.12-CONTENT_TOP
    tw=6.15 if image else 12.1
    allfit=_th([definition,"HOW IT WORKS"]+["•  "+m for m in mechanism],tw,FLOOR,8)<=avail
    if allfit: return one(bool(image),True,True,"")
    if image:   # definition + picture, then mechanism full width
        one(True,True,False,""); return one(False,False,True," (cont.)")
    one(False,True,False,""); return one(False,False,True," (cont.)")

def concept_apply(kicker,heading,example,trap,exam,keyterms):
    s=prs.slides.add_slide(BLANK); _bg(s,WHITE); _header(s,kicker+"  ·  apply (1/2)",heading)
    _stack_cards(s,[(BLUE,BLUE_T,"🌍  Real example (Nepal / model college)",example),
                    (CORAL,CORAL_T,"⚠️  Common trap — and the fix",trap)],CONTENT_TOP,CONTENT_BOTTOM)
    s2=prs.slides.add_slide(BLANK); _bg(s2,WHITE); _header(s2,kicker+"  ·  apply (2/2)",heading)
    _stack_cards(s2,[(TEAL,TEAL_T,"🎯  Exam-ready answer",exam),
                     (AMBER,AMBER_T,"🔑  Key terms",keyterms)],CONTENT_TOP,CONTENT_BOTTOM)
    return s2

def add_table_slide(kicker,title,headers,rows,per_page=8,widths=None,note="",fs=11):
    """Native PPTX table, projector-sized (15 pt, header 16 pt); paginates by estimated row height."""
    ncols=len(headers)
    if widths is None: widths=[1]*ncols
    tot=sum(widths); ws=[12.5*w/tot for w in widths]
    def row_h(vals,pt):
        return max(_lines(str(v),max(0.4,ws[j]-0.16),pt) for j,v in enumerate(vals))*pt*1.17/72+0.10
    note_h=(_th(["ℹ️  "+note],12.5,14,0)+0.12) if note else 0
    avail=CONTENT_BOTTOM-CONTENT_TOP-note_h
    # choose the largest body pt (15 → 14) — a smaller font only if it saves a page
    def paginate(pt):
        hh=row_h(headers,pt+1); pages=[]; cur=[]; used=hh
        for r in rows:
            h=row_h(r,pt)
            if cur and used+h>avail: pages.append(cur); cur=[]; used=hh
            cur.append(r); used+=h
        pages.append(cur); return pages
    pt=TBL; pages=paginate(pt)
    alt=paginate(TFLOOR)
    if len(alt)<len(pages): pt,pages=TFLOOR,alt
    for pi,chunk in enumerate(pages):
        s=prs.slides.add_slide(BLANK); _bg(s,WHITE)
        _header(s,kicker,title+("  (cont.)" if pi else ""))
        hts=[row_h(headers,pt+1)]+[row_h(r,pt) for r in chunk]
        gt=s.shapes.add_table(len(chunk)+1,ncols,Inches(0.42),Inches(CONTENT_TOP),Inches(12.5),Inches(sum(hts)))
        table=gt.table; table.first_row=False; table.horz_banding=False
        for j,w in enumerate(ws): table.columns[j].width=Inches(w)
        for i,h in enumerate(hts): table.rows[i].height=Inches(h)
        for j,h in enumerate(headers):
            c=table.cell(0,j); c.fill.solid(); c.fill.fore_color.rgb=NAVY; c.vertical_anchor=MSO_ANCHOR.MIDDLE
            c.margin_left=Inches(0.08); c.margin_right=Inches(0.06); c.margin_top=Inches(0.04); c.margin_bottom=Inches(0.04)
            tf=c.text_frame; tf.word_wrap=True; r=tf.paragraphs[0].add_run(); r.text=h
            r.font.size=Pt(pt+1); r.font.bold=True; r.font.color.rgb=WHITE
        for i,row in enumerate(chunk,1):
            for j,val in enumerate(row):
                c=table.cell(i,j); c.fill.solid(); c.fill.fore_color.rgb=(WHITE if i%2 else ROWALT); c.vertical_anchor=MSO_ANCHOR.MIDDLE
                c.margin_left=Inches(0.08); c.margin_right=Inches(0.06); c.margin_top=Inches(0.04); c.margin_bottom=Inches(0.04)
                tf=c.text_frame; tf.word_wrap=True; r=tf.paragraphs[0].add_run(); r.text=str(val)
                r.font.size=Pt(pt); r.font.color.rgb=DARK
                if j==0: r.font.bold=True; r.font.color.rgb=NAVY
        if note:
            nb=_box(s,0.42,CONTENT_BOTTOM-note_h+0.08,12.5,note_h); nb.word_wrap=True
            r=nb.paragraphs[0].add_run(); r.text="ℹ️  "+note; r.font.size=Pt(14); r.font.italic=True; r.font.color.rgb=GREY
    return

def add_comparison_table(kicker,title,headers,rows,per_page=8,widths=None,note="",fs=11):
    """A confusable-set comparison table (X vs Y vs Z). Alias of add_table_slide."""
    return add_table_slide(kicker,title,headers,rows,per_page,widths,note,fs)
def add_examples_table(kicker,title,headers,rows,per_page=8,widths=None,note="",fs=11):
    """A concrete-example table (X vs not-X, ≥6 localised rows). Alias of add_table_slide."""
    return add_table_slide(kicker,title,headers,rows,per_page,widths,note,fs)

def _activity_slide(title,steps,expected,timing,suffix=""):
    s=prs.slides.add_slide(BLANK); _bg(s,PALET); _bar(s,TEAL,0,0,SW.inches,0.18)
    tk=_box(s,0.6,0.28,12,0.42); r=tk.paragraphs[0].add_run(); r.text="🛠  IN-CLASS ACTIVITY  ·  THINK–PAIR–SHARE"+suffix
    r.font.size=Pt(KICK); r.font.bold=True; r.font.color.rgb=TEAL
    th=_box(s,0.6,0.68,12.1,1.0); th.word_wrap=True; r=th.paragraphs[0].add_run(); r.text=title
    r.font.size=Pt(HEAD if _lines(title,12.1,HEAD)<=1 else 26); r.font.bold=True; r.font.color.rgb=NAVY
    return s
def add_activity(title,steps,expected,timing=""):
    w=12.1; full=CONTENT_BOTTOM-CONTENT_TOP
    for pt in (20,19,18,17):
        ch=_card_h("✅  Expected answer / what to draw out",expected,w,pt-1)
        if _th(["•  "+x for x in steps],w,pt,8)+ch+0.15<=full:
            s=_activity_slide(title,steps,expected,timing)
            tf=_box(s,0.6,CONTENT_TOP,w,full-ch-0.15); tf.word_wrap=True
            for k,text in enumerate(steps):
                p=tf.paragraphs[0] if k==0 else tf.add_paragraph()
                r=p.add_run(); r.text="•  "+text; r.font.size=Pt(pt); r.font.color.rgb=DARK; p.space_after=Pt(8)
            _card(s,0.6,CONTENT_BOTTOM-ch,w,ch,TEAL,WHITE,"✅  Expected answer / what to draw out",expected,body_sz=pt-1)
            _notes(s,timing); return s
    s=_activity_slide(title,steps,expected,timing)
    pt=_fit_pt(lambda p:_th(["•  "+x for x in steps],w,p,8)<=full,20,FLOOR) or FLOOR
    tf=_box(s,0.6,CONTENT_TOP,w,full); tf.word_wrap=True
    for k,text in enumerate(steps):
        p=tf.paragraphs[0] if k==0 else tf.add_paragraph()
        r=p.add_run(); r.text="•  "+text; r.font.size=Pt(pt); r.font.color.rgb=DARK; p.space_after=Pt(8)
    _notes(s,timing)
    s2=_activity_slide(title,steps,expected,timing,suffix="  ·  ANSWER")
    _stack_cards(s2,[(TEAL,WHITE,"✅  Expected answer / what to draw out",expected)],CONTENT_TOP,CONTENT_BOTTOM)
    return s2

def add_quiz(title,items,timing="",compact=False):
    """Questions + answers on the face; paginates by height. compact kept for API compatibility."""
    qz,az=(21,18) if compact else (22,19)
    w=12.1; avail=CONTENT_BOTTOM-CONTENT_TOP
    def ih(t,k): return _th([t],w-(0 if k=="q" else 0.4),qz if k=="q" else az,6)+(0.08 if k=="q" else 0)
    pages=[]; cur=[]; used=0
    # keep a question together with its answer lines
    groups=[];
    for t,k in items:
        if k=="q" or not groups: groups.append([(t,k)])
        else: groups[-1].append((t,k))
    for g in groups:
        gh=sum(ih(t,k) for t,k in g)
        if cur and used+gh>avail: pages.append(cur); cur=[]; used=0
        cur.extend(g); used+=gh
    pages.append(cur)
    for pi,chunk in enumerate(pages):
        s=prs.slides.add_slide(BLANK); _bg(s,LIGHT); _bar(s,AMBER,0,0,SW.inches,0.18)
        tk=_box(s,0.6,0.28,12,0.42); r=tk.paragraphs[0].add_run(); r.text="CHECK FOR UNDERSTANDING"
        r.font.size=Pt(KICK); r.font.bold=True; r.font.color.rgb=AMBER
        tt=title+("  (cont.)" if pi else "")
        th=_box(s,0.6,0.68,12.1,1.0); th.word_wrap=True; r=th.paragraphs[0].add_run(); r.text=tt
        r.font.size=Pt(HEAD if _lines(tt,12.1,HEAD)<=1 else 26); r.font.bold=True; r.font.color.rgb=NAVY
        tf=_box(s,0.6,CONTENT_TOP,w,avail); tf.word_wrap=True
        for n,(text,kind) in enumerate(chunk):
            p=tf.paragraphs[0] if n==0 else tf.add_paragraph()
            r=p.add_run(); r.text=text
            if kind=="q": r.font.size=Pt(qz); r.font.bold=True; r.font.color.rgb=NAVY; p.space_before=Pt(8 if n else 0)
            elif kind=="a": r.font.size=Pt(az); r.font.color.rgb=TEAL; r.font.bold=True; p.level=1
            else: r.font.size=Pt(az); r.font.color.rgb=DARK; r.font.italic=True; p.level=1; p.space_before=Pt(3)
            p.space_after=Pt(4)
        _notes(s,timing)
    return s

def add_summary(kicker,takeaways,why,nxt,timing=""):
    w=12.1; full=CONTENT_BOTTOM-CONTENT_TOP
    tk=[f"{i}.  "+t for i,t in enumerate(takeaways,1)]
    for pt in (20,19,18,17):
        cw=_card_h("💡  Why this matters",why,w,pt-2); cn=_card_h("➡️  Next",nxt,w,pt-2)
        th=_th(tk,w,pt,9)
        if th+cw+cn+0.3<=full:
            s=prs.slides.add_slide(BLANK); _bg(s,WHITE); _header(s,kicker,"Summary & Key Takeaways",kc=NAVY)
            tf=_box(s,0.6,CONTENT_TOP,w,th); tf.word_wrap=True
            for n,t in enumerate(tk):
                p=tf.paragraphs[0] if n==0 else tf.add_paragraph(); r=p.add_run(); r.text=t; r.font.size=Pt(pt); r.font.color.rgb=DARK; p.space_after=Pt(9)
            _card(s,0.6,CONTENT_BOTTOM-cn-0.12-cw,w,cw,TEAL,TEAL_T,"💡  Why this matters",why,body_sz=pt-2)
            _card(s,0.6,CONTENT_BOTTOM-cn,w,cn,BLUE,BLUE_T,"➡️  Next",nxt,body_sz=pt-2)
            _notes(s,timing); return s
    s=prs.slides.add_slide(BLANK); _bg(s,WHITE); _header(s,kicker,"Summary & Key Takeaways",kc=NAVY)
    pt=_fit_pt(lambda p:_th(tk,w,p,9)<=full,20,FLOOR) or FLOOR
    tf=_box(s,0.6,CONTENT_TOP,w,full); tf.word_wrap=True
    for n,t in enumerate(tk):
        p=tf.paragraphs[0] if n==0 else tf.add_paragraph(); r=p.add_run(); r.text=t; r.font.size=Pt(pt); r.font.color.rgb=DARK; p.space_after=Pt(9)
    _notes(s,timing)
    s2=prs.slides.add_slide(BLANK); _bg(s2,WHITE); _header(s2,kicker,"Summary — why it matters & what's next",kc=NAVY)
    _stack_cards(s2,[(TEAL,TEAL_T,"💡  Why this matters",why),(BLUE,BLUE_T,"➡️  Next",nxt)],CONTENT_TOP,CONTENT_BOTTOM)
    return s2

def add_cheatsheet(kicker,title,blocks):
    """Revision blocks, full width, as many slides as needed at projector size."""
    w=12.1; avail=CONTENT_BOTTOM-CONTENT_TOP; pt=17; pages=[]; cur=[]; used=0
    for lab,body in blocks:
        h=_card_h(lab,body,w,pt)+0.12
        if cur and used+h>avail: pages.append(cur); cur=[]; used=0
        cur.append((lab,body)); used+=h
    pages.append(cur)
    for pi,chunk in enumerate(pages):
        s=prs.slides.add_slide(BLANK); _bg(s,WHITE); _header(s,kicker,title+(f"  ({pi+1}/{len(pages)})" if len(pages)>1 else ""))
        _stack_cards(s,[(BLUE,BLUE_T,l,b) for l,b in chunk],CONTENT_TOP,CONTENT_BOTTOM,start=18,floor=16,gap=0.12)
    return s

def add_glossary(kicker,title,terms):
    """Two columns of term — definition at 17 pt; paginates."""
    colw=5.95; avail=CONTENT_BOTTOM-CONTENT_TOP; pt=17
    def th_(t,d): return _th([t+" — "+d],colw,pt,7)
    pages=[]; cur=[]; col=0; used=0
    cols=[[],[]]
    for t,d in terms:
        h=th_(t,d)
        if used+h>avail:
            col+=1; used=0
            if col==2: pages.append(cols); cols=[[],[]]; col=0
        cols[col].append((t,d)); used+=h
    pages.append(cols)
    for pi,(c1,c2) in enumerate(pages):
        s=prs.slides.add_slide(BLANK); _bg(s,WHITE); _header(s,kicker,title+(f"  ({pi+1}/{len(pages)})" if len(pages)>1 else ""))
        for x,group in [(0.6,c1),(6.75,c2)]:
            tf=_box(s,x,CONTENT_TOP,colw,avail); tf.word_wrap=True
            for n,(term,defn) in enumerate(group):
                p=tf.paragraphs[0] if n==0 else tf.add_paragraph()
                r=p.add_run(); r.text=term+" — "; r.font.size=Pt(pt); r.font.bold=True; r.font.color.rgb=NAVY
                r2=p.add_run(); r2.text=defn; r2.font.size=Pt(pt); r2.font.color.rgb=DARK; p.space_after=Pt(7)
    return s

def add_solved_problem(kicker,title,scenario,steps,answer,timing=""):
    """Problem card + numbered steps (paginated), then a slide with the worked answer."""
    w=12.1; pt=18
    pc=_card_h("📋  Problem",scenario,w,17)
    if pc>2.6: pt_p=16; pc=_card_h("📋  Problem",scenario,w,16)
    else: pt_p=17
    sl=[f"Step {i}.  "+st for i,st in enumerate(steps,1)]
    pages=[]; cur=[]; avail=CONTENT_BOTTOM-CONTENT_TOP-pc-0.15; used=0
    for k,st in enumerate(sl):
        h=_th([st],w-0.2,pt,6)
        if cur and used+h>avail: pages.append(cur); cur=[]; used=0; avail=CONTENT_BOTTOM-CONTENT_TOP
        cur.append(st); used+=h
    pages.append(cur)
    for pi,chunk in enumerate(pages):
        s=prs.slides.add_slide(BLANK); _bg(s,WHITE); _header(s,kicker,title+("  (cont.)" if pi else ""),kc=AMBER)
        top=CONTENT_TOP
        if pi==0:
            _card(s,0.6,top,w,pc,AMBER,AMBER_T,"\U0001F4CB  Problem",scenario,body_sz=pt_p); top+=pc+0.15
        tf=_box(s,0.7,top,w-0.2,CONTENT_BOTTOM-top); tf.word_wrap=True
        for n,st in enumerate(chunk):
            p=tf.paragraphs[0] if n==0 else tf.add_paragraph()
            head,rest=st.split(".  ",1)
            r=p.add_run(); r.text=head+".  "; r.font.size=Pt(pt); r.font.bold=True; r.font.color.rgb=AMBER
            r2=p.add_run(); r2.text=rest; r2.font.size=Pt(pt); r2.font.color.rgb=DARK; p.space_after=Pt(6)
        _notes(s,timing)
    s=prs.slides.add_slide(BLANK); _bg(s,WHITE); _header(s,kicker,title+"  —  worked answer",kc=AMBER)
    _stack_cards(s,[(TEAL,TEAL_T,"✅  Worked answer",answer)],CONTENT_TOP,CONTENT_BOTTOM,start=21,floor=16)
    return s

def add_image_slide(kicker,title,image,caption=""):
    """A full-width diagram slide (e.g. a worked DFD / Gantt / UML picture) with an optional caption."""
    s=prs.slides.add_slide(BLANK); _bg(s,WHITE); _header(s,kicker,title)
    ch=(_th([caption],12.1,17,0)+0.1) if caption else 0
    _place_image(s,image,0.6,CONTENT_TOP,12.1,CONTENT_BOTTOM-CONTENT_TOP-ch)
    if caption:
        tb=_box(s,0.6,CONTENT_BOTTOM-ch+0.05,12.1,ch); tb.word_wrap=True; p=tb.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
        r=p.add_run(); r.text=caption; r.font.size=Pt(17); r.font.italic=True; r.font.color.rgb=GREY
    return s

def _add_page_numbers():
    total=len(prs.slides._sldIdLst)
    for i,s in enumerate(prs.slides,1):
        try:
            h=str(s.background.fill.fore_color.rgb); rr,gg,bb=int(h[0:2],16),int(h[2:4],16),int(h[4:6],16)
            dark=(0.299*rr+0.587*gg+0.114*bb)<128
        except Exception: dark=False
        col=RGBColor(0xE8,0xF0,0xF7) if dark else GREY
        tb=_box(s,11.95,0.26,1.25,0.4); p=tb.paragraphs[0]; p.alignment=PP_ALIGN.RIGHT
        r=p.add_run(); r.text=f"{i} / {total}"; r.font.size=Pt(12); r.font.color.rgb=col

def save(filename):
    """Save the deck next to this toolkit (fifth/)."""
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),filename)
    prs.save(out); print("Saved",out,"with",len(prs.slides._sldIdLst),"slides"); return out

__all__=["prs","BLANK","SW","SH","IMG",
    "NAVY","BLUE","TEAL","AMBER","CORAL","LIGHT","PALET","WHITE","DARK","GREY","ROWALT",
    "BLUE_T","CORAL_T","TEAL_T","AMBER_T","Inches","Pt","RGBColor","PP_ALIGN","MSO_ANCHOR","MSO_SHAPE",
    "_bg","_box","_bar","_notes","_header","_card","_lines","_th","_card_h","_fit_pt","_stack_cards","_place_image",
    "add_title","add_outcomes","add_roadmap","add_divider","concept_understand","concept_apply",
    "add_table_slide","add_comparison_table","add_examples_table","add_activity","add_quiz",
    "add_summary","add_solved_problem","add_cheatsheet","add_glossary","add_image_slide","_add_page_numbers","save"]
