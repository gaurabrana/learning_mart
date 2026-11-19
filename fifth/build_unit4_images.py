#!/usr/bin/env python3
"""Concept diagrams for IT242 (fifth) Unit 4 — Planning (S11–S15).
Spatial / sequential / quantitative concepts only: project identification & selection process,
weighted-scoring result, corporate strategic planning, IS planning (top-down vs bottom-up),
initiation & planning flow, the six feasibility types, cost/benefit classification grid,
time value of money, break-even chart (cumulative PV lines), technical-risk matrix,
Baseline Project Plan structure, structured walkthrough roles.
Comparisons and example sets are native PPTX tables in the deck (§7A).
Running case: Model College SIS (fictional) — numbers from CASE_BIBLE.md.
Output -> fifth/images/s11_*.png … s15_*.png    Run: /usr/bin/python3 build_unit4_images.py
"""
import os, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch, Rectangle

OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"images"); os.makedirs(OUT,exist_ok=True)
NAVY="#0C2B4A"; BLUE="#185FA5"; TEAL="#0F6E56"; AMBER="#B07A1E"; CORAL="#993C1D"
GREY="#55606B"; LGREY="#C7CFD6"; PALEB="#E6F1FB"; PALET="#E1F5EE"; PALEA="#FAEEDA"; PALEC="#FAECE7"
WHITE="#FFFFFF"; INK="#1A1A1A"
plt.rcParams["font.family"]="DejaVu Sans"

# ---- case numbers (CASE_BIBLE.md) — same calculation as build_unit4_pptx.py ----
DEV=2800000; OPS=400000; BEN=1200000; RATE=0.10; YEARS=5
DF=[round(1/(1+RATE)**y,4) for y in range(YEARS+1)]          # 4-dp discount factors
PVB=[round((BEN if y else 0)*DF[y]) for y in range(YEARS+1)]
PVC=[round((OPS if y else DEV)*DF[y]) for y in range(YEARS+1)]

def npr(x):
    """Nepali/Indian digit grouping: 2800000 -> 28,00,000."""
    s=str(abs(int(round(x))))
    if len(s)>3:
        h,t=s[:-3],s[-3:]; parts=[]
        while len(h)>2: parts.insert(0,h[-2:]); h=h[:-2]
        if h: parts.insert(0,h)
        s=",".join(parts)+","+t
    return ("−" if x<0 else "")+s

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
def title(ax,t,y=95,fs=13): ax.text(50,y,t,ha="center",color=NAVY,fontsize=fs,fontweight="bold")
def caption(ax,text,y=2,fs=9.6): ax.text(50,y,text,ha="center",fontsize=fs,style="italic",color=GREY)

# ---------------------------------------------------------------- S11
def s11_selection_process():
    fig,ax=canvas(10,5.4)
    title(ax,"Identifying & selecting projects — a 3-step process")
    srcs=[("Top management\n(Principal, board)",NAVY),("Steering committee\n(cross-department)",BLUE),
          ("User departments\n(accounts, exam)",TEAL),("IS / IT group\n(campus IT officer)",GREY)]
    ax.text(11,84,"WHERE REQUESTS\nCOME FROM",ha="center",color=GREY,fontsize=8.5,fontweight="bold")
    for i,(t,c) in enumerate(srcs):
        y=64-i*17; rbox(ax,1,y,20,13,t,fc=c,fs=7.6)
        arrow(ax,21,y+6.5,28,46,color=LGREY,lw=1.4)
    steps=[("1  IDENTIFY\npotential\nprojects",TEAL),("2  CLASSIFY\n& RANK\n(criteria, weights)",BLUE),("3  SELECT\nprojects to fund\n& start",AMBER)]
    for i,(t,c) in enumerate(steps):
        x=28+i*22; rbox(ax,x,36,18,22,t,fc=c,fs=8.6)
        if i<2: arrow(ax,x+18,47,x+22,47,color=NAVY,lw=2.2)
    rbox(ax,76,70,22,17,"OUTPUT\nschedule of\napproved projects",fc=PALET,tc=TEAL,ec=TEAL,fs=8.3)
    arrow(ax,82,58,86,70,color=TEAL,lw=1.8)
    rbox(ax,28,12,62,13,"Incremental commitment: after EACH phase, decide again —\ncontinue, change scope, or stop",fc=PALEA,tc=AMBER,ec=AMBER,fs=8.4)
    caption(ax,"Model College: 3 requests (SIS, library system, e-learning portal) compete for one budget.",y=1)
    save(fig,"s11_selection_process.png")

def s11_weighted_scores():
    crit=[("Strategic alignment",30),("Potential benefits",25),("Resource availability",15),("Size / duration",10),("Technical risk (5 = low)",20)]
    scores={"A  SIS":[5,5,3,2,3],"B  Library system":[3,3,4,4,4],"C  E-learning portal":[4,3,3,3,2]}
    cols=[NAVY,TEAL,BLUE,AMBER,CORAL]
    fig,ax=plt.subplots(figsize=(11,4.6))
    names=list(scores.keys())[::-1]
    for yi,n in enumerate(names):
        left=0
        for (c,w),s,col in zip(crit,scores[n],cols):
            v=w*s/100; ax.barh(yi,v,left=left,color=col,edgecolor="white",height=0.58)
            ax.text(left+v/2,yi,f"{s}×{w}",ha="center",va="center",color="white",fontsize=8.2,fontweight="bold")
            left+=v
        ax.text(left+0.05,yi,f"{left:.2f}",va="center",fontsize=12,fontweight="bold",color=NAVY)
    ax.set_yticks(range(len(names))); ax.set_yticklabels(names,fontsize=11,color=NAVY,fontweight="bold")
    ax.set_xlim(0,4.75); ax.set_xlabel("Weighted score  (Σ score × weight ÷ 100, max 5.00)",color=GREY,fontsize=10)
    for s in ["top","right"]: ax.spines[s].set_visible(False)
    ax.tick_params(colors=GREY)
    handles=[Rectangle((0,0),1,1,color=c) for c in cols]
    ax.legend(handles,[f"{c} ({w}%)" for c,w in crit],ncol=3,fontsize=8.6,loc="upper center",bbox_to_anchor=(0.5,-0.2),frameon=False)
    ax.set_title("Weighted scoring — the SIS ranks first",color=NAVY,fontsize=13,fontweight="bold")
    fig.tight_layout(); save(fig,"s11_weighted_scores.png")

# ---------------------------------------------------------------- S12
def s12_strategic_planning():
    fig,ax=canvas(10,5.2)
    title(ax,"Corporate strategic planning — from today's college to tomorrow's")
    rbox(ax,0,32,22,36,"CURRENT\nENTERPRISE\n\npaper admission\nregister, Excel fees,\nresult-day chaos",fc=GREY,fs=8.6)
    rbox(ax,78,32,22,36,"FUTURE\nENTERPRISE\n\n'most trusted\ncollege in Pokhara',\nonline services",fc=TEAL,fs=8.6)
    ax.add_patch(FancyBboxPatch((33,22),34,56,boxstyle="round,pad=0.02,rounding_size=2",fc=PALEB,ec=BLUE,lw=1.5,mutation_aspect=0.5,zorder=1))
    ax.text(50,72,"STRATEGIC PLAN",ha="center",fontsize=10.5,fontweight="bold",color=NAVY)
    for i,(t,c) in enumerate([("Mission — why we exist",NAVY),("Objectives — measurable goals",BLUE),("Competitive strategy — how we win",AMBER)]):
        rbox(ax,34.5,56-i*14,31,11,t,fc=c,fs=7.8)
    arrow(ax,22,50,33,50,color=NAVY,lw=2.2); arrow(ax,67,50,78,50,color=NAVY,lw=2.2)
    ax.text(27.5,54,"where\nwe are",ha="center",fontsize=7.6,color=GREY,style="italic")
    ax.text(72.5,54,"where we\nwant to be",ha="center",fontsize=7.6,color=GREY,style="italic")
    caption(ax,"Strategic planning comes FIRST; IS planning then asks: which information systems move us from left to right?",y=8)
    save(fig,"s12_strategic_planning.png")

def s12_is_planning():
    fig,ax=canvas(10,5.6)
    title(ax,"IS planning: top-down vs bottom-up")
    # top-down column
    ax.text(26,86,"TOP-DOWN (preferred)",ha="center",fontsize=10.5,fontweight="bold",color=TEAL)
    lv=[("Corporate strategic plan",NAVY),("IS plan (systems, data, tech)",BLUE),("Specific projects: SIS, library…",TEAL)]
    for i,(t,c) in enumerate(lv):
        y=66-i*20; rbox(ax,6,y,40,13,t,fc=c,fs=8.6)
        if i<2: arrow(ax,26,y,26,y-7,color=NAVY,lw=2.2)
    ax.text(26,14,"broad view of the whole college →\nprojects fit the strategy & share data",ha="center",fontsize=8.4,color=TEAL)
    ax.plot([50,50],[8,90],color=LGREY,lw=1.2,ls="--")
    ax.text(75,86,"BOTTOM-UP",ha="center",fontsize=10.5,fontweight="bold",color=CORAL)
    rbox(ax,55,66,40,13,"Overall plan (assembled later)",fc=PALEC,tc=CORAL,ec=CORAL,fs=8.6)
    for i,t in enumerate(["Accounts:\nfee app","Exam:\nmarks sheet","Library:\nbook list"]):
        x=55+i*14; rbox(ax,x,26,12,15,t,fc=GREY,fs=7.6)
        arrow(ax,x+6,41,75,66,color=CORAL,lw=1.6)
    ax.text(75,14,"solves local pain fast → but systems\noverlap, data duplicated, gaps",ha="center",fontsize=8.4,color=CORAL)
    save(fig,"s12_is_planning.png")

# ---------------------------------------------------------------- S13
def s13_initiation_planning():
    fig,ax=canvas(10,5.6)
    title(ax,"Project initiation & planning — what happens, what comes out")
    rbox(ax,1,40,15,20,"System\nService\nRequest\n(SSR)",fc=GREY,fs=8.6)
    arrow(ax,16,50,20,50,color=NAVY)
    ax.add_patch(FancyBboxPatch((20,14),36,72,boxstyle="round,pad=0.02,rounding_size=2",fc=PALET,ec=TEAL,lw=1.4,mutation_aspect=0.5,zorder=1))
    ax.text(38,80,"INITIATION",ha="center",fontsize=10.5,fontweight="bold",color=TEAL)
    for i,t in enumerate(["Form the project team","Build the customer relationship","Initiation plan + procedures","Set up project workbook"]):
        rbox(ax,22,64-i*13,32,10,t,fc=TEAL,fs=8)
    arrow(ax,56,50,60,50,color=NAVY)
    ax.add_patch(FancyBboxPatch((60,14),24,72,boxstyle="round,pad=0.02,rounding_size=2",fc=PALEB,ec=BLUE,lw=1.4,mutation_aspect=0.5,zorder=1))
    ax.text(72,80,"PLANNING",ha="center",fontsize=10.5,fontweight="bold",color=BLUE)
    for i,t in enumerate(["Scope & alternatives","FEASIBILITY","Tasks, schedule,\nresources, budget","Risk & comms plan"]):
        rbox(ax,61.5,64-i*13,21,10,t,fc=BLUE if i!=1 else AMBER,fs=7.8)
    arrow(ax,84,50,87,50,color=NAVY)
    rbox(ax,87,30,12,40,"BASELINE\nPROJECT\nPLAN\n+\nStatement\nof Work",fc=NAVY,fs=7.8)
    caption(ax,"Ends with a decision point: approve (go to Analysis), redirect, or cancel.",y=4)
    save(fig,"s13_initiation_planning.png")

def s13_feasibility_six():
    fig,ax=canvas(10,6.0)
    title(ax,"Six types of feasibility — six questions before we spend",y=96)
    cx,cy=50,48
    ax.add_patch(Circle((cx,cy),12,fc=NAVY,ec="none",zorder=3))
    ax.text(cx,cy,"Is the SIS\nworth doing?",ha="center",va="center",color=WHITE,fontsize=9.5,fontweight="bold",zorder=4)
    six=[("ECONOMIC\nbenefits > costs?",TEAL),("TECHNICAL\ncan we build it?",BLUE),("OPERATIONAL\nwill they use it?",AMBER),
         ("SCHEDULE\nready in time?",CORAL),("LEGAL &\nCONTRACTUAL\nany legal block?",GREY),("POLITICAL\nwho resists?",NAVY)]
    for i,(t,c) in enumerate(six):
        a=math.radians(90-i*60); x=cx+35*math.cos(a); y=cy+36*math.sin(a)*0.95
        rbox(ax,x-13,y-8.5,26,17,t,fc=c,fs=8.4)
        arrow(ax,x-(x-cx)*0.33,y-(y-cy)*0.33,cx+(x-cx)*0.40,cy+(y-cy)*0.40,color=LGREY,lw=1.6,style="-")
    caption(ax,"All six together = the feasibility assessment section of the Baseline Project Plan.",y=0)
    save(fig,"s13_feasibility_six.png")

# ---------------------------------------------------------------- S14
def s14_cost_benefit_grid():
    fig,ax=canvas(10,5.8)
    title(ax,"Classify every item on TWO questions (SIS examples)",y=96)
    ax.text(37,86,"TANGIBLE  (can be measured in NPR)",ha="center",fontsize=9.6,fontweight="bold",color=TEAL)
    ax.text(78,86,"INTANGIBLE  (hard to price)",ha="center",fontsize=9.6,fontweight="bold",color=AMBER)
    ax.text(6,62,"ONE-\nTIME\n(start-up)",ha="center",va="center",fontsize=9.2,fontweight="bold",color=NAVY)
    ax.text(6,28,"RECUR-\nRING\n(every\nyear)",ha="center",va="center",fontsize=9.2,fontweight="bold",color=NAVY)
    cells=[(14,46,"COSTS: development contract,\nserver, data conversion,\ntraining  =  NPR 28,00,000",PALET,TEAL),
           (60,46,"COSTS: staff stress & dip in\nproductivity at changeover",PALEA,AMBER),
           (14,11,"COSTS: AMC, hosting, SMS\n= NPR 4,00,000 / yr\nBENEFITS: NPR 12,00,000 / yr",PALET,TEAL),
           (60,11,"BENEFITS: parent trust,\ncalm result day, better\ndecisions, college image",PALEA,AMBER)]
    for x,y,t,fc,ec in cells:
        ax.add_patch(FancyBboxPatch((x,y),37 if x<50 else 37,31,boxstyle="round,pad=0.02,rounding_size=2",fc=fc,ec=ec,lw=1.6,mutation_aspect=0.5))
        ax.text(x+18.5,y+15.5,t,ha="center",va="center",fontsize=9.2,color=INK)
    caption(ax,"Tangible items enter the NPV table; intangible items are listed beside it, never ignored.",y=1)
    save(fig,"s14_cost_benefit_grid.png")

def s14_tvm():
    fig,ax=plt.subplots(figsize=(9.5,4.6))
    yrs=list(range(6)); vals=[100000*DF[y] for y in yrs]
    bars=ax.bar([f"Year {y}" for y in yrs],vals,color=[NAVY,BLUE,BLUE,TEAL,TEAL,AMBER],width=0.6)
    for b,v,y in zip(bars,vals,yrs):
        ax.text(b.get_x()+b.get_width()/2,v+1800,f"NPR {npr(v)}\n(×{DF[y]:.4f})",ha="center",fontsize=9,color=INK,fontweight="bold")
    ax.set_ylim(0,122000); ax.set_ylabel("Value TODAY (NPR)",color=GREY)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,p: npr(v)))
    ax.set_title("Time value of money: NPR 1,00,000 received in year n is worth less today (10%)",color=NAVY,fontsize=12,fontweight="bold")
    for s in ["top","right"]: ax.spines[s].set_visible(False)
    ax.tick_params(colors=GREY)
    fig.text(0.5,-0.03,"Present value PV = F ÷ (1 + i)ⁿ      discount factor = 1 ÷ (1.10)ⁿ",ha="center",fontsize=11,color=NAVY,fontweight="bold")
    fig.tight_layout(); save(fig,"s14_tvm.png")

def s14_breakeven():
    cb=[];cc=[];b=c=0
    for y in range(YEARS+1): b+=PVB[y]; c+=PVC[y]; cb.append(b); cc.append(c)
    net=[x-y for x,y in zip(cb,cc)]
    k=next(i for i,v in enumerate(net) if v>=0)
    yearly=net[k]-net[k-1]; be=(k-1)+(yearly-net[k])/yearly
    be_val=cc[k-1]+(cc[k]-cc[k-1])*(be-(k-1))
    fig,ax=plt.subplots(figsize=(10,5.2))
    L=[v/100000 for v in cb]; C=[v/100000 for v in cc]
    ax.plot(range(6),C,"-o",color=CORAL,lw=2.6,label="Cumulative PV of COSTS")
    ax.plot(range(6),L,"-o",color=TEAL,lw=2.6,label="Cumulative PV of BENEFITS")
    for y in range(6):
        cy_=C[y]+1.6 if y<5 else C[y]-3.2
        by_=(L[y]-3.4 if y<5 else L[y]+1.4) if y>0 else 2.2
        ax.text(y+(0.18 if y==0 else 0),cy_,f"{C[y]:.2f}",ha="center",fontsize=8.8,color=CORAL,fontweight="bold")
        ax.text(y+(0.25 if y==0 else 0),by_,f"{L[y]:.2f}",ha="center",fontsize=8.8,color=TEAL,fontweight="bold")
    ax.fill_between([0,be],[0,0],[48,48],color=PALEC,alpha=0.55,lw=0)
    ax.fill_between([be,5.25],[0,0],[48,48],color=PALET,alpha=0.7,lw=0)
    ax.axvline(be,color=NAVY,ls="--",lw=1.6)
    ax.plot([be],[be_val/100000],"o",color=NAVY,ms=10,zorder=5)
    ax.annotate(f"BREAK-EVEN ≈ {be:.2f} years\n(about 4 years 6 months)",xy=(be,be_val/100000),xytext=(2.55,12),
                fontsize=10.5,fontweight="bold",color=NAVY,arrowprops=dict(arrowstyle="-|>",color=NAVY,lw=1.6))
    ax.text(1.25,40.5,"costs still ahead of benefits",fontsize=9.5,color=CORAL,style="italic")
    ax.text(4.9,6,"profit\nzone",fontsize=9.5,color=TEAL,style="italic",ha="center")
    ax.set_xlim(-0.25,5.25); ax.set_ylim(0,49)
    ax.set_xticks(range(6)); ax.set_xticklabels([f"Year {y}" for y in range(6)])
    ax.set_ylabel("NPR lakh (1 lakh = 1,00,000)",color=GREY)
    ax.set_title("SIS break-even chart — cumulative present values at 10%",color=NAVY,fontsize=13,fontweight="bold")
    for s in ["top","right"]: ax.spines[s].set_visible(False)
    ax.tick_params(colors=GREY); ax.legend(loc="upper left",fontsize=9.5,frameon=True,facecolor="white",edgecolor="none")
    fig.tight_layout(); save(fig,"s14_breakeven.png")

# ---------------------------------------------------------------- S15
def s15_risk_matrix():
    fig,ax=canvas(10,5.8)
    title(ax,"Technical risk = project size × project structure × team familiarity",y=96,fs=12.5)
    caption(ax,"Adapted from Valacich & George (ch5). Familiarity = the development team's experience with the technology.",y=-1,fs=8.6)
    ax.text(40,86,"HIGH structure\n(clear, stable requirements)",ha="center",fontsize=9,fontweight="bold",color=NAVY)
    ax.text(77,86,"LOW structure\n(unclear, changing requirements)",ha="center",fontsize=9,fontweight="bold",color=NAVY)
    ax.text(10,62,"HIGH\nfamiliarity\nwith the\ntechnology",ha="center",va="center",fontsize=8.8,fontweight="bold",color=NAVY)
    ax.text(10,25,"LOW\nfamiliarity\nwith the\ntechnology",ha="center",va="center",fontsize=8.8,fontweight="bold",color=NAVY)
    cells=[(22,44,"Large: LOW risk\nSmall: VERY LOW risk",PALET,TEAL),(59,44,"Large: LOW risk\nSmall: VERY LOW risk",PALET,TEAL),
           (22,7,"Large: MEDIUM risk\nSmall: MEDIUM-LOW risk",PALEA,AMBER),(59,7,"Large: VERY HIGH risk\nSmall: HIGH risk",PALEC,CORAL)]
    for x,y,t,fc,ec in cells:
        ax.add_patch(FancyBboxPatch((x,y),36,32,boxstyle="round,pad=0.02,rounding_size=2",fc=fc,ec=ec,lw=1.8,mutation_aspect=0.5))
        ax.text(x+18,y+20,t,ha="center",va="center",fontsize=10,color=ec,fontweight="bold")
    ax.text(77,52,"★ SIS core modules\n(Laravel/MySQL known)",ha="center",fontsize=8.2,color=TEAL,fontweight="bold")
    ax.text(77,15,"★ SIS eSewa/Khalti link\n(API new to Fewa Tech)",ha="center",fontsize=8.2,color=CORAL,fontweight="bold")
    save(fig,"s15_risk_matrix.png")

def s15_bpp_structure():
    fig,ax=canvas(10,5.6)
    title(ax,"The Baseline Project Plan (BPP) — four sections")
    secs=[("1\nINTRODUCTION","overview\nrecommendation\nscope (in / out)",NAVY),
          ("2\nSYSTEM\nDESCRIPTION","alternatives\nconsidered\nchosen solution",BLUE),
          ("3\nFEASIBILITY\nASSESSMENT","economic (NPV,\nROI, break-even)\ntechnical · operational\nschedule · legal\npolitical",TEAL),
          ("4\nMANAGEMENT\nISSUES","team structure\ncommunication plan\nstandards\nGantt / schedule",AMBER)]
    for i,(h,b,c) in enumerate(secs):
        x=2+i*24.5; rbox(ax,x,56,22,18,h,fc=c,fs=8.6)
        ax.add_patch(FancyBboxPatch((x,22),22,32,boxstyle="round,pad=0.02,rounding_size=2",fc=WHITE,ec=c,lw=1.5,mutation_aspect=0.5))
        ax.text(x+11,38,b,ha="center",va="center",fontsize=8.6,color=INK)
    rbox(ax,14,80,72,9,"BPP for Model College SIS  =  the planning phase's main deliverable",fc=PALEB,tc=NAVY,ec=BLUE,fs=9.2)
    rbox(ax,14,5,72,10,"Reviewed in a STRUCTURED WALKTHROUGH → approved = baseline\n(later changes go through change control)",fc=PALEA,tc=AMBER,ec=AMBER,fs=8.6)
    save(fig,"s15_bpp_structure.png")

def s15_walkthrough():
    fig,ax=canvas(10,5.6)
    title(ax,"A structured walkthrough — who sits at the table")
    ax.add_patch(Circle((50,48),15,fc=PALEB,ec=BLUE,lw=1.6))
    ax.text(50,48,"BPP draft\nunder review\n(SIS)",ha="center",va="center",fontsize=9.5,color=NAVY,fontweight="bold")
    roles=[("COORDINATOR\nruns the meeting\n(senior analyst)",NAVY),("PRESENTER\nexplains the work\n(author of BPP)",BLUE),
           ("USER\nchecks it meets needs\n(accountant)",TEAL),("SECRETARY\nrecords issues\n& actions",GREY),
           ("STANDARDS BEARER\nchecks standards\nare followed",AMBER),("MAINTENANCE ORACLE\n'can we maintain\nthis later?'",CORAL)]
    for i,(t,c) in enumerate(roles):
        a=math.radians(90-i*60); x=50+36*math.cos(a); y=48+33*math.sin(a)
        rbox(ax,x-14,y-8,28,16,t,fc=c,fs=7.8)
        arrow(ax,x-(x-50)*0.32,y-(y-48)*0.30,50+(x-50)*0.47,48+(y-48)*0.50,color=LGREY,lw=1.5,style="-")
    caption(ax,"Goal: FIND problems, not fix them in the meeting · peers, not bosses, review · 1–2 hours.",y=0)
    save(fig,"s15_walkthrough.png")

if __name__=="__main__":
    for f in [s11_selection_process,s11_weighted_scores,s12_strategic_planning,s12_is_planning,
              s13_initiation_planning,s13_feasibility_six,s14_cost_benefit_grid,s14_tvm,s14_breakeven,
              s15_risk_matrix,s15_bpp_structure,s15_walkthrough]:
        f()
