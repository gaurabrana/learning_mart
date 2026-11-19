#!/usr/bin/env python3
"""Diagrams for IT242 (fifth) Unit 6 — Design (S28–S35), all on the Model College SIS
(fictional running case, see CASE_BIBLE.md).
Spatial / structural content only: database-design flow, relation anatomy, anomalies, marksheet &
fee-receipt normalization (dependency diagram, 3NF schemas), E-R → relation patterns, the full SIS
relation schema, view merging, file organisations, form vs report, form/report design process,
before/after fee-entry form, table vs charts, interaction methods, form zones, GUI window, and the
exam-form dialogue diagram. Comparisons & example sets are native PPTX tables in the deck (§7A).
Output -> fifth/images/s28_*.png … s35_*.png     Run: /usr/bin/python3 build_unit6_images.py
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch, Circle

OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"images"); os.makedirs(OUT,exist_ok=True)
NAVY="#0C2B4A"; BLUE="#185FA5"; TEAL="#0F6E56"; AMBER="#B07A1E"; CORAL="#993C1D"
GREY="#55606B"; LGREY="#C7CFD6"; PALEB="#E6F1FB"; PALET="#E1F5EE"; PALEA="#FAEEDA"; PALEC="#FAECE7"
WHITE="#FFFFFF"; INK="#1A1A1A"; GREEN="#2E7D32"; RED="#C62828"
plt.rcParams["font.family"]="DejaVu Sans"

def canvas(w=12,h=6.2):
    fig,ax=plt.subplots(figsize=(w,h)); ax.set_xlim(0,100); ax.set_ylim(0,100); ax.axis("off"); return fig,ax
def save(fig,name):
    fig.savefig(os.path.join(OUT,name),dpi=150,bbox_inches="tight",facecolor="white",pad_inches=0.15)
    plt.close(fig); print("wrote",name)
def rbox(ax,x,y,w,h,text,fc=BLUE,tc=WHITE,fs=11,ec="none",bold=True,ha="center"):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=1.5",fc=fc,ec=ec,lw=1.4,mutation_aspect=0.5,zorder=3))
    tx=x+w/2 if ha=="center" else x+1.2
    ax.text(tx,y+h/2,text,ha=ha,va="center",color=tc,fontsize=fs,fontweight="bold" if bold else "normal",zorder=4)
def arrow(ax,x1,y1,x2,y2,color=NAVY,lw=2.0,style="-|>",rad=0.0,ms=16):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle=style,mutation_scale=ms,color=color,lw=lw,zorder=2,
                                 connectionstyle=f"arc3,rad={rad}"))
def title(ax,t,y=97,fs=15): ax.text(50,y,t,ha="center",va="center",color=NAVY,fontsize=fs,fontweight="bold")
def caption(ax,text,y=1,fs=11.5): ax.text(50,y,text,ha="center",va="center",fontsize=fs,style="italic",color=GREY)
def badge(ax,x,y,n,color=RED,r=1.7,fs=10.5):
    W,H=ax.figure.get_size_inches()
    ax.add_patch(matplotlib.patches.Ellipse((x,y),2*r,2*r*W/H,fc=color,ec="white",lw=1.2,zorder=6))
    ax.text(x,y,str(n),ha="center",va="center",color="white",fontsize=fs,fontweight="bold",zorder=7)

# ---------- relation strip:  NAME | attr | attr …  (PK = teal + underlined, FK = amber + "→ TARGET")
def relation(ax,fig,x,y,name,attrs,h=6.0,fs=11,namew=None,cw=None):
    """attrs: list of (label,kind[,target]) kind in pk|fk|pkfk|plain. Returns right edge x."""
    W,H=fig.get_size_inches()
    cw=cw or 0.72*fs/72*100/W           # data units per character
    nw=namew or (len(name)*cw*1.22+3.0)
    ax.add_patch(Rectangle((x,y),nw,h,fc=NAVY,ec=NAVY,zorder=3))
    ax.text(x+nw/2,y+h/2,name,ha="center",va="center",color=WHITE,fontsize=fs,fontweight="bold",zorder=4)
    cx=x+nw
    for a in attrs:
        lab,kind=a[0],a[1]; tgt=a[2] if len(a)>2 else ""
        lines=[lab]+([f"→ {tgt}"] if tgt else [])
        w=max(len(l)*(1.08 if kind in ("pk","pkfk") else 1.03) for l in lines)*cw+3.0
        fc={"pk":PALET,"fk":PALEA,"pkfk":PALET,"plain":WHITE}[kind]
        ax.add_patch(Rectangle((cx,y),w,h,fc=fc,ec=GREY,lw=1.0,zorder=3))
        bold=kind in ("pk","pkfk")
        col=TEAL if bold else (AMBER if kind=="fk" else INK)
        if tgt:
            ax.text(cx+w/2,y+h*0.70,lab,ha="center",va="center",fontsize=fs,color=col,fontweight="bold" if bold else "normal",
                    style="italic" if kind=="fk" else "normal",zorder=4)
            ax.text(cx+w/2,y+h*0.22,"→ "+tgt,ha="center",va="center",fontsize=fs-2.5,color=AMBER,zorder=4)
            uy=y+h*0.70-fs*0.52/72*100/H
        else:
            ax.text(cx+w/2,y+h/2,lab,ha="center",va="center",fontsize=fs,color=col,fontweight="bold" if bold else "normal",
                    style="italic" if kind=="fk" else "normal",zorder=4)
            uy=y+h/2-fs*0.62/72*100/H
        if bold:
            tw=len(lab)*cw*0.88
            ax.plot([cx+w/2-tw/2,cx+w/2+tw/2],[uy,uy],color=TEAL,lw=1.4,zorder=5)
        cx+=w
    return cx
def legend_keys(ax,x,y,fs=10.5):
    """PK cells teal; FK cells amber; a teal cell with '→ X' is both PK and FK."""
    ax.add_patch(Rectangle((x,y),3,2.6,fc=PALET,ec=GREY)); ax.text(x+4,y+1.3,"primary key (bold, underlined)",va="center",fontsize=fs,color=TEAL,fontweight="bold")
    ax.add_patch(Rectangle((x+40,y),3,2.6,fc=PALEA,ec=GREY)); ax.text(x+44,y+1.3,"foreign key (italic, → table it points to)",va="center",fontsize=fs,color=AMBER,style="italic")

def grid_table(ax,x,y,colw,rowh,header,rows,fs=10.5,hl=None,hfc=NAVY):
    """Simple drawn table; y = top. hl = {(r,c): colour} cell highlights (r from 0 = first data row)."""
    hl=hl or {}
    cx=x
    for j,hd in enumerate(header):
        ax.add_patch(Rectangle((cx,y-rowh),colw[j],rowh,fc=hfc,ec=WHITE,lw=1,zorder=3))
        ax.text(cx+colw[j]/2,y-rowh/2,hd,ha="center",va="center",color=WHITE,fontsize=fs,fontweight="bold",zorder=4)
        cx+=colw[j]
    for i,r in enumerate(rows):
        cx=x; yy=y-rowh*(i+2)
        for j,v in enumerate(r):
            fc=hl.get((i,j),WHITE if i%2==0 else "#EEF3F8")
            ax.add_patch(Rectangle((cx,yy),colw[j],rowh,fc=fc,ec=LGREY,lw=0.8,zorder=3))
            ax.text(cx+colw[j]/2,yy+rowh/2,v,ha="center",va="center",color=INK,fontsize=fs,zorder=4)
            cx+=colw[j]

# ---------- UI mock helpers
def window(ax,x,y,w,h,ttl,bar=NAVY):
    ax.add_patch(Rectangle((x,y),w,h,fc=WHITE,ec=GREY,lw=1.5,zorder=1))
    ax.add_patch(Rectangle((x,y+h-5),w,5,fc=bar,ec=bar,zorder=2))
    ax.text(x+1.5,y+h-2.5,ttl,va="center",color=WHITE,fontsize=11,fontweight="bold",zorder=3)
def field(ax,x,y,label,value,lw=16,fw=18,fs=10.5,h=4.2,fc=WHITE,vc=INK,ro=False,align="left"):
    ax.text(x,y+h/2,label,va="center",ha="left",fontsize=fs,color=INK,zorder=3)
    ax.add_patch(Rectangle((x+lw,y),fw,h,fc=("#EDEFF2" if ro else fc),ec=GREY,lw=1,zorder=3))
    if align=="right": ax.text(x+lw+fw-0.8,y+h/2,value,va="center",ha="right",fontsize=fs,color=vc,zorder=4)
    else: ax.text(x+lw+0.8,y+h/2,value,va="center",ha="left",fontsize=fs,color=vc,zorder=4)
def button(ax,x,y,w,h,text,fc=BLUE,tc=WHITE,fs=10.5,ec="none"):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.01,rounding_size=0.8",fc=fc,ec=ec,lw=1.2,mutation_aspect=0.5,zorder=3))
    ax.text(x+w/2,y+h/2,text,ha="center",va="center",color=tc,fontsize=fs,fontweight="bold",zorder=4)

# ================================================================ S28
def s28_db_design_flow():
    fig,ax=canvas(12,5.4)
    title(ax,"Database design for the SIS: from the E-R model to a working MySQL database")
    steps=[("CONCEPTUAL\nE-R diagram\n(Unit 5: entities,\nrelationships)",TEAL),
           ("LOGICAL\nrelations + keys,\nnormalized to 3NF\n(S28–S31)",BLUE),
           ("PHYSICAL\ndata types, indexes,\nfile organisation,\nbackup (S31)",AMBER),
           ("BUILT DATABASE\nMySQL tables\nused by the\nLaravel SIS app",NAVY)]
    for i,(t,c) in enumerate(steps):
        x=3+i*25; rbox(ax,x,30,20,34,t,fc=c,fs=11.5)
        if i<3: arrow(ax,x+20.3,47,x+24.7,47,color=GREY,lw=2.4)
    rbox(ax,21,74,40,12,"User views: forms & reports\n(admission form, fee receipt, marksheet)",fc=PALEB,tc=NAVY,ec=BLUE,fs=11)
    arrow(ax,41,73.5,38,64.5,color=BLUE,lw=2)
    ax.text(64,80,"each view is normalized,\nthen all views are MERGED (S31)",fontsize=10.5,color=BLUE,style="italic",va="center")
    for i,q in enumerate(["What things & links?","Which tables, which keys?","How stored & how fast?","Runs on the server"]):
        ax.text(13+i*25,24,q,ha="center",fontsize=11,color=GREY,style="italic")
    caption(ax,"Logical design is independent of any DBMS; physical design is where MySQL, disks and speed come in.",y=12,fs=12)
    save(fig,"s28_db_design_flow.png")

def s28_relation_anatomy():
    fig,ax=canvas(12,5.6)
    title(ax,"Anatomy of a relation — the SIS STUDENT table")
    header=["student_id","name","dob","phone","programme_code"]
    rows=[["MC1001","Sita Gurung","2004-02-11","9846012345","BIM"],
          ["MC1002","Ram Thapa","2003-11-30","9806554321","BIM"],
          ["MC1103","Anu Poudel","2004-07-05","9825112233","BBA"],
          ["MC1210","Bikash KC","2002-09-19","9817665544","BBS"]]
    colw=[13,15,12.5,13,18]
    grid_table(ax,8,80,colw,7.5,header,rows,fs=11.5,hl={(1,c):"#FFF3C4" for c in range(5)})
    ax.text(8,82.5,"relation name: STUDENT",fontsize=12,color=NAVY,fontweight="bold")
    # callouts
    ax.add_patch(Rectangle((8,42.5),13,37.5,fill=False,ec=TEAL,lw=2.6,zorder=5))
    ax.text(14.5,37.5,"PRIMARY KEY\nunique, never null",ha="center",va="top",fontsize=11,color=TEAL,fontweight="bold")
    ax.add_patch(Rectangle((61.5,42.5),18,37.5,fill=False,ec=AMBER,lw=2.6,zorder=5))
    ax.text(70.5,37.5,"FOREIGN KEY\nmust match a\nPROGRAMME row",ha="center",va="top",fontsize=11,color=AMBER,fontweight="bold")
    arrow(ax,81,61,87,61,color=GREY,lw=1.6)
    ax.text(88,61,"one ROW\n= one tuple\n= one student",va="center",fontsize=11,color=INK)
    arrow(ax,35.5,86,35.5,81,color=GREY,lw=1.6)
    ax.text(37,88,"one COLUMN = one attribute (named, one domain)",fontsize=11,color=INK,va="center")
    ax.text(42,13,"Every cell holds ONE value (atomic).  Row order and column order do not matter.\nNo two rows are identical — the primary key guarantees it.",
            ha="center",va="center",fontsize=11.5,color=NAVY)
    save(fig,"s28_relation_anatomy.png")

def s28_anomalies():
    fig,ax=canvas(12.5,6.4)
    title(ax,"A badly structured relation: STUDENT_FEE stores two topics in one table",y=97)
    header=["student_id","name","prog_code","programme_name","invoice_no","amount"]
    rows=[["MC1001","Sita Gurung","BIM","Bachelor of Info. Mgmt","INV-501","32,000"],
          ["MC1001","Sita Gurung","BIM","Bachelor of Info. Mgmt","INV-622","30,000"],
          ["MC1002","Ram Thapa","BIM","Bachelor of Info Mgt","INV-502","32,000"],
          ["MC1103","Anu Poudel","BBA","Bachelor of Business Admin","INV-540","35,000"],
          ["MC1210","Bikash KC","BBS","Bachelor of Business Studies","INV-560","18,000"]]
    colw=[11,13,9.5,23,11,9.5]
    hl={(0,1):PALEA,(1,1):PALEA,(0,3):PALEA,(1,3):PALEA,(2,3):PALEC,(4,2):"#F6D5CB",(4,3):"#F6D5CB",(4,0):"#F6D5CB"}
    grid_table(ax,2,90,colw,7,header,rows,fs=10.8,hl=hl)
    bx=[("UPDATE anomaly","Programme name is copied in every\nrow. Someone types 'Info Mgt' in\nrow 3 only → two spellings; the\ndata now contradicts itself.",CORAL,PALEC),
        ("DELETION anomaly","Bikash is the only BBS row.\nDelete his invoice → we also\nlose the fact that BBS exists.",CORAL,"#F6D5CB"),
        ("INSERTION anomaly","College starts BCA. We cannot\nstore 'BCA' until a BCA student\nis invoiced (invoice_no is part\nof the key — cannot be null).",AMBER,PALEA)]
    for i,(h,t,c,fc) in enumerate(bx):
        x=2+i*33
        ax.add_patch(FancyBboxPatch((x,4),31,38,boxstyle="round,pad=0.01,rounding_size=1.2",fc=fc,ec=c,lw=1.6,mutation_aspect=0.5))
        ax.text(x+15.5,37,h,ha="center",va="center",fontsize=12.5,color=c,fontweight="bold")
        ax.text(x+15.5,20,t,ha="center",va="center",fontsize=11,color=INK)
    ax.text(80,82,"Sita's name & programme\nrepeat for every invoice\n= REDUNDANCY",fontsize=11,color=AMBER,fontweight="bold",va="center")
    save(fig,"s28_anomalies.png")

# ================================================================ S29
def s29_marksheet_unf():
    fig,ax=canvas(12,6.0)
    title(ax,"The user view: a Semester-5 marksheet (UNNORMALIZED — one form, many courses)")
    ax.add_patch(Rectangle((8,6),58,84,fc="#FFFDF6",ec=GREY,lw=1.5))
    ax.text(37,85,"MODEL COLLEGE, POKHARA",ha="center",fontsize=12.5,fontweight="bold",color=NAVY)
    ax.text(37,79.5,"Marksheet — Semester 5 (2083)",ha="center",fontsize=11.5,color=NAVY)
    info=[("Student ID:","MC1001"),("Name:","Sita Gurung"),("Programme:","BIM — Bachelor of Information Mgmt")]
    for i,(a,b) in enumerate(info):
        ax.text(11,72-i*5.5,a,fontsize=11,color=INK,fontweight="bold"); ax.text(25,72-i*5.5,b,fontsize=11,color=INK)
    grid_table(ax,11,52,[11,21,8,9.5],6,["course","title","credit","marks"],
               [["IT242","Software Design & Dev.","3","78"],["IT244","Web Technology","3","84"],
                ["MGT241","Business Research","3","69"],["ACC240","Cost Accounting","3","72"]],fs=10.8,hfc=GREY)
    ax.text(11,11,"Total credits: 12          Percentage: 75.75 %",fontsize=11,color=INK,fontweight="bold")
    ax.add_patch(FancyBboxPatch((10.5,15.5),50.5,31,boxstyle="round,pad=0.01,rounding_size=1",fill=False,ec=CORAL,lw=2.4,ls="--",mutation_aspect=0.5))
    ax.text(70,62,"Written as one record:",fontsize=12,color=NAVY,fontweight="bold")
    ax.text(70,49,"MARKSHEET(student_id,\n   name, programme_code,\n   programme_name,\n   {course_code, title,\n    credit, marks} )",fontsize=11.5,color=INK,family="DejaVu Sans Mono",va="center")
    ax.text(70,30,"{ … } = REPEATING GROUP:\none student, MANY courses\n→ violates 1NF",fontsize=11.5,color=CORAL,fontweight="bold",va="center")
    ax.text(70,15,"Totals & percentage are\nCALCULATED → not stored",fontsize=11,color=AMBER,fontweight="bold",va="center")
    save(fig,"s29_marksheet_unf.png")

def s29_fd_diagram():
    fig,ax=canvas(12.8,6.0)
    title(ax,"1NF relation MARKS_1NF — its functional dependencies (key = student_id + course_code)")
    cols=[("student_id","pk"),("course_code","pk"),("name","p"),("prog_code","p"),("prog_name","p"),("title","p"),("credit","p"),("marks","p")]
    xs=[]; x=3; w=11.6
    for i,(c,k) in enumerate(cols):
        fc=PALET if k=="pk" else WHITE
        ax.add_patch(Rectangle((x,52),w,9,fc=fc,ec=NAVY,lw=1.3,zorder=3))
        ax.text(x+w/2,56.5,c,ha="center",va="center",fontsize=11,color=TEAL if k=="pk" else INK,fontweight="bold" if k=="pk" else "normal",zorder=4)
        if k=="pk": ax.plot([x+1.5,x+w-1.5],[54.2,54.2],color=TEAL,lw=1.3,zorder=5)
        xs.append(x+w/2); x+=w+0.4
    # full dependency (both keys -> marks) above
    ax.plot([xs[0],xs[0],xs[7]],[61,80,80],color=TEAL,lw=2); ax.plot([xs[1],xs[1]],[61,80],color=TEAL,lw=2)
    arrow(ax,xs[7],80,xs[7],61.3,color=TEAL,lw=2)
    ax.text(50,84,"FULL dependency:  student_id + course_code → marks   (needs the WHOLE key — keep)",ha="center",fontsize=11.5,color=TEAL,fontweight="bold")
    # partial: student_id -> name, prog_code, prog_name
    ax.plot([xs[0],xs[0]],[52,40],color=CORAL,lw=2); ax.plot([xs[0],xs[4]],[40,40],color=CORAL,lw=2)
    for k in (2,3,4): arrow(ax,xs[k],40,xs[k],51.7,color=CORAL,lw=2)
    ax.text(xs[0]-1,36.5,"PARTIAL:  student_id → name, prog_code, prog_name (only PART of the key)",fontsize=11,color=CORAL,fontweight="bold")
    # partial: course_code -> title, credit
    ax.plot([xs[1],xs[1]],[52,28],color=AMBER,lw=2); ax.plot([xs[1],xs[6]],[28,28],color=AMBER,lw=2)
    for k in (5,6): arrow(ax,xs[k],28,xs[k],51.7,color=AMBER,lw=2)
    ax.text(xs[1]-1,24.5,"PARTIAL:  course_code → title, credit",fontsize=11,color=AMBER,fontweight="bold")
    # transitive prog_code -> prog_name (curved above)
    arrow(ax,xs[3],61.3,xs[4],61.3,color=BLUE,lw=2.2,rad=-0.9)
    ax.text(xs[4]+7,70,"TRANSITIVE:  prog_code → prog_name",ha="left",fontsize=10.5,color=BLUE,fontweight="bold")
    caption(ax,"2NF removes the two PARTIAL dependencies (orange, amber); 3NF removes the TRANSITIVE one (blue).",y=12,fs=12)
    save(fig,"s29_fd_diagram.png")

def s29_nf_ladder():
    fig,ax=canvas(12.5,5.6)
    title(ax,"The normalization ladder — each step removes ONE kind of problem")
    st=[("UNNORMALIZED","repeating group\n{course, marks…}\ninside one record",GREY),
        ("1NF","atomic values,\nno repeating groups;\nkey = student_id+course",TEAL),
        ("2NF","1NF + NO partial\ndependency on part\nof a composite key",BLUE),
        ("3NF","2NF + NO transitive\ndependency between\nnon-key attributes",NAVY)]
    for i,(h,t,c) in enumerate(st):
        x=3+i*24; y=10+i*16
        ax.add_patch(Rectangle((x,y),22,20,fc=c,ec="none"))
        ax.text(x+11,y+15.5,h,ha="center",va="center",color=WHITE,fontsize=13,fontweight="bold")
        ax.text(x+11,y+7,t,ha="center",va="center",color=WHITE,fontsize=10.3)
        if i<3:
            arrow(ax,x+16,y+21,x+26,y+26,color=AMBER,lw=2.2)
    acts=["flatten: one row per\nstudent per course","split off what depends on\nstudent_id / course_code only","split off\nprog_code → prog_name"]
    for i,a in enumerate(acts):
        ax.text(13+i*24,40+i*16,a,ha="center",va="bottom",fontsize=10.5,color=AMBER,fontweight="bold")
    ax.text(3,88,"Memory hook:  the key, the WHOLE key,\nand NOTHING BUT the key.",fontsize=12.5,color=NAVY,fontweight="bold",va="center")
    save(fig,"s29_nf_ladder.png")

def s29_marksheet_3nf():
    fig,ax=canvas(12,5.0)
    title(ax,"Marksheet normalized to 3NF — four relations, each about ONE thing")
    relation(ax,fig,6,74,"STUDENT",[("student_id","pk"),("name","plain"),("programme_code","fk","PROGRAMME")],h=8)
    relation(ax,fig,6,58,"PROGRAMME",[("programme_code","pk"),("programme_name","plain")],h=8)
    relation(ax,fig,6,42,"COURSE",[("course_code","pk"),("title","plain"),("credit","plain")],h=8)
    relation(ax,fig,6,26,"MARKS",[("student_id","pkfk"),("course_code","pkfk"),("marks","plain")],h=8)
    ax.text(70,78,"from the PARTIAL\nstudent_id → …",fontsize=11,color=CORAL,va="center")
    ax.text(70,62,"from the TRANSITIVE\nprog_code → prog_name",fontsize=11,color=BLUE,va="center")
    ax.text(70,46,"from the PARTIAL\ncourse_code → …",fontsize=11,color=AMBER,va="center")
    ax.text(70,30,"the FULL dependency\nstays with the whole key",fontsize=11,color=TEAL,va="center")
    legend_keys(ax,6,12)
    save(fig,"s29_marksheet_3nf.png")

def s29_fee_receipt():
    fig,ax=canvas(12,6.0)
    title(ax,"Solved problem 2 — the fee receipt the accountant prints (unnormalized)")
    ax.add_patch(Rectangle((6,5),54,85,fc="#FFFDF6",ec=GREY,lw=1.5))
    ax.text(33,85,"MODEL COLLEGE — FEE RECEIPT",ha="center",fontsize=12,fontweight="bold",color=NAVY)
    left=[("Receipt no:","R-8841"),("Date (BS):","2083-08-04"),("Student:","MC1001  Sita Gurung"),("Programme:","BIM — Bachelor of Info. Mgmt"),("Paid by:","eSewa")]
    for i,(a,b) in enumerate(left):
        ax.text(9,78-i*5.3,a,fontsize=10.8,color=INK,fontweight="bold"); ax.text(22,78-i*5.3,b,fontsize=10.8,color=INK)
    grid_table(ax,9,50,[11,21,14],6,["head","fee head","amount"],
               [["TUI","Tuition fee","28,000"],["EXM","Exam fee","1,650"],["LAT","Late fee","350"]],fs=10.8,hfc=GREY)
    ax.text(9,17,"TOTAL   NPR 30,000",fontsize=11.5,fontweight="bold",color=INK)
    ax.add_patch(FancyBboxPatch((8.6,21.5),46.8,23,boxstyle="round,pad=0.01,rounding_size=1",fill=False,ec=CORAL,lw=2.3,ls="--",mutation_aspect=0.5))
    ax.text(64,70,"As one record:",fontsize=12,color=NAVY,fontweight="bold")
    ax.text(64,55,"RECEIPT(receipt_no, date_bs,\n  student_id, student_name,\n  programme_code,\n  programme_name, method,\n  {fee_head_code, head_name,\n   amount}, total)",
            fontsize=11,color=INK,family="DejaVu Sans Mono",va="center")
    ax.text(64,30,"{…} repeating group (many fee\nheads per receipt) → not 1NF",fontsize=11.5,color=CORAL,fontweight="bold",va="center")
    ax.text(64,16,"total is calculated (sum)\n→ do not store it",fontsize=11.5,color=AMBER,fontweight="bold",va="center")
    save(fig,"s29_fee_receipt.png")

def s29_receipt_3nf():
    fig,ax=canvas(12,5.2)
    title(ax,"Fee receipt normalized to 3NF")
    relation(ax,fig,4,78,"RECEIPT",[("receipt_no","pk"),("date_bs","plain"),("method","plain"),("student_id","fk","STUDENT")],h=8)
    relation(ax,fig,4,63,"RECEIPT_LINE",[("receipt_no","pkfk"),("fee_head_code","pkfk"),("amount","plain")],h=8)
    relation(ax,fig,4,48,"FEE_HEAD",[("fee_head_code","pk"),("head_name","plain")],h=8)
    relation(ax,fig,4,33,"STUDENT",[("student_id","pk"),("student_name","plain"),("programme_code","fk","PROGRAMME")],h=8)
    relation(ax,fig,4,18,"PROGRAMME",[("programme_code","pk"),("programme_name","plain")],h=8)
    ax.text(76,82,"partial: receipt_no → …",fontsize=11,color=CORAL,va="center")
    ax.text(76,67,"full: both keys → amount",fontsize=11,color=TEAL,va="center")
    ax.text(76,52,"partial: fee_head_code → …",fontsize=11,color=AMBER,va="center")
    ax.text(76,37,"transitive: receipt_no →\nstudent_id → name",fontsize=11,color=BLUE,va="center")
    ax.text(76,22,"transitive: prog_code →\nprogramme_name",fontsize=11,color=BLUE,va="center")
    legend_keys(ax,4,6)
    save(fig,"s29_receipt_3nf.png")

# ================================================================ S30
def ent(ax,x,y,w,h,name,fc=BLUE,fs=11,double=False):
    if double: ax.add_patch(Rectangle((x-0.8,y-1.2),w+1.6,h+2.4,fill=False,ec=fc,lw=1.4,zorder=2))
    ax.add_patch(Rectangle((x,y),w,h,fc=fc,ec=fc,zorder=3))
    ax.text(x+w/2,y+h/2,name,ha="center",va="center",color=WHITE,fontsize=fs,fontweight="bold",zorder=4)
def rel(ax,x,y,w,h,name,fs=10,fc=PALEA,ec=AMBER):
    ax.add_patch(plt.Polygon([(x,y+h/2),(x+w/2,y+h),(x+w,y+h/2),(x+w/2,y)],fc=fc,ec=ec,lw=1.5,zorder=3))
    ax.text(x+w/2,y+h/2,name,ha="center",va="center",fontsize=fs,color=INK,fontweight="bold",zorder=4)
def line(ax,x1,y1,x2,y2,c=GREY,lw=1.6): ax.plot([x1,x2],[y1,y2],color=c,lw=lw,zorder=2)
def lab(ax,x,y,t,c=NAVY,fs=11): ax.text(x,y,t,ha="center",va="center",fontsize=fs,color=c,fontweight="bold",zorder=5)

def s30_sis_er():
    fig,ax=canvas(13,7.2)
    title(ax,"The SIS E-R model we start from (the Unit 5 model, simplified)",y=98)
    W=16; H=7
    ent(ax,30,82,W,H,"PROGRAMME"); ent(ax,66,82,W,H,"TEACHER")
    ent(ax,30,52,W,H,"STUDENT"); ent(ax,66,52,W,H,"COURSE")
    ent(ax,76,20,18,H,"EXAM_TYPE")
    ent(ax,2,38,W,H,"GUARDIAN"); ent(ax,2,20,W,H,"EXAM_FORM")
    ent(ax,22,6,18,H,"FEE_INVOICE"); ent(ax,50,6,16,H,"PAYMENT")
    # coordinates 1:1
    line(ax,46,85.5,66,85.5); lab(ax,48,88,"1",fs=10); lab(ax,64,88,"1",fs=10)
    ax.text(56,88.5,"coordinates",ha="center",fontsize=9.5,color=GREY)
    # enrols STUDENT 1:N, offers COURSE 1:N, teaches COURSE 1:N
    line(ax,38,82,38,59); lab(ax,40,79.5,"1",fs=10); lab(ax,40,61.5,"N",fs=10)
    line(ax,44,82,68,59); lab(ax,47,78.5,"1",fs=10); lab(ax,64.5,62,"N",fs=10); ax.text(57,73,"offers",fontsize=9.5,color=GREY)
    line(ax,74,82,74,59); lab(ax,76,79.5,"1",fs=10); lab(ax,76,61.5,"N",fs=10); ax.text(75.5,71,"teaches",fontsize=9.5,color=GREY)
    ax.text(26,71,"enrols\n(programme)",fontsize=9.5,color=GREY,ha="center")
    # ENROLMENT M:N
    rel(ax,47,50,18,11,"ENROLMENT\n{semester, year}",fs=8.6); line(ax,46,55.5,47,55.5); line(ax,65,55.5,66,55.5)
    lab(ax,46.5,59,"M",fs=10); lab(ax,65.5,59,"N",fs=10)
    # PREREQUISITE unary M:N
    rel(ax,86,50,13,11,"prereq\n{min_grade}",fs=8.6); line(ax,82,57.5,86,55.5); line(ax,82,53.5,86,55.5)
    lab(ax,84,60,"M",fs=10); lab(ax,84,51,"N",fs=10)
    # MARKS ternary
    rel(ax,47,27,18,12,"MARKS\n{marks}",fs=9.5)
    line(ax,40,52,52,37.5); line(ax,72,52,60,37.5); line(ax,65,33,76,25)
    ax.text(57,23,"ternary: STUDENT + COURSE + EXAM_TYPE",ha="center",fontsize=9.5,color=AMBER)
    # STUDENT has GUARDIAN, EXAM_FORM, FEE_INVOICE
    line(ax,30,54,18,42); lab(ax,28,51,"1",fs=10); lab(ax,20,45.5,"N",fs=10); ax.text(22,49,"has",fontsize=9.5,color=GREY)
    line(ax,31,52,18,27); lab(ax,25,40,"1",fs=10); lab(ax,20,29.5,"N",fs=10)
    line(ax,35,52,31,13); lab(ax,36,48,"1",fs=10); lab(ax,33.5,16,"N",fs=10)
    line(ax,40,9.5,50,9.5); lab(ax,42,12,"1",fs=10); lab(ax,48,12,"N",fs=10)
    ax.text(70,9.5,"Boxes = entities · diamonds = relationships\n{ } = attributes · 1 / N / M = cardinality",fontsize=9.6,color=GREY,va="center")
    save(fig,"s30_sis_er.png")

def s30_patterns_a():
    fig,ax=canvas(12.5,6.0)
    title(ax,"Mapping rules 1 & 2 — a 1:N relationship and an M:N relationship")
    ax.text(25,88,"(a) 1 : N   PROGRAMME offers STUDENT",ha="center",fontsize=12.5,color=NAVY,fontweight="bold")
    ent(ax,3,70,16,8,"PROGRAMME",fs=10.5); rel(ax,21,69,10,10,"offers",fs=9.5); ent(ax,33,70,15,8,"STUDENT",fs=10.5)
    line(ax,19,74,21,74); line(ax,31,74,33,74); lab(ax,20,77,"1"); lab(ax,32,77,"N")
    arrow(ax,25,66,25,58,color=GREY,lw=2)
    ax.text(25,55,"Put the 1-side's key into the N-side as a FOREIGN KEY",ha="center",fontsize=10.5,color=TEAL,fontweight="bold")
    relation(ax,fig,2,42,"PROGRAMME",[("programme_code","pk"),("name","plain"),("years","plain")],h=7,fs=10)
    relation(ax,fig,2,30,"STUDENT",[("student_id","pk"),("name","plain"),("programme_code","fk","PROGRAMME")],h=7,fs=10)
    ax.plot([51,51],[8,92],color=LGREY,ls="--",lw=1.2)
    ax.text(76,88,"(b) M : N   STUDENT enrols in COURSE",ha="center",fontsize=12.5,color=NAVY,fontweight="bold")
    ent(ax,54,70,14,8,"STUDENT",fs=10.5); rel(ax,70,68,13,12,"ENROLMENT",fs=8.8); ent(ax,85,70,13,8,"COURSE",fs=10.5)
    line(ax,68,74,70,74); line(ax,83,74,85,74); lab(ax,69,77,"M"); lab(ax,84,77,"N")
    ax.text(76.5,64,"{semester, year}",ha="center",fontsize=9.5,color=GREY)
    arrow(ax,76,62.5,76,59.5,color=GREY,lw=2)
    ax.text(76,54,"Make a NEW (associative) relation;\nits key = both entity keys (+ year)",ha="center",fontsize=10.5,color=TEAL,fontweight="bold")
    relation(ax,fig,53,36,"ENROLMENT",[("student_id","pkfk"),("course_code","pkfk"),("year","pk"),("semester","plain")],h=7,fs=8.8)
    ax.text(53,30,"student_id → STUDENT,  course_code → COURSE",fontsize=10,color=AMBER)
    ax.text(53,22,"year is in the key so a back-paper student can\nre-enrol in the same course in a later year.",fontsize=10,color=GREY,va="center")
    legend_keys(ax,2,8,fs=10)
    save(fig,"s30_patterns_a.png")

def s30_patterns_b():
    fig,ax=canvas(12.5,6.2)
    title(ax,"Mapping rules 3 & 4 — a multivalued attribute and a supertype/subtype")
    ax.text(22,88,"(c) if GUARDIAN had many {phone}s",ha="center",fontsize=12.5,color=NAVY,fontweight="bold")
    ent(ax,8,70,17,8,"GUARDIAN",fs=10.5)
    ax.add_patch(matplotlib.patches.Ellipse((38,74),13,6.5,fc=WHITE,ec=BLUE,lw=1.4,zorder=3))
    ax.add_patch(matplotlib.patches.Ellipse((38,74),14.6,8,fill=False,ec=BLUE,lw=1.2,zorder=3))
    ax.text(38,74,"phone",ha="center",va="center",fontsize=10,zorder=4); line(ax,25,74,30.7,74)
    arrow(ax,22,67,22,61,color=GREY,lw=2)
    ax.text(22,55,"Move the multivalued attribute\nto a NEW relation: key = owner's key + the value",ha="center",fontsize=10.5,color=TEAL,fontweight="bold")
    relation(ax,fig,3,38,"GUARDIAN",[("guardian_id","pk"),("name","plain")],h=7,fs=10)
    relation(ax,fig,3,26,"GUARDIAN_PHONE",[("guardian_id","pkfk"),("phone","pk")],h=7,fs=10)
    ax.text(3,19,"Father with 2 mobiles = 2 rows (no 'phone2').",fontsize=10,color=GREY)
    ax.plot([44,44],[12,92],color=LGREY,ls="--",lw=1.2)
    ax.text(72,88,"(d) illustration: PERSON → STUDENT / TEACHER / STAFF",ha="center",fontsize=12.5,color=NAVY,fontweight="bold")
    ent(ax,64,76,16,7,"PERSON",fc=NAVY,fs=10.5); ent(ax,47,62,14,7,"STUDENT",fs=10); ent(ax,65,62,14,7,"TEACHER",fs=10); ent(ax,83,62,13,7,"STAFF",fs=10)
    line(ax,72,76,54,69); line(ax,72,76,72,69); line(ax,72,76,89.5,69)
    arrow(ax,72,59,72,55,color=GREY,lw=2)
    ax.text(72,50.5,"One relation for the supertype + one per subtype;\nsubtype key = supertype key (also an FK)",ha="center",fontsize=10.5,color=TEAL,fontweight="bold")
    relation(ax,fig,46,33,"PERSON",[("person_id","pk"),("name","plain"),("phone","plain"),("address","plain"),("person_type","plain")],h=7,fs=9.6)
    relation(ax,fig,46,22,"STUDENT",[("student_id","pkfk"),("dob","plain"),("programme_code","fk","PROGRAMME")],h=7,fs=9.6)
    relation(ax,fig,46,11,"TEACHER",[("teacher_id","pkfk"),("department","plain")],h=7,fs=9.6)
    ax.text(80,14.5,"(STAFF likewise)",fontsize=9.6,color=GREY,va="center")
    legend_keys(ax,3,6,fs=10)
    save(fig,"s30_patterns_b.png")

def _schema(fig,ax,items,top=86,step=11.2,fs=10.5,x=2):
    for i,(n,a) in enumerate(items): relation(ax,fig,x,top-i*step,n,a,h=8,fs=fs,namew=17)

def s30_sis_schema_a():
    fig,ax=canvas(13,6.0)
    title(ax,"Final SIS relational schema (1/2) — programmes, people, courses",y=98)
    _schema(fig,ax,[("PROGRAMME",[("programme_code","pk"),("name","plain"),("years","plain"),("coordinator_id","fk","TEACHER")]),
        ("TEACHER",[("teacher_id","pk"),("name","plain"),("department","plain")]),
        ("STUDENT",[("student_id","pk"),("name","plain"),("dob","plain"),("phone","plain"),("address","plain"),("programme_code","fk","PROGRAMME")]),
        ("GUARDIAN",[("guardian_id","pk"),("name","plain"),("phone","plain"),("relation","plain"),("student_id","fk","STUDENT")]),
        ("COURSE",[("course_code","pk"),("title","plain"),("credit","plain"),("semester","plain"),("programme_code","fk","PROGRAMME"),("teacher_id","fk","TEACHER")]),
        ("PREREQUISITE",[("course_code","pkfk","COURSE"),("prereq_code","pkfk","COURSE"),("min_grade","plain")])],step=12.5,fs=10)
    ax.text(2,9,"coordinator_id: optional (NULL allowed) and UNIQUE — that is how a 1:1 is enforced.  PREREQUISITE: both keys point to COURSE (unary M:N).",fontsize=10.2,color=GREY)
    legend_keys(ax,2,1,fs=10.5)
    save(fig,"s30_sis_schema_a.png")

def s30_sis_schema_b():
    fig,ax=canvas(13,6.0)
    title(ax,"Final SIS relational schema (2/2) — enrolment, marks, fees, exam forms",y=98)
    _schema(fig,ax,[("ENROLMENT",[("student_id","pkfk","STUDENT"),("course_code","pkfk","COURSE"),("year","pk"),("semester","plain")]),
        ("EXAM_TYPE",[("exam_type","pk"),("name","plain"),("weight","plain")]),
        ("MARKS",[("student_id","pkfk","STUDENT"),("course_code","pkfk","COURSE"),("exam_type","pkfk","EXAM_TYPE"),("marks","plain")]),
        ("FEE_INVOICE",[("invoice_no","pk"),("student_id","fk","STUDENT"),("semester","plain"),("amount","plain"),("due_date","plain")]),
        ("PAYMENT",[("payment_id","pk"),("invoice_no","fk","FEE_INVOICE"),("amount","plain"),("method","plain"),("paid_on","plain")]),
        ("EXAM_FORM",[("form_id","pk"),("student_id","fk","STUDENT"),("semester","plain"),("status","plain")])],step=12.5)
    ax.text(70,62,"MARKS = ternary:\nits key has all three\nparticipants' keys",fontsize=10.5,color=AMBER,va="center")
    legend_keys(ax,2,3,fs=10.5)
    save(fig,"s30_sis_schema_b.png")

# ================================================================ S31
def s31_merge():
    fig,ax=canvas(13.5,6.8)
    title(ax,"Merging two normalized user views into one set of relations",y=98)
    ax.text(2,89,"View A — Admission office",fontsize=12,color=BLUE,fontweight="bold")
    relation(ax,fig,2,78,"STUDENT_A",[("roll_no","pk"),("name","plain"),("phone","plain"),("address","plain"),("prog_code","plain"),("prog_name","plain")],h=7,fs=9.6,namew=13)
    ax.text(2,69,"View B — Accounts office",fontsize=12,color=BLUE,fontweight="bold")
    relation(ax,fig,2,58,"STUDENT_B",[("student_id","pk"),("name","plain"),("phone","plain"),("fee_balance","plain")],h=7,fs=9.6,namew=13)
    issues=[("1  SYNONYM","roll_no ≡ student_id: same thing, two\nnames → keep one name (student_id)",TEAL),
            ("2  HOMONYM","'phone' = student's mobile in A but the\nguardian's SMS number in B → rename",CORAL),
            ("3  TRANSITIVE","after merging, prog_code → prog_name\n→ split off PROGRAMME",BLUE),
            ("4  DERIVED","fee_balance = invoices − payments\n→ calculate it, do not store it",AMBER)]
    for i,(h,t,c) in enumerate(issues):
        y=90-i*11
        ax.text(70,y,h,fontsize=11.5,color=c,fontweight="bold",va="center")
        ax.text(70,y-4.6,t,fontsize=10,color=INK,va="center")
    ax.plot([2,98],[46,46],color=LGREY,ls="--")
    ax.text(2,41.5,"Merged result",fontsize=12,color=TEAL,fontweight="bold")
    relation(ax,fig,2,30,"STUDENT",[("student_id","pk"),("name","plain"),("student_phone","plain"),("address","plain"),("programme_code","fk","PROGRAMME")],h=8,fs=10,namew=18)
    relation(ax,fig,2,19,"PROGRAMME",[("programme_code","pk"),("programme_name","plain")],h=8,fs=10,namew=18)
    relation(ax,fig,2,8,"GUARDIAN",[("guardian_id","pk"),("name","plain"),("phone","plain"),("relation","plain"),("student_id","fk","STUDENT")],h=8,fs=10,namew=18)
    ax.text(66,23,"fee_balance → computed by a query\n(SUM of FEE_INVOICE.amount −\n SUM of PAYMENT.amount)",fontsize=10,color=AMBER,va="center")
    save(fig,"s31_merge.png")

def s31_file_org():
    fig,ax=canvas(13,6.2)
    title(ax,"Three file organisations — how the rows are placed on disk",y=97)
    heads=[("SEQUENTIAL",TEAL,"rows stored in student_id order"),("INDEXED",BLUE,"a sorted index points to the rows"),("HASHED",AMBER,"a formula computes the row's address")]
    for i,(h,c,s) in enumerate(heads):
        x=2+i*33; ax.add_patch(Rectangle((x,8),31,80,fc="#FAFBFC",ec=c,lw=1.6))
        ax.text(x+15.5,84,h,ha="center",fontsize=13,color=c,fontweight="bold"); ax.text(x+15.5,79,s,ha="center",fontsize=10,color=GREY,style="italic")
    for k,sid in enumerate(["MC1001","MC1002","MC1003","MC1004","…","MC1799"]):
        ax.add_patch(Rectangle((8,68-k*7.5),19,6,fc=PALET,ec=TEAL)); ax.text(17.5,71-k*7.5,sid,ha="center",va="center",fontsize=10.5)
    arrow(ax,5,69,5,27,color=TEAL,lw=2)
    ax.text(17.5,17,"to find MC1799, read from\nthe start → slow lookup;\nfast for printing ALL\nmarksheets in order",ha="center",va="center",fontsize=10,color=INK)
    idx=[("Gurung, Sita","→ r1"),("KC, Bikash","→ r4"),("Poudel, Anu","→ r3"),("Thapa, Ram","→ r2")]
    ax.text(43,73,"index on name",fontsize=10,color=BLUE,fontweight="bold")
    for k,(n,p) in enumerate(idx):
        ax.add_patch(Rectangle((37,63-k*7),17,6,fc=PALEB,ec=BLUE)); ax.text(38,66-k*7,n+" "+p,va="center",fontsize=9.5)
    ax.text(57,73,"rows",fontsize=10,color=BLUE,fontweight="bold")
    for k,r in enumerate(["r1 Sita","r2 Ram","r3 Anu","r4 Bikash"]):
        ax.add_patch(Rectangle((57,63-k*7),9.5,6,fc=WHITE,ec=GREY)); ax.text(61.75,66-k*7,r,ha="center",va="center",fontsize=9.5)
    for a,b in [(0,0),(1,3),(2,2),(3,1)]: arrow(ax,54,66-a*7,57,66-b*7,color=BLUE,lw=1.2,ms=10)
    ax.text(50.5,24,"search by ID OR by name,\nand ranges (all MC10xx);\nindex must be updated on\nevery insert",ha="center",va="center",fontsize=10,color=INK)
    ax.add_patch(Rectangle((70,62),26,8,fc=PALEA,ec=AMBER)); ax.text(83,66,"eSewa ref 7Y3KQ9",ha="center",va="center",fontsize=10.5)
    arrow(ax,83,62,83,55,color=AMBER,lw=2)
    ax.text(83,51,"hash(ref) mod 5 = 3",ha="center",fontsize=10.5,color=AMBER,fontweight="bold")
    for k in range(5):
        ax.add_patch(Rectangle((70+k*5.2,36),4.8,8,fc=(PALEA if k==3 else WHITE),ec=AMBER)); ax.text(72.4+k*5.2,40,str(k),ha="center",va="center",fontsize=10.5)
    arrow(ax,83,48,87.5,44.5,color=AMBER,lw=1.6,ms=10)
    ax.text(83,20,"exact-match lookup in one\nstep (is this eSewa ref\nalready paid?); useless for\nranges or sorted lists",ha="center",va="center",fontsize=10,color=INK)
    save(fig,"s31_file_org.png")

# ================================================================ S32
def s32_form_vs_report():
    fig,ax=canvas(13,6.4)
    title(ax,"FORM = data goes IN (and can be edited)   ·   REPORT = data comes OUT (read-only)",y=97)
    window(ax,2,8,46,82,"SIS · New Admission (FORM)")
    flds=[("Student name","Sita Gurung"),("Date of birth (BS)","2060-10-28"),("Mobile","9846012345"),("Programme","BIM  ▾"),("Guardian name","Hari Gurung"),("Guardian mobile","9856023456")]
    for i,(a,b) in enumerate(flds): field(ax,4,74-i*8.3,a,b,lw=18,fw=24)
    button(ax,26,13,20,6,"Save admission"); button(ax,5,13,12,6,"Cancel",fc=WHITE,tc=GREY,ec=GREY)
    ax.text(25,22,"user TYPES and CHOOSES values",ha="center",fontsize=10.5,color=BLUE,style="italic")
    ax.add_patch(Rectangle((52,8),46,82,fc="#FFFDF6",ec=GREY,lw=1.5))
    ax.text(75,85,"Daily Fee Collection — 2083-08-04 (BS)",ha="center",fontsize=11.5,fontweight="bold",color=NAVY)
    ax.text(75,80,"Model College · Accounts section",ha="center",fontsize=9.8,color=GREY)
    grid_table(ax,54,76,[11,15,9,7],6,["receipt","student","method","NPR"],
        [["R-8838","MC1002 Ram T.","cash","32,000"],["R-8839","MC1103 Anu P.","Khalti","35,000"],["R-8840","MC1210 Bikash","bank","18,000"],
         ["R-8841","MC1001 Sita G.","eSewa","30,000"],["R-8842","MC1015 Nabin S.","cash","2,350"]],fs=10)
    ax.text(54,32,"Total collected:  NPR 1,17,350",fontsize=11,fontweight="bold",color=INK)
    ax.text(54,26,"Cash 34,350 · eSewa 30,000 · Khalti 35,000 · Bank 18,000",fontsize=9.8,color=INK)
    ax.text(75,14,"user only READS — printed or on screen",ha="center",fontsize=10.5,color=TEAL,style="italic")
    save(fig,"s32_form_vs_report.png")

def s32_design_process():
    fig,ax=canvas(12.5,5.4)
    title(ax,"Designing a form or report — a user-centred, prototyping loop")
    rbox(ax,2,38,22,30,"1  COLLECT\nWho will use it?\nWhat is its purpose?\nWhen & where is it\nused? How many\npeople use it?",fc=TEAL,fs=10.5)
    rbox(ax,32,38,22,30,"2  PROTOTYPE\nsketch / mock-up\nof the fee form or\ndues report with\nreal SIS data",fc=BLUE,fs=10.5)
    rbox(ax,62,38,22,30,"3  ASSESS\naccountant & clerks\ntry it: speed,\naccuracy, ease;\nnote problems",fc=AMBER,fs=10.5)
    arrow(ax,24.3,53,31.7,53,color=GREY,lw=2.2); arrow(ax,54.3,53,61.7,53,color=GREY,lw=2.2)
    arrow(ax,73,37,43,37,color=CORAL,lw=2.2,rad=-0.45)
    ax.text(58,17,"not good enough? refine & re-test",ha="center",fontsize=11,color=CORAL,fontweight="bold")
    arrow(ax,84.3,53,88.5,53,color=GREY,lw=2.2)
    rbox(ax,88.5,30,11,46,"DESIGN\nSPEC\n\n1 narrative\noverview\n2 sample\ndesign\n3 testing &\nusability\nresults",fc=NAVY,fs=9.6)
    caption(ax,"Deliverable = design specification. Users judge forms by looking at them, so show early and often.",y=6,fs=11.5)
    save(fig,"s32_design_process.png")

# ================================================================ S33
def s33_fee_form_before():
    fig,ax=canvas(13,6.6)
    title(ax,"BEFORE — the fee-entry form the accountant hates",y=98)
    window(ax,2,6,58,86,"Form1",bar="#7A7A7A")
    ax.add_patch(Rectangle((2.3,6.3),57.4,80.4,fc="#E9F7D9",ec="none",zorder=1.5))
    f=[("STDNT","",14),("AMT","30000",14),("DT (mm/dd/yy)","11/20/26",18),("MTHD (C/E/K/B)","E",18),("LATE?","",10),("REF","",10)]
    ys=[76,68,60,52,44,36]; xs=[4,32,4,32,4,32]
    for (a,b,lw),x,y in zip(f,xs,ys):
        ax.text(x,y+2,a,va="center",fontsize=10.5,color=RED,fontweight="bold",zorder=3)
        ax.add_patch(Rectangle((x+lw-2,y),11,4.2,fc=WHITE,ec=GREY,zorder=3)); ax.text(x+lw-1.4,y+2.1,b,va="center",fontsize=10.5,zorder=4)
    ax.text(5,27,"ENTER ALL FIELDS CORRECTLY!!!",fontsize=11.5,color=RED,fontweight="bold",zorder=3)
    button(ax,5,12,9,6,"OK",fc="#7A7A7A"); button(ax,15.5,12,9,6,"CLEAR",fc=RED); button(ax,47,12,10,6,"Cancel",fc="#7A7A7A")
    pts=[(29.5,78),(57.5,70),(33.5,62),(57,60.5),(25.5,46),(40,27),(27,15),(40,89.5)]
    for k,(x,y) in enumerate(pts,1): badge(ax,x,y,k)
    probs=["Cryptic labels (STDNT, MTHD) & ALL CAPS","Amount: no NPR unit, no due shown","AD date, typed free-text; receipts need BS",
           "Codes C/E/K/B must be memorised","Late fee left to the clerk to compute","Shouting message, no real help",
           "CLEAR next to OK — one slip wipes all","Meaningless title 'Form1'; garish colours;\nstudent name never shown to confirm"]
    ax.text(63,90,"What is wrong",fontsize=13,color=RED,fontweight="bold")
    for k,p in enumerate(probs,1):
        badge(ax,64.5,84-(k-1)*9.6,k,r=1.6,fs=10)
        ax.text(67.5,84-(k-1)*9.6,p,fontsize=10.6,color=INK,va="center")
    save(fig,"s33_fee_form_before.png")

def s33_fee_form_after():
    fig,ax=canvas(13,6.8)
    title(ax,"AFTER — the same form redesigned against the guidelines",y=98)
    window(ax,2,4,60,88,"SIS · Fees › Record a Payment")
    ax.text(4,83,"Student",fontsize=11.5,color=NAVY,fontweight="bold")
    field(ax,4,76,"Student ID","MC1001",lw=13,fw=13); button(ax,31.5,76,8,4.2,"Find")
    field(ax,4,70,"Name","Sita Gurung · BIM · Sem 5",lw=13,fw=33,ro=True)
    ax.text(4,63,"Dues",fontsize=11.5,color=NAVY,fontweight="bold")
    field(ax,4,56,"Invoice","INV-622  (due 2083-07-27 BS)",lw=13,fw=33,ro=True)
    field(ax,4,50,"Fee due (NPR)","30,000.00",lw=13,fw=16,ro=True,align="right")
    field(ax,4,44,"Late fee (NPR)","350.00",lw=13,fw=16,ro=True,align="right")
    ax.text(34,46,"7 days × 50 (max 1,000)",fontsize=9.6,color=GREY,va="center")
    ax.text(4,37,"Payment",fontsize=11.5,color=NAVY,fontweight="bold")
    field(ax,4,30,"Method","eSewa  ▾",lw=13,fw=16); field(ax,38,30,"Ref no.","7Y3KQ9",lw=8,fw=13)
    field(ax,4,24,"Amount (NPR)","30,350.00",lw=13,fw=16,align="right"); field(ax,38,24,"Date (BS)","2083-08-04",lw=8,fw=13)
    ax.add_patch(Rectangle((4,14.5),56,5,fc=PALET,ec=TEAL,zorder=3))
    ax.text(5,17,"✓ Dues after this payment: NPR 0 — exam form can be accepted",fontsize=10,color=TEAL,va="center",fontweight="bold",zorder=4)
    button(ax,4,6.5,13,5.5,"Cancel",fc=WHITE,tc=GREY,ec=GREY); button(ax,36,6.5,24,5.5,"Save & print receipt",fc=TEAL)
    pts=[(56,89),(41,78),(52,72),(35.5,52),(35.5,32),(35.5,26),(61,17),(29,9)]
    for k,(x,y) in enumerate(pts,1): badge(ax,x,y,k,color=GREEN)
    fixes=["Meaningful title + menu path","Look up by ID — no retyping","Name & programme shown to CONFIRM",
           "Due, late fee COMPUTED (read-only, grey)","Drop-down (Cash/eSewa/Khalti/Bank)","NPR units, numbers right-aligned; BS date",
           "Live feedback on dues status","Safe buttons: Cancel apart from the\nmain action; 'Save & print' named clearly"]
    ax.text(65,90,"What was fixed",fontsize=13,color=GREEN,fontweight="bold")
    for k,p in enumerate(fixes,1):
        badge(ax,66.5,84-(k-1)*9.6,k,color=GREEN,r=1.6,fs=10)
        ax.text(69.5,84-(k-1)*9.6,p,fontsize=10.6,color=INK,va="center")
    save(fig,"s33_fee_form_after.png")

def s33_table_vs_charts():
    fig=plt.figure(figsize=(13,5.0))
    fig.suptitle("Same SIS data, three displays — choose by the question the reader asks",color=NAVY,fontsize=15,fontweight="bold",y=1.0)
    months=["Shrawan","Bhadra","Asoj","Kartik","Mangsir","Poush"]; vals=[9.8,6.1,4.2,3.0,7.5,5.4]
    a1=fig.add_axes([0.02,0.08,0.28,0.75]); a1.axis("off")
    a1.set_title("TABLE → exact values",color=TEAL,fontsize=12.5,fontweight="bold")
    tb=a1.table(cellText=[[m,f"{v:.1f}"] for m,v in zip(months,vals)],colLabels=["Month","Fees (NPR lakh)"],loc="center",cellLoc="center")
    tb.auto_set_font_size(False); tb.set_fontsize(11.5); tb.scale(1,1.75)
    for (r,c),cell in tb.get_celld().items():
        cell.set_edgecolor(LGREY)
        if r==0: cell.set_facecolor(NAVY); cell.get_text().set_color("white"); cell.get_text().set_fontweight("bold")
        if c==1 and r>0: cell.get_text().set_ha("right"); cell._loc="right"
    a2=fig.add_axes([0.38,0.14,0.26,0.66])
    progs=["BIM","BBA","BBS"]; pas=[82,76,64]
    bars=a2.bar(progs,pas,color=[BLUE,TEAL,AMBER])
    for b,v in zip(bars,pas): a2.text(b.get_x()+b.get_width()/2,v+1.5,f"{v}%",ha="center",fontsize=11.5,fontweight="bold")
    a2.set_ylim(0,100); a2.set_ylabel("pass rate, Sem-5 (%)",fontsize=11); a2.tick_params(labelsize=11)
    a2.set_title("BAR → compare categories",color=BLUE,fontsize=12.5,fontweight="bold")
    for s in ("top","right"): a2.spines[s].set_visible(False)
    a3=fig.add_axes([0.72,0.14,0.27,0.66])
    a3.plot(months,vals,marker="o",color=CORAL,lw=2.4)
    a3.set_ylim(0,11); a3.set_ylabel("fees collected (NPR lakh)",fontsize=11); a3.tick_params(axis="x",labelsize=9.8,rotation=30); a3.tick_params(axis="y",labelsize=11)
    a3.set_title("LINE → trend over time",color=CORAL,fontsize=12.5,fontweight="bold")
    for s in ("top","right"): a3.spines[s].set_visible(False)
    a3.annotate("admission\nseason",xy=(0,9.8),xytext=(1.3,9.6),fontsize=10,color=GREY,arrowprops=dict(arrowstyle="->",color=GREY))
    fig.savefig(os.path.join(OUT,"s33_table_vs_charts.png"),dpi=150,bbox_inches="tight",facecolor="white",pad_inches=0.15)
    plt.close(fig); print("wrote s33_table_vs_charts.png")

# ================================================================ S34
def s34_interaction_methods():
    fig,ax=canvas(13.5,7.0)
    title(ax,"One task, five interaction methods:  'show the dues of student MC1001'",y=98)
    P=[(1,52,"1  COMMAND LANGUAGE",NAVY),(34,52,"2  MENU",BLUE),(67,52,"3  FORM",TEAL),(17,6,"4  OBJECT-BASED (icons)",AMBER),(50,6,"5  NATURAL LANGUAGE",CORAL)]
    for x,y,h,c in P:
        ax.add_patch(Rectangle((x,y),32,40,fc="#FAFBFC",ec=c,lw=1.8)); ax.text(x+16,y+36.5,h,ha="center",fontsize=11.5,color=c,fontweight="bold")
    ax.add_patch(Rectangle((3,58),28,26,fc="#1E1E1E")); ax.text(4,79,"sis> dues MC1001",color="#7CFC9A",fontsize=11,family="DejaVu Sans Mono",va="center")
    ax.text(4,72,"Balance: NPR 2,350",color="white",fontsize=11,family="DejaVu Sans Mono",va="center"); ax.text(4,65,"sis> _",color="#7CFC9A",fontsize=11,family="DejaVu Sans Mono",va="center")
    ax.text(17,54.5,"fast for experts, must memorise",ha="center",fontsize=9.8,color=GREY,style="italic")
    for k,t in enumerate(["Students","Fees  ▸","Exams","Reports"]):
        ax.add_patch(Rectangle((36,80-k*5.5),12,5,fc=(PALEB if k==1 else WHITE),ec=GREY)); ax.text(37,82.5-k*5.5,t,va="center",fontsize=10)
    for k,t in enumerate(["Collect payment","Dues by student","Dues list (all)"]):
        ax.add_patch(Rectangle((48,74.5-k*5.5),17,5,fc=(PALEB if k==1 else WHITE),ec=GREY)); ax.text(49,77-k*5.5,t,va="center",fontsize=10)
    ax.text(50,54.5,"recognise, don't recall",ha="center",fontsize=9.8,color=GREY,style="italic")
    field(ax,69,76,"Student ID","MC1001",lw=11,fw=12); button(ax,81,68,11,5,"Show dues",fc=TEAL)
    ax.text(69,62,"Dues: NPR 2,350",fontsize=11,color=INK,fontweight="bold")
    ax.text(83,54.5,"guided entry, like paper",ha="center",fontsize=9.8,color=GREY,style="italic")
    for k,(t,c) in enumerate([("Students",BLUE),("Fees",TEAL),("Exams",AMBER),("Reports",CORAL)]):
        x=19.5+k*7.3; ax.add_patch(FancyBboxPatch((x,24),5.6,7,boxstyle="round,pad=0.01,rounding_size=0.8",fc=c,ec="none",mutation_aspect=0.5))
        ax.text(x+2.8,21.5,t,ha="center",fontsize=9.5)
    ax.add_patch(Circle((30,27.5),4.6,fill=False,ec=RED,lw=2))
    ax.text(33,12,"click / tap the icon — touch-friendly",ha="center",fontsize=9.8,color=GREY,style="italic")
    ax.add_patch(FancyBboxPatch((52,30),26,6,boxstyle="round,pad=0.01,rounding_size=1.5",fc=PALEB,ec=BLUE,mutation_aspect=0.5))
    ax.text(53,33,"How much does Sita Gurung owe?",fontsize=10,va="center")
    ax.add_patch(FancyBboxPatch((58,20),23,6,boxstyle="round,pad=0.01,rounding_size=1.5",fc=PALET,ec=TEAL,mutation_aspect=0.5))
    ax.text(59,23,"MC1001 owes NPR 2,350.",fontsize=10,va="center")
    ax.text(66,12,"no training, but ambiguous",ha="center",fontsize=9.8,color=GREY,style="italic")
    save(fig,"s34_interaction_methods.png")

def s34_form_zones():
    fig,ax=canvas(13,6.6)
    title(ax,"Structure of a well-laid-out form — the SIS exam form, zone by zone",y=98)
    ax.add_patch(Rectangle((2,3),56,89,fc=WHITE,ec=GREY,lw=1.5))
    Z=[(84,7,"Model College · Exam Form — Semester 5 (2083)",NAVY,PALEB,"HEADER — who, what form"),
       (76,6.5,"Form no. EF-2083-0412      Date: 2083-08-05 BS",GREY,"#F4F6F8","SEQUENCE & TIME — form no., date"),
       (68,6.5,"Tick each course you will sit. Back-papers are charged separately.",AMBER,PALEA,"INSTRUCTIONS — how to fill it"),
       (34,32,"",TEAL,PALET,"BODY — the data itself"),
       (25,7,"Exam fee: NPR 1,650   Back-paper fee: NPR 0   Total: NPR 1,650",BLUE,PALEB,"TOTALS — computed summary"),
       (6,17,"",CORAL,PALEC,"AUTHORISATION & COMMENTS")]
    for y,h,t,c,fc,lab_ in Z:
        ax.add_patch(Rectangle((3,y),54,h,fc=fc,ec=c,lw=1.6))
        if t: ax.text(4,y+h/2,t,va="center",fontsize=10.2,color=INK)
        ax.text(62,y+h/2,lab_,va="center",fontsize=11.5,color=c,fontweight="bold"); arrow(ax,61.5,y+h/2,57.4,y+h/2,color=c,lw=1.5,ms=12)
    for k,(a,b) in enumerate([("Student","MC1001  Sita Gurung (BIM)"),("Courses","☑ IT242   ☑ IT244   ☑ MGT241   ☑ ACC240"),("Back-paper","none")]):
        ax.text(5,59-k*8,a,fontsize=10.5,color=INK,fontweight="bold",va="center"); ax.text(18,59-k*8,b,fontsize=10.5,color=INK,va="center")
    ax.text(5,19.5,"☐ I declare the above is correct.",fontsize=10.5,va="center")
    ax.text(5,13.5,"Accounts: dues cleared ✓     Exam section: ________",fontsize=10.5,va="center")
    ax.text(5,8.5,"Remarks: ______________________",fontsize=10.5,va="center")
    ax.text(62,39,"Order = how the student thinks;\ngroup related fields; computed\nvalues read-only.",fontsize=10.5,color=GREY,va="center",style="italic")
    save(fig,"s34_form_zones.png")

# ================================================================ S35
def dbox(ax,x,y,ref,name,dests,w=20,h=15,c=BLUE,fc=PALEB):
    ax.add_patch(Rectangle((x,y),w,h,fc=fc,ec=c,lw=1.8,zorder=3))
    ax.plot([x,x+w],[y+h*0.72,y+h*0.72],color=c,lw=1.2,zorder=4); ax.plot([x,x+w],[y+h*0.28,y+h*0.28],color=c,lw=1.2,zorder=4)
    ax.text(x+w/2,y+h*0.86,ref,ha="center",va="center",fontsize=11,fontweight="bold",color=c,zorder=5)
    ax.text(x+w/2,y+h*0.5,name,ha="center",va="center",fontsize=10.2,color=INK,zorder=5)
    ax.text(x+w/2,y+h*0.14,dests,ha="center",va="center",fontsize=10,color=GREY,zorder=5)

def s35_dialogue_diagram():
    fig,ax=canvas(13.5,7.2)
    title(ax,"Dialogue diagram — SIS student portal: submitting the exam form",y=98)
    B={0:(2,72,"Login"),1:(28,72,"Student main menu"),2:(56,72,"Exam form:\nchoose courses"),
       3:(56,40,"Dues notice\n('NPR 2,350 due')"),4:(82,40,"Review &\nconfirm"),5:(28,40,"Pay fees\n(eSewa / Khalti)"),
       6:(82,8,"Submitted:\nform no. + print")}
    D={0:"1",1:"0, 2, 5",2:"1, 3, 4",3:"1, 5",4:"2, 6",5:"1, 2",6:"1"}
    for k,(x,y,n) in B.items():
        c=TEAL if k==6 else (CORAL if k==3 else BLUE); fc=PALET if k==6 else (PALEC if k==3 else PALEB)
        dbox(ax,x,y,str(k),n,D[k],w=16,h=17,c=c,fc=fc)
    arrow(ax,18.2,82,27.8,82,lw=1.8); arrow(ax,27.8,76,18.2,76,color=GREY,lw=1.4)
    ax.text(23,85,"valid login",ha="center",fontsize=9.5,color=NAVY); ax.text(23,72.3,"logout",ha="center",fontsize=9.5,color=GREY)
    arrow(ax,44.2,82,55.8,82,lw=1.8); arrow(ax,55.8,76,44.2,76,color=GREY,lw=1.4)
    ax.text(50,85,"Exam form",ha="center",fontsize=9.5,color=NAVY); ax.text(50,72.3,"back",ha="center",fontsize=9.5,color=GREY)
    arrow(ax,64,71.8,64,57.2,color=CORAL,lw=1.8); ax.text(65,64.5,"submit &\ndues > 0",fontsize=9.5,color=CORAL,va="center")
    arrow(ax,72.2,80,88,57.2,color=TEAL,lw=1.8,rad=-0.25); ax.text(84,70,"submit &\ndues = 0",fontsize=9.5,color=TEAL,va="center")
    arrow(ax,55.8,48,44.2,48,color=CORAL,lw=1.8); ax.text(50,50.5,"Pay now",ha="center",fontsize=9.5,color=CORAL)
    arrow(ax,40,57.2,58,71.8,color=BLUE,lw=1.6,rad=-0.15); ax.text(36,64.5,"paid → back to form",fontsize=9.5,color=BLUE,va="center",ha="center")
    arrow(ax,82,52,72,72,color=GREY,lw=1.4,rad=0.2); ax.text(76.6,61.5,"edit",fontsize=9.5,color=GREY)
    arrow(ax,90,39.8,90,25.2,color=TEAL,lw=1.8); ax.text(91,32.5,"Confirm",fontsize=9.5,color=TEAL,va="center")
    ax.text(64,24,"Lines show the main path. Every\n'back to menu' link (→ 1) is listed\nin the bottom row of its box.",fontsize=10,color=GREY,va="center",ha="center",style="italic")
    # legend
    dbox(ax,2,6,"ref no.","display name","can go to: refs",w=20,h=20,c=NAVY,fc=WHITE)
    ax.text(24,22,"top = unique reference number",fontsize=10,color=NAVY,va="center")
    ax.text(24,16,"middle = name of the display",fontsize=10,color=NAVY,va="center")
    ax.text(24,10,"bottom = displays reachable from here",fontsize=10,color=NAVY,va="center")
    save(fig,"s35_dialogue_diagram.png")

def s35_gui_window():
    fig,ax=canvas(13.5,7.0)
    title(ax,"GUI design — the exam form as a window, element by element",y=98)
    window(ax,2,4,62,88,"SIS — Exam Form (Semester 5)")
    ax.add_patch(Rectangle((2,82),62,5,fc="#F1F3F5",ec=LGREY)); ax.text(3,84.5,"File    Edit    View    Help",va="center",fontsize=10.5)
    for k,t in enumerate(["Courses","Fees","Declaration"]):
        ax.add_patch(Rectangle((3+k*14,74),13.5,6,fc=(WHITE if k==0 else "#E8ECEF"),ec=GREY)); ax.text(9.75+k*14,77,t,ha="center",va="center",fontsize=10.5,fontweight="bold" if k==0 else "normal")
    ax.text(4,68,"Semester",fontsize=10.5,va="center"); ax.add_patch(Rectangle((15,65.5),14,5,fc=WHITE,ec=GREY)); ax.text(16,68,"5   ▾",va="center",fontsize=10.5)
    ax.text(4,60,"Type:",fontsize=10.5,va="center"); ax.text(12,60,"◉ Regular     ○ Back-paper",fontsize=10.5,va="center")
    for k,c in enumerate(["☑ IT242  Software Design & Dev.","☑ IT244  Web Technology","☑ MGT241  Business Research","☑ ACC240  Cost Accounting"]):
        ax.text(5,51-k*6,c,fontsize=10.5,va="center")
    ax.text(4,25,"☐ I declare the information is correct.",fontsize=10.5,va="center")
    button(ax,8,8,12,6,"Cancel",fc=WHITE,tc=GREY,ec=GREY); button(ax,40,8,20,6,"Submit",fc="#B9C3CC",tc=WHITE)
    ax.add_patch(Rectangle((2,4),62,3.5,fc="#F1F3F5",ec=LGREY)); ax.text(3,5.75,"Dues: NPR 0 ✓   ·   Deadline 2083-08-15 BS",va="center",fontsize=9.8,color=TEAL)
    notes=[(85,"Title bar: says which window & which record",50,89.5),(84.5,"Menu bar: same menus on every SIS screen",40,84.5),
           (77,"Tabs split a long form into logical pages",46,77),(68,"Drop-down for a fixed list (no typing)",30,68),
           (60,"Radio buttons: choose exactly ONE",37,60),(45,"Check boxes: choose ANY number",44,47),
           (25,"Declaration must be ticked before Submit",43,25),(11,"Submit DISABLED (grey) until form is valid",61,11),
           (5.5,"Status bar: live feedback (dues, deadline)",64,5.75)]
    ys=[88,80,72,64,56,48,32,16,7]
    for (yy,t,px,py),ty in zip(notes,ys):
        ax.text(70,ty,t,fontsize=10.5,color=NAVY,va="center")
        ax.plot([px,69.5],[py,ty],color=LGREY,lw=1.1,zorder=1)
        ax.add_patch(Circle((px,py),0.7,fc=AMBER,ec="none",zorder=6))
    save(fig,"s35_gui_window.png")

if __name__=="__main__":
    for f in [s28_db_design_flow,s28_relation_anatomy,s28_anomalies,
              s29_marksheet_unf,s29_fd_diagram,s29_nf_ladder,s29_marksheet_3nf,s29_fee_receipt,s29_receipt_3nf,
              s30_sis_er,s30_patterns_a,s30_patterns_b,s30_sis_schema_a,s30_sis_schema_b,
              s31_merge,s31_file_org,s32_form_vs_report,s32_design_process,
              s33_fee_form_before,s33_fee_form_after,s33_table_vs_charts,
              s34_interaction_methods,s34_form_zones,s35_dialogue_diagram,s35_gui_window]:
        f()
