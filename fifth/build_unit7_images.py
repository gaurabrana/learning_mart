#!/usr/bin/env python3
"""Concept diagrams for IT242 (fifth) Unit 7 — Implementation and Maintenance (S36–S40).
Spatial concepts only (implementation process flow, static/dynamic × manual/automated grid, V-model of
testing levels, late-fee boundary plot, acceptance flow, four installation timelines, documentation tree,
support tiers, success factors, maintenance-type pie, lifetime cost bars, change-request flow).
Comparisons and example sets are native PPTX tables in the deck (§7A).
Running case: Model College SIS (fictional — CASE_BIBLE.md).
Output -> fifth/images/   Run: /usr/bin/python3 build_unit7_images.py
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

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

# ---------------------------------------------------------------- S36
def s36_impl_process():
    fig,ax=canvas(10,5.4)
    title(ax,"The implementation process — six activities, each with a deliverable")
    steps=[("1 CODING","programs\n(SIS modules)",BLUE),("2 TESTING","test plan,\ntest results",TEAL),
           ("3 INSTALL","working SIS\non college server",AMBER),("4 DOCUMENT","system & user\ndocuments",NAVY),
           ("5 TRAIN","trained clerks,\naccountant…",CORAL),("6 SUPPORT","help desk,\nFAQ, fixes",GREY)]
    w=14; gap=(100-6*w)/7
    for i,(h,d,c) in enumerate(steps):
        x=gap+i*(w+gap)
        rbox(ax,x,58,w,16,h,fc=c,fs=9.2)
        rbox(ax,x,30,w,18,d,fc=WHITE,tc=INK,fs=8.4,ec=c,bold=False)
        arrow(ax,x+w/2,57,x+w/2,49,color=c,lw=1.6)
        if i<5: arrow(ax,x+w+0.4,66,x+w+gap-0.4,66,color=NAVY,lw=1.8)
    ax.text(50,84,"Coding & testing overlap (fix → re-test).  Documentation & training start BEFORE go-live.",
            ha="center",fontsize=9.6,color=NAVY)
    ax.text(50,22,"DELIVERABLES ↑", ha="center",fontsize=9,color=GREY,fontweight="bold")
    caption(ax,"Model College SIS (fictional): Fewa Tech codes & tests; the college installs, documents, trains and supports.",y=8,fs=9)
    save(fig,"s36_impl_process.png")

def s36_test_grid():
    fig,ax=canvas(9,6.2)
    title(ax,"Classifying tests (Valacich & George): two questions")
    ax.text(41,85,"STATIC\n(code is NOT executed)",ha="center",fontsize=10,color=NAVY,fontweight="bold")
    ax.text(77,85,"DYNAMIC\n(code IS executed)",ha="center",fontsize=10,color=NAVY,fontweight="bold")
    ax.text(10,58,"MANUAL\n(people\ndo it)",ha="center",va="center",fontsize=10,color=NAVY,fontweight="bold")
    ax.text(10,25,"AUTOMATED\n(a tool\ndoes it)",ha="center",va="center",fontsize=10,color=NAVY,fontweight="bold")
    cells=[(23,43,"INSPECTIONS\nteam reads code\nagainst a checklist",PALEB,BLUE),
           (59,43,"WALKTHROUGHS\nDESK CHECKING\nprogrammer 'runs'\ncode on paper",PALET,TEAL),
           (23,9,"SYNTAX CHECKING\ncompiler / linter\nfinds syntax errors",PALEA,AMBER),
           (59,9,"UNIT · INTEGRATION\n· SYSTEM TESTS\nrun the program\nwith test data",PALEC,CORAL)]
    for x,y,t,fc,ec in cells:
        rbox(ax,x,y,34,31,t,fc=fc,tc=ec,fs=9.6,ec=ec)
    caption(ax,"Static = examine the code.  Dynamic = execute it (for real, or 'in the head' for desk checking).",y=0,fs=9.2)
    save(fig,"s36_test_grid.png")

def s36_testing_levels():
    fig,ax=canvas(10,5.8)
    title(ax,"Testing levels — the V-model (each build level is checked by a matching test level)")
    left=[("Requirements\n(what users need)",82),("System design\n(whole SIS)",64),("Module design\n(fee, exam, marks)",46),("Code\n(each program)",28)]
    right=[("ACCEPTANCE TEST\nusers: alpha → beta",82),("SYSTEM TEST\nall modules together",64),("INTEGRATION TEST\nmodules joined",46),("UNIT TEST\none module alone",28)]
    cols=[TEAL,BLUE,AMBER,CORAL]
    for i,((lt,y),(rt,_)) in enumerate(zip(left,right)):
        xl=4+i*6; xr=96-i*6-24
        rbox(ax,xl,y-6,24,12,lt,fc=WHITE,tc=INK,fs=8.4,ec=cols[i],bold=False)
        rbox(ax,xr,y-6,24,12,rt,fc=cols[i],fs=8.4)
        ax.plot([xl+24.5,xr-0.5],[y,y],color=LGREY,lw=1.2,ls="--",zorder=1)
        if i<3:
            arrow(ax,xl+10,y-6.5,xl+14,y-11.5,color=GREY,lw=1.4)              # build: down the left
            xr_next=96-(i+1)*6-24
            arrow(ax,xr_next+14,y-11.5,xr+10,y-6.5,color=GREY,lw=1.4)         # test: up the right
    ax.text(50,12,"build down the left  →  test up the right",ha="center",fontsize=10,color=NAVY,fontweight="bold")
    caption(ax,"Dashed line = 'tested against'.  Unit/integration/system = Fewa Tech's team;  acceptance = college users.",y=3,fs=9.2)
    save(fig,"s36_testing_levels.png")

# ---------------------------------------------------------------- S37
def s37_late_fee_boundaries():
    days=list(range(-5,32)); fee=[0 if d<=0 else min(50*d,1000) for d in days]
    fig,ax=plt.subplots(figsize=(10,5.4))
    ax.step(days,fee,where="post",color=BLUE,lw=2.4,label="correct rule: NPR 50/day, max 1,000")
    bug=[0 if d<=0 else 50*d for d in days]
    ax.plot([d for d in days if d>=20],[b for d,b in zip(days,bug) if d>=20],color=CORAL,lw=1.6,ls="--",label="buggy code: forgot the cap")
    pts=[(-5,(4,12),"left"),(0,(-4,14),"center"),(1,(6,-4),"left"),(19,(-12,-2),"right"),(20,(-26,20),"center"),
         (21,(10,-22),"left"),(30,(0,12),"center")]
    for d,off,ha in pts:
        f=0 if d<=0 else min(50*d,1000)
        ax.plot(d,f,"o",color=TEAL if d not in (20,21) else AMBER,ms=9,zorder=5)
        ax.annotate(f"{d} d → {f:,}".replace("-","−"),(d,f),textcoords="offset points",xytext=off,fontsize=9.2,color=NAVY,
                    fontweight="bold",ha=ha,va="center")
    ax.axvspan(-5,0.5,color=PALET,alpha=0.6); ax.axvspan(0.5,20.5,color=PALEB,alpha=0.6); ax.axvspan(20.5,31,color=PALEA,alpha=0.6)
    ax.text(-2.3,1380,"partition A\n≤ 0 days\nfee = 0",ha="center",fontsize=9,color=TEAL,fontweight="bold")
    ax.text(10.5,1380,"partition B:  1–20 days\nfee = 50 × days",ha="center",fontsize=9,color=BLUE,fontweight="bold")
    ax.text(25.8,560,"partition C\n≥ 21 days\nfee = 1,000 (cap)",ha="center",fontsize=9,color=AMBER,fontweight="bold")
    ax.set_ylim(-80,1650); ax.set_xlim(-5,31)
    ax.set_xlabel("days paid after the due date",fontsize=10,color=NAVY); ax.set_ylabel("late fee (NPR)",fontsize=10,color=NAVY)
    ax.set_title("SIS late-fee rule — partitions & boundary values to test",fontsize=13,color=NAVY,fontweight="bold")
    for s in ("top","right"): ax.spines[s].set_visible(False)
    ax.legend(loc="lower right",fontsize=9,frameon=False)
    ax.text(15,-460,"Test one value inside each partition AND both sides of every boundary (0|1 and 20|21) — bugs live at the edges.",
            ha="center",fontsize=9.4,style="italic",color=GREY)
    fig.savefig(os.path.join(OUT,"s37_late_fee_boundaries.png"),dpi=150,bbox_inches="tight",facecolor="white",pad_inches=0.15)
    plt.close(fig); print("wrote s37_late_fee_boundaries.png")

def s37_acceptance_flow():
    fig,ax=canvas(10,5.0)
    title(ax,"From the developer's tests to the users' acceptance")
    boxes=[("SYSTEM TEST\nFewa Tech team\ntest data",GREY),("ALPHA TEST\ncollege users\nSIMULATED data\n(on the test server)",BLUE),
           ("BETA TEST\ncollege users\nREAL data, real office\n(e.g. one department)",TEAL),("SIGN-OFF\n→ GO-LIVE\nprincipal accepts",NAVY)]
    w=21; gap=(100-4*w)/5
    for i,(t,c) in enumerate(boxes):
        x=gap+i*(w+gap); rbox(ax,x,44,w,30,t,fc=c,fs=8.8)
        if i<3: arrow(ax,x+w+0.4,59,x+w+gap-0.4,59,lw=2)
    x2=gap+(w+gap)
    ax.text(x2+w/2,36,"inside alpha:",ha="center",fontsize=8.8,color=BLUE,fontweight="bold")
    for k,t in enumerate(["recovery","security","stress","performance"]):
        rbox(ax,x2-3+k*0,27-k*6.5,w+6,5.4,t,fc=PALEB,tc=BLUE,fs=8.4,ec=BLUE)
    x3=gap+2*(w+gap)
    ax.text(x3+w/2,33,"finds what alpha can't:\nreal volumes, real habits,\nreal BS dates & names",ha="center",va="top",fontsize=8.6,color=TEAL)
    caption(ax,"Acceptance testing = the USERS decide whether the system is acceptable. Alpha before beta; both before go-live.",y=0,fs=9.2)
    save(fig,"s37_acceptance_flow.png")

# ---------------------------------------------------------------- S38
def s38_installation_timelines():
    fig,ax=canvas(10.5,6.4)
    title(ax,"Four installation strategies — old system (grey) vs new SIS (colour) over time",y=97)
    rows=[("DIRECT\n(cold turkey)",86),("PARALLEL",65),("SINGLE-LOCATION\n(pilot)",44),("PHASED\n(staged)",23)]
    for lab,y in rows: ax.text(1,y,lab,va="center",fontsize=9.2,color=NAVY,fontweight="bold")
    X0,X1=22,98; cut=55
    def bar(x0,x1,y,c,t="",tc=WHITE):
        ax.add_patch(Rectangle((x0,y-3.2),x1-x0,6.4,fc=c,ec="none",zorder=3))
        if t: ax.text((x0+x1)/2,y,t,ha="center",va="center",fontsize=8,color=tc,fontweight="bold",zorder=4)
    # direct
    bar(X0,cut,86,LGREY,"old: register + Excel",INK); bar(cut,X1,86,CORAL,"new SIS for everyone, same day")
    ax.plot([cut,cut],[81,91],color=NAVY,lw=2,zorder=5)
    # parallel
    bar(X0,70,67.5,LGREY,"old system keeps running",INK); bar(cut-15,X1,62.5,AMBER,"new SIS runs alongside → compare")
    ax.text(62.5,72.5,"overlap",fontsize=8,color=AMBER,ha="center")
    # pilot
    bar(X0,cut,46.5,LGREY,"",INK); bar(cut,X1,46.5,BLUE,"pilot: BIM dept only")
    bar(X0,80,41.5,LGREY,"other depts stay on old",INK); bar(80,X1,41.5,BLUE,"all depts")
    # phased
    bar(X0,45,26.5,LGREY,"",INK); bar(45,X1,26.5,TEAL,"Admission module")
    bar(X0,62,22,LGREY,"",INK); bar(62,X1,22,TEAL,"Fees module")
    bar(X0,80,17.5,LGREY,"",INK); bar(80,X1,17.5,TEAL,"Exam & Marks")
    arrow(ax,X0,7,X1,7,color=GREY,lw=1.5); ax.text(X1,9.5,"time →",ha="right",fontsize=8.6,color=GREY)
    caption(ax,"Risk ↓ and cost ↑ as you go from direct → phased/pilot → parallel (parallel = run & pay for both).",y=0,fs=9.2)
    save(fig,"s38_installation_timelines.png")

def s38_documentation_tree():
    fig,ax=canvas(10.5,5.6)
    title(ax,"Documenting the system — two audiences, two families of documents")
    rbox(ax,38,78,24,10,"SIS DOCUMENTATION",fc=NAVY,fs=10)
    rbox(ax,8,56,32,11,"SYSTEM documentation\n(for developers & maintainers)",fc=BLUE,fs=9)
    rbox(ax,60,56,32,11,"USER documentation\n(for clerks, accountant, students)",fc=TEAL,fs=9)
    arrow(ax,46,77.5,26,67.5); arrow(ax,54,77.5,74,67.5)
    sysd=[("INTERNAL\ncomments in code,\ncompiler listings",1),("EXTERNAL\nDFDs, E-R diagram,\ndesign specs,\ndata dictionary",24)]
    for t,x in sysd:
        rbox(ax,x,20,21,27,t,fc=PALEB,tc=BLUE,fs=8,ec=BLUE,bold=False)
        arrow(ax,24,55.5,x+10.5,47.5,color=BLUE,lw=1.4)
    users=["Reference guide","Quick-reference card","User's guide / tutorial","Release description",
           "Sys-admin guide","Acceptance sign-off","Online help / FAQ"]
    for k,t in enumerate(users):
        col=k%2; row=k//2; x=50+col*25; y=45-row*9.2
        rbox(ax,x,y,23,7.4,t,fc=PALET,tc=TEAL,fs=8.2,ec=TEAL,bold=False)
    arrow(ax,76,55.5,76,53,color=TEAL,lw=1.4)
    caption(ax,"System docs explain HOW the SIS works (to change it later). User docs explain HOW TO USE it (to do a job).",y=4,fs=9.2)
    save(fig,"s38_documentation_tree.png")

# ---------------------------------------------------------------- S39
def s39_support_tiers():
    fig,ax=canvas(10,5.6)
    title(ax,"Supporting SIS users after go-live — escalate only when needed")
    tiers=[("SELF-HELP  (automated support)\nonline help · FAQ · video · knowledge base",PALET,TEAL,9,76,72),
           ("TIER 1 — College HELP DESK\ncampus IT officer: phone / walk-in / ticket",PALEB,BLUE,14,66,51),
           ("TIER 2 — INFORMATION CENTER / power users\ntrained 'resident experts' in each office",PALEA,AMBER,19,56,30),
           ("TIER 3 — VENDOR (Fewa Tech)\nbugs, code changes, server",PALEC,CORAL,26,42,9)]
    for t,fc,ec,x,w,y in tiers:
        rbox(ax,x,y,w,16,t,fc=fc,tc=ec,fs=9,ec=ec)
    for y in (71,50,29): arrow(ax,47,y+0.5,47,y-3.5,color=GREY,lw=1.6)
    ax.text(99,80,"most\nquestions\nend here",ha="right",fontsize=8.6,color=TEAL)
    ax.text(99,15,"few, hard\nproblems",ha="right",fontsize=8.6,color=CORAL)
    caption(ax,"e.g. 'How do I print a BS-date receipt?' → FAQ.  'Receipt shows wrong amount' → help desk → Fewa Tech.",y=1,fs=9)
    save(fig,"s39_support_tiers.png")

def s39_success_factors():
    fig,ax=canvas(10.5,5.8)
    title(ax,"What makes an implementation succeed? (Valacich & George)")
    rbox(ax,38,40,24,20,"SUCCESS\n=\nsystem USE\n+ user\nSATISFACTION",fc=NAVY,fs=9.6)
    fac=[("Management support\n(principal backs it)",3,76,TEAL),("Commitment to the PROJECT\n& to CHANGE",36,76,TEAL),
         ("Project defined &\nplanned well",70,76,TEAL),("Realistic user\nexpectations",3,40,BLUE),
         ("User involvement\n& personal stake",70,40,BLUE),("System: easy, reliable,\nrelevant to the job",3,6,AMBER),
         ("User characteristics\n(age, skill, attitude)",36,6,AMBER),("Support & training\navailable",70,6,AMBER)]
    for t,x,y,c in fac:
        rbox(ax,x,y,27,13,t,fc=WHITE,tc=c,fs=8.4,ec=c)
        cx,cy=x+13.5,y+6.5
        arrow(ax,cx+(50-cx)*0.30,cy+(50-cy)*0.30,cx+(50-cx)*0.62,cy+(50-cy)*0.62,color=LGREY,lw=1.6)
    save(fig,"s39_success_factors.png")

# ---------------------------------------------------------------- S40
def s40_maintenance_types():
    fig,ax=plt.subplots(figsize=(10,5.4))
    vals=[50,25,21,4]; labs=["PERFECTIVE ≈50%\nadd/improve features","ADAPTIVE ≈25%\nnew environment / rules",
                            "CORRECTIVE ≈21%\nfix defects","PREVENTIVE ≈4%\nprevent future problems"]
    cols=[TEAL,BLUE,CORAL,AMBER]
    w,_=ax.pie(vals,colors=cols,startangle=90,counterclock=False,wedgeprops=dict(width=0.45,edgecolor="white",linewidth=2))
    import math
    ang=90
    for v,l,c in zip(vals,labs,cols):
        mid=math.radians(ang-v*3.6/2); ang-=v*3.6
        x,y=1.18*math.cos(mid),1.18*math.sin(mid)
        ax.text(x,y,l,ha="left" if x>0 else "right",va="center",fontsize=10,color=c,fontweight="bold")
    ax.text(0,0,"SIS\nmaintenance\neffort",ha="center",va="center",fontsize=11,color=NAVY,fontweight="bold")
    ax.set_title("Where maintenance effort goes (classic Lientz & Swanson survey)",fontsize=13,color=NAVY,fontweight="bold",pad=34)
    ax.text(0,-1.42,"Figures differ by study. A new or badly built system is corrective-heavy at first;\na stable, liked system becomes perfective-heavy (users keep asking for more).",
            ha="center",fontsize=9.2,style="italic",color=GREY)
    ax.set_xlim(-2.3,2.3); ax.set_aspect("equal")
    fig.savefig(os.path.join(OUT,"s40_maintenance_types.png"),dpi=150,bbox_inches="tight",facecolor="white",pad_inches=0.15)
    plt.close(fig); print("wrote s40_maintenance_types.png")

def s40_lifetime_cost():
    fig,ax=plt.subplots(figsize=(10,5.2))
    dev=28; ops=[4]*5
    years=["Build\n(Yr 0)","Yr 1","Yr 2","Yr 3","Yr 4","Yr 5"]
    ax.bar(years[0],dev,color=BLUE,width=0.6)
    cum=[dev]
    for i,y in enumerate(years[1:]):
        ax.bar(y,ops[i],color=AMBER,width=0.6); cum.append(cum[-1]+ops[i])
    ax2=ax.twinx(); ax2.plot(years,cum,"o-",color=NAVY,lw=2)
    for k,(x,c) in enumerate(zip(years,cum)): ax2.annotate(f"{c} L",(x,c),textcoords="offset points",xytext=(26,-4) if k==0 else (0,8),ha="center",fontsize=9,color=NAVY,fontweight="bold")
    ax.set_ylabel("cost in the year (NPR lakh)",fontsize=10,color=NAVY); ax2.set_ylabel("cumulative cost (NPR lakh)",fontsize=10,color=NAVY)
    ax.set_ylim(0,34); ax2.set_ylim(0,58)
    for a in (ax,ax2):
        for s in ("top",): a.spines[s].set_visible(False)
    ax.set_title("SIS: build once, then pay every year (case numbers: build 28 L, run 4 L/yr)",fontsize=12.5,color=NAVY,fontweight="bold")
    ax.text(2.5,30,"Over 5 years: 20 L of 48 L (≈42%) is AFTER go-live —\nand real systems live 10–15 years, so post-go-live work\ncommonly reaches 60–80% of lifetime cost.",
            ha="center",fontsize=9.4,color=CORAL)
    fig.savefig(os.path.join(OUT,"s40_lifetime_cost.png"),dpi=150,bbox_inches="tight",facecolor="white",pad_inches=0.15)
    plt.close(fig); print("wrote s40_lifetime_cost.png")

def s40_change_flow():
    fig,ax=canvas(10.5,5.8)
    title(ax,"Controlling change: from a request to a new SIS version")
    steps=[("1 REQUEST\nuser fills\nCR form",BLUE),("2 LOG &\nCLASSIFY\n(which type?)",BLUE),
           ("3 EVALUATE\n& PRIORITISE\n(change\nboard)",AMBER),("4 DESIGN\nthe change",TEAL),
           ("5 CHECK OUT\nbaseline\nmodule",NAVY),("6 CODE &\nTEST\n(regression)",TEAL),
           ("7 CHECK IN\n& BUILD\nv1.1 + docs",NAVY)]
    xs=[2,16,30,44,58,72,86]
    for (t,c),x in zip(steps,xs):
        rbox(ax,x,52,12.5,24,t,fc=c,fs=8)
    for i in range(6): arrow(ax,xs[i]+12.7,64,xs[i+1]-0.2,64,lw=1.6)
    rbox(ax,30,22,12.5,12,"REJECT /\nDEFER",fc=PALEC,tc=CORAL,fs=8,ec=CORAL)
    arrow(ax,36.25,51.5,36.25,34.5,color=CORAL,lw=1.5)
    ax.text(38,42,"no / not now",fontsize=8,color=CORAL)
    rbox(ax,56,20,42,16,"SYSTEM LIBRARIAN keeps the\nBASELINE modules (approved,\ntested versions — e.g. in Git)",fc=PALEB,tc=NAVY,fs=8.4,ec=NAVY)
    arrow(ax,64,35.5,64,51.5,color=NAVY,lw=1.3,style="<|-|>"); arrow(ax,92,35.5,92,51.5,color=NAVY,lw=1.3,style="<|-|>")
    caption(ax,"Configuration management = this discipline: only approved changes, made to a known baseline, by checked-out copies.",y=6,fs=9.2)
    save(fig,"s40_change_flow.png")

if __name__=="__main__":
    s36_impl_process(); s36_test_grid(); s36_testing_levels()
    s37_late_fee_boundaries(); s37_acceptance_flow()
    s38_installation_timelines(); s38_documentation_tree()
    s39_support_tiers(); s39_success_factors()
    s40_maintenance_types(); s40_lifetime_cost(); s40_change_flow()
