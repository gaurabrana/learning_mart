#!/usr/bin/env python3
"""Concept diagrams for IT242 (fifth) Unit 1 — Systems Development Environment (S1–S6).
Spatial concepts only (IS components wheel, separate-files vs shared-database, SDLC cycle,
heart-of-the-process loop, waterfall cascade, cost-of-change curve, prototyping cycle, spiral
quadrants, Scrum sprint cycle). Comparisons and example sets are native PPTX tables in the deck (§7A).
Output -> fifth/images/   Run: python3 build_unit1_images.py
"""
import os, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch, Wedge, Rectangle

OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"images"); os.makedirs(OUT,exist_ok=True)
NAVY="#0C2B4A"; BLUE="#185FA5"; TEAL="#0F6E56"; AMBER="#B07A1E"; CORAL="#993C1D"
GREY="#55606B"; LGREY="#C7CFD6"; PALEB="#E6F1FB"; PALET="#E1F5EE"; PALEA="#FAEEDA"; PALEC="#FAECE7"
WHITE="#FFFFFF"; INK="#1A1A1A"
plt.rcParams["font.family"]="DejaVu Sans"

def canvas(w=10,h=5.6):
    fig,ax=plt.subplots(figsize=(w,h)); ax.set_xlim(0,100); ax.set_ylim(0,100); ax.axis("off"); return fig,ax
def save(fig,name):
    fig.savefig(os.path.join(OUT,name),dpi=150,bbox_inches="tight",facecolor="white",pad_inches=0.15)
    plt.close(fig); print("wrote",name)
def rbox(ax,x,y,w,h,text,fc=BLUE,tc=WHITE,fs=10,ec="none",bold=True):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=2",fc=fc,ec=ec,lw=1.4,mutation_aspect=0.5,zorder=3))
    ax.text(x+w/2,y+h/2,text,ha="center",va="center",color=tc,fontsize=fs,fontweight="bold" if bold else "normal",zorder=4)
def arrow(ax,x1,y1,x2,y2,color=NAVY,lw=2.0,style="-|>",rad=0.0):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle=style,mutation_scale=14,color=color,lw=lw,zorder=2,
                                 connectionstyle=f"arc3,rad={rad}"))
def title(ax,t,y=95): ax.text(50,y,t,ha="center",color=NAVY,fontsize=13,fontweight="bold")
def caption(ax,text,y=2,fs=9.6): ax.text(50,y,text,ha="center",fontsize=fs,style="italic",color=GREY)

# ---------------------------------------------------------------- S1
def s1_is_components():
    fig,ax=canvas(10,5.6)
    title(ax,"An information system = six parts working together")
    cx,cy=50,50
    ax.add_patch(Circle((cx,cy),12,fc=NAVY,ec="none",zorder=3))
    ax.text(cx,cy,"INFORMATION\nSYSTEM\n(e.g. college SIS)",ha="center",va="center",color=WHITE,fontsize=9,fontweight="bold",zorder=4)
    parts=[("PEOPLE\nstudents, clerks,\naccountant",TEAL),("PROCEDURES\nadmission & fee\nrules",AMBER),
           ("DATA\nstudent records,\nmarks, fees",BLUE),("SOFTWARE\nSIS app,\ndatabase",CORAL),
           ("HARDWARE\nPCs, server,\nprinters",GREY),("NETWORK\nLAN, internet,\nWi-Fi",TEAL)]
    for i,(t,c) in enumerate(parts):
        a=math.radians(90-i*60); x=cx+34*math.cos(a); y=cy+34*math.sin(a)*0.95
        rbox(ax,x-12,y-8,24,16,t,fc=c,fs=8.3)
        arrow(ax,x-(x-cx)*0.30,y-(y-cy)*0.30,cx+(x-cx)*0.42,cy+(y-cy)*0.42,color=LGREY,lw=1.6,style="<|-|>")
    caption(ax,"Information technology (IT) = only the hardware, software and network. The SYSTEM also needs people, procedures and data.",y=0)
    save(fig,"s1_is_components.png")

# ---------------------------------------------------------------- S2
def s2_files_vs_db():
    fig,ax=canvas(10,5.2)
    title(ax,"Process-oriented (separate files) vs data-oriented (shared database)")
    ax.text(25,84,"BEFORE: each program owns its data",ha="center",color=CORAL,fontsize=10.5,fontweight="bold")
    ax.text(75,84,"AFTER: one database, many programs",ha="center",color=TEAL,fontsize=10.5,fontweight="bold")
    ax.plot([50,50],[10,88],color=LGREY,lw=1.2,ls="--")
    for i,(p,f) in enumerate([("Admission\nprogram","Student file\n(copy 1)"),("Fee\nprogram","Student file\n(copy 2)"),("Exam\nprogram","Student file\n(copy 3)")]):
        y=64-i*22
        rbox(ax,5,y,16,14,p,fc=BLUE,fs=8.3); rbox(ax,29,y,17,14,f,fc=PALEC,tc=CORAL,fs=8.3,ec=CORAL)
        arrow(ax,21,y+7,29,y+7,color=GREY,lw=1.5)
    for i,p in enumerate(["Admission\nprogram","Fee\nprogram","Exam\nprogram"]):
        y=64-i*22
        rbox(ax,55,y,16,14,p,fc=BLUE,fs=8.3)
        arrow(ax,71,y+7,80,46,color=GREY,lw=1.5)
    rbox(ax,80,36,17,20,"ONE shared\nSTUDENT\nDATABASE",fc=TEAL,fs=9)
    ax.text(25,12,"Same student stored 3×  →  address changed in one\nfile but not the others  →  inconsistent records",ha="center",color=CORAL,fontsize=8.6)
    ax.text(75,12,"Stored once  →  change it once, every program\nsees it  (application independence)",ha="center",color=TEAL,fontsize=8.6)
    save(fig,"s2_files_vs_db.png")

# ---------------------------------------------------------------- S3
def s3_sdlc_cycle():
    fig,ax=canvas(10,5.8)
    title(ax,"The Systems Development Life Cycle (Valacich & George — 4 phases)",y=97)
    cx,cy,R=50,48,30
    phases=[("1  PLANNING\nWhy build it?\nIs it worth it?",TEAL,90),("2  ANALYSIS\nWhat must it do?\n(requirements)",BLUE,0),
            ("3  DESIGN\nHow will it work?\n(specifications)",AMBER,-90),("4  IMPLEMENTATION\n& MAINTENANCE\nBuild · test · run · fix",CORAL,180)]
    pos=[]
    for t,c,deg in phases:
        a=math.radians(deg); x=cx+R*1.12*math.cos(a); y=cy+R*math.sin(a)
        rbox(ax,x-15,y-10,30,20,t,fc=c,fs=8.6); pos.append((x,y))
    for i in range(4):
        x1,y1=pos[i]; x2,y2=pos[(i+1)%4]
        arrow(ax,x1+(x2-x1)*0.32,y1+(y2-y1)*0.32,x1+(x2-x1)*0.68,y1+(y2-y1)*0.68,color=GREY,lw=2.0,rad=-0.25)
    ax.text(cx,cy,"a CYCLE:\nmaintenance requests\nstart new planning",ha="center",va="center",color=NAVY,fontsize=9,style="italic")
    caption(ax,"Every SDLC model (waterfall, prototyping, spiral, agile) passes through these same phases — they differ in ORDER and REPETITION.",y=0)
    save(fig,"s3_sdlc_cycle.png")

def s3_heart():
    fig,ax=canvas(10,4.8)
    title(ax,"The heart of the process: analysis and design keep feeding each other")
    rbox(ax,3,40,17,18,"PLANNING\n(sets scope)",fc=TEAL,fs=9)
    rbox(ax,80,40,17,18,"IMPLEMENTATION\n(builds it)",fc=CORAL,fs=8.6)
    ax.add_patch(Circle((50,49),23,fc=PALEB,ec=BLUE,lw=1.5,zorder=1))
    rbox(ax,30,58,40,13,"ANALYSIS  —  what is needed?",fc=BLUE,fs=9)
    rbox(ax,30,27,40,13,"DESIGN  —  how to provide it?",fc=AMBER,fs=9)
    arrow(ax,66,57,66,41,color=NAVY,lw=2.2,rad=-0.5); arrow(ax,34,41,34,57,color=NAVY,lw=2.2,rad=-0.5)
    ax.text(50,49,"iterate",ha="center",va="center",color=NAVY,fontsize=10,fontweight="bold",style="italic",zorder=5)
    arrow(ax,20,49,27,49,color=GREY); arrow(ax,73,49,80,49,color=GREY)
    caption(ax,"A design idea exposes a missing requirement; a new requirement changes the design. Real projects loop here — not a straight line.",y=6)
    save(fig,"s3_heart.png")

# ---------------------------------------------------------------- S4
def s4_waterfall():
    fig,ax=canvas(10,5.4)
    title(ax,"The waterfall SDLC — each phase finishes and is signed off before the next")
    steps=[("Planning",TEAL),("Analysis",BLUE),("Design",AMBER),("Implementation\n(code + test)",CORAL),("Maintenance",GREY)]
    for i,(t,c) in enumerate(steps):
        x=4+i*18.5; y=72-i*15
        rbox(ax,x,y,20,11,t,fc=c,fs=9)
        if i<4:
            arrow(ax,x+20,y+5.5,x+25,y-4,color=NAVY,lw=2.0,rad=-0.4)
            ax.text(x+22.5,y+4,"sign-off",fontsize=7.2,color=GREY,style="italic")
    arrow(ax,59,30,30,56,color=CORAL,lw=1.8,rad=-0.35,style="-|>")
    ax.text(22,32,"going BACK upstream\nis hard and expensive",ha="center",color=CORAL,fontsize=9,fontweight="bold")
    caption(ax,"Water flows down, not up: requirements are frozen early, and users see working software only near the end.",y=2)
    save(fig,"s4_waterfall.png")

def s4_cost_curve():
    fig,ax=plt.subplots(figsize=(9,4.8))
    phases=["Requirements","Design","Coding","Testing","After release"]
    cost=[1,5,10,25,100]
    bars=ax.bar(phases,cost,color=[TEAL,BLUE,AMBER,CORAL,NAVY],width=0.6)
    for b,c in zip(bars,cost): ax.text(b.get_x()+b.get_width()/2,c+2,f"×{c}",ha="center",color=INK,fontsize=11,fontweight="bold")
    ax.set_ylabel("Relative cost to fix ONE error",color=GREY); ax.set_ylim(0,115)
    ax.set_title("The later an error is found, the more it costs to fix",color=NAVY,fontsize=13,fontweight="bold")
    for s in ["top","right"]: ax.spines[s].set_visible(False)
    ax.tick_params(colors=GREY)
    fig.text(0.5,-0.02,"Illustrative ratios (commonly cited ~1 : 100). A missing 're-totaling' rule costs a sentence at requirements, a rewrite after release.",
             ha="center",fontsize=9,style="italic",color=GREY)
    fig.tight_layout(); save(fig,"s4_cost_curve.png")

# ---------------------------------------------------------------- S5
def s5_prototype_cycle():
    fig,ax=canvas(10,5.0)
    title(ax,"Prototyping — show, get feedback, refine")
    cx,cy,R=50,47,27
    st=[("1  Identify basic\nrequirements",TEAL,90),("2  Build a quick\nprototype",BLUE,0),("3  Users try it\n& give feedback",AMBER,-90),("4  Revise the\nprototype",CORAL,180)]
    pos=[]
    for t,c,deg in st:
        a=math.radians(deg); x=cx+R*1.22*math.cos(a); y=cy+R*math.sin(a)
        rbox(ax,x-13,y-8,26,16,t,fc=c,fs=8.6); pos.append((x,y))
    for i in range(4):
        x1,y1=pos[i]; x2,y2=pos[(i+1)%4]
        arrow(ax,x1+(x2-x1)*0.35,y1+(y2-y1)*0.35,x1+(x2-x1)*0.65,y1+(y2-y1)*0.65,color=GREY,lw=2.0,rad=-0.25)
    ax.text(cx,cy,"repeat until\nusers say\n'yes, that's it'",ha="center",va="center",color=NAVY,fontsize=9,style="italic")
    rbox(ax,78,82,20,11,"→ final system\n(or throw away)",fc=PALET,tc=TEAL,ec=TEAL,fs=8)
    save(fig,"s5_prototype_cycle.png")

def s5_spiral():
    fig,ax=plt.subplots(figsize=(7.6,7.0)); ax.set_xlim(-11,11); ax.set_ylim(-11,11); ax.axis("off"); ax.set_aspect("equal")
    quad=[(0,90,PALEB,"1  DETERMINE\nOBJECTIVES\n& constraints",-6.6,7.4),(90,180,PALEC,"2  IDENTIFY &\nRESOLVE RISKS\n(prototype risky parts)",-6.6,-7.6),
          (180,270,PALET,"3  DEVELOP &\nTEST\nthis increment",6.6,-7.6),(270,360,PALEA,"4  PLAN THE\nNEXT LOOP\n(review with client)",6.6,7.4)]
    # angles laid out so the spiral goes 1 (top-left) -> 2 (bottom-left) -> 3 (bottom-right) -> 4 (top-right)
    for (a1,a2,c,t,tx,ty),(w1,w2) in zip(quad,[(90,180),(180,270),(270,360),(0,90)]):
        ax.add_patch(Wedge((0,0),10.5,w1,w2,fc=c,ec="white",lw=2))
        ax.text(tx,ty,t,ha="center",va="center",fontsize=9,fontweight="bold",color=NAVY)
    th=np.linspace(0,4*math.pi,600); r=1.0+th*0.62
    x=r*np.cos(th+math.pi/2); y=r*np.sin(th+math.pi/2)
    ax.plot(x,y,color=NAVY,lw=2.2)
    ax.annotate("",xy=(x[-1],y[-1]),xytext=(x[-8],y[-8]),arrowprops=dict(arrowstyle="-|>",color=NAVY,lw=2.2))
    ax.text(0,0,"start",ha="center",va="center",fontsize=8,color=GREY)
    ax.text(0,10.9,"cost & completeness grow with each loop →",ha="center",fontsize=8.5,style="italic",color=GREY)
    ax.set_title("Boehm's spiral model — every loop passes through RISK analysis",color=NAVY,fontsize=12.5,fontweight="bold")
    save(fig,"s5_spiral.png")

# ---------------------------------------------------------------- S6
def s6_scrum():
    fig,ax=canvas(10,5.0)
    title(ax,"Scrum in one picture — a 2-week sprint")
    rbox(ax,2,40,17,22,"PRODUCT\nBACKLOG\n(all wanted\nfeatures, ranked\nby Product Owner)",fc=NAVY,fs=8)
    arrow(ax,19,51,25,51,color=GREY)
    rbox(ax,25,42,15,18,"Sprint\nplanning\n→ SPRINT\nBACKLOG",fc=BLUE,fs=8.2)
    arrow(ax,40,51,47,51,color=GREY)
    ax.add_patch(Circle((60,51),13,fc=PALEB,ec=BLUE,lw=1.8))
    ax.text(60,55,"SPRINT",ha="center",fontsize=11,fontweight="bold",color=NAVY)
    ax.text(60,46,"1–4 weeks\n(often 2)",ha="center",fontsize=8.5,color=GREY)
    ax.add_patch(Circle((60,74),6,fc=PALEA,ec=AMBER,lw=1.6)); ax.text(60,74,"Daily\nscrum\n15 min",ha="center",va="center",fontsize=7.2,color=AMBER,fontweight="bold")
    arrow(ax,66,72,69,62,color=AMBER,lw=1.4,rad=-0.4)
    arrow(ax,73,51,80,51,color=GREY)
    rbox(ax,80,42,18,18,"Working\nINCREMENT\n(potentially\nshippable)",fc=TEAL,fs=8.2)
    rbox(ax,44,12,54,13,"Sprint REVIEW (show users) + RETROSPECTIVE (improve team)",fc=PALET,tc=TEAL,ec=TEAL,fs=7.6)
    arrow(ax,44,18,12,38,color=TEAL,lw=1.6,rad=-0.25)
    ax.text(16,14,"feedback re-orders\nthe backlog",ha="center",fontsize=8,color=TEAL,style="italic")
    save(fig,"s6_scrum.png")

if __name__=="__main__":
    for f in [s1_is_components,s2_files_vs_db,s3_sdlc_cycle,s3_heart,s4_waterfall,s4_cost_curve,
              s5_prototype_cycle,s5_spiral,s6_scrum]:
        f()
