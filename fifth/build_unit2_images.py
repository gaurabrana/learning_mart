#!/usr/bin/env python3
"""Concept diagrams for IT242 (fifth) Unit 2 — Project Management (S7–S10).
Spatial / procedural concepts only: triple constraint, the 4 PM phases, the SIS work breakdown structure,
the SIS Gantt chart, the activity-on-node (AON) network, the AON node anatomy, the fully solved CPM network
(ES/EF/LS/LF/slack, critical path), the critical-path Gantt with slack, the "what-if D slips 3 weeks" Gantt,
the PM-software workflow and a baseline-vs-actual tracking Gantt. Comparisons and example sets are native
PPTX tables in the deck (§7A).

ONE schedule model (ACTS below) drives every Gantt/network so the numbers can never disagree; the CPM is
COMPUTED here (and re-asserted in build_unit2_pptx.py). Unit = weeks; week 0 = 1 Shrawan 2083 (mid-July 2026).
Running case: Model College SIS (fictional) — see CASE_BIBLE.md.
Output -> fifth/images/s7_*.png … s10_*.png    Run: /usr/bin/python3 build_unit2_images.py
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Polygon

OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"images"); os.makedirs(OUT,exist_ok=True)
NAVY="#0C2B4A"; BLUE="#185FA5"; TEAL="#0F6E56"; AMBER="#B07A1E"; CORAL="#993C1D"
GREY="#55606B"; LGREY="#C7CFD6"; PALEB="#E6F1FB"; PALET="#E1F5EE"; PALEA="#FAEEDA"; PALEC="#FAECE7"
WHITE="#FFFFFF"; INK="#1A1A1A"
plt.rcParams["font.family"]="DejaVu Sans"

# ---------------------------------------------------------------- the SIS schedule model (weeks)
# id: (short name, duration te, predecessors)
ACTS={"A":("Initiate & plan project",3,[]),
      "B":("Requirements determination",7,["A"]),
      "C":("Database & system design",5,["B"]),
      "D":("UI design & prototype",4,["B"]),
      "E":("Admission, Fees & Notices dev",15,["C","D"]),
      "F":("Exam, Results & Portal dev",12,["C"]),
      "G":("Data migration",6,["C"]),
      "H":("Integration & system testing",6,["E","F"]),
      "I":("User training",3,["E"]),
      "J":("Install & go-live",2,["G","H","I"])}

def cpm(acts):
    ES,EF={},{}
    for a,(n,d,p) in acts.items():
        ES[a]=max([EF[x] for x in p],default=0); EF[a]=ES[a]+d
    T=max(EF.values()); LS,LF={},{}
    succ={a:[b for b,(n,d,p) in acts.items() if a in p] for a in acts}
    for a in reversed(list(acts)):
        LF[a]=min([LS[s] for s in succ[a]],default=T); LS[a]=LF[a]-acts[a][1]
    SL={a:LS[a]-ES[a] for a in acts}
    return ES,EF,LS,LF,SL,T

ES,EF,LS,LF,SL,T=cpm(ACTS)
assert T==38 and [a for a in ACTS if SL[a]==0]==list("ABCEHJ")
assert (SL["D"],SL["F"],SL["G"],SL["I"])==(1,3,15,3)

MONTHS=["Shrawan","Bhadra","Asoj","Kartik","Mangsir","Poush","Magh","Falgun","Chaitra","Baisakh"]
WPM=4.35  # weeks per month (approx.)

def canvas(w=10,h=5.6):
    fig,ax=plt.subplots(figsize=(w,h)); ax.set_xlim(0,100); ax.set_ylim(0,100); ax.axis("off"); return fig,ax
def save(fig,name):
    fig.savefig(os.path.join(OUT,name),dpi=150,bbox_inches="tight",facecolor="white",pad_inches=0.15)
    plt.close(fig); print("wrote",name)
def rbox(ax,x,y,w,h,text,fc=BLUE,tc=WHITE,fs=10,ec="none",bold=True,lw=1.4):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=1.5",fc=fc,ec=ec,lw=lw,mutation_aspect=0.5,zorder=3))
    ax.text(x+w/2,y+h/2,text,ha="center",va="center",color=tc,fontsize=fs,fontweight="bold" if bold else "normal",zorder=4)
def arrow(ax,x1,y1,x2,y2,color=NAVY,lw=2.0,style="-|>",rad=0.0,z=2):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle=style,mutation_scale=14,color=color,lw=lw,zorder=z,
                                 connectionstyle=f"arc3,rad={rad}"))
def title(ax,t,y=96,fs=13.5): ax.text(50,y,t,ha="center",color=NAVY,fontsize=fs,fontweight="bold")
def caption(ax,text,y=1,fs=10): ax.text(50,y,text,ha="center",fontsize=fs,style="italic",color=GREY)

# ---------------------------------------------------------------- S7
def s7_triple_constraint():
    fig,ax=canvas(10,5.8)
    title(ax,"The triple constraint — SIS project baseline")
    tri=[(50,84),(20,22),(80,22)]
    ax.add_patch(Polygon(tri,closed=True,fc=PALEB,ec=BLUE,lw=2.5,zorder=1))
    ax.text(50,44,"QUALITY\n(fit for the\ncollege's use)",ha="center",va="center",fontsize=11,fontweight="bold",color=NAVY)
    rbox(ax,36,80,28,11,"SCOPE\n6 modules",fc=TEAL,fs=11)
    rbox(ax,4,10,27,13,"TIME\n~9 months (38 wk)\nShrawan–Chaitra 2083",fc=AMBER,fs=10)
    rbox(ax,69,10,27,13,"COST\nNPR 28 lakh\n(one-time)",fc=CORAL,fs=10)
    ax.text(4,66,"Add a module\n(scope ↑) →\nmore time or\nmore money",ha="left",fontsize=10,color=TEAL,fontweight="bold")
    ax.text(96,66,"Go-live 2 months\nearlier (time ↓) →\nmore people (cost ↑)\nor fewer modules",ha="right",fontsize=10,color=AMBER,fontweight="bold")
    caption(ax,"Pull one corner and at least one other must move — or quality is what silently gives way.",y=1)
    save(fig,"s7_triple_constraint.png")

def s7_pm_phases():
    fig,ax=canvas(12,5.6)
    title(ax,"Project management = four phases (Valacich & George)")
    ph=[("1  INITIATING","Set up the project:\nteam, customer link,\ninitiation plan,\nPM workbook",TEAL,"Weeks 0–1\nProject charter"),
        ("2  PLANNING","Scope, WBS, estimates,\nschedule, budget,\nrisks, communication\nplan",BLUE,"Weeks 1–3\nBaseline project plan"),
        ("3  EXECUTING","Do the work in the\nbaseline plan; monitor,\nmanage change,\nreport status",AMBER,"Weeks 3–38\nWorking SIS"),
        ("4  CLOSING DOWN","Hand over, close the\ncontract, post-project\nreview, release team",CORAL,"Week 38+\nSigned acceptance")]
    for i,(h,b,c,o) in enumerate(ph):
        x=2+i*24.8
        rbox(ax,x,66,21,13,h,fc=c,fs=11.5)
        rbox(ax,x,34,21,29,b,fc=WHITE,tc=INK,ec=c,fs=10,bold=False,lw=2)
        ax.text(x+10.5,26,o,ha="center",va="center",fontsize=10,color=c,fontweight="bold")
        if i<3: arrow(ax,x+21.3,72.5,x+24.6,72.5,color=GREY,lw=2.2)
    ax.add_patch(Rectangle((51.6,8),47,8,fc=PALEA,ec=AMBER,lw=1.2))
    ax.text(75.1,12,"MONITOR & CONTROL runs all through executing",ha="center",va="center",fontsize=10,color=AMBER,fontweight="bold")
    ax.text(2,12,"SIS timings shown in weeks from 1 Shrawan 2083",ha="left",va="center",fontsize=10,color=GREY,style="italic")
    save(fig,"s7_pm_phases.png")

# ---------------------------------------------------------------- S8
def s8_wbs():
    fig,ax=canvas(14,6.6)
    title(ax,"Work breakdown structure (WBS) — Model College SIS",y=97)
    rbox(ax,28,82,44,9,"0  SIS PROJECT  (38 weeks · NPR 28 lakh)",fc=NAVY,fs=11)
    l1=[("1  Project\nmanagement",["1.1 Charter &\nbaseline plan","1.2 Status\nreporting","1.3 Closing &\nreview"],TEAL),
        ("2  Requirements",["2.1 Interview\nclerk, accountant","2.2 Study\nregisters & Excel","2.3 Require-\nments sign-off"],BLUE),
        ("3  Design",["3.1 Database\ndesign","3.2 UI & screen\nprototype","3.3 Design\nreview"],AMBER),
        ("4  Development",["4.1 Admission,\nFees & Notices","4.2 Exam,\nResults & Portal","4.3 eSewa/Khalti\nintegration"],CORAL),
        ("5  Data\nmigration",["5.1 Clean Excel\ndata","5.2 Import to\nMySQL","5.3 Verify\ncounts"],GREY),
        ("6  Testing",["6.1 Integration\ntest","6.2 User accep-\ntance test"],BLUE),
        ("7  Training &\ngo-live",["7.1 Train clerks\n& teachers","7.2 Install on\nserver","7.3 Go-live &\nsupport"],TEAL)]
    n=len(l1); w=13.2; gap=(100-n*w)/(n+1)
    ax.plot([50,50],[82,76],color=GREY,lw=1.6)
    xs=[gap+i*(w+gap) for i in range(n)]
    ax.plot([xs[0]+w/2,xs[-1]+w/2],[76,76],color=GREY,lw=1.6)
    for x,(h,kids,c) in zip(xs,l1):
        ax.plot([x+w/2,x+w/2],[76,72],color=GREY,lw=1.6)
        rbox(ax,x,62,w,10,h,fc=c,fs=10.2)
        ax.plot([x+0.6,x+0.6],[62,49-(len(kids)-1)*16+5.5],color=LGREY,lw=1.4,zorder=1)
        for k,t in enumerate(kids):
            y=49-k*16
            ax.plot([x+0.6,x+1.2],[y+5.5,y+5.5],color=LGREY,lw=1.4)
            rbox(ax,x+1.2,y,w-1.2,11,t,fc=WHITE,tc=INK,ec=c,fs=9,bold=False,lw=1.5)
    caption(ax,"Level 1 = major deliverables · Level 2 = WORK PACKAGES (small enough to estimate, assign to one owner, and track).",y=-1,fs=10.5)
    save(fig,"s8_wbs.png")

def _month_axis(ax,top,xmax=40):
    for m in range(int(xmax/WPM)+1):
        x0=m*WPM; x1=min(xmax,(m+1)*WPM)
        if x1-x0<3: break
        ax.add_patch(Rectangle((x0,top),x1-x0,0.9,fc=PALEB if m%2==0 else WHITE,ec=LGREY,lw=0.8,clip_on=False))
        ax.text((x0+x1)/2,top+0.45,MONTHS[m],ha="center",va="center",fontsize=9.5,color=NAVY,fontweight="bold",clip_on=False)

def _gantt(name,ttl,es,dur,crit=None,slack=None,deadline=None,cap="",show_links=True,extra=None,xmax=41):
    ids=list(ACTS); n=len(ids)
    fig,ax=plt.subplots(figsize=(13,6.6))
    ax.set_xlim(0,xmax); ax.set_ylim(n+1.2,-0.8)
    for x in range(0,xmax+1,2): ax.axvline(x,color="#EEF1F4",lw=0.8,zorder=0)
    _month_axis(ax,-0.75,xmax)
    for i,a in enumerate(ids):
        c=CORAL if (crit and a in crit) else BLUE
        ax.barh(i+0.6,dur[a],left=es[a],height=0.62,color=c,zorder=3)
        ax.text(es[a]+dur[a]/2,i+0.6,f"{dur[a]} wk",ha="center",va="center",color=WHITE,fontsize=9.5,fontweight="bold",zorder=4)
        if slack and slack.get(a,0)>0:
            ax.barh(i+0.6,slack[a],left=es[a]+dur[a],height=0.62,color=WHITE,ec=GREY,hatch="///",lw=0.8,zorder=2)
            ax.text(es[a]+dur[a]+slack[a]+0.3,i+0.6,f"slack {slack[a]}",va="center",fontsize=9.5,color=GREY,style="italic")
    if show_links:
        for i,a in enumerate(ids):
            for p in ACTS[a][2]:
                j=ids.index(p); x=es[p]+dur[p]
                ax.annotate("",xy=(es[a],i+0.6),xytext=(x,j+0.6),arrowprops=dict(arrowstyle="-|>",color=GREY,lw=0.9,
                            connectionstyle="angle,angleA=0,angleB=90,rad=0",shrinkA=0,shrinkB=2),zorder=1)
    fin=max(es[a]+dur[a] for a in ids)
    ax.plot([fin],[n+0.6],marker="D",color=NAVY,ms=11,zorder=5)
    ax.text(fin+0.5,n+0.6,f"Go-live  (week {fin})",va="center",fontsize=10,color=NAVY,fontweight="bold")
    if deadline is not None:
        ax.axvline(deadline,color=AMBER,lw=2,ls="--",zorder=1)
        ax.text(deadline-0.3,n+0.25,f"promised: wk {deadline}",ha="right",fontsize=9.5,color=AMBER,fontweight="bold")
    ax.set_yticks([i+0.6 for i in range(n)]+[n+0.6])
    ax.set_yticklabels([f"{a}  {ACTS[a][0]}" for a in ids]+["◆ Milestone"],fontsize=10.5,color=INK)
    ax.set_xticks(range(0,xmax+1,2)); ax.tick_params(axis="x",labelsize=9.5,colors=GREY)
    ax.set_xlabel("Weeks from 1 Shrawan 2083  (start of week)",color=GREY,fontsize=10)
    for s in ["top","right","left"]: ax.spines[s].set_visible(False)
    ax.tick_params(axis="y",length=0)
    if extra: extra(ax)
    ax.set_title(ttl,color=NAVY,fontsize=14,fontweight="bold",pad=26)
    if cap: fig.text(0.5,-0.01,cap,ha="center",fontsize=10,style="italic",color=GREY)
    fig.tight_layout(); save(fig,name)

def s8_sis_gantt():
    dur={a:ACTS[a][1] for a in ACTS}
    _gantt("s8_sis_gantt.png","Gantt chart — SIS project (each bar starts as early as its predecessors allow)",ES,dur,
           cap="Bar = activity, length = duration, position = when. Grey elbows = dependencies (finish-to-start). Parallel bars run at the same time.")

def _node(ax,cx,cy,a,w=11,h=17,filled=False,crit=False):
    ec=CORAL if crit else BLUE; lw=2.8 if crit else 1.8
    x=cx-w/2; y=cy-h/2
    ax.add_patch(Rectangle((x,y),w,h,fc=WHITE,ec=ec,lw=lw,zorder=3))
    name=ACTS[a][0]; d=ACTS[a][1]
    if filled:
        rh=h*0.23
        for yy in (y+rh,y+h-rh): ax.plot([x,x+w],[yy,yy],color=ec,lw=1,zorder=4)
        for xx in (x+w/3,x+2*w/3):
            ax.plot([xx,xx],[y+h-rh,y+h],color=ec,lw=1,zorder=4); ax.plot([xx,xx],[y,y+rh],color=ec,lw=1,zorder=4)
        top=[str(ES[a]),str(d),str(EF[a])]; bot=[str(LS[a]),str(SL[a]),str(LF[a])]
        for k in range(3):
            ax.text(x+w/6+k*w/3,y+h-rh/2,top[k],ha="center",va="center",fontsize=10.5,fontweight="bold",color=NAVY,zorder=5)
            col=CORAL if (k==1 and SL[a]==0) else (TEAL if k==1 else NAVY)
            ax.text(x+w/6+k*w/3,y+rh/2,bot[k],ha="center",va="center",fontsize=10.5,fontweight="bold",color=col,zorder=5)
        ax.text(cx,cy,_wrap(f"{a} · {name}",16),ha="center",va="center",fontsize=9,color=INK,zorder=5,linespacing=1.05)
    else:
        ax.text(cx,cy+h*0.28,a,ha="center",va="center",fontsize=13,fontweight="bold",color=ec,zorder=5)
        ax.text(cx,cy-h*0.02,_wrap(name),ha="center",va="center",fontsize=9,color=INK,zorder=5)
        ax.text(cx,cy-h*0.36,f"{d} weeks",ha="center",va="center",fontsize=10,color=NAVY,fontweight="bold",zorder=5)

def _wrap(s,n=15):
    words=s.split(); lines=[]; cur=""
    for wd in words:
        if cur and len(cur)+1+len(wd)>n: lines.append(cur); cur=wd
        else: cur=(cur+" "+wd).strip()
    lines.append(cur); return "\n".join(lines)

POS={"A":(11.5,47),"B":(25,47),"C":(38.5,47),"D":(38.5,83),"E":(54,67),"F":(54,28),"G":(54,2),
     "H":(69.5,47),"I":(69.5,83),"J":(84.5,47)}
def _network(name,ttl,filled,cap,crit_hl):
    fig,ax=plt.subplots(figsize=(14,7.8)); ax.set_xlim(-1,101); ax.set_ylim(-15,100); ax.axis("off")
    w,h=(11.2,21) if filled else (10.5,16)
    crit=set(a for a in ACTS if SL[a]==0) if crit_hl else set()
    # start / finish
    for lab,(cx,cy) in [("START",(2.2,47)),("FINISH",(97.6,47))]:
        ax.add_patch(FancyBboxPatch((cx-2.2,cy-7),4.4,14,boxstyle="round,pad=0.3,rounding_size=1.5",fc=NAVY,ec="none",zorder=3))
        ax.text(cx,cy,lab,ha="center",va="center",fontsize=8.5,color=WHITE,fontweight="bold",rotation=90,zorder=4)
    def edge(p,q,c):
        (x1,y1),(x2,y2)=p,q
        arrow(ax,x1,y1,x2,y2,color=c,lw=2.6 if c==CORAL else 1.5,z=2)
    succ={a:[b for b in ACTS if a in ACTS[b][2]] for a in ACTS}
    edge((4.7,47),(POS["A"][0]-w/2,47),CORAL if crit_hl else GREY)
    edge((POS["J"][0]+w/2,47),(95.1,47),CORAL if crit_hl else GREY)
    for a in ACTS:
        for s in succ[a]:
            (x1,y1),(x2,y2)=POS[a],POS[s]
            c=CORAL if (a in crit and s in crit and ES[s]==EF[a]) else GREY
            sx=x1+w/2; tx=x2-w/2
            sy=y1+(0 if y1==y2 else (h*0.3 if y2>y1 else -h*0.3)); ty=y2+(0 if y1==y2 else (-h*0.3 if y2>y1 else h*0.3))
            edge((sx,sy),(tx,ty),c)
    for a,(cx,cy) in POS.items(): _node(ax,cx,cy,a,w,h,filled,a in crit)
    ax.text(50,97.5,ttl,ha="center",fontsize=14,fontweight="bold",color=NAVY)
    if cap: ax.text(50,-14,cap,ha="center",fontsize=10.5,style="italic",color=GREY)
    save(fig,name)

def s8_network_aon():
    _network("s8_network_aon.png","Network diagram (activity-on-node) — SIS project",False,
             "Each box = one activity; each arrow = 'must finish before'. Two paths can run in parallel (e.g. D beside C; E, F, G together).",False)

# ---------------------------------------------------------------- S9
def s9_node_legend():
    fig,ax=canvas(12,5.6)
    title(ax,"Reading an activity-on-node box (the CPM 'node')")
    def box(x0,y0,w,h,top,mid,bot,ec,mcol):
        ax.add_patch(Rectangle((x0,y0),w,h,fc=WHITE,ec=ec,lw=2.5))
        rh=h*0.27
        for yy in (y0+rh,y0+h-rh): ax.plot([x0,x0+w],[yy,yy],color=ec,lw=1.2)
        for xx in (x0+w/3,x0+2*w/3):
            ax.plot([xx,xx],[y0+h-rh,y0+h],color=ec,lw=1.2); ax.plot([xx,xx],[y0,y0+rh],color=ec,lw=1.2)
        for k in range(3):
            ax.text(x0+w/6+k*w/3,y0+h-rh/2,top[k],ha="center",va="center",fontsize=12,fontweight="bold",color=NAVY)
            ax.text(x0+w/6+k*w/3,y0+rh/2,bot[k],ha="center",va="center",fontsize=12,fontweight="bold",color=mcol if k==1 else NAVY)
        ax.text(x0+w/2,y0+h/2,mid,ha="center",va="center",fontsize=11,color=INK)
    box(6,24,30,52,["ES","Dur","EF"],"Activity ID\n& name",["LS","Slack","LF"],BLUE,TEAL)
    ax.text(21,82,"TEMPLATE",ha="center",fontsize=11,fontweight="bold",color=BLUE)
    ax.text(21,14,"top row ← FORWARD pass\nbottom row ← BACKWARD pass",ha="center",va="center",fontsize=10.5,color=GREY)
    box(64,24,30,52,[str(ES["F"]),"12",str(EF["F"])],"F\nExam, Results &\nPortal dev",[str(LS["F"]),str(SL["F"]),str(LF["F"])],BLUE,TEAL)
    ax.text(79,82,"EXAMPLE — activity F (SIS)",ha="center",fontsize=11,fontweight="bold",color=BLUE)
    ax.text(79,14,f"F can start in week {ES['F']} at the earliest,\nbut may wait until week {LS['F']} → slack {SL['F']}",ha="center",va="center",fontsize=10.5,color=TEAL,fontweight="bold")
    notes=["ES = earliest start","EF = ES + Dur","LF = latest finish","LS = LF − Dur","Slack = LS − ES","Slack 0 → CRITICAL"]
    for k,t in enumerate(notes):
        ax.text(50,72-k*9,t,ha="center",va="center",fontsize=11,color=CORAL if k==5 else NAVY,fontweight="bold")
    save(fig,"s9_node_legend.png")

def s9_cpm_network():
    _network("s9_cpm_network.png","Solved CPM network — SIS project  (critical path in red, 38 weeks)",True,
             "Box: top = ES | Dur | EF, bottom = LS | Slack | LF.  Critical path A → B → C → E → H → J (slack 0).  Slack: D 1 · F 3 · I 3 · G 15.",True)

def s9_gantt_critical():
    dur={a:ACTS[a][1] for a in ACTS}
    _gantt("s9_gantt_critical.png","Critical-path Gantt — red bars have zero slack; hatched = how far a bar may slide",ES,dur,
           crit=[a for a in ACTS if SL[a]==0],slack={a:SL[a] for a in ACTS},show_links=False,
           cap="Delay any RED bar by a week and go-live moves a week. A blue bar can slip up to its hatched slack with no effect on the finish date.")

def s9_whatif_gantt():
    acts2=dict(ACTS); acts2["D"]=(ACTS["D"][0],7,ACTS["D"][2])
    es2,ef2,ls2,lf2,sl2,t2=cpm(acts2)
    assert t2==40 and [a for a in acts2 if sl2[a]==0]==list("ABDEHJ")
    dur={a:acts2[a][1] for a in acts2}
    _gantt("s9_whatif_gantt.png","What if D (UI design & prototype) slips 3 weeks?  4 → 7 weeks",es2,dur,
           crit=[a for a in acts2 if sl2[a]==0],slack={a:sl2[a] for a in acts2},deadline=38,show_links=False,
           cap="D had only 1 week of slack: it absorbs 1 week, the other 2 push E, H and J → go-live week 40. D is now critical; C gains 2 weeks of slack.")

# ---------------------------------------------------------------- S10
def s10_pm_software_workflow():
    fig,ax=canvas(13,5.8)
    title(ax,"Using PM software (ProjectLibre / MS Project / GanttProject) — the 8-step workflow")
    steps=[("1  Project info\n& calendar","start 1 Shrawan,\n5-day weeks,\nDashain holidays",TEAL),
           ("2  Enter tasks\n(the WBS)","indent work\npackages under\nsummary tasks",BLUE),
           ("3  Durations","3, 7, 5, 4, 15…\nweeks (PERT te)",BLUE),
           ("4  Link tasks","predecessors:\nE ← C, D\n(finish-to-start)",BLUE),
           ("5  Resources\n& costs","4 devs, 1 tester,\nrates in NPR",AMBER),
           ("6  Save the\nBASELINE","freeze the\napproved plan",CORAL),
           ("7  Track\nprogress","% complete,\nactual dates\neach week",AMBER),
           ("8  Report","critical path,\nvariance, cost\n→ principal",TEAL)]
    for i,(h,b,c) in enumerate(steps):
        r,k=divmod(i,4); x=3+k*24.5; y=56 if r==0 else 12
        rbox(ax,x,y+17,20,12,h,fc=c,fs=10.5)
        rbox(ax,x,y,20,16,b,fc=WHITE,tc=INK,ec=c,fs=10,bold=False,lw=1.8)
        if k<3: arrow(ax,x+20.3,y+23,x+24.2,y+23,color=GREY,lw=2)
    ax.text(50,48,"steps 1–4 = the plan  ·  5–8 = resources & control  ·  the software CALCULATES ES/EF/LS/LF, slack & critical path",ha="center",fontsize=10.5,color=NAVY,fontweight="bold",style="italic",
            bbox=dict(fc=WHITE,ec="none",pad=1))
    save(fig,"s10_pm_software_workflow.png")

def s10_tracking_gantt():
    # Status date: end of week 20 (Mangsir). C took 6 weeks (1 late); E, F, G started week 16; E only 20 % done.
    ids=list("ABCDEFGHIJ"); n=len(ids)
    base={a:(ES[a],ACTS[a][1]) for a in ids}
    act={"A":(0,3,1.0),"B":(3,7,1.0),"C":(10,6,1.0),"D":(10,4,1.0),"E":(16,16,0.2),"F":(16,12,4/12),"G":(16,6,0.5),
         "H":(32,6,0),"I":(32,3,0),"J":(38,2,0)}
    fig,ax=plt.subplots(figsize=(13,6.8)); xmax=42
    ax.set_xlim(0,xmax+1.5); ax.set_ylim(n+1.3,-0.8)
    for x in range(0,xmax+1,2): ax.axvline(x,color="#EEF1F4",lw=0.8,zorder=0)
    _month_axis(ax,-0.75,xmax)
    for i,a in enumerate(ids):
        s,d=base[a]; ax.barh(i+0.38,d,left=s,height=0.26,color=LGREY,zorder=2)
        s2,d2,pc=act[a]
        ax.barh(i+0.74,d2,left=s2,height=0.34,color=WHITE,ec=BLUE,lw=1.2,zorder=3)
        if pc>0: ax.barh(i+0.74,d2*pc,left=s2,height=0.34,color=BLUE,zorder=4)
        if pc>0: ax.text(s2+d2+0.3,i+0.74,f"{int(round(pc*100))}%",va="center",fontsize=9.5,color=BLUE,fontweight="bold")
    ax.axvline(20,color=CORAL,lw=2.2,zorder=5)
    ax.text(20.3,n+0.85,"STATUS DATE: end of week 20",fontsize=10,color=CORAL,fontweight="bold",va="center")
    ax.axvline(38,color=GREY,lw=1.4,ls="--"); ax.text(37.7,n+0.85,"baseline finish 38",ha="right",va="center",fontsize=9.5,color=GREY,fontweight="bold")
    ax.axvline(40,color=CORAL,lw=1.4,ls="--"); ax.text(40.3,n+0.85,"forecast 40",va="center",fontsize=9.5,color=CORAL,fontweight="bold")
    ax.set_yticks([i+0.56 for i in range(n)]); ax.set_yticklabels([f"{a}  {ACTS[a][0]}" for a in ids],fontsize=10.5)
    ax.set_xticks(range(0,xmax+1,2)); ax.tick_params(axis="x",labelsize=9.5,colors=GREY); ax.tick_params(axis="y",length=0)
    for s in ["top","right","left"]: ax.spines[s].set_visible(False)
    ax.set_xlabel("Weeks from 1 Shrawan 2083",color=GREY,fontsize=10)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=LGREY,label="Baseline (approved plan)"),Patch(fc=WHITE,ec=BLUE,label="Actual / forecast"),
                       Patch(color=BLUE,label="% complete (work done)")],loc="lower left",fontsize=10,frameon=False,ncol=3,bbox_to_anchor=(0,-0.2))
    ax.set_title("Tracking Gantt at week 20 — baseline (grey) vs actual / forecast (blue)",color=NAVY,fontsize=14,fontweight="bold",pad=26)
    fig.tight_layout(); save(fig,"s10_tracking_gantt.png")

if __name__=="__main__":
    for f in [s7_triple_constraint,s7_pm_phases,s8_wbs,s8_sis_gantt,s8_network_aon,
              s9_node_legend,s9_cpm_network,s9_gantt_critical,s9_whatif_gantt,
              s10_pm_software_workflow,s10_tracking_gantt]:
        f()
    print("CPM: T =",T,"critical =","-".join(a for a in ACTS if SL[a]==0),"slack =",{a:SL[a] for a in ACTS if SL[a]})
