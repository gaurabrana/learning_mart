#!/usr/bin/env python3
"""Diagrams for IT242 (fifth) Unit 5 PART B — Conceptual Data Modelling (S22–S27).
Crow's-foot E-R diagrams in Valacich & George style: entity = rectangle with the name in a coloured
header and attributes listed inside; identifier UNDERLINED; (composite), {multivalued}, [derived].
Relationship ends: inner symbol (next to the entity) = MAXIMUM, outer symbol = MINIMUM.
   "||" exactly one · "o|" zero or one · "|<" one or many · "o<" zero or many
Running case = Model College SIS (fictional) — entities from fifth/CASE_BIBLE.md.
Comparisons/example sets are native PPTX tables in the deck (§7A); these PNGs are the spatial models.
Output -> fifth/images/s22_*.png … s27_*.png      Run: /usr/bin/python3 build_unit5b_images.py
"""
import os, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon, Ellipse, FancyArrowPatch

OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"images"); os.makedirs(OUT,exist_ok=True)
NAVY="#0C2B4A"; BLUE="#185FA5"; TEAL="#0F6E56"; AMBER="#B07A1E"; CORAL="#993C1D"
GREY="#55606B"; LGREY="#C7CFD6"; PALEB="#E6F1FB"; PALET="#E1F5EE"; PALEA="#FAEEDA"; PALEC="#FAECE7"
WHITE="#FFFFFF"; INK="#1A1A1A"
plt.rcParams["font.family"]="DejaVu Sans"

# ------------------------------------------------------------------ canvas: 10 data units = 1 inch
def canvas(w,h):
    fig=plt.figure(figsize=(w,h)); ax=fig.add_axes([0,0,1,1])
    ax.set_xlim(0,w*10); ax.set_ylim(0,h*10); ax.set_aspect("equal"); ax.axis("off")
    ax._rend=fig.canvas.get_renderer(); return fig,ax
def save(fig,name):
    fig.savefig(os.path.join(OUT,name),dpi=150,facecolor="white",bbox_inches="tight",pad_inches=0.12)
    plt.close(fig); print("wrote",name)
def textw(ax,t):
    """width of a drawn Text artist in data units"""
    bb=t.get_window_extent(ax._rend); inv=ax.transData.inverted()
    (x0,_),(x1,_)=inv.transform([(bb.x0,0),(bb.x1,0)]); return x1-x0
def title(ax,t,x,y,fs=15): ax.text(x,y,t,ha="center",va="center",color=NAVY,fontsize=fs,fontweight="bold")
def note(ax,t,x,y,fs=11,color=GREY,ha="center",style="italic",bold=False):
    ax.text(x,y,t,ha=ha,va="center",color=color,fontsize=fs,style=style,fontweight="bold" if bold else "normal",linespacing=1.3)
def rbox(ax,x,y,w,h,text,fc=BLUE,tc=WHITE,fs=11,ec="none",bold=True,lw=1.4):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=1.2",fc=fc,ec=ec,lw=lw,zorder=3))
    ax.text(x+w/2,y+h/2,text,ha="center",va="center",color=tc,fontsize=fs,fontweight="bold" if bold else "normal",zorder=4,linespacing=1.3)
def arrow(ax,x1,y1,x2,y2,color=NAVY,lw=2.0,rad=0.0,ms=18):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=ms,color=color,lw=lw,zorder=2,
                                 connectionstyle=f"arc3,rad={rad}"))

# ------------------------------------------------------------------ crow's-foot E-R primitives
HDR=4.4; ROW=3.1
class Ent:
    def __init__(s,x,y,w,h): s.x,s.y,s.w,s.h=x,y,w,h
    def top(s,f=0.5): return (s.x+s.w*f,s.y)
    def bot(s,f=0.5): return (s.x+s.w*f,s.y-s.h)
    def left(s,yy=None): return (s.x,s.y-s.h/2 if yy is None else yy)
    def right(s,yy=None): return (s.x+s.w,s.y-s.h/2 if yy is None else yy)
    @property
    def mid(s): return s.y-s.h/2

def entity(ax,x,y,w,name,attrs=(),color=BLUE,fs=12,afs=11,assoc=False):
    """x,y = top-left. attrs: '_id' = identifier (underlined). Returns Ent."""
    h=HDR+(len(attrs)*ROW+1.0 if attrs else 0)
    if assoc:   # associative entity: rounded corners (VG draws it as an entity with rounded corners)
        ax.add_patch(FancyBboxPatch((x,y-h),w,h,boxstyle="round,pad=0,rounding_size=1.6",fc=WHITE,ec=color,lw=1.8,zorder=3))
        ax.add_patch(FancyBboxPatch((x,y-HDR),w,HDR,boxstyle="round,pad=0,rounding_size=1.6",fc=color,ec=color,lw=1.8,zorder=3))
        if attrs: ax.add_patch(Rectangle((x+0.05,y-HDR),w-0.1,1.2,fc=color,ec="none",zorder=3))
    else:
        ax.add_patch(Rectangle((x,y-h),w,h,fc=WHITE,ec=color,lw=1.8,zorder=3))
        ax.add_patch(Rectangle((x,y-HDR),w,HDR,fc=color,ec=color,lw=1.8,zorder=3))
    t=ax.text(x+w/2,y-HDR/2,name,ha="center",va="center",color=WHITE,fontsize=fs,fontweight="bold",zorder=5)
    if textw(ax,t)>w-0.6: print("  !! name too wide:",name)
    for i,a in enumerate(attrs):
        ident=a.startswith("_"); s=a[1:] if ident else a
        yy=y-HDR-0.5-ROW*(i+0.5)
        t=ax.text(x+1.1,yy,s,ha="left",va="center",color=INK,fontsize=afs,fontweight="bold" if ident else "normal",zorder=5)
        tw=textw(ax,t)
        if tw>w-1.4: print("  !! attr too wide:",name,s)
        if ident: ax.plot([x+1.1,x+1.1+tw],[yy-1.05,yy-1.05],color=INK,lw=1.1,zorder=5)
    return Ent(x,y,w,h)

def _end(ax,P,Q,code,color,lw):
    """symbols at end P of a line whose next point is Q. code = min+max, e.g. 'o<' or '||'."""
    dx,dy=Q[0]-P[0],Q[1]-P[1]; L=math.hypot(dx,dy); dx,dy=dx/L,dy/L; nx,ny=-dy,dx
    mn,mx=code[0],code[1]; px,py=P
    if mx=="<":
        ax_,ay_=px+dx*2.7,py+dy*2.7
        for k in (-1.55,0,1.55):
            ax.plot([ax_,px+nx*k],[ay_,py+ny*k],color=color,lw=lw,zorder=4,solid_capstyle="round")
        d=4.0
    else:
        bx,by=px+dx*1.5,py+dy*1.5
        ax.plot([bx-nx*1.4,bx+nx*1.4],[by-ny*1.4,by+ny*1.4],color=color,lw=lw,zorder=4); d=2.9
    if mn=="o":
        cx,cy=px+dx*(d+0.55),py+dy*(d+0.55)
        ax.add_patch(Circle((cx,cy),0.85,fc=WHITE,ec=color,lw=lw,zorder=5))
    else:
        bx,by=px+dx*d,py+dy*d
        ax.plot([bx-nx*1.4,bx+nx*1.4],[by-ny*1.4,by+ny*1.4],color=color,lw=lw,zorder=4)

def rel(ax,pts,c1,c2,label=None,lpos=None,color=NAVY,lw=1.8,fs=11,lcolor=None,ha="center"):
    """pts: polyline from entity-1 border to entity-2 border. c1/c2: end codes at each entity."""
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    ax.plot(xs,ys,color=color,lw=lw,zorder=2,solid_joinstyle="miter")
    if c1: _end(ax,pts[0],pts[1],c1,color,lw)
    if c2: _end(ax,pts[-1],pts[-2],c2,color,lw)
    if label and lpos:
        ax.text(lpos[0],lpos[1],label,ha=ha,va="center",fontsize=fs,color=lcolor or NAVY,style="italic",zorder=6,
                bbox=dict(fc=WHITE,ec="none",pad=0.6))

def diamond(ax,cx,cy,w,h,text,fc=PALEA,ec=AMBER,fs=11):
    ax.add_patch(Polygon([(cx-w/2,cy),(cx,cy+h/2),(cx+w/2,cy),(cx,cy-h/2)],closed=True,fc=fc,ec=ec,lw=1.8,zorder=3))
    ax.text(cx,cy,text,ha="center",va="center",fontsize=fs,color=NAVY,fontweight="bold",zorder=4,linespacing=1.2)

# ================================================================== S22
def s22_modeling_levels():
    fig,ax=canvas(8.4,6.2)
    title(ax,"Three levels of data model — this deck is the FIRST",42,59,fs=14)
    lv=[("CONCEPTUAL data model  (Analysis — Unit 5b)",TEAL,PALET,
         "WHAT data the college needs and how it relates.\nE-R diagram: STUDENT —belongs to— PROGRAMME.\nNo tables, no data types, no software chosen."),
        ("LOGICAL data model  (Design — Unit 6)",BLUE,PALEB,
         "Relations with keys: STUDENT(student_id, name,\n… , programme_code FK). Normalised to 3NF.\nStill independent of MySQL / Oracle."),
        ("PHYSICAL data model  (Design → Implementation)",AMBER,PALEA,
         "Real MySQL tables: student_id INT PRIMARY KEY,\nname VARCHAR(80), indexes, storage.\nTied to one DBMS product.")]
    y=52
    for t,c,pc,body in lv:
        ax.add_patch(Rectangle((3,y-14.5),78,14.5,fc=pc,ec=c,lw=1.8,zorder=2))
        ax.add_patch(Rectangle((3,y-4.2),78,4.2,fc=c,ec=c,lw=1.8,zorder=3))
        ax.text(42,y-2.1,t,ha="center",va="center",color=WHITE,fontsize=12.5,fontweight="bold",zorder=4)
        ax.text(5,y-9.3,body,ha="left",va="center",color=INK,fontsize=11.5,zorder=4,linespacing=1.35)
        if y>20: arrow(ax,42,y-14.6,42,y-17.4,color=GREY,lw=2.2)
        y-=17.6
    note(ax,"More technical detail  ↓      ·      more business meaning  ↑",42,0.2,fs=11)
    save(fig,"s22_modeling_levels.png")

def s22_topdown_bottomup():
    fig,ax=canvas(8.4,6.4)
    title(ax,"Two directions to gather data requirements",42,61,fs=14)
    # top-down column
    rbox(ax,2,44,36,12,"TOP-DOWN\nstart from the business:\nmission, rules, interviews",fc=TEAL,fs=11.5)
    arrow(ax,20,43.5,20,30,color=TEAL,lw=2.6)
    note(ax,"'What things does the\ncollege keep track of?'",21,36.8,fs=10.5,color=TEAL,ha="left")
    # bottom-up column
    rbox(ax,46,44,36,12,"BOTTOM-UP\nstart from documents:\nforms, receipts, reports",fc=AMBER,fs=11.5)
    arrow(ax,64,43.5,64,30,color=AMBER,lw=2.6)
    note(ax,"'Which fields are\non each form?'",65,36.8,fs=10.5,color=AMBER,ha="left")
    # meeting point
    rbox(ax,10,17,64,12.5,"CONCEPTUAL E-R MODEL\nentities · relationships (mostly top-down)\nattributes · identifiers (mostly bottom-up)",fc=NAVY,fs=11.5)
    # mini fee receipt
    ax.add_patch(Rectangle((50,1),32,13,fc=WHITE,ec=GREY,lw=1.2,zorder=3))
    ax.text(66,12.2,"FEE RECEIPT  (bottom-up source)",ha="center",fontsize=9.5,color=GREY,fontweight="bold",zorder=4)
    for i,f in enumerate(["Receipt no: 2083-0457","Student ID: 10234   Sem: 5","Amount: NPR 32,500   via eSewa","Date: 2083-08-12 (BS)"]):
        ax.text(51.5,9.6-i*2.4,f,ha="left",fontsize=9.3,color=INK,zorder=4,family="DejaVu Sans Mono")
    arrow(ax,58,14.2,52,16.8,color=AMBER,lw=1.6)
    ax.text(3,9.5,"Principal: 'A student\nbelongs to one programme\nand pays fees each\nsemester.'",ha="left",va="center",fontsize=10,color=TEAL,style="italic")
    arrow(ax,16,14.5,22,16.8,color=TEAL,lw=1.6)
    save(fig,"s22_topdown_bottomup.png")

# ================================================================== S23
def s23_entity_instance():
    fig,ax=canvas(8.6,6.0)
    title(ax,"Entity TYPE (the template)  vs  entity INSTANCES (the rows)",43,57,fs=13)
    entity(ax,2,48,24,"STUDENT",["_student_id","name","dob","{phone}","address"],fs=13,afs=11.5)
    note(ax,"ONE entity type\n= one box in the ERD",14,24,fs=11,color=BLUE,bold=True,style="normal")
    arrow(ax,27,38,33,38,color=GREY,lw=2.4)
    note(ax,"has many\ninstances",30,43,fs=10)
    # instance table
    cols=["student_id","name","dob (BS)","address"]; xw=[11,17,11,10]; x0=34; y0=48
    x=x0
    for c,w in zip(cols,xw):
        ax.add_patch(Rectangle((x,y0-4),w,4,fc=NAVY,ec=WHITE,lw=1,zorder=3)); ax.text(x+w/2,y0-2,c,ha="center",va="center",color=WHITE,fontsize=10,fontweight="bold",zorder=4); x+=w
    rows=[["10234","Sita Gurung","2061-03-14","Pokhara"],["10235","Bikash Thapa","2060-11-02","Syangja"],
          ["10236","Anisha Pariyar","2061-07-21","Lekhnath"],["10237","Ramesh K.C.","2060-01-30","Baglung"]]
    for i,r in enumerate(rows):
        x=x0; yy=y0-4-(i+1)*4.4
        for v,w in zip(r,xw):
            ax.add_patch(Rectangle((x,yy),w,4.4,fc=WHITE if i%2==0 else PALEB,ec=LGREY,lw=1,zorder=3))
            ax.text(x+w/2,yy+2.2,v,ha="center",va="center",fontsize=10,color=INK,zorder=4); x+=w
    note(ax,"MANY instances = the actual students\n(about 1,800 rows at Model College)",57,17,fs=11,color=TEAL,bold=True,style="normal")
    note(ax,"Name the TYPE in the singular: STUDENT, not STUDENTS.",43,4,fs=11.5,color=CORAL,bold=True,style="normal")
    save(fig,"s23_entity_instance.png")

def s23_attribute_kinds():
    fig,ax=canvas(8.6,6.2)
    title(ax,"Kinds of attribute — Valacich & George notation inside the box",43,59,fs=13)
    e=entity(ax,3,52,36,"STUDENT",["_student_id","name (first_name, last_name)","dob","{phone}",
                                     "address (ward, municipality, district)","[age]","email  (optional)"],fs=13,afs=11)
    calls=[(0,"underlined = IDENTIFIER (primary key)",BLUE),(1,"( ) = COMPOSITE — made of parts",TEAL),
           (3,"{ } = MULTIVALUED — several values",AMBER),(5,"[ ] = DERIVED — computed from dob",CORAL),
           (6,"optional — may be empty for a student",GREY)]
    for i,t,c in calls:
        yy=52-HDR-0.5-ROW*(i+0.5)
        ty=yy if i!=6 else yy-1.5
        ax.text(48,ty,t,ha="left",va="center",fontsize=11,color=c,fontweight="bold")
        ax.plot([e.x+e.w+0.6,47.2],[yy,ty],color=c,lw=1.4)
    note(ax,"Also simple / single-valued / stored / required — the 'default' kinds.\n"
            "address is composite (3 parts);  phone is multivalued (a student may have 2–3 numbers).",43,15,fs=10.5)
    note(ax,"Conceptual model: NO data types, NO foreign keys — those come in design (Unit 6).",43,5,fs=11,color=NAVY,bold=True,style="normal")
    save(fig,"s23_attribute_kinds.png")

def s23_narrative_erd():
    fig,ax=canvas(13.2,5.8)
    title(ax,"First-cut E-R model from the college narrative  (cardinalities are added in S24)",66,56,fs=14)
    T=entity(ax,4,50,23,"TEACHER",["_teacher_id","name","department"])
    C=entity(ax,37,50,23,"COURSE",["_course_code","title","credit","semester"])
    P=entity(ax,70,50,23,"PROGRAMME",["_programme_code","name","years"])
    G=entity(ax,103,50,24,"GUARDIAN",["_guardian_id","name","phone","relation"])
    Y=entity(ax,4,22,23,"PAYMENT",["_payment_id","amount","method","paid_on"])
    F=entity(ax,37,22,23,"FEE_INVOICE",["_invoice_no","semester","amount","due_date"])
    S=entity(ax,70,22,23,"STUDENT",["_student_id","name","dob","{phone}","address"])
    rel(ax,[T.right(43),C.left(43)],None,None,"teaches",(32,46))
    rel(ax,[C.right(43),P.left(43)],None,None,"offers",(65,46))
    rel(ax,[P.bot(0.7),(P.x+P.w*0.7,S.y)],None,None,"admits",(P.x+P.w*0.7+0.4,29),ha="left")
    rel(ax,[S.right(16),(115,16),G.bot(12/24)],None,None,"has",(115,24))
    rel(ax,[(S.x+4,S.y),(S.x+4,29),(C.x+C.w*0.6,29),C.bot(0.6)],None,None,"takes",(62,29))
    rel(ax,[S.left(12),F.right(12)],None,None,"is billed",(65,15))
    rel(ax,[F.left(12),Y.right(12)],None,None,"settles",(32,15))
    note(ax,"Nouns → entities or attributes ·  verbs → relationships ·  plain lines = cardinality not decided yet",66,-2.6,fs=11)
    save(fig,"s23_narrative_erd.png")

# ================================================================== S24
def s24_crowsfoot_symbols():
    fig,ax=canvas(8.6,6.2)
    title(ax,"Crow's-foot end symbols — read the symbol next to the FAR entity",43,59,fs=13)
    rows=[("||","exactly one","mandatory one","min 1 · max 1","(1,1)"),
          ("o|","zero or one","optional one","min 0 · max 1","(0,1)"),
          ("|<","one or many","mandatory many","min 1 · max N","(1,N)"),
          ("o<","zero or many","optional many","min 0 · max N","(0,N)")]
    ax.text(5,51.5,"symbol",fontsize=10.5,color=GREY,fontweight="bold")
    ax.text(36,51.5,"meaning",fontsize=10.5,color=GREY,fontweight="bold")
    ax.text(70,51.5,"Chen (min,max)",fontsize=10.5,color=GREY,fontweight="bold")
    for i,(code,m1,m2,mm,chen) in enumerate(rows):
        y=44-i*10.5
        ax.plot([3,30],[y,y],color=NAVY,lw=2.0,zorder=2)
        ax.add_patch(Rectangle((30,y-2.6),2.2,5.2,fc=BLUE,ec=BLUE,zorder=3))
        _end(ax,(30,y),(3,y),code,NAVY,2.0)
        ax.text(36,y+1.4,m1,fontsize=12.5,color=NAVY,fontweight="bold",va="center")
        ax.text(36,y-2.0,m2+"  ·  "+mm,fontsize=10.5,color=GREY,va="center")
        ax.text(74,y,chen,fontsize=12.5,color=CORAL,fontweight="bold",va="center",ha="center")
    note(ax,"INNER symbol (touching the entity) = MAXIMUM:  bar = 1,  crow's foot = many",43,6.5,fs=11,color=AMBER,bold=True,style="normal")
    note(ax,"OUTER symbol (further along the line) = MINIMUM:  circle = 0,  bar = 1",43,2.5,fs=11,color=TEAL,bold=True,style="normal")
    save(fig,"s24_crowsfoot_symbols.png")

def s24_degree():
    fig,ax=canvas(13.2,5.4)
    for x in (44,88): ax.plot([x,x],[3,50],color=LGREY,lw=1.2,ls="--")
    title(ax,"UNARY (degree 1)",22,51,fs=13); title(ax,"BINARY (degree 2)",66,51,fs=13); title(ax,"TERNARY (degree 3)",110,51,fs=13)
    # unary
    C=entity(ax,10,38,22,"COURSE",fs=12.5)
    rel(ax,[C.right(C.mid+1.2),(39,C.mid+1.2),(39,24),(C.x+C.w*0.6,24),C.bot(0.6)],"o<","o<","is prerequisite for",(25,20.5),fs=10.5)
    note(ax,"one entity type related to ITSELF\nIT 220 is prerequisite for IT 242",22,9,fs=10.5)
    # binary
    S=entity(ax,50,38,19,"STUDENT",fs=12.5); P=entity(ax,50,20,19,"PROGRAMME",fs=12)
    rel(ax,[S.bot(0.5),P.top(0.5)],"o<","||","belongs to",(62,27),fs=10.5,ha="left")
    note(ax,"two entity types — the most common\n(about 80–90% of real relationships)",66,7,fs=10.5)
    # ternary
    diamond(ax,110,27,16,10,"records\nmarks",fs=10)
    S2=entity(ax,92,44,15,"STUDENT",fs=11); C2=entity(ax,113,44,15,"COURSE",fs=11); E2=entity(ax,101.5,14,17,"EXAM_TYPE",fs=11)
    rel(ax,[S2.bot(0.5),(99.5,27),(102,27)],None,None); rel(ax,[C2.bot(0.5),(120.5,27),(118,27)],None,None)
    rel(ax,[E2.top(0.5),(110,22)],None,None)
    note(ax,"three entity types in ONE fact:\n'Sita scored 68 in IT 242 in the board exam'",110,3.5,fs=10.5)
    save(fig,"s24_degree.png")

def s24_cardinality_read():
    fig,ax=canvas(13.2,5.0)
    title(ax,"Reading one relationship in BOTH directions",66,47,fs=14)
    P=entity(ax,6,34,26,"PROGRAMME",["_programme_code","name"],fs=13)
    S=entity(ax,100,34,26,"STUDENT",["_student_id","name"],fs=13)
    y=P.mid
    rel(ax,[P.right(y),S.left(y)],"||","o<","enrols / belongs to",(66,y+3.2),fs=12)
    # left→right reading
    arrow(ax,40,y-6,92,y-6,color=TEAL,lw=2.0)
    note(ax,"Each PROGRAMME enrols ZERO or MANY students   (read the symbol at STUDENT: o<)",66,y-10,fs=12,color=TEAL,bold=True,style="normal")
    arrow(ax,92,y-14,40,y-14,color=AMBER,lw=2.0)
    note(ax,"Each STUDENT belongs to EXACTLY ONE programme   (read the symbol at PROGRAMME: ||)",66,y-18,fs=12,color=AMBER,bold=True,style="normal")
    ax.annotate("min 1, max 1",xy=(P.x+P.w+2.2,y+1.6),xytext=(P.x+P.w+3,y+9),fontsize=10.5,color=AMBER,
                arrowprops=dict(arrowstyle="-|>",color=AMBER,lw=1.2))
    ax.annotate("min 0, max many",xy=(S.x-4.6,y+1.0),xytext=(S.x-16,y+9),fontsize=10.5,color=TEAL,
                arrowprops=dict(arrowstyle="-|>",color=TEAL,lw=1.2))
    save(fig,"s24_cardinality_read.png")

def s24_chen_vs_crowsfoot():
    fig,ax=canvas(13.2,5.8)
    ax.plot([3,129],[29,29],color=LGREY,lw=1.2,ls="--")
    note(ax,"CROW'S FOOT  (Valacich & George — this course)",4,54,fs=12.5,color=BLUE,ha="left",bold=True,style="normal")
    P=entity(ax,14,49,26,"PROGRAMME",["_programme_code","name"],fs=12.5)
    S=entity(ax,92,49,26,"STUDENT",["_student_id","name"],fs=12.5)
    rel(ax,[P.right(P.mid),S.left(P.mid)],"||","o<","enrols",(66,P.mid+2.6),fs=11.5)
    note(ax,"attributes INSIDE the box · cardinality as end symbols",66,P.mid-4.5,fs=10.5)
    note(ax,"CHEN  (IT 220 DBMS — same meaning)",4,26,fs=12.5,color=CORAL,ha="left",bold=True,style="normal")
    ax.add_patch(Rectangle((14,8),24,7,fc=WHITE,ec=NAVY,lw=1.8,zorder=3)); ax.text(26,11.5,"PROGRAMME",ha="center",va="center",fontsize=11.5,fontweight="bold",color=NAVY,zorder=4)
    ax.add_patch(Rectangle((94,8),22,7,fc=WHITE,ec=NAVY,lw=1.8,zorder=3)); ax.text(105,11.5,"STUDENT",ha="center",va="center",fontsize=11.5,fontweight="bold",color=NAVY,zorder=4)
    diamond(ax,66,11.5,18,9,"ENROLS",fs=10.5)
    ax.plot([38,57],[11.5,11.5],color=NAVY,lw=1.8); ax.plot([75,94],[12.2,12.2],color=NAVY,lw=1.6); ax.plot([75,94],[10.8,10.8],color=NAVY,lw=1.6)
    ax.text(47,13.3,"1",fontsize=12,color=CORAL,fontweight="bold",ha="center"); ax.text(85,13.8,"N",fontsize=12,color=CORAL,fontweight="bold",ha="center")
    for (cx,cy,t,u) in [(12,22,"programme_code",True),(36,22,"name",False),(96,22,"student_id",True),(118,22,"name",False)]:
        ax.add_patch(Ellipse((cx,cy),19 if u else 11,4.6,fc=PALEB,ec=BLUE,lw=1.3,zorder=3))
        t_=ax.text(cx,cy,t,ha="center",va="center",fontsize=9.5,color=INK,zorder=4)
        if u: w=textw(ax,t_); ax.plot([cx-w/2,cx+w/2],[cy-1.2,cy-1.2],color=INK,lw=1,zorder=5)
    ax.plot([16,22],[19.7,15],color=BLUE,lw=1.1); ax.plot([34,30],[19.7,15],color=BLUE,lw=1.1)
    ax.plot([99,103],[19.7,15],color=BLUE,lw=1.1); ax.plot([115,110],[19.7,15],color=BLUE,lw=1.1)
    note(ax,"attributes = ovals · relationship = diamond · 1 : N labels · double line = total (mandatory) participation",66,3,fs=10.5)
    save(fig,"s24_chen_vs_crowsfoot.png")

def s24_six_relationships():
    fig,ax=canvas(13.4,6.0)
    title(ax,"Solved: cardinalities for six Model College relationships",67,57.5,fs=14)
    cells=[("(a)","PROGRAMME","STUDENT","||","o<","enrols","a new programme may have 0 students; every student is in exactly 1"),
           ("(b)","STUDENT","GUARDIAN","||","|<","has","every student lists ≥1 guardian; a guardian record belongs to 1 student"),
           ("(c)","STUDENT","COURSE","o<","o<","takes","M:N — a fresher may have 0 courses yet; a new elective 0 students"),
           ("(d)","FEE_INVOICE","PAYMENT","||","o<","is settled by","unpaid invoice = 0 payments; instalments = many; payment → 1 invoice"),
           ("(e)","TEACHER","PROGRAMME","||","o|","coordinates","1:1 — each programme has exactly 1 coordinator; most teachers coordinate none"),
           ("(f)","STUDENT","EXAM_FORM","||","o<","submits","0 forms before the first exam; each form is from exactly 1 student")]
    for k,(tag,a,b,ca,cb,lab,why) in enumerate(cells):
        col=k%2; row=k//2; x0=2+col*67; y0=48-row*16.5
        ax.text(x0,y0-3,tag,fontsize=12.5,color=AMBER,fontweight="bold",va="center")
        A=entity(ax,x0+5,y0,20,a,fs=11); B=entity(ax,x0+42,y0,20,b,fs=11)
        rel(ax,[A.right(A.mid),B.left(A.mid)],ca,cb,lab,(x0+35,A.mid+2.6),fs=10.5)
        ax.text(x0+5,y0-7.8,why,fontsize=9.6,color=GREY,va="center",style="italic")
    save(fig,"s24_six_relationships.png")

# ================================================================== S25
def s25_mn_resolve():
    fig,ax=canvas(13.2,6.0)
    note(ax,"BEFORE — M:N relationship: where would 'semester' and 'year' live?",4,57,fs=12.5,color=CORAL,ha="left",bold=True,style="normal")
    S=entity(ax,10,52,22,"STUDENT",["_student_id","name"]); C=entity(ax,100,52,22,"COURSE",["_course_code","title"])
    rel(ax,[S.right(S.mid),C.left(S.mid)],"o<","o<","takes   (semester? year?)",(66,S.mid+2.6),fs=11)
    arrow(ax,66,36,66,30,color=GREY,lw=2.6); note(ax,"resolve with an ASSOCIATIVE ENTITY",68,33,fs=11,color=GREY,ha="left")
    note(ax,"AFTER — two 1:M relationships; the 'many' ends point AT the associative entity",4,26.5,fs=12.5,color=TEAL,ha="left",bold=True,style="normal")
    S2=entity(ax,6,21,22,"STUDENT",["_student_id","name"]); C2=entity(ax,104,21,22,"COURSE",["_course_code","title"])
    E=entity(ax,53,22,26,"ENROLMENT",["semester","year","grade  (optional)"],color=TEAL,assoc=True)
    y=S2.mid
    rel(ax,[S2.right(y),E.left(y)],"||","o<","has",(40.5,y+2.6),fs=11)
    rel(ax,[E.right(y),C2.left(y)],">o"[::-1] if False else "o<","||","is for",(91.5,y+2.6),fs=11)
    note(ax,"identifier = student + course + semester + year",66,2.2,fs=10.5,color=TEAL)
    save(fig,"s25_mn_resolve.png")

def s25_unary_prereq():
    fig,ax=canvas(13.2,5.4)
    for x in (52,): ax.plot([x,x],[3,49],color=LGREY,lw=1.2,ls="--")
    title(ax,"(a) unary M:N as a relationship",26,51,fs=13); title(ax,"(b) same, as an associative entity",92,51,fs=13)
    C=entity(ax,10,40,24,"COURSE",["_course_code","title","credit"])
    rel(ax,[C.right(C.mid+3),(46,C.mid+3),(46,14),(C.x+C.w*0.5,14),C.bot(0.5)],"o<","o<","is prerequisite for",(28,16.5),fs=10.5)
    note(ax,"no attributes of its own → may stay a relationship",26,4,fs=10.5)
    C2=entity(ax,58,40,24,"COURSE",["_course_code","title","credit"])
    P=entity(ax,98,24,26,"PREREQUISITE",["min_grade  (e.g. C)"],color=TEAL,assoc=True)
    rel(ax,[C2.right(36),(110,36),P.top(12/26)],"||","o<","is required by",(96,38.8),fs=10.5)
    rel(ax,[C2.bot(0.5),(70,P.mid),P.left(P.mid)],"||","o<","requires",(84,P.mid+2.4),fs=10.5)
    note(ax,"gets an attribute (min_grade) → becomes an associative entity\nrow: IT 242 requires IT 220 with min_grade C",92,5,fs=10.5)
    save(fig,"s25_unary_prereq.png")

def s25_ternary_marks():
    fig,ax=canvas(13.2,5.8)
    ax.plot([58,58],[3,52],color=LGREY,lw=1.2,ls="--")
    title(ax,"(a) ternary relationship",28,55,fs=13); title(ax,"(b) as associative entity MARKS",95,55,fs=13)
    S=entity(ax,3,48,18,"STUDENT",fs=11.5); C=entity(ax,35,48,18,"COURSE",fs=11.5); E=entity(ax,18,12,20,"EXAM_TYPE",fs=11.5)
    diamond(ax,28,28,17,10,"records\nmarks",fs=10)
    ax.plot([12,12,19.5],[S.y-S.h,28,28],color=NAVY,lw=1.8,zorder=2)
    ax.plot([44,44,36.5],[C.y-C.h,28,28],color=NAVY,lw=1.8,zorder=2)
    ax.plot([28,28],[23,12],color=NAVY,lw=1.8,zorder=2)
    ax.text(40,19.5,"attribute:\nmarks",fontsize=10.5,color=AMBER,ha="left",va="center",fontweight="bold")
    note(ax,"one fact needs all THREE at once",28,3,fs=10.5)
    S2=entity(ax,63,48,20,"STUDENT",["_student_id"]); C2=entity(ax,107,48,20,"COURSE",["_course_code"])
    E2=entity(ax,63,26,20,"EXAM_TYPE",["_exam_type","weight"])
    M=entity(ax,98,24,24,"MARKS",["marks"],color=TEAL,assoc=True)
    rel(ax,[S2.right(S2.mid),(103,S2.mid),M.top(5/24)],"||","o<",None)
    rel(ax,[C2.bot(0.6),(C2.x+C2.w*0.6,M.y)],"||","o<",None)
    rel(ax,[E2.right(M.mid-1),M.left(M.mid-1)],"||","o<",None)
    note(ax,"identifier = student + course + exam_type\n(matches MARKS in the case bible)",95,4,fs=10.5,color=TEAL)
    save(fig,"s25_ternary_marks.png")

def s25_sis_academic():
    fig,ax=canvas(13.2,5.9)
    title(ax,"SIS walk-through — the academic side (crow's foot, all cardinalities)",66,57,fs=14)
    T=entity(ax,8,52,22,"TEACHER",["_teacher_id","name","department"])
    P=entity(ax,72,52,22,"PROGRAMME",["_programme_code","name","years"])
    G=entity(ax,104,52,22,"GUARDIAN",["_guardian_id","name","phone","relation"])
    C=entity(ax,8,25,22,"COURSE",["_course_code","title","credit","semester"])
    E=entity(ax,40,25,22,"ENROLMENT",["semester","year"],color=TEAL,assoc=True)
    S=entity(ax,72,25,22,"STUDENT",["_student_id","name","dob","{phone}","address"])
    rel(ax,[T.right(45),P.left(45)],"||","o|","coordinates",(51,47.6),fs=10.5)
    rel(ax,[T.bot(0.4),C.top(0.4)],"||","o<","teaches",(17.4,31.4),fs=10.5,ha="right")
    rel(ax,[P.bot(0.2),(P.x+P.w*0.2,31.5),(C.x+C.w*0.75,31.5),C.top(0.75)],"||","|<","offers",(50,31.5),fs=10.5)
    rel(ax,[P.bot(0.75),S.top(0.75)],"||","o<","enrols",(P.x+P.w*0.75+0.8,31.5),fs=10.5,ha="left")
    rel(ax,[S.right(21),(115,21),G.bot(0.5)],"||","|<","has",(116,27),fs=10.5,ha="left")
    rel(ax,[C.right(19),E.left(19)],"||","o<",None)
    rel(ax,[E.right(19),S.left(19)],"o<","||",None)
    rel(ax,[C.left(14),(3,14),(3,3.5),(C.x+C.w*0.5,3.5),C.bot(0.5)],"o<","o<","is prerequisite for",(21,3.5),fs=10.5,ha="left")
    note(ax,"teal rounded box = associative entity",56,9,fs=10.5,color=TEAL)
    save(fig,"s25_sis_academic.png")

# ================================================================== S26
def _subtypes(ax,sup,subs,total,disjoint,disc=None,vals=None,cy=None,color=NAVY):
    """VG-style specialisation: supertype → circle (d/o) → subtypes. total = double line."""
    cx=sup.x+sup.w/2; cy=cy if cy is not None else sup.y-sup.h-6
    top=sup.y-sup.h
    if total:
        ax.plot([cx-0.5,cx-0.5],[top,cy+1.8],color=color,lw=1.6,zorder=2); ax.plot([cx+0.5,cx+0.5],[top,cy+1.8],color=color,lw=1.6,zorder=2)
    else: ax.plot([cx,cx],[top,cy+1.8],color=color,lw=1.6,zorder=2)
    ax.add_patch(Circle((cx,cy),1.9,fc=WHITE,ec=color,lw=1.6,zorder=4))
    ax.text(cx,cy,"d" if disjoint else "o",ha="center",va="center",fontsize=12,fontweight="bold",color=CORAL,zorder=5)
    for i,s in enumerate(subs):
        sx=s.x+s.w/2
        ax.plot([cx,sx,sx],[cy-1.9 if abs(sx-cx)<0.1 else cy,cy if abs(sx-cx)>=0.1 else cy-1.9,s.y],color=color,lw=1.6,zorder=2) if False else None
        ax.plot([cx,sx],[cy,cy],color=color,lw=1.6,zorder=1); ax.plot([sx,sx],[cy,s.y],color=color,lw=1.6,zorder=2)
        if vals: ax.text(sx+0.8,(cy+s.y)/2,vals[i],ha="left",va="center",fontsize=10,color=CORAL,style="italic")
    if disc: ax.text(cx+1.6,(top+cy+1.9)/2,disc,ha="left",va="center",fontsize=10.5,color=CORAL,fontweight="bold")

def s26_payment_subtypes():
    fig,ax=canvas(8.8,6.2)
    title(ax,"Supertype / subtypes — PAYMENT  (total, disjoint)",44,59,fs=13)
    P=entity(ax,30,54,28,"PAYMENT",["_payment_id","amount","paid_on","method"],fs=12.5)
    A=entity(ax,2,23,25,"CASH_PAYMENT",["receipt_book_no","received_by"],fs=11)
    B=entity(ax,31.5,23,25,"ONLINE_PAYMENT",["wallet (eSewa/Khalti)","txn_ref"],fs=11)
    C=entity(ax,61,23,25,"BANK_DEPOSIT",["bank_name","voucher_no"],fs=11)
    _subtypes(ax,P,[A,B,C],True,True,"discriminator: method",['"cash"','"eSewa" | "Khalti"','"bank"'],cy=29)
    note(ax,"shared attributes stay in the SUPERTYPE; each subtype holds only what is unique to it\n"
            "double line = TOTAL (every payment is one of these) · d = DISJOINT (only one of them)",44,3.5,fs=10.5)
    save(fig,"s26_payment_subtypes.png")

def s26_person_hierarchy():
    fig,ax=canvas(13.2,5.8)
    title(ax,"Solved: PERSON supertype in the college SIS  (total specialisation, OVERLAP rule)",66,56,fs=14)
    P=entity(ax,50,51,32,"PERSON",["_person_id","name","dob","phone","address"],fs=13)
    S=entity(ax,6,20,30,"STUDENT",["student_id (TU reg.)","programme (via rel.)"],fs=12)
    T=entity(ax,51,20,30,"TEACHER",["department","qualification"],fs=12)
    F=entity(ax,96,20,30,"STAFF",["post","section"],fs=12)
    ax.text(84,33,"discriminator (multivalued flags):\nis_student · is_teacher · is_staff",ha="left",va="center",fontsize=10.5,color=CORAL,fontweight="bold")
    _subtypes(ax,P,[S,T,F],True,False,None,
              ['is_student = Y','is_teacher = Y','is_staff = Y'],cy=26)
    note(ax,"o = OVERLAP: the accountant (STAFF) who studies evening BBS is ALSO a STUDENT.  Double line = TOTAL: every PERSON stored is at least one subtype.",66,2.5,fs=10.5)
    save(fig,"s26_person_hierarchy.png")

def s26_constraint_grid():
    fig,ax=canvas(13.2,6.2)
    ax.plot([66,66],[2,60],color=LGREY,lw=1.2,ls="--"); ax.plot([2,130],[32.6,32.6],color=LGREY,lw=1.2,ls="--")
    def quad(x0,y0,ttl,sup,a,b,total,disj,foot):
        ax.text(x0+31,y0+28,ttl,ha="center",fontsize=12,fontweight="bold",color=NAVY)
        P=entity(ax,x0+19,y0+25,24,sup,fs=11)
        A=entity(ax,x0+3,y0+11,25,a,fs=10.5); B=entity(ax,x0+34,y0+11,25,b,fs=10.5)
        _subtypes(ax,P,[A,B],total,disj,cy=y0+14.3)
        ax.text(x0+31,y0+2,foot,ha="center",fontsize=9.8,color=GREY,style="italic")
    quad(2,33,"TOTAL + DISJOINT","PAYMENT","CASH_PAYMENT","ONLINE_PAYMENT",True,True,"every payment is exactly ONE kind")
    quad(68,33,"PARTIAL + DISJOINT","STAFF","ACCOUNTANT","LIBRARIAN",False,True,"a peon or guard is neither — and none is both")
    quad(2,2,"TOTAL + OVERLAP","PERSON","STUDENT","TEACHER",True,False,"everyone is ≥1 kind; a teacher may also study")
    quad(68,2,"PARTIAL + OVERLAP","COURSE","LAB_COURSE","ONLINE_COURSE",False,False,"many courses are neither; some are both")
    save(fig,"s26_constraint_grid.png")

def s26_integrity():
    fig,ax=canvas(13.2,5.6)
    title(ax,"Business rules the database must enforce — FEE_INVOICE and PAYMENT",66,54,fs=14)
    def table(x0,y0,name,cols,ws,rows,bad):
        ax.text(x0,y0+1.8,name,fontsize=12,fontweight="bold",color=NAVY)
        x=x0
        for c,w in zip(cols,ws):
            ax.add_patch(Rectangle((x,y0-4),w,4,fc=NAVY,ec=WHITE,lw=1)); ax.text(x+w/2,y0-2,c,ha="center",va="center",color=WHITE,fontsize=10,fontweight="bold"); x+=w
        for i,r in enumerate(rows):
            x=x0; yy=y0-4-(i+1)*4.3
            for j,(v,w) in enumerate(zip(r,ws)):
                fc=PALEC if (i,j) in bad else (WHITE if i%2==0 else PALEB)
                ax.add_patch(Rectangle((x,yy),w,4.3,fc=fc,ec=LGREY,lw=1))
                ax.text(x+w/2,yy+2.15,v,ha="center",va="center",fontsize=10,color=CORAL if (i,j) in bad else INK,fontweight="bold" if (i,j) in bad else "normal"); x+=w
    table(3,46,"FEE_INVOICE",["invoice_no","student","semester","amount","due_date"],[11,9,9,10,11],
          [["INV-501","10234","5","32,500","2083-08-15"],["INV-502","10235","5","32,500","2083-08-15"],["(blank)","10236","5","32,500","2083-08-15"],["INV-504","10237","5","-500","2083-08-15"]],
          {(2,0),(3,3)})
    table(70,46,"PAYMENT",["payment_id","invoice_no","amount","method"],[12,12,10,12],
          [["P-9001","INV-501","32,500","eSewa"],["P-9002","INV-502","15,000","cash"],["P-9003","INV-999","20,000","Khalti"],["P-9004","INV-502","17,500","cheque"]],
          {(2,1),(3,3)})
    msgs=[(3,"✗ ENTITY INTEGRITY — identifier invoice_no can never be null",CORAL),
          (3,"✗ DOMAIN — amount must be a positive number (NPR)",CORAL),
          (70,"✗ REFERENTIAL INTEGRITY — INV-999 does not exist",CORAL),
          (70,"✗ DOMAIN — method ∈ {cash, eSewa, Khalti, bank}",CORAL)]
    for k,(x,t,c) in enumerate(msgs):
        ax.text(x,17-(k%2)*4.2,t,fontsize=10.8,color=c,fontweight="bold")
    ax.text(3,5,"✓ TRIGGERING OPERATION — when an EXAM_FORM is inserted: IF the student's unpaid invoice balance > 0 THEN reject the form",
            fontsize=10.8,color=TEAL,fontweight="bold")
    save(fig,"s26_integrity.png")

# ================================================================== S27
def s27_packaged_flow():
    fig,ax=canvas(13.2,5.6)
    title(ax,"Packaged data models — start from a template, then adapt it to the college",66,54,fs=14)
    cols=[("UNIVERSAL model\n(any organisation)",GREY,["PARTY","PARTY_ROLE","AGREEMENT","PRODUCT","INVOICE","PAYMENT"]),
          ("INDUSTRY model\n(higher education)",BLUE,["PERSON","LEARNER / INSTRUCTOR","ACADEMIC_PROGRAM","COURSE_OFFERING","ENROLLMENT","STUDENT_ACCOUNT"]),
          ("Model College\nSIS (adapted)",TEAL,["PERSON","STUDENT / TEACHER","PROGRAMME","COURSE","ENROLMENT","FEE_INVOICE"])]
    for k,(h,c,items) in enumerate(cols):
        x0=4+k*44
        rbox(ax,x0,41,36,8,h,fc=c,fs=11.5)
        for i,it in enumerate(items):
            ax.add_patch(Rectangle((x0+3,35.5-i*5.6),30,4.4,fc=WHITE,ec=c,lw=1.5,zorder=3))
            ax.text(x0+18,37.7-i*5.6,it,ha="center",va="center",fontsize=10.5,color=NAVY,fontweight="bold",zorder=4)
        if k<2:
            arrow(ax,x0+37,22,x0+43,22,color=AMBER,lw=2.6)
    ax.text(44,17.5,"specialise",ha="center",fontsize=11,color=AMBER,fontweight="bold")
    ax.text(88,14.5,"rename ·\nprune ·\nextend",ha="center",fontsize=11,color=AMBER,fontweight="bold")
    ax.text(110,2.5,"",ha="center")
    save(fig,"s27_packaged_flow.png")

def s27_sis_erd_overview():
    fig,ax=canvas(13.4,6.6)
    title(ax,"Capstone: Model College SIS — full conceptual E-R diagram",67,64,fs=14)
    k=dict(fs=11.5,afs=10.5)
    T=entity(ax,8,59,22,"TEACHER",["_teacher_id"],**k)
    P=entity(ax,72,59,22,"PROGRAMME",["_programme_code"],**k)
    G=entity(ax,106,59,22,"GUARDIAN",["_guardian_id"],**k)
    C=entity(ax,8,36,22,"COURSE",["_course_code"],**k)
    E=entity(ax,40,36,22,"ENROLMENT",["semester, year"],color=TEAL,assoc=True,**k)
    S=entity(ax,72,36,22,"STUDENT",["_student_id"],**k)
    F=entity(ax,106,36,22,"FEE_INVOICE",["_invoice_no"],**k)
    X=entity(ax,8,13,22,"EXAM_TYPE",["_exam_type"],**k)
    M=entity(ax,40,13,22,"MARKS",["marks"],color=TEAL,assoc=True,**k)
    R=entity(ax,72,13,22,"EXAM_FORM",["_form_id"],**k)
    Y=entity(ax,106,13,22,"PAYMENT",["_payment_id"],**k)
    rel(ax,[T.right(T.mid),P.left(T.mid)],"||","o|","coordinates",(51,T.mid+2.4),fs=10)
    rel(ax,[T.bot(0.3),C.top(0.3)],"||","o<","teaches",(T.x+T.w*0.3-0.8,44.5),fs=10,ha="right")
    rel(ax,[P.bot(0.2),(P.x+P.w*0.2,45),(C.x+C.w*0.75,45),C.top(0.75)],"||","|<","offers",(51,45),fs=10)
    rel(ax,[P.bot(0.75),S.top(0.75)],"||","o<","enrols",(P.x+P.w*0.75+0.8,44.5),fs=10,ha="left")
    rel(ax,[S.right(S.mid+1.8),(100,S.mid+1.8),(100,G.mid),G.left(G.mid)],"||","|<","has",(100,44.5),fs=10)
    rel(ax,[S.right(S.mid-2.0),F.left(S.mid-2.0)],"||","o<",None)
    ax.text(100,S.mid-4.6,"is billed",ha="center",fontsize=10,style="italic",color=NAVY)
    rel(ax,[F.bot(0.5),Y.top(0.5)],"||","o<","settles",(F.x+F.w*0.5+0.8,19.5),fs=10,ha="left")
    rel(ax,[S.bot(0.7),R.top(0.7)],"||","o<","submits",(S.x+S.w*0.7+0.8,19.5),fs=10,ha="left")
    rel(ax,[C.right(C.mid),E.left(C.mid)],"||","o<",None)
    rel(ax,[E.right(C.mid),S.left(C.mid)],"o<","||",None)
    rel(ax,[S.bot(0.15),(S.x+S.w*0.15,20.5),(M.x+M.w*0.75,20.5),M.top(0.75)],"||","o<",None)
    rel(ax,[C.bot(0.75),(C.x+C.w*0.75,17.5),(M.x+M.w*0.3,17.5),M.top(0.3)],"||","o<",None)
    rel(ax,[X.right(X.mid),M.left(X.mid)],"||","o<",None)
    rel(ax,[C.left(C.mid+1.5),(3,C.mid+1.5),(3,22.5),(C.x+C.w*0.3,22.5),C.bot(0.3)],"o<","o<",None)
    ax.text(3.6,20.0,"is prerequisite for",fontsize=9.5,style="italic",color=NAVY,ha="left")
    note(ax,"blue = entity · teal rounded = associative entity (ENROLMENT resolves STUDENT–COURSE M:N; MARKS is the STUDENT–COURSE–EXAM_TYPE ternary)",67,0.8,fs=10)
    save(fig,"s27_sis_erd_overview.png")

def s27_sis_erd_finance():
    fig,ax=canvas(13.2,5.9)
    title(ax,"SIS walk-through — fees, exam forms and marks (with attributes)",66,57,fs=14)
    C=entity(ax,6,52,22,"COURSE",["_course_code","title","credit","semester"])
    M=entity(ax,40,52,22,"MARKS",["marks"],color=TEAL,assoc=True)
    X=entity(ax,74,52,22,"EXAM_TYPE",["_exam_type","name","weight"])
    R=entity(ax,6,27,22,"EXAM_FORM",["_form_id","semester","status"])
    S=entity(ax,40,27,22,"STUDENT",["_student_id","name","dob","{phone}","address"])
    F=entity(ax,74,27,22,"FEE_INVOICE",["_invoice_no","semester","amount","due_date"])
    Y=entity(ax,106,27,22,"PAYMENT",["_payment_id","amount","method","paid_on"])
    rel(ax,[C.right(M.mid),M.left(M.mid)],"||","o<",None)
    rel(ax,[X.left(M.mid),M.right(M.mid)],"||","o<",None)
    rel(ax,[S.top(0.5),M.bot(0.5)],"||","o<",None)
    rel(ax,[S.left(19),R.right(19)],"||","o<","submits",(34,22),fs=10.5)
    rel(ax,[S.right(19),F.left(19)],"||","o<","is billed",(68,22),fs=10.5)
    rel(ax,[F.right(19),Y.left(19)],"||","o<","settles",(101,22),fs=10.5)
    ax.add_patch(Rectangle((101,34),28,18,fc=PALEA,ec=AMBER,lw=1.4))
    ax.text(102.2,43,"Rules the ERD can't draw:\n• dues = 0 before an exam\n   form is accepted\n• late fee NPR 50/day,\n   max NPR 1,000\n• marks only for enrolled\n   courses",fontsize=9.6,color=NAVY,va="center",linespacing=1.25)
    save(fig,"s27_sis_erd_finance.png")

if __name__=="__main__":
    for f in [s22_modeling_levels,s22_topdown_bottomup,s23_entity_instance,s23_attribute_kinds,s23_narrative_erd,
              s24_crowsfoot_symbols,s24_degree,s24_cardinality_read,s24_chen_vs_crowsfoot,s24_six_relationships,
              s25_mn_resolve,s25_unary_prereq,s25_ternary_marks,s25_sis_academic,
              s26_payment_subtypes,s26_person_hierarchy,s26_constraint_grid,s26_integrity,
              s27_packaged_flow,s27_sis_erd_overview,s27_sis_erd_finance]:
        f()
