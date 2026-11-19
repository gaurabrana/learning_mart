#!/usr/bin/env python3
"""UML + OO diagrams for IT242 (fifth) Unit 8 — Object-Oriented Development (S41–S48).
Every diagram is built on the running case (Model College SIS, fictional — fifth/CASE_BIBLE.md)
and uses correct UML 2.x notation: stick-figure actors, use-case ovals, dashed «include»/«extend»
arrows, 3-compartment class boxes, hollow-triangle generalization, hollow/filled diamonds,
lifelines with activation bars, rounded states, swimlanes, fork/join bars.
Comparisons and example sets are native PPTX tables in the deck (§7A), not images.
Output -> fifth/images/s41_*.png … s48_*.png      Run: /usr/bin/python3 build_unit8_images.py
"""
import os, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Ellipse, Rectangle, Polygon, FancyArrowPatch

OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"images"); os.makedirs(OUT,exist_ok=True)
NAVY="#0C2B4A"; BLUE="#185FA5"; TEAL="#0F6E56"; AMBER="#B07A1E"; CORAL="#993C1D"
GREY="#55606B"; LGREY="#C7CFD6"; PALEB="#E6F1FB"; PALET="#E1F5EE"; PALEA="#FAEEDA"; PALEC="#FAECE7"
WHITE="#FFFFFF"; INK="#1A1A1A"; CLS="#FFF8E6"
plt.rcParams["font.family"]="DejaVu Sans"

# ------------------------------------------------------------------ canvas (10 units = 1 inch, equal aspect)
def canvas(w,h):
    fig,ax=plt.subplots(figsize=(w,h)); ax.set_xlim(0,w*10); ax.set_ylim(0,h*10); ax.set_aspect("equal"); ax.axis("off")
    fig.subplots_adjust(0,0,1,1); return fig,ax
def save(fig,name):
    fig.savefig(os.path.join(OUT,name),dpi=150,bbox_inches="tight",facecolor="white",pad_inches=0.12)
    plt.close(fig); print("wrote",name)
def title(ax,t,x,y,fs=15): ax.text(x,y,t,ha="center",va="center",color=NAVY,fontsize=fs,fontweight="bold")
def note(ax,x,y,t,fs=11,color=GREY,ha="center",style="italic",weight="normal"):
    ax.text(x,y,t,ha=ha,va="center",fontsize=fs,color=color,style=style,fontweight=weight,zorder=6)
def rbox(ax,x,y,w,h,text,fc=BLUE,tc=WHITE,fs=11,ec="none",bold=True,r=1.2,lw=1.4,z=3):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={r}",fc=fc,ec=ec,lw=lw,zorder=z))
    if text: ax.text(x+w/2,y+h/2,text,ha="center",va="center",color=tc,fontsize=fs,fontweight="bold" if bold else "normal",zorder=z+1)

# ------------------------------------------------------------------ geometry helpers
def _unit(p1,p2):
    dx,dy=p2[0]-p1[0],p2[1]-p1[1]; L=math.hypot(dx,dy) or 1; return dx/L,dy/L
def seg(ax,p1,p2,color=INK,lw=1.6,ls="-",z=2): ax.plot([p1[0],p2[0]],[p1[1],p2[1]],color=color,lw=lw,ls=ls,zorder=z,solid_capstyle="butt")
def head_open(ax,p1,p2,color=INK,lw=1.6,s=1.6):
    ux,uy=_unit(p1,p2); px,py=-uy,ux; x,y=p2
    for sgn in (1,-1): seg(ax,(x,y),(x-ux*s+px*s*0.55*sgn,y-uy*s+py*s*0.55*sgn),color,lw)
def head_filled(ax,p1,p2,color=INK,s=1.7):
    ux,uy=_unit(p1,p2); px,py=-uy,ux; x,y=p2
    ax.add_patch(Polygon([(x,y),(x-ux*s+px*s*0.45,y-uy*s+py*s*0.45),(x-ux*s-px*s*0.45,y-uy*s-py*s*0.45)],closed=True,fc=color,ec=color,zorder=4))
def tri(ax,p1,p2,color=INK,s=2.4):
    """Hollow generalization triangle, tip at p2. Returns base-centre point."""
    ux,uy=_unit(p1,p2); px,py=-uy,ux; x,y=p2; bx,by=x-ux*s,y-uy*s
    ax.add_patch(Polygon([(x,y),(bx+px*s*0.6,by+py*s*0.6),(bx-px*s*0.6,by-py*s*0.6)],closed=True,fc=WHITE,ec=color,lw=1.6,zorder=4))
    return (bx,by)
def dia(ax,p_whole,p_part,filled,color=INK,s=2.6):
    """Diamond at the WHOLE end (tip touches p_whole). Returns far point of diamond."""
    ux,uy=_unit(p_whole,p_part); px,py=-uy,ux; x,y=p_whole
    m=(x+ux*s/2,y+uy*s/2); far=(x+ux*s,y+uy*s)
    ax.add_patch(Polygon([(x,y),(m[0]+px*s*0.32,m[1]+py*s*0.32),far,(m[0]-px*s*0.32,m[1]-py*s*0.32)],closed=True,
                         fc=color if filled else WHITE,ec=color,lw=1.6,zorder=4))
    return far
def gen(ax,child,parent,color=INK): b=tri(ax,child,parent,color); seg(ax,child,b,color)
def gen_path(ax,pts,color=INK):
    """Orthogonal generalization path; triangle on last point."""
    b=tri(ax,pts[-2],pts[-1],color)
    for a,c in zip(pts[:-2],pts[1:-1]): seg(ax,a,c,color)
    seg(ax,pts[-2],b,color)
def dashed_arrow(ax,p1,p2,label=None,color=INK,lw=1.5,fs=11,loff=(0,1.6)):
    seg(ax,p1,p2,color,lw,ls=(0,(4,3))); head_open(ax,p1,p2,color,lw)
    if label:
        mx,my=(p1[0]+p2[0])/2+loff[0],(p1[1]+p2[1])/2+loff[1]
        ax.text(mx,my,label,ha="center",va="center",fontsize=fs,color=color,zorder=6,
                bbox=dict(fc=WHITE,ec="none",pad=0.6))
def msg(ax,x1,x2,y,label,kind="sync",color=INK,fs=10.5,above=True,lab_x=None):
    if kind=="return": seg(ax,(x1,y),(x2,y),color,1.4,ls=(0,(4,3))); head_open(ax,(x1,y),(x2,y),color,1.4)
    else: seg(ax,(x1,y),(x2,y),color,1.6); head_filled(ax,(x1,y),(x2,y),color)
    lx=lab_x if lab_x is not None else (x1+x2)/2
    ax.text(lx,y+(0.6 if above else -0.6),label,ha="center",va="bottom" if above else "top",fontsize=fs,color=color,zorder=6,
            bbox=dict(fc=WHITE,ec="none",pad=0.4))

# ------------------------------------------------------------------ UML elements
def actor(ax,x,y,label,s=1.0,fs=11,color=INK,lab_below=True):
    """Stick figure; (x,y) = feet centre."""
    h=s
    ax.add_patch(Circle((x,y+8.2*h),1.25*h,fc=WHITE,ec=color,lw=1.6,zorder=4))
    seg(ax,(x,y+6.95*h),(x,y+3.4*h),color); seg(ax,(x-2.4*h,y+5.6*h),(x+2.4*h,y+5.6*h),color)
    seg(ax,(x,y+3.4*h),(x-2.0*h,y),color); seg(ax,(x,y+3.4*h),(x+2.0*h,y),color)
    if label: ax.text(x,y-1.0,label,ha="center",va="top",fontsize=fs,color=color,fontweight="bold",zorder=6)
def sys_actor(ax,x,y,w,h,label,fs=10.5):
    """External system as actor: box with «system» keyword."""
    ax.add_patch(Rectangle((x-w/2,y),w,h,fc=PALEA,ec=AMBER,lw=1.6,zorder=3))
    ax.text(x,y+h*0.68,"«system»",ha="center",va="center",fontsize=fs-1,color=AMBER,zorder=4)
    ax.text(x,y+h*0.32,label,ha="center",va="center",fontsize=fs,color=INK,fontweight="bold",zorder=4)
def usecase(ax,x,y,w,h,text,fs=10.5,fc=PALEB,ec=BLUE):
    ax.add_patch(Ellipse((x,y),w,h,fc=fc,ec=ec,lw=1.6,zorder=3))
    ax.text(x,y,text,ha="center",va="center",fontsize=fs,color=INK,zorder=4)
def uc_edge(x,y,w,h,tx,ty):
    """Point on ellipse boundary towards (tx,ty)."""
    a,b=w/2,h/2; dx,dy=tx-x,ty-y
    t=1/math.sqrt((dx/a)**2+(dy/b)**2) if (dx or dy) else 0; return (x+dx*t,y+dy*t)

def cls(ax,x,top,w,name,attrs=(),ops=(),fs=10,stereo=None,italic=False,hdr=PALEB,body=WHITE,ec=NAVY,underline=False,show_empty=True):
    """3-compartment class box. Returns dict with geometry and anchor helper."""
    lh=fs*0.19; pad=0.5
    nh=lh*(2 if stereo else 1)+2*pad
    ah=(len(attrs)*lh+2*pad) if (attrs or show_empty) else 0
    oh=(len(ops)*lh+2*pad) if (ops or show_empty) else 0
    if not attrs and show_empty: ah=1.4
    if not ops and show_empty: oh=1.4
    H=nh+ah+oh; bot=top-H
    ax.add_patch(Rectangle((x,top-nh),w,nh,fc=hdr,ec=ec,lw=1.6,zorder=3))
    if ah: ax.add_patch(Rectangle((x,top-nh-ah),w,ah,fc=body,ec=ec,lw=1.6,zorder=3))
    if oh: ax.add_patch(Rectangle((x,bot),w,oh,fc=body,ec=ec,lw=1.6,zorder=3))
    yy=top-pad-lh/2
    if stereo: ax.text(x+w/2,yy,stereo,ha="center",va="center",fontsize=fs-1,color=GREY,zorder=4); yy-=lh
    t=ax.text(x+w/2,yy,name,ha="center",va="center",fontsize=fs+0.5,color=NAVY,fontweight="bold",
              style="italic" if italic else "normal",zorder=4)
    if underline:
        r=ax.figure.canvas.get_renderer(); bb=t.get_window_extent(r).transformed(ax.transData.inverted())
        seg(ax,(bb.x0,yy-lh*0.42),(bb.x1,yy-lh*0.42),NAVY,1.0,z=5)
    yy=top-nh-pad-lh/2
    for a in attrs: ax.text(x+0.6,yy,a,ha="left",va="center",fontsize=fs,color=INK,zorder=4); yy-=lh
    yy=top-nh-ah-pad-lh/2
    for o in ops: ax.text(x+0.6,yy,o,ha="left",va="center",fontsize=fs,color=INK,zorder=4); yy-=lh
    return dict(x=x,y=bot,w=w,h=H,top=top,cx=x+w/2,cy=bot+H/2,L=(x,bot+H/2),R=(x+w,bot+H/2),T=(x+w/2,top),B=(x+w/2,bot))
def mult(ax,x,y,t,fs=10.5,color=INK,ha="center"): ax.text(x,y,t,ha=ha,va="center",fontsize=fs,color=color,fontweight="bold",zorder=6)

def state(ax,x,y,w,h,name,act=None,fs=11,fc=PALEB,ec=BLUE):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=1.8",fc=fc,ec=ec,lw=1.8,zorder=3))
    if act:
        ax.text(x+w/2,y+h-2.0,name,ha="center",va="center",fontsize=fs,fontweight="bold",color=NAVY,zorder=4)
        seg(ax,(x,y+h-3.6),(x+w,y+h-3.6),ec,1.2,z=4)
        ax.text(x+w/2,(y+h-3.6+y)/2,act,ha="center",va="center",fontsize=fs-1.5,color=INK,zorder=4)
    else: ax.text(x+w/2,y+h/2,name,ha="center",va="center",fontsize=fs,fontweight="bold",color=NAVY,zorder=4)
def init_node(ax,x,y,r=1.3): ax.add_patch(Circle((x,y),r,fc=INK,ec=INK,zorder=4))
def final_node(ax,x,y,r=1.5):
    ax.add_patch(Circle((x,y),r,fc=WHITE,ec=INK,lw=1.6,zorder=4)); ax.add_patch(Circle((x,y),r*0.6,fc=INK,ec=INK,zorder=5))
def decision(ax,x,y,s=2.2,fc=WHITE):
    ax.add_patch(Polygon([(x,y+s),(x+s*1.2,y),(x,y-s),(x-s*1.2,y)],closed=True,fc=fc,ec=INK,lw=1.6,zorder=4))
def bar(ax,x,y,w,h=0.9,vertical=False):
    if vertical: ax.add_patch(Rectangle((x-h/2,y-w/2),h,w,fc=INK,ec=INK,zorder=4))
    else: ax.add_patch(Rectangle((x-w/2,y-h/2),w,h,fc=INK,ec=INK,zorder=4))
def arr(ax,pts,color=INK,lw=1.6,label=None,lpos=None,fs=10.5,lcolor=None,ha="center"):
    """Polyline control flow / transition with filled-ish open arrow at the end."""
    for a,b in zip(pts[:-1],pts[1:]): seg(ax,a,b,color,lw)
    head_open(ax,pts[-2],pts[-1],color,lw,s=1.5)
    if label and lpos: ax.text(lpos[0],lpos[1],label,ha=ha,va="center",fontsize=fs,color=lcolor or color,zorder=6,
                               bbox=dict(fc=WHITE,ec="none",pad=0.5))
def action(ax,x,y,w,h,text,fs=10.5,fc=PALEB,ec=BLUE):
    """Activity action node (rounded rect), (x,y) = centre."""
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle="round,pad=0,rounding_size=1.6",fc=fc,ec=ec,lw=1.6,zorder=3))
    ax.text(x,y,text,ha="center",va="center",fontsize=fs,color=INK,zorder=4)

# =================================================================== S41
def s41_class_object():
    fig,ax=canvas(7.2,6.0)
    title(ax,"One CLASS (template) → many OBJECTS (instances)",36,57,fs=13.5)
    c=cls(ax,1,50,25,"Student",["- studentId : String","- name : String","- dob : Date","- phone : String"],
          ["+ enrol(c : Course)","+ getDues() : Money","+ submitExamForm()"],fs=10)
    note(ax,13.5,c["y"]-2.5,"CLASS = blueprint\n(written once, in code)",fs=10.5,color=BLUE,weight="bold",style="normal")
    objs=[("ram : Student",["studentId = \"MC1142\"","name = \"Ram Gurung\"","phone = \"9846…\""]),
          ("sita : Student",["studentId = \"MC1143\"","name = \"Sita Thapa\"","phone = \"9856…\""]),
          ("bikash : Student",["studentId = \"MC1201\"","name = \"Bikash KC\"","phone = \"9806…\""])]
    tops=[50,33,16]
    for (n,a),t in zip(objs,tops):
        o=cls(ax,42,t,28,n,a,(),fs=9.5,hdr=PALET,ec=TEAL,underline=True,show_empty=False)
        dashed_arrow(ax,(42,o["cy"]),(26.3,c["cy"]+(t-33)*0.25),None,color=TEAL)
    note(ax,34,47.5,"«instanceOf»",fs=9.5,color=TEAL,style="normal")
    note(ax,56,1.2,"OBJECTS = real students at run time\n(same structure, own values)",fs=10.5,color=TEAL,weight="bold",style="normal")
    save(fig,"s41_class_object.png")

def s41_encapsulation():
    fig,ax=canvas(7.2,6.0)
    title(ax,"Encapsulation: data hidden inside, reached only through methods",36,57,fs=12.5)
    cx,cy=44,28
    ax.add_patch(Circle((cx,cy),21,fc=PALEB,ec=BLUE,lw=2,zorder=2))
    ax.add_patch(Circle((cx,cy),10.5,fc=PALEA,ec=AMBER,lw=2,zorder=3))
    ax.text(cx,cy+4.5,"PRIVATE DATA",ha="center",fontsize=10,color=AMBER,fontweight="bold",zorder=5)
    ax.text(cx,cy-1.5,"- invoiceNo\n- amount\n- dueDate\n- balance",ha="center",va="center",fontsize=10,color=INK,zorder=5)
    ax.text(cx,cy+18.0,": FeeInvoice  (object)",ha="center",fontsize=11,color=NAVY,fontweight="bold",zorder=5)
    meths=[("+ getAmountDue()",150),("+ applyLateFee()",25),("+ markPaid(amt)",-30),("+ applyScholarship(pct)",-150)]
    for m,deg in meths:
        a=math.radians(deg); x=cx+15.8*math.cos(a); y=cy+15.8*math.sin(a)
        ax.text(x,y,m,ha="center",va="center",fontsize=9.5,color=WHITE,fontweight="bold",zorder=6,
                bbox=dict(boxstyle="round,pad=0.3",fc=BLUE,ec="none"))
    ax.text(cx,cy-15.5,"PUBLIC METHODS (the interface)",ha="center",fontsize=9.5,color=BLUE,fontweight="bold",zorder=5)
    # outside object sending a message
    rbox(ax,0.5,44,15,7,":FeeController",fc=TEAL,fs=10)
    arr(ax,[(8,44),(8,35.9),(22.3,35.9)],color=TEAL)
    note(ax,3.5,39.5,"message ✔",fs=10,color=TEAL,style="normal",weight="bold",ha="left")
    # forbidden direct access
    seg(ax,(8,25),(32,25),CORAL,1.8,ls=(0,(4,3))); head_open(ax,(8,25),(32,25),CORAL)
    ax.text(21,25,"✖",ha="center",va="center",fontsize=20,color=CORAL,fontweight="bold",zorder=7)
    note(ax,9,19.5,"amount = 0\n(direct access\nNOT allowed)",fs=10,color=CORAL,style="normal",weight="bold")
    note(ax,36,1.5,"Other objects ask; they never reach in. The invoice guards its own rules (late fee max NPR 1,000).",fs=9.5)
    save(fig,"s41_encapsulation.png")

# =================================================================== S42
def s42_inheritance():
    fig,ax=canvas(7.2,6.0)
    title(ax,"Inheritance: general → specialised (\"is-a\")",36,57,fs=13.5)
    p=cls(ax,21,52,30,"Person",["# name : String","# phone : String","# address : String"],["+ getContactInfo()","+ login()"],
          fs=10,stereo="«abstract»",italic=True)
    s=cls(ax,1,25,32,"Student",["- studentId : String","- dob : Date","- programmeCode"],["+ enrol(c : Course)","+ getDues() : Money"],fs=10)
    t=cls(ax,39,25,32,"Teacher",["- teacherId : String","- department"],["+ enterMarks()","+ viewTimetable()"],fs=10)
    ym=(p["y"]+s["top"])/2
    seg(ax,s["T"],(s["cx"],ym)); seg(ax,t["T"],(t["cx"],ym)); seg(ax,(s["cx"],ym),(t["cx"],ym))
    b=tri(ax,(p["cx"],ym),p["B"]); seg(ax,(p["cx"],ym),b)
    note(ax,36,1.8,"Student and Teacher INHERIT name, phone, address, login() — written once in Person.\nItalic name = abstract class (no plain 'Person' object is ever created).",fs=9.5)
    note(ax,62,ym+1.6,"hollow triangle\n= generalization",fs=9.5,color=NAVY,style="normal",weight="bold")
    save(fig,"s42_inheritance.png")

def s42_polymorphism():
    fig,ax=canvas(13.6,5.8)
    title(ax,"Polymorphism + dynamic binding: ONE message, different behaviour per object",68,55,fs=14)
    rbox(ax,2,25,22,10,":FeeController\n\npayment.process()",fc=NAVY,fs=11)
    objs=[(":CashPayment","Print counter receipt;\naccountant's cash book +1",TEAL),
          (":ESewaPayment","Redirect to eSewa, verify\nrefId via eSewa API",BLUE),
          (":KhaltiPayment","Open Khalti widget, verify\ntoken via Khalti API",CORAL),
          (":BankPayment","Check deposit voucher no.\nagainst bank statement",AMBER)]
    for i,(n,b,c) in enumerate(objs):
        y=47-i*12
        rbox(ax,46,y-4,22,8,n,fc=c,fs=11)
        arr(ax,[(24,30),(46,y)],color=GREY,lw=1.4)
        ax.text(70,y,"process()  →  "+b.replace("\n"," "),ha="left",va="center",fontsize=10.5,color=INK,zorder=5)
    note(ax,13,21,"The controller does not know\nor care which kind it holds.",fs=10.5,color=NAVY,style="normal")
    note(ax,13,13,"Which process() runs is decided\nat RUN TIME by the real object\n= dynamic (late) binding",fs=10.5,color=CORAL,style="normal",weight="bold")
    note(ax,68,1.5,"All four classes inherit from an abstract Payment class that declares process(); each OVERRIDES it. Add 'IMEPayPayment' later → controller code unchanged.",fs=10.5)
    save(fig,"s42_polymorphism.png")

def s42_unified_process():
    fig,ax=canvas(13.6,6.6)
    title(ax,"The Unified Process: 4 phases (time) × workflows (effort) — iterative humps",68,63,fs=14)
    X0,X1=34,134; ph=[("Inception",34,48),("Elaboration",48,74),("Construction",74,114),("Transition",114,134)]
    rows=["Business modelling","Requirements","Analysis & design","Implementation","Testing","Deployment","Project management","Config. & change mgmt"]
    prof={"Business modelling":[(40,1.0,7),(60,0.4,8)],"Requirements":[(46,1.0,8),(62,0.7,9),(95,0.25,14)],
          "Analysis & design":[(52,0.6,7),(66,1.0,9),(88,0.5,10)],"Implementation":[(62,0.25,6),(84,0.9,8),(102,1.0,8),(118,0.3,5)],
          "Testing":[(60,0.2,5),(88,0.6,7),(106,0.9,7),(120,1.0,5)],"Deployment":[(108,0.25,5),(124,1.0,6)],
          "Project management":[(42,0.6,6),(62,0.55,8),(94,0.5,14),(124,0.55,6)],"Config. & change mgmt":[(70,0.3,8),(100,0.6,12),(124,0.7,6)]}
    top=55; rh=5.6; xs=np.linspace(X0,X1,400)
    for i,(n,a,b) in enumerate(ph):
        ax.add_patch(Rectangle((a,top),b-a,3.6,fc=[TEAL,BLUE,AMBER,CORAL][i],ec=WHITE,lw=1.5,zorder=3))
        ax.text((a+b)/2,top+1.8,n,ha="center",va="center",color=WHITE,fontsize=11,fontweight="bold",zorder=4)
    for i,r in enumerate(rows):
        y0=top-(i+1)*rh
        ax.add_patch(Rectangle((X0,y0),X1-X0,rh,fc=(PALEB if i%2==0 else WHITE),ec=LGREY,lw=0.6,zorder=1))
        ax.text(X0-1.2,y0+rh/2,r,ha="right",va="center",fontsize=10.5,color=NAVY if i<6 else GREY,fontweight="bold",zorder=4)
        ys=sum(h*np.exp(-((xs-m)/s)**2) for m,h,s in prof[r]); ys=np.clip(ys,0,1.05)
        ax.fill_between(xs,y0+0.3,y0+0.3+ys*(rh-0.8),color=(NAVY if i<6 else GREY),alpha=0.85,zorder=2,lw=0)
    for _,a,b in ph[1:]: seg(ax,(a,top-len(rows)*rh),(a,top),GREY,1.0,ls=(0,(3,3)),z=3)
    seg(ax,(X0,top-6*rh),(X1,top-6*rh),INK,1.2,z=3)
    note(ax,X0-17,top-6*rh-0.9,"supporting ↓",fs=9.5,color=GREY)
    iters=["I1","E1","E2","C1","C2","C3","T1","T2"]; ix=[41,55,67,79,94,108,119,129]
    for t,x in zip(iters,ix): ax.text(x,top-len(rows)*rh-2.2,t,ha="center",va="center",fontsize=10,color=GREY,fontweight="bold")
    note(ax,20,top-len(rows)*rh-2.2,"iterations →",fs=10,color=GREY)
    note(ax,84,1.0,"Read across a row: every workflow runs in EVERY phase, only the amount changes. Read down a column: each phase mixes all workflows.",fs=10.5)
    save(fig,"s42_unified_process.png")

# =================================================================== S43
def s43_uml_families():
    fig,ax=canvas(13.6,6.4)
    title(ax,"UML 2.x — 14 diagram types in two families (★ = used in this course)",68,61,fs=14)
    rbox(ax,56,49,24,7,"UML 2.x diagram",fc=NAVY,fs=12)
    rbox(ax,14,36,30,7,"STRUCTURE diagrams\n(what the system IS made of)",fc=BLUE,fs=10.5)
    rbox(ax,86,36,36,7,"BEHAVIOR diagrams\n(what the system DOES)",fc=TEAL,fs=10.5)
    gen_path(ax,[(29,43),(29,46),(68,46),(68,49)],NAVY); gen_path(ax,[(104,43),(104,46),(68,46),(68,49)],NAVY)
    struct=[("★ Class",True),("★ Object",True),("Package",False),("Component",False),("Deployment",False),("Composite structure",False),("Profile",False)]
    for i,(n,star) in enumerate(struct):
        y=30-i*4.3
        rbox(ax,6,y-1.7,24,3.4,n,fc=(PALEB if star else WHITE),tc=(NAVY if star else GREY),ec=BLUE,fs=10.5,bold=star,r=0.6)
        seg(ax,(3,y),(6,y),BLUE,1.2)
    seg(ax,(3,30),(3,30-6*4.3),BLUE,1.2); seg(ax,(3,30),(3,36),BLUE,1.2); seg(ax,(3,36),(14,36),BLUE,1.2)
    beh=[("★ Activity",True),("★ Use case",True),("★ State machine",True)]
    for i,(n,star) in enumerate(beh):
        y=30-i*4.3
        rbox(ax,52,y-1.7,24,3.4,n,fc=PALET,tc=TEAL,ec=TEAL,fs=10.5,bold=True,r=0.6)
        seg(ax,(49,y),(52,y),TEAL,1.2)
    seg(ax,(49,30),(49,30-2*4.3),TEAL,1.2); seg(ax,(49,30),(49,34),TEAL,1.2); seg(ax,(49,34),(90,34),TEAL,1.2); seg(ax,(90,34),(90,36),TEAL,1.2)
    rbox(ax,92,26,30,4.6,"INTERACTION diagrams\n(objects sending messages)",fc=AMBER,fs=10,r=0.6)
    seg(ax,(107,30.6),(107,36),TEAL,1.2)
    inter=[("★ Sequence",True),("★ Communication",True),("Timing",False),("Interaction overview",False)]
    for i,(n,star) in enumerate(inter):
        y=21-i*4.3
        rbox(ax,98,y-1.7,24,3.4,n,fc=(PALEA if star else WHITE),tc=(INK if star else GREY),ec=AMBER,fs=10.5,bold=star,r=0.6)
        seg(ax,(95,y),(98,y),AMBER,1.2)
    seg(ax,(95,26),(95,21-3*4.3),AMBER,1.2)
    note(ax,68,-1.5,"Dennis/Wixom/Tegarden group the starred ones by purpose: FUNCTIONAL (activity, use case) · STRUCTURAL (class, object + CRC cards) · BEHAVIORAL (sequence, communication, state machine).",fs=10)
    save(fig,"s43_uml_families.png")

def s43_three_models():
    fig,ax=canvas(13.6,6.2)
    title(ax,"Three views of ONE system — the Model College SIS",68,59,fs=14)
    cols=[("FUNCTIONAL models","What does the system DO\nfor its users?","Activity diagram\nUse-case description\nUse-case diagram","'Pay Fee Online' use case;\nexam-form activity flow",TEAL,PALET),
          ("STRUCTURAL models","What THINGS does it know\nabout, and how are they linked?","CRC cards\nClass diagram\nObject diagram","Student, Course, Enrolment,\nFeeInvoice, Payment classes",BLUE,PALEB),
          ("BEHAVIORAL models","How do objects COLLABORATE\nand CHANGE over time?","Sequence diagram\nCommunication diagram\nState machine (+ CRUDE)","Messages in 'Pay via eSewa';\nEXAM_FORM states",AMBER,PALEA)]
    for i,(h,q,d,e,c,pc) in enumerate(cols):
        x=3+i*44.5
        rbox(ax,x,46,41,8,h,fc=c,fs=13)
        rbox(ax,x,34,41,10.5,q,fc=pc,tc=INK,ec=c,fs=11.5,bold=False)
        rbox(ax,x,17,41,15,d,fc=WHITE,tc=NAVY,ec=c,fs=12,bold=True)
        rbox(ax,x,4.5,41,10.5,e,fc=pc,tc=INK,ec=c,fs=11,bold=False)
    for y,t in [(39.2,"question"),(24.5,"diagrams"),(9.75,"SIS example")]:
        ax.text(1.5,y,t,ha="right",va="center",fontsize=10,color=GREY,style="italic",rotation=90)
    for x in (44.5,89):
        arr(ax,[(x,50),(x+2.5,50)],color=GREY)
    note(ax,68,1.2,"Built in this order (use-case driven): functional → structural → behavioral — then the views are cross-checked against each other.",fs=10.5)
    save(fig,"s43_three_models.png")

# =================================================================== S44
def s44_activity_notation():
    fig,ax=canvas(7.2,6.0)
    title(ax,"Activity diagram notation",36,57,fs=14)
    items=[("init","Initial node — where the flow starts"),("action","Action — one step of work (verb phrase)"),
           ("flow","Control flow — what happens next"),("dec","Decision / merge — branch on a [guard]"),
           ("fork","Fork / join — split into / wait for parallel flows"),("obj","Object node — a document/data that flows"),
           ("final","Activity final — the whole activity ends"),("flowfinal","Flow final — only this branch ends")]
    for i,(k,t) in enumerate(items):
        y=50-i*6.3; x=8
        if k=="init": init_node(ax,x,y)
        elif k=="action": action(ax,x,y,13,4,"Submit form",fs=9.5)
        elif k=="flow": arr(ax,[(x-6,y),(x+6,y)])
        elif k=="dec": decision(ax,x,y,2.2)
        elif k=="fork": bar(ax,x,y,12,0.9)
        elif k=="obj": ax.add_patch(Rectangle((x-6,y-2),12,4,fc=WHITE,ec=INK,lw=1.6,zorder=3)); ax.text(x,y,"Receipt",ha="center",va="center",fontsize=9.5,zorder=4)
        elif k=="final": final_node(ax,x,y)
        elif k=="flowfinal":
            ax.add_patch(Circle((x,y),1.5,fc=WHITE,ec=INK,lw=1.6,zorder=4))
            seg(ax,(x-1.06,y-1.06),(x+1.06,y+1.06),INK,1.4,z=5); seg(ax,(x-1.06,y+1.06),(x+1.06,y-1.06),INK,1.4,z=5)
        ax.text(17,y,t,ha="left",va="center",fontsize=11,color=INK)
    note(ax,36,0.8,"Swimlanes (partitions) = vertical columns showing WHO does each action.",fs=10.5,color=NAVY,weight="bold",style="normal")
    save(fig,"s44_activity_notation.png")

def s44_exam_form_activity():
    fig,ax=canvas(14.4,8.2)
    lanes=[("Accounts section",30),("Student",34),("SIS (system)",36),("Exam section",40)]; top=76; bot=1.5
    x=2; C=[]
    for i,(n,w) in enumerate(lanes):
        ax.add_patch(Rectangle((x,bot),w,top-bot,fc=(WHITE if i%2 else "#F7FAFC"),ec=NAVY,lw=1.4,zorder=1))
        ax.add_patch(Rectangle((x,top),w,4,fc=NAVY,ec=NAVY,lw=1.4,zorder=1))
        ax.text(x+w/2,top+2,n,ha="center",va="center",color=WHITE,fontsize=12,fontweight="bold",zorder=2)
        C.append(x+w/2); x+=w
    acc,st,sis,ex=C   # 17, 49, 84, 122
    aw,ah=26,5.6
    init_node(ax,st,71)
    action(ax,st,64,aw,ah,"Log in & open exam form"); arr(ax,[(st,69.7),(st,66.8)])
    action(ax,st,56,aw,ah,"Tick subjects\n(+ back papers, if any)"); arr(ax,[(st,61.2),(st,58.8)])
    action(ax,st,48,aw,ah,"Submit exam form"); arr(ax,[(st,53.2),(st,50.8)])
    decision(ax,sis,48,2.4); arr(ax,[(st+aw/2,48),(sis-2.9,48)])
    note(ax,sis+5,50.5,"merge",fs=9.5)
    action(ax,sis,39,aw+4,ah,"Calculate dues\n(fees + back-paper + late fee)"); arr(ax,[(sis,45.6),(sis,41.8)])
    decision(ax,sis,30,2.4); arr(ax,[(sis,36.2),(sis,32.4)])
    action(ax,st,30,aw,ah,"Pay dues\n(eSewa / Khalti / cash)")
    arr(ax,[(sis-2.9,30),(st+aw/2,30)],label="[dues > 0]",lpos=(71,32.2),lcolor=CORAL)
    action(ax,acc,30,24,ah,"Record payment,\nclear balance",fc=PALEA,ec=AMBER)
    arr(ax,[(st-aw/2,30),(acc+12,30)])
    arr(ax,[(acc,32.8),(acc,73.5),(sis,73.5),(sis,50.4)])
    note(ax,acc+5.5,52,"loop back:\nre-check\ndues",fs=10)
    action(ax,ex,30,26,ah,"Verify eligibility\n(attendance, registration)",fc=PALET,ec=TEAL)
    arr(ax,[(sis+2.9,30),(ex-13,30)],label="[dues = 0]",lpos=(97,32.2),lcolor=TEAL)
    decision(ax,ex,21,2.4); arr(ax,[(ex,27.2),(ex,23.4)])
    action(ax,133,12.5,16,6,"Reject with\nreason",fc=PALEC,ec=CORAL,fs=10)
    arr(ax,[(ex+2.9,21),(133,21),(133,15.5)],label="[not eligible]",lpos=(133,23.2),lcolor=CORAL,fs=10)
    final_node(ax,133,4.5); arr(ax,[(133,9.5),(133,6.1)])
    bar(ax,(84+117)/2,14.5,40,0.9)
    arr(ax,[(ex,18.6),(ex,15.0)],label="[eligible]",lpos=(ex-7,17),lcolor=TEAL)
    action(ax,sis,8,22,ah,"Generate admit card\n& SMS student",fs=10); arr(ax,[(sis,14.0),(sis,10.8)])
    action(ax,113,8,20,ah,"Add to exam roll\n& seat plan",fc=PALET,ec=TEAL,fs=10); arr(ax,[(113,14.0),(113,10.8)])
    note(ax,101,16.6,"fork",fs=9.5)
    bar(ax,63,6,8,0.9,vertical=True)
    arr(ax,[(sis-11,8),(63.5,8)]); arr(ax,[(113,5.2),(113,3.2),(63.5,3.2)])
    note(ax,63,11.5,"join",fs=9.5)
    final_node(ax,52,6); arr(ax,[(62.5,6),(53.6,6)])
    save(fig,"s44_exam_form_activity.png")

# =================================================================== S45
def s45_usecase_sis():
    fig,ax=canvas(14.4,7.8)
    bx,by,bw,bh=31,3,83,72
    ax.add_patch(Rectangle((bx,by),bw,bh,fc="#FBFCFE",ec=NAVY,lw=1.8,zorder=1))
    ax.text(bx+bw/2,by+bh-2.6,"Model College SIS  (system boundary)",ha="center",va="center",fontsize=12,color=NAVY,fontweight="bold")
    H=7.4
    U={"reg":(48,64,24,"Register Student"),"view":(48,52,24,"View Dues & Results"),"online":(48,39,24,"Pay Fee Online"),
       "late":(48,25,22,"Apply Late Fee"),"submit":(48,11,24,"Submit Exam Form"),
       "pay":(74,52,18,"Pay Fee"),"verify":(74,36,20,"Verify Payment\nwith Gateway"),"dues":(74,21,18,"Check Dues"),
       "invoice":(100,64,22,"Generate Fee\nInvoice"),"counter":(100,52,22,"Record Counter\nPayment"),
       "publish":(100,25,22,"Publish Results"),"approve":(100,11,22,"Approve\nExam Form")}
    for k,(x,y,w,t) in U.items(): usecase(ax,x,y,w,H,t,fs=10.5)
    def P(k,tx,ty): x,y,w,_=U[k]; return uc_edge(x,y,w,H,tx,ty)
    # actors (left)
    actor(ax,13,58,"Admission Clerk",fs=10.5)
    actor(ax,13,38,"Portal User",fs=10.5)
    actor(ax,6,15,"Parent",fs=10.5); actor(ax,21,15,"Student",fs=10.5)
    gen_path(ax,[(6,25.2),(6,29),(13,29),(13,33.6)]); gen_path(ax,[(21,25.2),(21,29),(13,29),(13,33.6)])
    seg(ax,(15.6,63.6),P("reg",15.6,63.6))
    seg(ax,(15.6,43.6),P("view",15.6,43.6)); seg(ax,(15.6,43.0),P("online",15.6,43.0))
    seg(ax,(23.6,20.6),P("submit",23.6,20.6))
    # actors (right)
    actor(ax,131,55,"Accountant",fs=10.5); actor(ax,131,13,"Exam Section",fs=10.5)
    sys_actor(ax,131,32,22,8.5,"eSewa / Khalti")
    seg(ax,(128.4,60.6),P("invoice",128.4,60.6)); seg(ax,(128.4,60.0),P("counter",128.4,60.0))
    seg(ax,(128.4,18.6),P("publish",128.4,18.6)); seg(ax,(128.4,18.0),P("approve",128.4,18.0))
    seg(ax,P("verify",120,36),(120,36))
    # use-case generalization: online/counter -> Pay Fee
    gen(ax,P("online",60,44),P("pay",66,49)); gen(ax,P("counter",88,52),P("pay",83,52))
    note(ax,74,59.5,"generalization\n(use case)",fs=9.5,color=GREY)
    # include / extend
    dashed_arrow(ax,P("online",62,37),P("verify",64,37),None)
    ax.text(62,33.2,"«include»",ha="center",va="center",fontsize=10,zorder=6)
    dashed_arrow(ax,P("late",48,30),P("online",48,34),None)
    ax.text(40.5,31.8,"«extend»",ha="center",va="center",fontsize=10,zorder=6)
    ax.text(49,31.8,"[paid after\n due date]",ha="left",va="center",fontsize=9.5,color=GREY,style="italic",zorder=6)
    dashed_arrow(ax,P("submit",62,14),P("dues",66,18),None)
    ax.text(57,17.8,"«include»",ha="center",va="center",fontsize=10,zorder=6)
    dashed_arrow(ax,P("approve",88,14),P("dues",82,18),None)
    ax.text(92,18.2,"«include»",ha="center",va="center",fontsize=10,zorder=6)
    save(fig,"s45_usecase_sis.png")

def s45_include_extend():
    fig,ax=canvas(13.6,5.0)
    title(ax,"«include» vs «extend» — read the arrow direction!",68,47,fs=14)
    # include
    ax.add_patch(Rectangle((2,3),62,38,fc="#F7FAFC",ec=TEAL,lw=1.4))
    ax.text(33,37.5,"«include» = ALWAYS happens (mandatory sub-step)",ha="center",fontsize=11.5,color=TEAL,fontweight="bold")
    usecase(ax,17,22,26,8,"Submit Exam Form",fs=10.5); usecase(ax,50,22,22,8,"Check Dues",fs=10.5)
    dashed_arrow(ax,(30,22),(39,22),"«include»",fs=10.5,loff=(0,2.4),color=TEAL)
    note(ax,33,9,"Base → included.  Every exam-form submission\nruns Check Dues. Also reused by Approve Exam Form.",fs=10.5,color=INK,style="normal")
    # extend
    ax.add_patch(Rectangle((72,3),62,38,fc="#FFFBF5",ec=AMBER,lw=1.4))
    ax.text(103,37.5,"«extend» = SOMETIMES happens (optional, on a condition)",ha="center",fontsize=11.5,color=AMBER,fontweight="bold")
    usecase(ax,87,22,22,8,"Apply Late Fee",fs=10.5); usecase(ax,120,22,24,8,"Pay Fee Online",fs=10.5)
    dashed_arrow(ax,(98,22),(108,22),"«extend»",fs=10.5,loff=(0,2.4),color=AMBER)
    note(ax,103,9,"Extension → base.  Only IF paid after the due date\n(extension point), NPR 50/day up to NPR 1,000 is added.",fs=10.5,color=INK,style="normal")
    save(fig,"s45_include_extend.png")

# =================================================================== S46
def s46_crc():
    fig,ax=canvas(13.6,5.6)
    title(ax,"CRC cards — Class · Responsibilities · Collaborators",68,53,fs=14)
    cards=[("Student",["Know studentId, name, dob, phone","Know own programme","Enrol in courses for a semester","Report total dues","Submit an exam form"],
            ["Programme","Enrolment / Course","FeeInvoice","ExamForm"]),
           ("FeeInvoice",["Know invoiceNo, semester, amount, due date","Apply scholarship reduction","Add late fee (NPR 50/day, max 1,000)","Know balance after payments","Mark itself paid"],
            ["Student","Payment"])]
    for i,(n,resp,col) in enumerate(cards):
        x=3+i*67; w=63; top=48; h=42
        ax.add_patch(Rectangle((x,top-h),w,h,fc=CLS,ec=AMBER,lw=1.8,zorder=2))
        ax.add_patch(Rectangle((x,top-6),w,6,fc=PALEA,ec=AMBER,lw=1.8,zorder=2))
        ax.text(x+1.5,top-3,"Class: "+n,ha="left",va="center",fontsize=13,color=NAVY,fontweight="bold",zorder=3)
        seg(ax,(x+40,top-6),(x+40,top-h),AMBER,1.4,z=3)
        ax.text(x+1.5,top-9,"Responsibilities (knows / does)",ha="left",va="center",fontsize=10.5,color=AMBER,fontweight="bold",zorder=3)
        ax.text(x+41.5,top-9,"Collaborators",ha="left",va="center",fontsize=10.5,color=AMBER,fontweight="bold",zorder=3)
        for j,r in enumerate(resp): ax.text(x+1.5,top-13.5-j*5,"• "+r,ha="left",va="center",fontsize=10.5,color=INK,zorder=3)
        for j,c in enumerate(col): ax.text(x+41.5,top-13.5-j*5,c,ha="left",va="center",fontsize=10.5,color=INK,zorder=3)
    note(ax,68,2,"Responsibilities → later become attributes & operations; collaborators → later become associations on the class diagram.",fs=10.5)
    save(fig,"s46_crc.png")

def s46_class_notation():
    fig,ax=canvas(13.6,6.2)
    title(ax,"Class diagram notation — one class box, six relationships",68,59,fs=14)
    c=cls(ax,2,52,34,"FeeInvoice",["- invoiceNo : String","- amount : Money","- dueDate : Date","# balance : Money"],
          ["+ getAmountDue() : Money","+ applyLateFee()","+ markPaid(amt : Money)","- recalcBalance()"],fs=10.5)
    for y,t in [(c["top"]-2.3,"← 1. name compartment"),(c["top"]-10,"← 2. attributes"),(c["y"]+4.2,"← 3. operations")]:
        ax.text(37,y,t,ha="left",va="center",fontsize=10,color=BLUE,fontweight="bold")
    note(ax,19,c["y"]-4.5,"Visibility:  + public   - private\n# protected   ~ package",fs=10.5,color=NAVY,style="normal",weight="bold")
    rels=[("Association","assoc","Student ——— Programme  (structural link)"),
          ("Aggregation (hollow ◇)","agg","Programme ◇— Course  (whole–part; part can live alone)"),
          ("Composition (filled ◆)","comp","FeeInvoice ◆— Payment  (part dies with whole)"),
          ("Generalization (hollow △)","gen","Student —▷ Person  (is-a; points to parent)"),
          ("Dependency (dashed →)","dep","FeeController - - → ESewaGateway  (uses)"),
          ("Multiplicity","mult","1   0..1   0..*   1..*   (how many at that end)")]
    for i,(n,k,t) in enumerate(rels):
        y=51-i*8.2; x1,x2=68,84
        ax.text(66,y+2.0,n,ha="left",va="center",fontsize=10.5,color=NAVY,fontweight="bold")
        yy=y-1.3
        if k=="assoc": seg(ax,(x1,yy),(x2,yy))
        elif k=="agg": f=dia(ax,(x1,yy),(x2,yy),False); seg(ax,f,(x2,yy))
        elif k=="comp": f=dia(ax,(x1,yy),(x2,yy),True); seg(ax,f,(x2,yy))
        elif k=="gen": b=tri(ax,(x1,yy),(x2,yy)); seg(ax,(x1,yy),b)
        elif k=="dep": seg(ax,(x1,yy),(x2,yy),ls=(0,(4,3))); head_open(ax,(x1,yy),(x2,yy))
        elif k=="mult": seg(ax,(x1,yy),(x2,yy)); mult(ax,x1+1.2,yy+1.4,"1"); mult(ax,x2-2,yy+1.4,"0..*")
        ax.text(87,yy,t,ha="left",va="center",fontsize=10,color=INK)
    save(fig,"s46_class_notation.png")

def s46_sis_class_people():
    fig,ax=canvas(14.4,7.4)
    title(ax,"SIS class diagram (1 of 3) — people, programmes, courses",72,72,fs=14)
    fs=10; G=dict(fs=9.5,color=GREY,style="normal")
    per=cls(ax,52,68,32,"Person",["# name : String","# phone : String","# address : String"],["+ login()"],fs=fs,stereo="«abstract»",italic=True)
    stu=cls(ax,6,44,34,"Student",["- studentId : String {PK}","- dob : Date"],["+ enrol(c : Course)","+ getDues() : Money"],fs=fs)
    tea=cls(ax,100,44,32,"Teacher",["- teacherId : String {PK}","- department : String"],["+ enterMarks()"],fs=fs)
    gua=cls(ax,6,20,32,"Guardian",["- guardianId {PK}","- name, phone","- relation : String"],[],fs=fs)
    prg=cls(ax,54,22,30,"Programme",["- programmeCode {PK}","- name : String","- years : int"],[],fs=fs)
    crs=cls(ax,100,22,32,"Course",["- courseCode {PK}","- title : String","- credit : int","- semester : int"],[],fs=fs)
    # generalization tree
    yb=per["y"]-4.5
    seg(ax,(stu["cx"],stu["top"]),(stu["cx"],yb)); seg(ax,(tea["cx"],tea["top"]),(tea["cx"],yb)); seg(ax,(stu["cx"],yb),(tea["cx"],yb))
    b=tri(ax,(per["cx"],yb),per["B"]); seg(ax,(per["cx"],yb),b)
    # Student — Guardian
    xg=16; seg(ax,(xg,stu["y"]),(xg,gua["top"]))
    mult(ax,xg+2.2,stu["y"]-1.5,"1"); mult(ax,xg+3,gua["top"]+1.5,"1..*"); note(ax,xg+10,(stu["y"]+gua["top"])/2,"has guardian ▾",**G)
    # Programme enrols Student
    y1=stu["y"]+3.5; xa=62
    seg(ax,(stu["x"]+stu["w"],y1),(xa,y1)); seg(ax,(xa,y1),(xa,prg["top"]))
    mult(ax,43.5,y1+1.4,"0..*"); mult(ax,xa+2,prg["top"]+1.5,"1"); note(ax,51,y1+1.5,"◂ enrols",**G)
    # Teacher coordinates Programme
    y2=tea["y"]+3.5; xb=78
    seg(ax,(tea["x"],y2),(xb,y2)); seg(ax,(xb,y2),(xb,prg["top"]))
    mult(ax,98,y2+1.4,"1"); mult(ax,xb+3,prg["top"]+1.5,"0..1"); note(ax,89,y2-1.6,"◂ coordinates",**G)
    # Teacher teaches Course
    xt=116; seg(ax,(xt,tea["y"]),(xt,crs["top"]))
    mult(ax,xt+2,tea["y"]-1.5,"1"); mult(ax,xt+3,crs["top"]+1.5,"1..*"); note(ax,xt+9,(tea["y"]+crs["top"])/2,"teaches ▾",**G)
    # Programme ◇— Course (offers)
    yo=prg["top"]-7; f=dia(ax,(prg["x"]+prg["w"],yo),(crs["x"],yo),False); seg(ax,f,(crs["x"],yo))
    mult(ax,88,yo+1.5,"1"); mult(ax,96.5,yo+1.5,"1..*"); note(ax,92,yo-1.6,"offers ▸",**G)
    # Course prerequisite (reflexive)
    l,r=106,126; yb2=crs["y"]-4.5
    seg(ax,(l,crs["y"]),(l,yb2)); seg(ax,(l,yb2),(r,yb2)); seg(ax,(r,yb2),(r,crs["y"]))
    mult(ax,l-2.6,crs["y"]-1.6,"0..*"); mult(ax,r+2.8,crs["y"]-1.6,"0..*")
    note(ax,116,yb2-1.8,"is prerequisite for  {minGrade}",fs=9.5,color=GREY,style="normal")
    save(fig,"s46_sis_class_people.png")

def s46_sis_class_enrolment():
    fig,ax=canvas(14.4,7.0)
    title(ax,"SIS class diagram (2 of 3) — enrolment and marks",72,68,fs=14)
    fs=10; G=dict(fs=9.5,color=GREY,style="normal")
    stu=cls(ax,4,50,34,"Student",["- studentId : String {PK}","- dob : Date"],["+ enrol(c : Course)"],fs=fs)
    crs=cls(ax,106,50,34,"Course",["- courseCode {PK}","- title : String","- credit : int"],[],fs=fs)
    enr=cls(ax,57,65,30,"Enrolment",["- semester : int","- year : int"],["+ getGrade()"],fs=fs)
    mrk=cls(ax,57,30,30,"Marks",["- marks : decimal"],["+ isPass() : bool"],fs=fs)
    ext=cls(ax,57,12,30,"ExamType",["- examType {PK}","- name : String","- weight : decimal"],[],fs=fs)
    yA=stu["top"]-4.5; seg(ax,(stu["x"]+stu["w"],yA),(crs["x"],yA))
    mult(ax,41.5,yA+1.4,"0..*"); mult(ax,102.5,yA+1.4,"1..*"); note(ax,94,yA-1.6,"enrols in ▸",**G)
    seg(ax,(enr["cx"],yA),(enr["cx"],enr["y"]),ls=(0,(4,3)))
    note(ax,enr["cx"]+10,(yA+enr["y"])/2,"association class",fs=9.5,color=BLUE,style="normal",weight="bold")
    # Marks: links to Student, Course, ExamType (ternary resolved as a class)
    ym=mrk["cy"]
    seg(ax,(stu["cx"],stu["y"]),(stu["cx"],ym)); seg(ax,(stu["cx"],ym),(mrk["x"],ym))
    seg(ax,(crs["cx"],crs["y"]),(crs["cx"],ym)); seg(ax,(crs["cx"],ym),(mrk["x"]+mrk["w"],ym))
    mult(ax,stu["cx"]+2,stu["y"]-1.5,"1"); mult(ax,53,ym+1.4,"0..*")
    mult(ax,crs["cx"]+2,crs["y"]-1.5,"1"); mult(ax,91,ym+1.4,"0..*")
    seg(ax,(mrk["cx"],mrk["y"]),(mrk["cx"],ext["top"]))
    mult(ax,mrk["cx"]+3,mrk["y"]-1.5,"0..*"); mult(ax,mrk["cx"]+2,ext["top"]+1.5,"1")
    nx,ny,nw,nh=96,2,44,14
    ax.add_patch(Polygon([(nx,ny),(nx+nw,ny),(nx+nw,ny+nh-2.5),(nx+nw-2.5,ny+nh),(nx,ny+nh)],closed=True,fc=PALEA,ec=AMBER,lw=1.4,zorder=2))
    ax.text(nx+1.2,ny+nh/2,"Marks = one mark for ONE student,\nin ONE course, for ONE exam type\n(internal, pre-board, final …)\n= the ternary MARKS entity of Unit 5",
            ha="left",va="center",fontsize=10,color=INK,zorder=3)
    seg(ax,(mrk["x"]+mrk["w"],mrk["y"]+1),(nx,ny+nh-3),GREY,1.2,ls=(0,(2,2)))
    save(fig,"s46_sis_class_enrolment.png")

def s46_sis_class_fees():
    fig,ax=canvas(14.4,6.4)
    title(ax,"SIS class diagram (3 of 3) — fees, payments, exam forms",72,61,fs=14)
    fs=10
    stu=cls(ax,4,46,34,"Student",["- studentId : String {PK}","- dob : Date"],["+ getDues() : Money","+ submitExamForm(sem)"],fs=fs)
    inv=cls(ax,56,56,36,"FeeInvoice",["- invoiceNo : String {PK}","- semester : int","- amount : Money","- dueDate : Date"],
            ["+ getAmountDue() : Money","+ applyLateFee()","+ applyScholarship(pct)","+ markPaid(amt)"],fs=fs)
    pay=cls(ax,108,56,32,"Payment",["- paymentId {PK}","- amount : Money","- method : {cash, eSewa,","   Khalti, bank}","- paidOn : Date (BS on receipt)"],
            ["+ process()"],fs=fs)
    exf=cls(ax,56,20,36,"ExamForm",["- formId {PK}","- semester : int","- status : FormStatus"],["+ submit()","+ accept()  + reject(reason)"],fs=fs)
    # Student 1 -- 0..* FeeInvoice
    y1=inv["cy"]+2;
    seg(ax,(stu["x"]+stu["w"],stu["top"]-4),(48,stu["top"]-4)); seg(ax,(48,stu["top"]-4),(48,y1)); seg(ax,(48,y1),(inv["x"],y1))
    mult(ax,41,stu["top"]-2.6,"1"); mult(ax,52.5,y1+1.4,"0..*"); note(ax,44,y1+1.5,"billed ▸",fs=9.5,color=GREY,style="normal")
    # FeeInvoice ◆— Payment
    yp=inv["cy"]; f=dia(ax,(inv["x"]+inv["w"],yp),(pay["x"],yp),True); seg(ax,f,(pay["x"],yp))
    mult(ax,96,yp+1.5,"1"); mult(ax,104.5,yp+1.5,"0..*")
    # Student 1 -- 0..* ExamForm
    y2=exf["cy"]; seg(ax,(stu["x"]+stu["w"],stu["y"]+3),(48,stu["y"]+3)); seg(ax,(48,stu["y"]+3),(48,y2)); seg(ax,(48,y2),(exf["x"],y2))
    mult(ax,41,stu["y"]+4.4,"1"); mult(ax,52.5,y2+1.4,"0..*"); note(ax,44,y2-1.6,"submits ▸",fs=9.5,color=GREY,style="normal")
    # constraint note (UML note shape)
    nx,ny,nw,nh=100,6,40,15
    ax.add_patch(Polygon([(nx,ny),(nx+nw,ny),(nx+nw,ny+nh-2.5),(nx+nw-2.5,ny+nh),(nx,ny+nh)],closed=True,fc=PALEA,ec=AMBER,lw=1.4,zorder=2))
    ax.text(nx+1.2,ny+nh/2,"{ ExamForm.accept() only if\n  student.getDues() = 0 }\n{ late fee ≤ NPR 1,000 }",ha="left",va="center",fontsize=10,color=INK,zorder=3)
    seg(ax,(exf["x"]+exf["w"],exf["cy"]),(nx,exf["cy"]),GREY,1.2,ls=(0,(2,2)))
    save(fig,"s46_sis_class_fees.png")

def s46_object_diagram():
    fig,ax=canvas(13.6,5.6)
    title(ax,"Object diagram — one real snapshot (Shrawan 2083) of the class diagram",68,53,fs=14)
    fs=10
    o1=cls(ax,2,44,32,"ram : Student",["studentId = \"MC1142\"","name = \"Ram Gurung\"","dob = 2061-04-12 BS"],(),fs=fs,hdr=PALET,ec=TEAL,underline=True,show_empty=False)
    o2=cls(ax,52,48,30,"bim : Programme",["programmeCode = \"BIM\"","years = 4"],(),fs=fs,hdr=PALET,ec=TEAL,underline=True,show_empty=False)
    o3=cls(ax,52,30,30,"e1 : Enrolment",["semester = 5","year = 2083"],(),fs=fs,hdr=PALET,ec=TEAL,underline=True,show_empty=False)
    o4=cls(ax,102,30,32,"it242 : Course",["courseCode = \"IT242\"","credit = 3"],(),fs=fs,hdr=PALET,ec=TEAL,underline=True,show_empty=False)
    o5=cls(ax,2,20,32,"inv5521 : FeeInvoice",["invoiceNo = \"INV-5521\"","amount = 45000","dueDate = 2083-05-15"],(),fs=fs,hdr=PALET,ec=TEAL,underline=True,show_empty=False)
    o6=cls(ax,52,14,30,"p901 : Payment",["amount = 45000","method = eSewa"],(),fs=fs,hdr=PALET,ec=TEAL,underline=True,show_empty=False)
    xr=o1["x"]+o1["w"]
    for pts in [[(xr,o1["top"]-2),(46,o1["top"]-2),(46,o2["cy"]),(o2["x"],o2["cy"])],[(xr,o1["y"]+2),(40,o1["y"]+2),(40,o3["cy"]),(o3["x"],o3["cy"])]]:
        for a,b in zip(pts[:-1],pts[1:]): seg(ax,a,b); seg(ax,(o3["x"]+o3["w"],o3["cy"]),(o4["x"],o3["cy"]))
    seg(ax,o1["B"],o5["T"]); seg(ax,(o5["x"]+o5["w"],o6["top"]-2),(o6["x"],o6["top"]-2))
    note(ax,117,14,"Objects: underlined  name : Class\nLinks: plain lines (NO multiplicities —\neach link joins exactly two objects)",fs=10.5,color=NAVY,style="normal")
    save(fig,"s46_object_diagram.png")

# =================================================================== S47
def lifeline(ax,x,top,bottom,label,kind="obj",w=18):
    if kind=="actor": actor(ax,x,top+2.2,None,s=0.75); ax.text(x,top+1.4,label,ha="center",va="top",fontsize=10.5,fontweight="bold",color=INK); y0=top-1.2
    elif kind=="sys":
        ax.add_patch(Rectangle((x-w/2,top),w,5.5,fc=PALEA,ec=AMBER,lw=1.6,zorder=3)); ax.text(x,top+2.75,label,ha="center",va="center",fontsize=10.5,fontweight="bold",zorder=4); y0=top
    else:
        ax.add_patch(Rectangle((x-w/2,top),w,5.5,fc=PALEB,ec=NAVY,lw=1.6,zorder=3)); ax.text(x,top+2.75,label,ha="center",va="center",fontsize=10.5,fontweight="bold",zorder=4); y0=top
    seg(ax,(x,y0),(x,bottom),GREY,1.2,ls=(0,(5,4)),z=1)
def act(ax,x,y1,y2,w=1.6): ax.add_patch(Rectangle((x-w/2,y2),w,y1-y2,fc=WHITE,ec=INK,lw=1.3,zorder=3))

def s47_sequence_esewa():
    fig,ax=canvas(14.4,8.2)
    title(ax,"Sequence diagram — \"Pay Fee via eSewa\" (time runs DOWN the page)",72,79,fs=14)
    X={"stu":8,"page":32,"ctl":58,"inv":84,"esw":108,"pay":130}
    T=68; B=2
    lifeline(ax,X["stu"],T,B,":Student",kind="actor")
    lifeline(ax,X["page"],T,B,":FeePage"); lifeline(ax,X["ctl"],T,B,":FeeController",w=20)
    lifeline(ax,X["inv"],T,B,"inv5521 :\nFeeInvoice",w=18); lifeline(ax,X["esw"],T,B,"eSewa\n«system»",kind="sys")
    # activations
    act(ax,X["page"],64,5); act(ax,X["ctl"],61,8); act(ax,X["inv"],58,54.5); act(ax,X["esw"],51,47.5); act(ax,X["esw"],38,34.5)
    act(ax,X["inv"],22.5,19.5)
    o=0.8
    msg(ax,X["stu"],X["page"]-o,64,"1: selectInvoice(\"INV-5521\")")
    msg(ax,X["page"]+o,X["ctl"]-o,61,"2: startPayment(inv)")
    msg(ax,X["ctl"]+o,X["inv"]-o,58,"3: getAmountDue()")
    msg(ax,X["inv"]-o,X["ctl"]+o,54.5,"NPR 45,450 (incl. late fee)",kind="return")
    msg(ax,X["ctl"]+o,X["esw"]-o,51,"4: redirect(amt, pid=INV-5521)",lab_x=(X["inv"]+X["esw"])/2+2)
    msg(ax,X["esw"]-o,X["stu"],47.5,"5: show eSewa login & confirm page",kind="return",lab_x=76)
    msg(ax,X["stu"],X["esw"]-o,44,"6: enter eSewa ID + MPIN, confirm",lab_x=76)
    msg(ax,X["esw"]-o,X["ctl"]+o,41,"7: callback(refId, status=OK)",lab_x=(X["inv"]+X["esw"])/2)
    msg(ax,X["ctl"]+o,X["esw"]-o,38,"8: verify(refId, amt)",lab_x=(X["inv"]+X["esw"])/2)
    msg(ax,X["esw"]-o,X["ctl"]+o,34.5,"VERIFIED / FAILED",kind="return",lab_x=(X["inv"]+X["esw"])/2)
    # alt fragment
    fx,fy,fw,fh=20,6.5,121,25.5
    ax.add_patch(Rectangle((fx,fy),fw,fh,fc="none",ec=NAVY,lw=1.5,zorder=5))
    ax.add_patch(Polygon([(fx,fy+fh),(fx+7,fy+fh),(fx+7,fy+fh-1.8),(fx+5.8,fy+fh-3),(fx,fy+fh-3)],closed=True,fc=PALEB,ec=NAVY,lw=1.3,zorder=6))
    ax.text(fx+3,fy+fh-1.5,"alt",ha="center",va="center",fontsize=10.5,fontweight="bold",color=NAVY,zorder=7)
    ax.text(fx+8.5,fy+fh-1.5,"[VERIFIED]",ha="left",va="center",fontsize=10.5,color=TEAL,fontweight="bold",zorder=7)
    seg(ax,(fx,12.6),(fx+fw,12.6),NAVY,1.2,ls=(0,(5,3)),z=5)
    ax.text(fx+1,11.4,"[FAILED]",ha="left",va="center",fontsize=10.5,color=CORAL,fontweight="bold",zorder=7)
    # create payment
    ax.add_patch(Rectangle((X["pay"]-8,25.5),16,5,fc=PALET,ec=TEAL,lw=1.6,zorder=6)); ax.text(X["pay"],28,"p901 :\nPayment",ha="center",va="center",fontsize=10,fontweight="bold",zorder=7)
    seg(ax,(X["pay"],25.5),(X["pay"],B),GREY,1.2,ls=(0,(5,4)),z=1)
    seg(ax,(X["ctl"]+o,28),(X["pay"]-8,28),INK,1.4,ls=(0,(4,3))); head_open(ax,(X["ctl"],28),(X["pay"]-8,28))
    ax.text((X["esw"]+X["pay"])/2-14,29.0,"9: «create»(inv, amt, eSewa)",ha="center",va="bottom",fontsize=10.5,zorder=7)
    msg(ax,X["ctl"]+o,X["inv"]-o,22.5,"10: markPaid(amt)")
    msg(ax,X["ctl"]-o,X["page"]+o,17,"11: showReceipt(BS date)")
    msg(ax,X["page"]-o,X["stu"],14.6,"receipt",kind="return",lab_x=20)
    msg(ax,X["ctl"]-o,X["page"]+o,10,"12: showError(\"not verified\")")
    save(fig,"s47_sequence_esewa.png")

def s47_communication():
    fig,ax=canvas(14.0,6.4)
    title(ax,"Communication diagram — same \"Pay Fee via eSewa\" scenario, drawn as a network",70,61,fs=14)
    def obj(x,y,t,w=22,fc=PALEB,ec=NAVY):
        ax.add_patch(Rectangle((x-w/2,y-3),w,6,fc=fc,ec=ec,lw=1.6,zorder=3)); ax.text(x,y,t,ha="center",va="center",fontsize=11,fontweight="bold",zorder=4)
    S=(10,34); P=(48,34); C=(88,34); I=(88,52); E=(44,8); Y=(126,34)
    actor(ax,S[0],30,":Student",s=0.75,fs=10.5)
    obj(*P,":FeePage"); obj(*C,":FeeController",w=24); obj(*I,"inv5521 : FeeInvoice",w=30); obj(*E,"eSewa «system»",w=26,fc=PALEA,ec=AMBER)
    obj(*Y,"p901 : Payment",w=24,fc=PALET,ec=TEAL)
    seg(ax,(13,34),(P[0]-11,34)); seg(ax,(P[0]+11,34),(C[0]-12,34)); seg(ax,(C[0],37),(I[0],49))
    seg(ax,(C[0]+12,34),(Y[0]-12,34)); seg(ax,(11.5,32.5),(E[0]-9,11)); seg(ax,(C[0]-6,31),(E[0]+9,11))
    def lab(x,y,t,color=INK,ha="center"): ax.text(x,y,t,ha=ha,va="center",fontsize=10.5,color=color,zorder=6)
    lab(25,36.8,"1: selectInvoice() →"); lab(25,31.2,"← receipt")
    lab(68,36.8,"2: startPayment() →"); lab(68,29.8,"← 11: showReceipt()\n← 12: showError()")
    lab(90,43,"↑ 3: getAmountDue()\n↑ 10: markPaid(amt)",ha="left")
    lab(107,36.8,"9: «create» →")
    lab(1,6.5,"5: login page (eSewa → Student)\n6: confirm MPIN (Student → eSewa)",ha="left")
    lab(70,17,"4: redirect(amt)  (Controller → eSewa)\n7: callback(refId)  (eSewa → Controller)\n8: verify(refId)  (Controller → eSewa)",ha="left")
    note(ax,70,1.2,"Same messages, same numbers as the sequence diagram — but laid out by WHO TALKS TO WHOM (links), not by time.",fs=10.5)
    save(fig,"s47_communication.png")

# =================================================================== S48
def s48_state_examform():
    fig,ax=canvas(15.0,6.6)
    title(ax,"Behavioral state machine — one EXAM_FORM object's life",75,63,fs=14)
    W,H=21,9
    init_node(ax,4,40)
    state(ax,10,35.5,W,H,"Draft","do / edit subjects")
    state(ax,46,35.5,W,H,"Submitted","entry / timestamp")
    state(ax,84,35.5,W,H,"FeeCheck","do / compute dues")
    state(ax,118,50,W+2,H,"Accepted","entry / issue admit card",fc=PALET,ec=TEAL)
    state(ax,118,18,W+2,H,"Rejected","entry / SMS reason",fc=PALEC,ec=CORAL)
    arr(ax,[(5.3,40),(10,40)])
    arr(ax,[(31,40),(46,40)],label="submit()",lpos=(38.5,42.4))
    arr(ax,[(67,40),(84,40)],label="[form complete]",lpos=(75.5,42.4),fs=10)
    arr(ax,[(105,42),(111,42),(111,54.5),(118,54.5)])
    ax.text(109.5,50,"[dues = 0]\n/ notify exam section",ha="right",va="center",fontsize=10,color=TEAL)
    arr(ax,[(105,38),(111,38),(111,22.5),(118,22.5)])
    ax.text(109.5,30,"[dues > 0]",ha="right",va="center",fontsize=10,color=CORAL)
    arr(ax,[(129.5,18),(129.5,11),(20.5,11),(20.5,35.5)],label="edit() [before deadline]  — student pays dues, fixes form, resubmits",lpos=(75,11),fs=10,lcolor=GREY)
    final_node(ax,146,40)
    arr(ax,[(141,54.5),(146,54.5),(146,41.6)])
    arr(ax,[(141,22.5),(146,22.5),(146,38.4)])
    ax.text(147.5,30,"deadline\npassed",ha="left",va="center",fontsize=10,color=GREY)
    note(ax,75,3.5,"Rounded box = state · arrow = transition labelled  event [guard] / action · ● start · ◉ end.  Rule from the case: dues must be zero before acceptance.",fs=10)
    save(fig,"s48_state_examform.png")

def s48_state_invoice():
    fig,ax=canvas(14.4,7.0)
    title(ax,"Behavioral state machine — one FEE_INVOICE object's life",72,67,fs=14)
    W,H=24,9
    init_node(ax,5,40)
    state(ax,14,35.5,W,H,"Issued","entry / SMS due date")
    state(ax,62,48,W,H,"PartiallyPaid","balance > 0")
    state(ax,62,18,W,H,"Overdue","do / +NPR 50 daily",fc=PALEC,ec=CORAL)
    state(ax,110,35.5,W,H,"Paid","entry / issue BS receipt",fc=PALET,ec=TEAL)
    arr(ax,[(6.3,40),(14,40)])
    arr(ax,[(30,44.5),(30,52.5),(62,52.5)],label="pay(part)",lpos=(46,54.8))
    arr(ax,[(30,35.5),(30,22.5),(62,22.5)],label="dueDate passed",lpos=(46,24.8),lcolor=CORAL)
    arr(ax,[(22,44.5),(22,60),(128,60),(128,44.5)],label="pay(full)  [balance = 0]",lpos=(98,61.8))
    arr(ax,[(86,52.5),(118,52.5),(118,44.5)],label="pay(rest) [balance = 0]",lpos=(101,54.8))
    arr(ax,[(86,22.5),(122,22.5),(122,35.5)],label="pay(all incl. late fee)",lpos=(103,24.8))
    arr(ax,[(74,48),(74,27)],label="dueDate passed",lpos=(83.5,37.5),fs=10,lcolor=CORAL)
    # self transition on Issued (bottom-left)
    arr(ax,[(17,35.5),(17,31),(22,31),(22,35.5)])
    note(ax,3,27.5,"applyScholarship(pct)\n/ reduce amount",fs=9.5,color=NAVY,style="normal",ha="left")
    # self transition Overdue
    arr(ax,[(70,18),(70,13.5),(78,13.5),(78,18)])
    note(ax,74,10.5,"dayPassed [lateFee < 1,000] / lateFee += 50",fs=10,color=CORAL,style="normal")
    final_node(ax,140,40); arr(ax,[(134,40),(138.3,40)])
    note(ax,72,3.5,"Late fee: NPR 50 per day after the due date, capped at NPR 1,000 (the guard stops the self-loop at the cap).",fs=10)
    save(fig,"s48_state_invoice.png")

def s48_models_connect():
    fig,ax=canvas(14.4,6.6)
    title(ax,"How the UML models connect — one requirement traced end to end (\"Pay Fee Online\")",72,63,fs=14)
    steps=[("Use-case\ndiagram","Pay Fee Online\n(Student, eSewa)",TEAL),("Use-case\ndescription","normal flow,\nalternate flows",TEAL),
           ("Activity\ndiagram","steps + who does\neach (swimlanes)",TEAL),("CRC cards →\nclass diagram","FeeInvoice,\nPayment, Student",BLUE),
           ("Sequence /\ncommunication","messages =\noperations needed",AMBER),("State\nmachine","Issued → Paid\nlife of FeeInvoice",AMBER),("Code &\ntests","classes, methods,\nacceptance tests",NAVY)]
    n=len(steps); w=17; gap=(140-n*w)/(n-1)
    for i,(h,d,c) in enumerate(steps):
        x=2+i*(w+gap)
        rbox(ax,x,38,w,13,h,fc=c,fs=11)
        rbox(ax,x,24,w,11,d,fc=WHITE,tc=INK,ec=c,fs=10,bold=False)
        if i<n-1: arr(ax,[(x+w+0.3,44.5),(x+w+gap-0.3,44.5)],color=GREY)
    for (a,b,c,t) in [(2,2+3*(w+gap)-gap,TEAL,"FUNCTIONAL"),(2+3*(w+gap),2+4*(w+gap)-gap,BLUE,"STRUCTURAL"),(2+4*(w+gap),2+6*(w+gap)-gap,AMBER,"BEHAVIORAL")]:
        seg(ax,(a,54.5),(b,54.5),c,3); ax.text((a+b)/2,57,t,ha="center",fontsize=11,color=c,fontweight="bold")
    # cross-check loop
    ax.add_patch(FancyArrowPatch((2+4.5*(w+gap),22),(2+3.5*(w+gap),22),connectionstyle="arc3,rad=-0.5",arrowstyle="-|>",mutation_scale=14,color=CORAL,lw=1.8))
    note(ax,80,12,"cross-check: every message in a sequence\ndiagram must be an operation on the class diagram",fs=10.5,color=CORAL,style="normal",weight="bold")
    note(ax,30,12,"every use case needs an actor,\na description and (if complex) an activity",fs=10.5,color=TEAL,style="normal",weight="bold")
    note(ax,127,12,"every object with a life\n(status field) gets a state machine",fs=10.5,color=AMBER,style="normal",weight="bold")
    save(fig,"s48_models_connect.png")

if __name__=="__main__":
    for f in [s41_class_object,s41_encapsulation,s42_inheritance,s42_polymorphism,s42_unified_process,
              s43_uml_families,s43_three_models,s44_activity_notation,s44_exam_form_activity,
              s45_usecase_sis,s45_include_extend,s46_crc,s46_class_notation,s46_sis_class_people,s46_sis_class_enrolment,s46_sis_class_fees,
              s46_object_diagram,s47_sequence_esewa,s47_communication,s48_state_examform,s48_state_invoice,s48_models_connect]:
        f()
