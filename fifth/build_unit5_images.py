#!/usr/bin/env python3
"""Diagrams for IT242 (fifth) Unit 5 PART A — Analysis: requirements & process modelling (S16–S21).
Spatial concepts only: analysis sub-phases, requirements-method map, JAD room, traditional→radical
spectrum, DFD symbol sets (Gane–Sarson vs DeMarco–Yourdon), SIS context diagrams, level-0 & level-1
DFDs, decomposition tree, balancing error, DFD errors (black hole / miracle / gray hole), spot-the-errors,
and decision tables (anatomy, full 16-rule, reduced 5-rule). Comparisons & example sets are native PPTX
tables in the deck (§7A). Running case: Model College SIS (fictional) — see CASE_BIBLE.md.
DFD notation = Gane & Sarson: rounded process with ID band, open-ended data store with ID box,
square external entity. Output -> fifth/images/s16_*.png … s21_*.png
Run: /usr/bin/python3 build_unit5_images.py
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch, Rectangle, Ellipse

OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"images"); os.makedirs(OUT,exist_ok=True)
NAVY="#0C2B4A"; BLUE="#185FA5"; TEAL="#0F6E56"; AMBER="#B07A1E"; CORAL="#993C1D"
GREY="#55606B"; LGREY="#C7CFD6"; PALEB="#E6F1FB"; PALET="#E1F5EE"; PALEA="#FAEEDA"; PALEC="#FAECE7"
WHITE="#FFFFFF"; INK="#1A1A1A"; RED="#C0392B"
plt.rcParams["font.family"]="DejaVu Sans"

def canvas(w=13,h=7.4,ylim=(0,104)):
    fig,ax=plt.subplots(figsize=(w,h)); ax.set_xlim(0,100); ax.set_ylim(*ylim); ax.axis("off"); return fig,ax
def save(fig,name):
    fig.savefig(os.path.join(OUT,name),dpi=150,bbox_inches="tight",facecolor="white",pad_inches=0.15)
    plt.close(fig); print("wrote",name)
def title(ax,t,y=101,fs=14): ax.text(50,y,t,ha="center",va="center",color=NAVY,fontsize=fs,fontweight="bold")
def caption(ax,text,y=1,fs=10.5,color=GREY): ax.text(50,y,text,ha="center",va="center",fontsize=fs,style="italic",color=color)
def rbox(ax,x,y,w,h,text,fc=BLUE,tc=WHITE,fs=11,ec="none",bold=True,lw=1.4):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=1.5",fc=fc,ec=ec,lw=lw,mutation_aspect=0.6,zorder=3))
    ax.text(x+w/2,y+h/2,text,ha="center",va="center",color=tc,fontsize=fs,fontweight="bold" if bold else "normal",zorder=4)
def arrow(ax,x1,y1,x2,y2,color=NAVY,lw=1.8,style="-|>",rad=0.0,ms=16):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle=style,mutation_scale=ms,color=color,lw=lw,zorder=2,
                                 connectionstyle=f"arc3,rad={rad}",shrinkA=0,shrinkB=0))

# ------------------------------------------------------------ DFD primitives (Gane & Sarson)
def process(ax,x,y,w,h,pid,name,fs=11,fc=PALEB,ec=BLUE,band=4.2):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=1.6",fc=fc,ec=ec,lw=2.0,mutation_aspect=0.7,zorder=3))
    ax.plot([x,x+w],[y+h-band,y+h-band],color=ec,lw=1.4,zorder=4)
    ax.text(x+w/2,y+h-band/2,pid,ha="center",va="center",fontsize=fs-0.5,fontweight="bold",color=ec,zorder=5)
    ax.text(x+w/2,y+(h-band)/2,name,ha="center",va="center",fontsize=fs,fontweight="bold",color=NAVY,zorder=5)
def store(ax,x,y,w,h,sid,name,fs=10.5,ec=TEAL,fc=PALET,idw=4.0):
    ax.add_patch(Rectangle((x,y),w,h,fc=fc,ec="none",zorder=3))
    ax.plot([x+w,x,x,x+w],[y+h,y+h,y,y],color=ec,lw=2.0,zorder=4)   # open on the right
    ax.plot([x+idw,x+idw],[y,y+h],color=ec,lw=1.4,zorder=4)
    ax.text(x+idw/2,y+h/2,sid,ha="center",va="center",fontsize=fs,fontweight="bold",color=ec,zorder=5)
    ax.text(x+idw+(w-idw)/2,y+h/2,name,ha="center",va="center",fontsize=fs,fontweight="bold",color=NAVY,zorder=5)
def entity(ax,x,y,w,h,name,fs=10.5,ec=AMBER,fc=PALEA):
    ax.add_patch(Rectangle((x+0.6,y-0.9),w,h,fc=ec,ec="none",zorder=2))   # shadow edge = G&S 'double' square
    ax.add_patch(Rectangle((x,y),w,h,fc=fc,ec=ec,lw=2.0,zorder=3))
    ax.text(x+w/2,y+h/2,name,ha="center",va="center",fontsize=fs,fontweight="bold",color=NAVY,zorder=5)
def flow(ax,pts,label="",lpos=None,color=NAVY,lw=1.7,fs=9.5,lc=None,bbox=True):
    """Polyline data flow; arrow head on the last segment. lpos = (x,y) for the label (default mid of segment 0)."""
    for (x1,y1),(x2,y2) in zip(pts[:-2],pts[1:-1]):
        ax.plot([x1,x2],[y1,y2],color=color,lw=lw,zorder=2,solid_capstyle="round")
    (x1,y1),(x2,y2)=pts[-2],pts[-1]
    arrow(ax,x1,y1,x2,y2,color=color,lw=lw)
    if label:
        if lpos is None: lpos=((pts[0][0]+pts[1][0])/2,(pts[0][1]+pts[1][1])/2)
        ax.text(lpos[0],lpos[1],label,ha="center",va="center",fontsize=fs,color=lc or color,style="italic",zorder=6,
                bbox=dict(boxstyle="round,pad=0.18",fc="white",ec="none") if bbox else None)
def tag(ax,x,y,n,color=RED):
    ax.add_patch(Circle((x,y),1.9,fc=color,ec="white",lw=1.5,zorder=8))
    ax.text(x,y,str(n),ha="center",va="center",fontsize=11,fontweight="bold",color="white",zorder=9)

# ============================================================ S16
def s16_analysis_phase():
    fig,ax=canvas(13,5.2,ylim=(0,100))
    title(ax,"Where requirements determination sits inside the ANALYSIS phase",y=95)
    steps=[("1  REQUIREMENTS\nDETERMINATION","gather facts: interviews,\nquestionnaires, observation,\ndocuments, JAD, prototypes\n(S16–S18)",TEAL),
           ("2  REQUIREMENTS\nSTRUCTURING","organise the facts into models:\nprocess models — DFDs (S19–S20)\nlogic — decision tables (S21)\ndata — E-R (Part B, S22–S27)",BLUE),
           ("3  ALTERNATIVE\nGENERATION & CHOICE","sketch candidate solutions\n(build / buy / outsource),\npick one to carry into design",AMBER)]
    for i,(h,b,c) in enumerate(steps):
        x=3+i*33
        rbox(ax,x,58,28,20,h,fc=c,fs=12)
        ax.text(x+14,38,b,ha="center",va="center",fontsize=10.5,color=INK,linespacing=1.4,
                bbox=dict(boxstyle="round,pad=0.5",fc=[PALET,PALEB,PALEA][i],ec=c,lw=1.2))
        if i<2: arrow(ax,x+28.5,68,x+32.5,68,color=GREY,lw=2.4)
    ax.text(50,84,"Planning phase (Unit 4) hands over the Baseline Project Plan  →",ha="center",fontsize=10.5,color=GREY,style="italic")
    caption(ax,"Model College SIS: first find out how fees & exam forms REALLY work today (1), then draw it (2), then choose how to build it (3).",y=8,fs=10.5)
    save(fig,"s16_analysis_phase.png")

# ============================================================ S17
def s17_methods_map():
    fig,ax=plt.subplots(figsize=(11,6.4)); ax.set_xlim(0,100); ax.set_ylim(0,100)
    for s in ["top","right"]: ax.spines[s].set_visible(False)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel("How many people / records you can cover  →  (few … many)",fontsize=12,color=GREY)
    ax.set_ylabel("Depth & richness of what you learn  →  (shallow … deep)",fontsize=12,color=GREY)
    pts=[("INTERVIEW\none person, follow-up\nquestions possible",20,80,BLUE),
         ("GROUP INTERVIEW\n/ NGT\nseveral at once",42,64,BLUE),
         ("OBSERVATION\nwhat people actually DO\n(not what they say)",18,48,TEAL),
         ("DOCUMENT ANALYSIS\nforms, receipts, registers,\nrules — no people needed",64,38,AMBER),
         ("QUESTIONNAIRE\nall 1,800 students,\nfixed questions",82,18,CORAL)]
    for t,x,y,c in pts:
        ax.text(x,y,t,ha="center",va="center",fontsize=10.5,color="white",fontweight="bold",linespacing=1.3,
                bbox=dict(boxstyle="round,pad=0.6",fc=c,ec="none"))
    ax.set_title("Traditional requirements methods — a trade-off between DEPTH and REACH",fontsize=14,color=NAVY,fontweight="bold")
    ax.text(70,88,"Real projects COMBINE them:\ninterview the accountant (depth),\nsurvey students (reach),\nwatch the fee counter (truth),\nread the receipts (facts).",
            fontsize=10.5,color=NAVY,va="center",ha="left",linespacing=1.35,bbox=dict(boxstyle="round,pad=0.5",fc=PALEB,ec=BLUE))
    fig.tight_layout(); save(fig,"s17_methods_map.png")

# ============================================================ S18
def s18_jad_room():
    fig,ax=canvas(13,6.6,ylim=(0,100))
    title(ax,"A JAD session for the Model College SIS — who sits where",y=97)
    # U-shaped table
    ax.add_patch(Rectangle((22,24),56,8,fc="#D9C7A6",ec=GREY,lw=1.2,zorder=2))
    ax.add_patch(Rectangle((22,24),8,52,fc="#D9C7A6",ec=GREY,lw=1.2,zorder=2))
    ax.add_patch(Rectangle((70,24),8,52,fc="#D9C7A6",ec=GREY,lw=1.2,zorder=2))
    # screen / whiteboard at the open end
    ax.add_patch(Rectangle((32,83.5),36,5,fc=NAVY,ec="none",zorder=2))
    ax.text(50,86,"projector: models drawn LIVE with a CASE tool",ha="center",va="center",fontsize=9.5,color="white",style="italic",zorder=3)
    def seat(x,y,t,c):
        ax.add_patch(Circle((x,y),3.2,fc=c,ec="white",lw=1.5,zorder=4))
        ax.text(x,y,t,ha="center",va="center",fontsize=8.5,color="white",fontweight="bold",zorder=5)
    # facilitator standing at the open end
    seat(50,74,"F",CORAL)
    ax.text(50,66.5,"FACILITATOR\n(session leader — neutral,\nruns agenda, settles conflict)",ha="center",va="center",fontsize=9.5,color=CORAL,fontweight="bold")
    left=[("U","Accountant (user)",TEAL),("U","Exam chief (user)",TEAL),("U","Admission clerk (user)",TEAL)]
    for i,(s,t,c) in enumerate(left):
        y=66-i*15; seat(17,y,s,c); ax.text(12.5,y,t,ha="right",va="center",fontsize=10,color=c,fontweight="bold")
    right=[("M","IT coordinator (manager)",BLUE),("S","Principal (sponsor)",NAVY),("IS","Fewa Tech analyst\n& developer",AMBER)]
    for i,(s,t,c) in enumerate(right):
        y=66-i*15; seat(83,y,s,c); ax.text(87.5,y,t,ha="left",va="center",fontsize=10,color=c,fontweight="bold")
    seat(42,18,"Sc",GREY); ax.text(42,11.5,"SCRIBE\n(records decisions)",ha="center",va="center",fontsize=9.5,color=GREY,fontweight="bold")
    seat(58,18,"O",LGREY); ax.text(58,11.5,"OBSERVERS\n(listen only)",ha="center",va="center",fontsize=9.5,color=GREY,fontweight="bold")
    caption(ax,"Everyone who owns a piece of the fee & exam-form rules is in ONE room for 1–2 days — conflicts are settled on the spot.",y=2,fs=10.5)
    save(fig,"s18_jad_room.png")

def s18_spectrum():
    fig,ax=canvas(13,5.0,ylim=(0,100))
    title(ax,"Three families of requirements methods — how much change they aim for",y=95)
    ax.add_patch(FancyArrowPatch((4,78),(97,78),arrowstyle="simple,head_length=1.4,head_width=1.6,tail_width=0.7",
                                 mutation_scale=18,fc=LGREY,ec="none",zorder=1))
    ax.text(6,87,"improve the CURRENT way",fontsize=10.5,color=GREY,ha="left",style="italic")
    ax.text(95,87,"RE-INVENT the process",fontsize=10.5,color=GREY,ha="right",style="italic")
    fam=[("TRADITIONAL","Interviews · questionnaires\nobservation · document analysis",
          "Analyst collects facts from\nusers ONE source at a time",TEAL),
         ("CONTEMPORARY","JAD · prototyping\n(+ agile: user in the team)",
          "Users & analyst work TOGETHER,\nreact to models / screens fast",BLUE),
         ("RADICAL","Business Process\nRe-engineering (BPR)",
          "Question WHY the process exists;\nuse disruptive technology",CORAL)]
    for i,(h,m,d,c) in enumerate(fam):
        x=4+i*32.5
        rbox(ax,x,56,27,13,h,fc=c,fs=13)
        ax.text(x+13.5,40,m,ha="center",va="center",fontsize=10.8,color=NAVY,fontweight="bold",linespacing=1.35)
        ax.text(x+13.5,22,d,ha="center",va="center",fontsize=10.3,color=INK,linespacing=1.35,
                bbox=dict(boxstyle="round,pad=0.45",fc=[PALET,PALEB,PALEC][i],ec=c,lw=1.1))
    caption(ax,"SIS: interview the accountant (traditional) → JAD + clickable fee screen (contemporary) → 'why have an exam-form queue at all?' (radical).",y=5,fs=10.5)
    save(fig,"s18_spectrum.png")

# ============================================================ S19
def s19_dfd_symbols():
    fig,ax=canvas(13,7.0,ylim=(0,100))
    title(ax,"The four DFD symbols in the two common notations",y=97)
    # column headers
    for x,t,c in [(14,"SYMBOL",NAVY),(40,"GANE & SARSON\n(used in this course)",BLUE),(64,"DeMARCO & YOURDON",GREY),(87,"SIS example",TEAL)]:
        ax.text(x,88,t,ha="center",va="center",fontsize=11.5,fontweight="bold",color=c)
    ax.plot([2,98],[83,83],color=LGREY,lw=1.2)
    rows=[("DATA FLOW\ndata in motion",72),("PROCESS\nwork that transforms data",52),("DATA STORE\ndata at rest",32),("EXTERNAL ENTITY\nsource / sink outside",12)]
    for t,y in rows:
        ax.text(14,y,t,ha="center",va="center",fontsize=10.5,fontweight="bold",color=NAVY,linespacing=1.3)
        ax.plot([2,98],[y-10,y-10],color="#E3E8EC",lw=1)
    # data flow (same in both)
    arrow(ax,31,72,50,72,lw=2.0); ax.text(40.5,75.5,"fee receipt",ha="center",fontsize=9.5,style="italic",color=NAVY)
    arrow(ax,55,72,74,72,lw=2.0); ax.text(64.5,75.5,"fee receipt",ha="center",fontsize=9.5,style="italic",color=NAVY)
    # process
    process(ax,32,45,16,15,"2.0","Record\nPayment",fs=10)
    ax.add_patch(Circle((64,52),7.2,fc=PALEB,ec=BLUE,lw=2,zorder=3))
    ax.text(64,52,"2.0\nRecord\nPayment",ha="center",va="center",fontsize=9.5,fontweight="bold",color=NAVY,zorder=4)
    # store
    store(ax,31,29,19,6,"D2","Fee Invoices",fs=10)
    ax.plot([55,74],[35,35],color=TEAL,lw=2); ax.plot([55,74],[29,29],color=TEAL,lw=2)
    ax.text(64.5,32,"Fee Invoices",ha="center",va="center",fontsize=10,fontweight="bold",color=NAVY)
    # entity
    entity(ax,34,7,12,10,"STUDENT",fs=10)
    ax.add_patch(Rectangle((58,7),12,10,fc=PALEA,ec=AMBER,lw=2.0,zorder=3))
    ax.text(64,12,"STUDENT",ha="center",va="center",fontsize=10,fontweight="bold",color=NAVY,zorder=4)
    ex=[("payment, exam form,\nreceipt, SMS",72),("Record Payment,\nProcess Exam Form",52),("Students, Fee Invoices,\nExam Forms",32),("Student, Guardian,\neSewa/Khalti, Exam Section",12)]
    for t,y in ex: ax.text(87,y,t,ha="center",va="center",fontsize=10,color=TEAL,linespacing=1.3)
    ax.text(40,61.8,"rounded rectangle, ID on top",ha="center",fontsize=8.8,color=GREY,style="italic")
    ax.text(64,61.8,"circle ('bubble')",ha="center",fontsize=8.8,color=GREY,style="italic")
    ax.text(40.5,25.5,"open-ended box with ID",ha="center",fontsize=8.8,color=GREY,style="italic")
    ax.text(64.5,25.5,"two parallel lines",ha="center",fontsize=8.8,color=GREY,style="italic")
    save(fig,"s19_dfd_symbols.png")

def s19_context_sis():
    fig,ax=canvas(13,7.6,ylim=(0,104))
    title(ax,"Context diagram — Model College Student Information System",y=101)
    process(ax,39,38,22,26,"0","Student\nInformation\nSystem (SIS)",fs=13,band=5)
    entity(ax,1,42,14,18,"STUDENT",fs=11)
    entity(ax,10,80,15,12,"TEACHER",fs=11)
    entity(ax,75,80,15,12,"EXAM\nSECTION",fs=11)
    entity(ax,85,42,14,18,"PRINCIPAL",fs=11)
    entity(ax,75,6,15,12,"GUARDIAN",fs=11)
    entity(ax,10,6,15,13,"PAYMENT\nGATEWAY\n(eSewa/Khalti)",fs=10)
    flow(ax,[(15,56),(39,56)],"admission details\ncash fee payment\nexam form application",lpos=(27,64),bbox=False)
    flow(ax,[(39,46),(15,46)],"fee receipt\nexam-form status\nresult / marksheet",lpos=(27,38.5),bbox=False)
    flow(ax,[(22,80),(42,64)],"internal &\nfinal marks",lpos=(37,76),bbox=False)
    flow(ax,[(58,64),(78,80)],"approved\nexam-form list",lpos=(63,76),bbox=False)
    flow(ax,[(61,51),(85,51)],"management\nreports",lpos=(73,56.5),bbox=False)
    flow(ax,[(58,38),(78,18)],"dues & result\nSMS",lpos=(63.5,24),bbox=False)
    flow(ax,[(22,19),(42,38)],"online payment\nconfirmation",lpos=(37,24),bbox=False)
    caption(ax,"ONE process (numbered 0) = the whole system · external entities around it · NO data stores on a context diagram.",y=1.5)
    save(fig,"s19_context_sis.png")

# ============================================================ S20
def s20_context_fee_exam():
    fig,ax=canvas(13,6.9,ylim=(-6,100))
    title(ax,"Zoom in: context diagram of the SIS fee & exam-form subsystem",y=97)
    process(ax,40,30,20,38,"0","Fee &\nExam-Form\nSubsystem\n(SIS)",fs=13,band=6)
    entity(ax,2,32,15,34,"STUDENT",fs=12)
    entity(ax,82,70,16,14,"EXAM\nSECTION",fs=11)
    entity(ax,82,10,16,14,"GUARDIAN",fs=11)
    entity(ax,12,2,17,13,"PAYMENT\nGATEWAY\n(eSewa/Khalti)",fs=10)
    for y,t,d in [(61,"exam form application",1),(53,"exam-form status",-1),(45,"cash payment",1),(37,"fee receipt",-1)]:
        pts=[(17,y),(40,y)] if d==1 else [(40,y),(17,y)]
        flow(ax,pts,t,lpos=(28.5,y+2.6),bbox=False,fs=10)
    flow(ax,[(29,9),(46,30)],"online payment\nconfirmation",lpos=(42,15),bbox=False,fs=10)
    flow(ax,[(60,60),(82,77)],"approved\nexam-form list",lpos=(66,74),bbox=False,fs=10)
    flow(ax,[(60,38),(82,17)],"dues reminder\nSMS",lpos=(67,23),bbox=False,fs=10)
    caption(ax,"7 flows cross the boundary: 3 in from Student/Gateway, 4 out. Every level-0 diagram of this subsystem must show exactly these 7.",y=-4,fs=10.3)
    save(fig,"s20_context_fee_exam.png")

def s20_level0():
    fig,ax=canvas(13.5,8.0,ylim=(2,104))
    title(ax,"Level-0 DFD — SIS fee & exam-form subsystem (Gane & Sarson)",y=102)
    entity(ax,1,42,12,14,"STUDENT",fs=10.5)
    entity(ax,1,5,12,14,"PAYMENT\nGATEWAY\n(eSewa/\nKhalti)",fs=9)
    entity(ax,88,78,11.5,13,"EXAM\nSECTION",fs=10)
    entity(ax,88,12,11.5,14,"GUARDIAN",fs=10)
    process(ax,25,66,16,16,"4.0","Process\nExam Form",fs=10.5)
    process(ax,25,10,16,16,"2.0","Record\nPayment",fs=10.5)
    process(ax,64,66,15,16,"1.0","Generate\nFee Invoices",fs=10.5)
    process(ax,64,10,15,16,"3.0","Send Dues\nReminders",fs=10.5)
    store(ax,43,43,20,6,"D2","Invoices & Payments",fs=9.5)
    store(ax,66,43,18,6,"D1","Students",fs=10)
    store(ax,47,71,16,6,"D3","Exam Forms",fs=10)
    # student <-> 4.0
    flow(ax,[(4,56),(25,79)],"exam form\napplication",lpos=(12.5,66.5))
    flow(ax,[(28,66),(13,53)],"exam-form\nstatus",lpos=(21.5,58.8))
    # student <-> 2.0
    flow(ax,[(7,42),(25,20)],"cash\npayment",lpos=(14.5,33))
    flow(ax,[(28,26),(13,45)],"fee\nreceipt",lpos=(21.5,36))
    # gateway -> 2.0
    flow(ax,[(13,12),(25,12)],"online payment\nconfirmation",lpos=(19,6),bbox=False)
    # D2 <-> 2.0
    flow(ax,[(45,43),(40.5,26)],"invoice\ndetails",lpos=(43.5,34.5))
    flow(ax,[(41,13),(55,13),(55,43)],"payment\nrecord",lpos=(55,28))
    # D2 -> 4.0
    flow(ax,[(47,49),(37,66)],"dues\nbalance",lpos=(42,57.5))
    # 4.0 -> D3
    flow(ax,[(41,74),(47,74)],"accepted\nexam form",lpos=(44.5,66),bbox=False)
    # 4.0 -> exam section
    flow(ax,[(31,82),(31,96),(93.5,96),(93.5,91)],"approved exam-form list",lpos=(62,96))
    # D1 -> 1.0, 1.0 -> D2
    flow(ax,[(74,49),(74,66)],"programme &\nscholarship",lpos=(74,57.5))
    flow(ax,[(66,66),(58,49)],"new\ninvoices",lpos=(62,57.5))
    # D1 -> 3.0, D2 -> 3.0
    flow(ax,[(74,43),(74,26)],"guardian\nphone",lpos=(74,34.5))
    flow(ax,[(61,43),(65,26)],"outstanding\ndues",lpos=(63,34.5))
    # 3.0 -> guardian
    flow(ax,[(79,19),(88,19)],"dues\nreminder\nSMS",lpos=(83.5,26),bbox=False,fs=9)
    save(fig,"s20_level0.png")

def _level1(ax,variant="ok"):
    entity(ax,1,56,13,14,"STUDENT",fs=10.5)
    entity(ax,87,8,12.5,14,"EXAM\nSECTION",fs=10)
    process(ax,21,56,15,16,"4.1","Check\nDues",fs=10.5)
    process(ax,46,56,15,16,"4.2","Compute\nExam Fee",fs=10.5)
    process(ax,71,56,15,16,"4.3","Record\nExam Form",fs=10.5)
    process(ax,46,10,15,16,"4.4","Notify\nOutcome",fs=10.5)
    store(ax,12,35,21,6,"D2","Invoices & Payments",fs=9.5)
    store(ax,70,86,17,6,"D3","Exam Forms",fs=10)
    flow(ax,[(14,66),(21,66)],"exam form\napplication",lpos=(17.5,76),bbox=False)
    flow(ax,[(25,41),(25,56)],"dues balance",lpos=(25,48.5))
    flow(ax,[(36,64),(46,64)],"cleared\napplication",lpos=(41,76),bbox=False)
    flow(ax,[(33,56),(46,22)],"rejection\n(dues not zero)",lpos=(43,30))
    flow(ax,[(61,64),(71,64)],"form +\nexam fee",lpos=(66,76),bbox=False)
    flow(ax,[(78.5,72),(78.5,86)],"accepted\nexam form",lpos=(78.5,79))
    flow(ax,[(76,56),(61,22)],"acceptance",lpos=(69,40))
    flow(ax,[(46,15),(7,15),(7,56)],"exam-form status",lpos=(25,15))
    if variant=="ok":
        flow(ax,[(61,15),(87,15)],"approved\nexam-form list",lpos=(74,20),bbox=False)
    else:
        flow(ax,[(4,70),(4,82),(53.5,82),(53.5,72)],"college ID-card copy",lpos=(30,82))
        ax.text(74,15,"(no flow to\nExam Section)",ha="center",va="center",fontsize=9.5,color=GREY,style="italic")

def s20_level1():
    fig,ax=canvas(13.5,7.6,ylim=(4,100))
    title(ax,"Level-1 DFD — decomposition of process 4.0 Process Exam Form",y=97)
    _level1(ax,"ok")
    caption(ax,"Same inputs (application, dues balance) and outputs (status, approved list, accepted form) as 4.0 on the level-0 diagram → BALANCED.",y=5.5,fs=10.3)
    save(fig,"s20_level1_exam.png")

def s20_unbalanced():
    fig,ax=canvas(13.5,7.6,ylim=(4,100))
    title(ax,"A student's DRAFT level-1 for 4.0 — is it balanced with the parent?",y=97)
    _level1(ax,"bad")
    caption(ax,"Compare every flow crossing this diagram's edge with the flows of 4.0 on the level-0 diagram.",y=5.5,fs=10.3)
    save(fig,"s20_unbalanced.png")

def s20_decomposition():
    fig,ax=canvas(13,6.6,ylim=(0,100))
    title(ax,"Functional decomposition — each level zooms into ONE process of the level above",y=97)
    for y,t in [(80,"CONTEXT"),(52,"LEVEL-0"),(22,"LEVEL-1")]:
        ax.text(5,y,t,ha="center",va="center",fontsize=11,fontweight="bold",color=GREY,rotation=0)
    rbox(ax,38,74,26,12,"0  Fee & Exam-Form\nSubsystem",fc=NAVY,fs=11)
    l0=[("1.0 Generate\nFee Invoices",14),("2.0 Record\nPayment",34),("3.0 Send Dues\nReminders",54),("4.0 Process\nExam Form",74)]
    for t,x in l0:
        rbox(ax,x,46,16,12,t,fc=BLUE if x!=74 else TEAL,fs=10)
        ax.plot([51,x+8],[74,58],color=LGREY,lw=1.5,zorder=1)
    l1=[("4.1 Check\nDues",46),("4.2 Compute\nExam Fee",61),("4.3 Record\nExam Form",76),("4.4 Notify\nOutcome",91)]
    for t,x in l1:
        rbox(ax,x-6.5,16,13,12,t,fc=PALET,tc=TEAL,ec=TEAL,fs=9.5)
        ax.plot([82,x],[46,28],color=TEAL,lw=1.5,zorder=1)
    ax.text(26,24,"1.0, 2.0, 3.0 are\nsimple enough →\nleave as primitives\n(or decompose to 2.1, 2.2 …)",ha="center",va="center",fontsize=10,color=GREY,style="italic")
    caption(ax,"Numbering shows the parent: 4.2 is the 2nd sub-process of 4.0; a level-2 child of 4.2 would be 4.2.1. Stop when a process is 'primitive'.",y=4,fs=10.3)
    save(fig,"s20_decomposition.png")

def s20_dfd_errors():
    fig,ax=canvas(13.5,5.6,ylim=(0,100))
    title(ax,"Three classic process errors",y=96)
    panels=[("BLACK HOLE","inputs but NO output",3,CORAL),("MIRACLE","outputs but NO input",36,AMBER),("GRAY HOLE","inputs too weak to produce the output",69,GREY)]
    for t,s,x,c in panels:
        ax.add_patch(FancyBboxPatch((x,8),29,78,boxstyle="round,pad=0,rounding_size=1.5",fc="#FBFCFD",ec=c,lw=1.6,mutation_aspect=0.6,zorder=1))
        ax.text(x+14.5,81,t,ha="center",va="center",fontsize=13,fontweight="bold",color=c)
        ax.text(x+14.5,75,s,ha="center",va="center",fontsize=10,color=c,style="italic")
    # black hole
    process(ax,11,38,13,16,"4.3","Record\nExam Form",fs=9.5)
    flow(ax,[(5,62),(12,54)],"exam form\napplication",lpos=(8.5,65),bbox=False,fs=9)
    flow(ax,[(5,28),(12,38)],"dues\nbalance",lpos=(7,24),bbox=False,fs=9)
    ax.text(28,46,"?",fontsize=26,color=CORAL,fontweight="bold",ha="center",va="center")
    ax.text(17.5,13,"data goes in and vanishes —\nnothing is stored or sent",ha="center",fontsize=9.5,color=INK)
    # miracle
    process(ax,40,38,13,16,"2.2","Print\nReceipt",fs=9.5)
    flow(ax,[(53,46),(62,46)],"fee\nreceipt",lpos=(58,54),bbox=False,fs=9)
    ax.text(38,46,"?",fontsize=26,color=AMBER,fontweight="bold",ha="center",va="center")
    ax.text(50.5,13,"a receipt appears from nowhere —\nno payment data comes in",ha="center",fontsize=9.5,color=INK)
    # gray hole
    process(ax,73,38,12,16,"3.0","Send Dues\nReminders",fs=9)
    flow(ax,[(73,64),(77,54)],"student\nname",lpos=(73.5,68),bbox=False,fs=9)
    flow(ax,[(85,46),(95,46)],"SMS: 'Pay\nNPR 7,450'\nto 98…",lpos=(91,56.5),bbox=False,fs=9)
    ax.text(83.5,13,"a name alone can't give the dues\namount or the guardian's phone",ha="center",fontsize=9.5,color=INK)
    save(fig,"s20_dfd_errors.png")

def _spot(ax,marked=False):
    entity(ax,1,44,13,14,"STUDENT",fs=10.5)
    entity(ax,86,76,13,13,"EXAM\nSECTION",fs=10)
    process(ax,30,64,15,16,"2.0","Record\nPayment",fs=10.5)
    process(ax,30,8,15,16,"6.0","Generate\nAdmit Card",fs=10.5)
    process(ax,66,8,15,16,"5.0","Archive\nOld Forms",fs=10.5)
    store(ax,30,40,19,6,"D2","Fee Invoices",fs=10)
    store(ax,62,40,19,6,"D3","Exam Forms",fs=10)
    flow(ax,[(14,54),(30,72)],"cash\npayment",lpos=(21,64.5))
    flow(ax,[(37.5,64),(37.5,46)],"payment\nrecord",lpos=(37.5,55))
    flow(ax,[(14,46),(30,43)],"online\npayment",lpos=(21.5,40))
    flow(ax,[(49,43),(62,43)],"dues data",lpos=(55.5,47.5),bbox=False)
    flow(ax,[(73.5,40),(73.5,24)],"old forms",lpos=(73.5,32))
    flow(ax,[(30,16),(7.5,16),(7.5,44)],"admit card",lpos=(18,16))
    flow(ax,[(7.5,58),(7.5,95),(92.5,95),(92.5,89)],"exam form",lpos=(50,95))
    if marked:
        tag(ax,60,95.2,1); tag(ax,21.5,35.3,2); tag(ax,55.5,38.5,3); tag(ax,84,16,4); tag(ax,49,16,5)

def s20_spot_errors():
    fig,ax=canvas(13,7.2,ylim=(4,100))
    title(ax,"Spot the errors — a junior analyst's DFD for the SIS",y=99.5,fs=13.5)
    _spot(ax,False)
    save(fig,"s20_spot_errors.png")

def s20_spot_errors_marked():
    fig,ax=canvas(13,7.2,ylim=(4,100))
    title(ax,"Spot the errors — ANSWER: the five errors marked",y=99.5,fs=13.5)
    _spot(ax,True)
    caption(ax,"1 entity→entity · 2 entity→store · 3 store→store · 4 black hole (5.0) · 5 miracle (6.0)",y=6,fs=11,color=RED)
    save(fig,"s20_spot_errors_marked.png")

# ============================================================ S21  decision tables
def dtable(ax,x0,y_top,conds,acts,rules,stub_w=30,col_w=4.0,row_h=6.0,fs=10.5,head="Rules",hl=None,title_fs=11):
    """Draw a decision table. conds/acts = stub texts; rules = list of (cond_entries, act_entries)."""
    n=len(rules); W=stub_w+n*col_w
    rows=[("hdr",head)]+[("c",c) for c in conds]+[("a",a) for a in acts]
    y=y_top
    def cell(x,y,w,h,txt,fc="white",tc=INK,bold=False,size=fs):
        ax.add_patch(Rectangle((x,y-h),w,h,fc=fc,ec=GREY,lw=0.9,zorder=2))
        ax.text(x+w/2 if w<stub_w else x+1.2,y-h/2,txt,ha="center" if w<stub_w else "left",va="center",fontsize=size,
                color=tc,fontweight="bold" if bold else "normal",zorder=3)
    # header
    cell(x0,y,stub_w,row_h,"Conditions / Actions",fc=NAVY,tc="white",bold=True)
    for j in range(n): cell(x0+stub_w+j*col_w,y,col_w,row_h,str(j+1),fc=NAVY,tc="white",bold=True)
    y-=row_h
    for i,c in enumerate(conds):
        cell(x0,y,stub_w,row_h,c,fc=PALEB,tc=NAVY,bold=True)
        for j,(ce,ae) in enumerate(rules):
            v=ce[i]; fc="white" if not (hl and j in hl) else "#FFF6DD"
            cell(x0+stub_w+j*col_w,y,col_w,row_h,v,fc=fc,tc=(GREY if v=="–" else NAVY),bold=True)
        y-=row_h
    ax.plot([x0,x0+W],[y,y],color=NAVY,lw=2.6,zorder=4)
    for i,a in enumerate(acts):
        cell(x0,y,stub_w,row_h,a,fc=PALET,tc=TEAL,bold=True)
        for j,(ce,ae) in enumerate(rules):
            v=ae[i]; fc="white" if not (hl and j in hl) else "#FFF6DD"
            cell(x0+stub_w+j*col_w,y,col_w,row_h,v,fc=fc,tc=CORAL,bold=True)
        y-=row_h
    return y

COND4=["C1  Dues zero (balance = 0)?","C2  Submitted late (after due date)?","C3  Back-paper student?","C4  Scholarship holder?"]
ACTS=["A1  Accept exam form","A2  Reject + send dues SMS","A3  Add late fee (NPR 50/day, max 1,000)","A4  Add back-paper fee"]

def full_rules():
    rules=[]
    for c1 in "YN":
        for c2 in "YN":
            for c3 in "YN":
                for c4 in "YN":
                    if c1=="Y": a=["X","","X" if c2=="Y" else "","X" if c3=="Y" else ""]
                    else: a=["","X","",""]
                    rules.append(([c1,c2,c3,c4],a))
    return rules

def s21_dt_anatomy():
    fig,ax=canvas(13,6.6,ylim=(0,104))
    title(ax,"Anatomy of a decision table — 2 conditions → 2 × 2 = 4 rules",y=101)
    conds=["Dues zero?","Back-paper student?"]; acts=["Accept exam form","Reject + send dues SMS","Add back-paper fee"]
    rules=[(["Y","Y"],["X","","X"]),(["Y","N"],["X","",""]),(["N","Y"],["","X",""]),(["N","N"],["","X",""])]
    x0=21; top=80
    dtable(ax,x0,top,conds,acts,rules,stub_w=29,col_w=7,row_h=9,fs=12)
    def note(xt,yt,xa,ya,t,c):
        ax.annotate(t,xy=(xa,ya),xytext=(xt,yt),fontsize=10.5,color=c,fontweight="bold",ha="center",va="center",
                    arrowprops=dict(arrowstyle="-|>",color=c,lw=1.4),zorder=6)
    note(9,62,21,62,"CONDITION\nSTUBS\n(the questions)",BLUE)
    note(9,30,21,30,"ACTION\nSTUBS\n(what to do)",TEAL)
    note(65,93,64,80.5,"RULE = one column: a combination of condition values",NAVY)
    note(90,62,78.5,62,"CONDITION\nENTRIES\n(Y / N)",BLUE)
    note(90,30,78.5,30,"ACTION\nENTRIES\n(X = do it)",CORAL)
    caption(ax,"Read rule 1 down its column: IF dues are zero AND the student has a back paper THEN accept the form AND add the back-paper fee.",y=4,fs=10.5)
    save(fig,"s21_dt_anatomy.png")

def s21_dt_full():
    fig,ax=canvas(14,7.0,ylim=(-8,100))
    title(ax,"STEP 3–4: the complete table — 4 yes/no conditions → 2⁴ = 16 rules",y=97)
    y=dtable(ax,1,90,COND4,ACTS,full_rules(),stub_w=34,col_w=4.0,row_h=8.5,fs=10)
    ax.text(1+34+8*4,y-4,"",fontsize=1)
    # bracket labels over halves
    ax.text(1+34+16,y-5.5,"rules 1–8: dues ARE zero",ha="center",fontsize=10.5,color=TEAL,fontweight="bold")
    ax.text(1+34+48,y-5.5,"rules 9–16: dues NOT zero → always reject",ha="center",fontsize=10.5,color=CORAL,fontweight="bold")
    caption(ax,"Fill pattern: C1 = 8 Y then 8 N · C2 = 4 Y, 4 N … · C3 = 2 Y, 2 N … · C4 alternates Y, N. This guarantees every combination appears exactly once.",y=-5,fs=10.3)
    save(fig,"s21_dt_full.png")

def s21_dt_reduced():
    fig,ax=canvas(13,6.8,ylim=(-8,100))
    title(ax,"STEP 5: the reduced table — 16 rules → 5 rules ( – = 'doesn't matter')",y=97)
    rules=[(["Y","Y","Y","–"],["X","","X","X"]),(["Y","Y","N","–"],["X","","X",""]),
           (["Y","N","Y","–"],["X","","","X"]),(["Y","N","N","–"],["X","","",""]),
           (["N","–","–","–"],["","X","",""])]
    y=dtable(ax,4,88,COND4,ACTS,rules,stub_w=44,col_w=9,row_h=9,fs=11.5)
    ax.text(4+44+22.5,y-5,"from old rules  1+2 · 3+4 · 5+6 · 7+8 · 9 to 16",ha="center",fontsize=10.5,color=GREY,style="italic")
    caption(ax,"C4 (scholarship) never changes an action — it already lowered the invoice, so it is '–' everywhere. If dues are not zero, nothing else matters.",y=-5,fs=10.3)
    save(fig,"s21_dt_reduced.png")

if __name__=="__main__":
    for f in [s16_analysis_phase,s17_methods_map,s18_jad_room,s18_spectrum,s19_dfd_symbols,s19_context_sis,
              s20_context_fee_exam,s20_level0,s20_level1,s20_unbalanced,s20_decomposition,s20_dfd_errors,
              s20_spot_errors,s20_spot_errors_marked,s21_dt_anatomy,s21_dt_full,s21_dt_reduced]:
        f()
