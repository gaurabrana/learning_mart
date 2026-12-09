/* IT 242 interactive teaching deck — engine.
   Keys: → / Space / PageDown / click = next step · ← / PageUp = back · T = teacher panel ·
   G = overview · F = fullscreen · A = autoplay a scene · Home/End.  ?cues = printable teacher cue sheet. */
(function(){
const COL={navy:'#0C2B4A',blue:'#185FA5',teal:'#0F6E56',amber:'#854F0B',coral:'#993C1D',grey:'#55606B',
  green:'#1E8E3E',red:'#C62828',gold:'#F4B400',purple:'#5B3FA0'};
window.COL=COL;
const D=window.DECK, S=D.slides;
const $=(s,r=document)=>r.querySelector(s);
const h=(tag,cls,html)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;return e;};
// tiny markup: **bold**  `code`  ~~strike~~
const md=s=>String(s==null?'':s)
  .replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/`(.+?)`/g,'<code>$1</code>').replace(/~~(.+?)~~/g,'<s>$1</s>')
  .replace(/\n/g,'<br>');

/* ---------------- stick figure ---------------- */
const POSE={
  stand:  {L:[[-18,-92],[-24,-66]], R:[[18,-92],[24,-66]]},
  wave:   {L:[[-18,-92],[-24,-66]], R:[[28,-132],[36,-166]], wave:1},
  up:     {L:[[-26,-140],[-36,-172]], R:[[26,-140],[36,-172]]},
  point:  {L:[[-18,-92],[-24,-66]], R:[[34,-118],[68,-124]]},
  pointL: {L:[[-34,-118],[-68,-124]], R:[[18,-92],[24,-66]]},
  shrug:  {L:[[-30,-104],[-44,-130]], R:[[30,-104],[44,-130]]},
  facepalm:{L:[[-18,-92],[-24,-66]], R:[[30,-106],[12,-150]]},
  think:  {L:[[-18,-92],[-24,-66]], R:[[28,-98],[8,-136]]},
  type:   {L:[[-4,-88],[34,-86]], R:[[14,-88],[50,-84]]},
  hold:   {L:[[-4,-92],[34,-104]], R:[[12,-92],[44,-108]], hand:[44,-112]},
  hands:  {L:[[-30,-100],[-50,-108]], R:[[30,-100],[50,-108]]}, // explaining, palms out
  sit:    {L:[[-4,-88],[34,-86]], R:[[14,-88],[50,-84]], sit:1}
};
const MOUTH={
  happy:'<path d="M-9,-146 Q0,-136 9,-146" />',
  big:'<path d="M-10,-147 Q0,-132 10,-147 Z" fill="#fff"/>',
  sad:'<path d="M-9,-139 Q0,-149 9,-139" />',
  neutral:'<path d="M-8,-143 L8,-143" />',
  shocked:'<circle cx="0" cy="-141" r="5" fill="#fff"/>',
  angry:'<path d="M-9,-139 Q0,-147 9,-139" /><path d="M-13,-165 L-3,-160 M13,-165 L3,-160" />',
  confused:'<path d="M-9,-143 Q-4,-148 0,-143 Q4,-138 9,-143" />',
  worried:'<path d="M-9,-140 Q0,-146 9,-140" /><path d="M-12,-161 L-3,-165 M12,-161 L3,-165" />'
};
const MOOD_ALIAS={think:'neutral',thinking:'neutral',curious:'neutral',calm:'neutral',smile:'happy',smiling:'happy',
  excited:'big',joy:'big',laugh:'big',surprised:'shocked',scared:'worried',nervous:'worried',upset:'sad',mad:'angry',puzzled:'confused'};
const POSE_ALIAS={thinking:'think',celebrate:'up',explain:'hands',typing:'type',holding:'hold',sitting:'sit',standing:'stand',waving:'wave',pointing:'point'};
function figSVG(a){
  const c=a.color||COL.navy, s=a.scale||1.25, p=POSE[POSE_ALIAS[a.pose]||a.pose||'stand']||POSE.stand;
  let m=MOOD_ALIAS[a.mood]||a.mood||'happy'; if(!MOUTH[m])m='happy';
  const arm=(pts,cls)=>`<polyline class="${cls||''}" points="0,-115 ${pts.map(q=>q.join(',')).join(' ')}" />`;
  let legs=p.sit?'<polyline points="0,-60 30,-58 30,-8"/><polyline points="0,-60 22,-60 22,-8"/>'
                :'<line x1="0" y1="-60" x2="-20" y2="0"/><line x1="0" y1="-60" x2="20" y2="0"/>';
  let acc='';
  if(a.acc==='tie')acc=`<path d="M0,-128 L-6,-112 L0,-92 L6,-112 Z" fill="${COL.coral}" stroke="none"/>`;
  if(a.acc==='glasses')acc='<circle cx="-7" cy="-155" r="6" fill="none" stroke-width="3"/><circle cx="7" cy="-155" r="6" fill="none" stroke-width="3"/><line x1="-1" y1="-155" x2="1" y2="-155" stroke-width="3"/>';
  if(a.acc==='cap')acc=`<path d="M-21,-163 Q0,-188 21,-163 Z" fill="${c}" stroke="none"/><rect x="-4" y="-168" width="34" height="6" rx="3" fill="${c}" stroke="none"/>`;
  if(a.acc==='bun')acc=`<circle cx="0" cy="-176" r="9" fill="${c}" stroke="none"/>`;
  const eyes=(m==='shocked')?'<circle cx="-7" cy="-156" r="3.6" fill="'+c+'"/><circle cx="7" cy="-156" r="3.6" fill="'+c+'"/>'
     :'<circle cx="-7" cy="-155" r="2.8" fill="'+c+'"/><circle cx="7" cy="-155" r="2.8" fill="'+c+'"/>';
  const sweat=a.sweat?'<path d="M26,-170 q6,10 0,14 q-6,-4 0,-14 Z" fill="#5fb0ff" stroke="none"><animate attributeName="opacity" values="1;.2;1" dur="1s" repeatCount="indefinite"/></path>':'';
  const q=m==='confused'?`<text x="18" y="-178" font-size="30" font-weight="900" fill="${c}" stroke="none">?</text>`:'';
  const hold=a.hold?`<text x="${(p.hand||[44,-112])[0]}" y="${(p.hand||[44,-112])[1]}" font-size="40" text-anchor="middle" stroke="none">${a.hold}</text>`:'';
  return `<svg viewBox="-75 -205 150 212" width="${150*s}" height="${212*s}" style="overflow:visible">
   <g fill="none" stroke="${c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
    <circle cx="0" cy="-152" r="21" fill="#fff"/>${acc}${eyes}
    <g stroke-width="4">${MOUTH[m]||MOUTH.happy}</g>${q}
    <line x1="0" y1="-131" x2="0" y2="-60"/>${legs}
    ${arm(p.L)}${arm(p.R,p.wave?'wave-arm':'')}${sweat}
   </g>${hold}</svg>`;
}
window.figSVG=figSVG;

/* ---------------- slide types ---------------- */
const T={};
function header(el,d){
  if(!d.title)return;
  const hd=h('div','hdr');
  if(d.chap)hd.appendChild(h('span','chip '+(d.cc||'c1'),md(d.chap)));
  hd.appendChild(h('h2',null,md(d.title)));el.appendChild(hd);
}
const vis=(e,on)=>{e.classList.toggle('hide',!on);e.classList.toggle('show',on);};

T.title={n:()=>1,build(el,d){el.classList.add('dark');
  const w=h('div','title-wrap');w.appendChild(h('div','kicker',md(d.kicker)));w.appendChild(h('div','ttl',md(d.title)));
  if(d.sub)w.appendChild(h('div','sub',md(d.sub)));el.appendChild(w);
  if(d.emoji)el.appendChild(h('div','bigemoji pop',d.emoji));return()=>{};}};

T.big={n:d=>d.reveal?d.lines.length:1,build(el,d){if(d.dark!==false)el.classList.add('dark');header(el,d);
  const w=h('div','big');if(d.emoji)w.appendChild(h('div','em pop',d.emoji));
  const ls=d.lines.map(l=>{const o=typeof l==='string'?{t:l}:l;const e=h('div','ln'+(o.small?' small':''),md(o.t));w.appendChild(e);return e;});
  el.appendChild(w);
  return st=>ls.forEach((e,i)=>vis(e,!d.reveal||i<=st));}};

T.reveal={n:d=>d.items.length+1+(d.punch?1:0),build(el,d){header(el,d);
  const b=h('div','body');if(d.q)b.appendChild(h('div','q',md(d.q)));
  const g=h('div','grid'+(d.cols?' cols':''));g.style.gridTemplateColumns=`repeat(${d.cols||1},1fr)`;
  const its=d.items.map(it=>{const e=h('div','item');if(it.c)e.style.borderColor=it.c;
    e.innerHTML=(it.e?`<div class="e">${it.e}</div>`:'')+`<div><div class="t">${md(it.t)}</div>${it.s?`<div class="s">${md(it.s)}</div>`:''}</div>`;
    g.appendChild(e);return e;});
  b.appendChild(g);let p=null;if(d.punch){p=h('div','punch',md(d.punch));b.appendChild(p);}el.appendChild(b);
  return st=>{its.forEach((e,i)=>vis(e,i<st));if(p)vis(p,st>d.items.length);};}};

T.cards={n:d=>d.cards.length+1+(d.punch?1:0),build(el,d){header(el,d);
  const b=h('div','body');const g=h('div','cards');const cols=d.cols||4;
  g.style.gridTemplateColumns=`repeat(${cols},1fr)`;g.style.height=d.punch?'calc(100% - 120px)':'100%';
  const cs=d.cards.map((c,i)=>{const e=h('div','card no-adv');
    e.innerHTML=`<div class="in"><div class="f">${c.e?`<div class="e">${c.e}</div>`:''}<div class="t">${md(c.f)}</div><div class="hint">guess, then tap</div></div>
      <div class="b" ${c.bc?`style="background:${c.bc}"`:''}><div class="s" style="margin:0 0 10px;font-weight:800;opacity:.75">${c.e||''} ${md(c.f)}</div><div class="t">${md(c.b)}</div>${c.s?`<div class="s">${md(c.s)}</div>`:''}</div></div>`;
    e.onclick=ev=>{ev.stopPropagation();e.classList.toggle('flip');};g.appendChild(e);return e;});
  b.appendChild(g);let p=null;if(d.punch){p=h('div','punch',md(d.punch));p.style.marginTop='24px';b.appendChild(p);}el.appendChild(b);
  return st=>{cs.forEach((e,i)=>e.classList.toggle('flip',i<st));if(p)vis(p,st>d.cards.length);};}};

T.sort={n:d=>2*d.items.length+1,build(el,d){header(el,d);
  const b=h('div','body');const w=h('div','sortwrap');
  const prompt=h('div','q',md(d.q||'Shout the answer, then reveal →'));prompt.style.textAlign='center';prompt.style.marginTop='6px';
  const ctr=h('div','center-item');const bins=h('div','bins');const bm={};
  d.bins.forEach(x=>{const e=h('div','bin');e.style.borderColor=x.c;e.style.background=x.c+'12';
    e.appendChild(h('h3',null,md(x.t))).style.color=x.c;bins.appendChild(e);bm[x.id]=e;});
  const chips=d.items.map(it=>{const c=h('div','chipitem',md(it.t)+(it.w?`<span class="w">${md(it.w)}</span>`:''));c.style.borderLeft='8px solid '+d.bins.find(x=>x.id===it.bin).c;return c;});
  w.appendChild(prompt);w.appendChild(ctr);w.appendChild(bins);b.appendChild(w);el.appendChild(b);
  return st=>{const k=Math.ceil(st/2)-1, inCenter=st%2===1;
    chips.forEach((c,i)=>{if(i<k||(i===k&&!inCenter)){if(c.parentNode!==bm[d.items[i].bin]){bm[d.items[i].bin].appendChild(c);c.classList.add('pop');}}else c.remove();});
    if(inCenter){ctr.style.display='';ctr.innerHTML=md(d.items[k].t)+'<span class="qm">'+md(d.ask||'Which one? 🤔')+'</span>';ctr.classList.remove('pop');void ctr.offsetWidth;ctr.classList.add('pop');}
    else ctr.style.display='none';
    prompt.style.visibility=st===0?'visible':'hidden';};}};

T.poll={n:()=>2,build(el,d){header(el,d);
  const b=h('div','body');b.appendChild(h('div','q',md(d.q)));const g=h('div','opts');
  const os=d.opts.map((o,i)=>{const e=h('div','opt no-adv',`<span class="L">${'ABCD'[i]}</span><span>${md(o)}</span><span class="cnt"></span>`);
    let n=0;e.onclick=ev=>{ev.stopPropagation();n+=ev.shiftKey?-1:1;if(n<0)n=0;e.querySelector('.cnt').textContent=n?('✋'+n):'';};
    g.appendChild(e);return e;});
  b.appendChild(g);const why=h('div','why',md('✅ '+d.why));b.appendChild(why);el.appendChild(b);
  b.appendChild(h('div','tnote','Tap an option to count raised hands (Shift-tap to subtract) · → reveals the answer')).style.fontSize='22px';
  return (st,fw)=>{os.forEach((e,i)=>{e.classList.toggle('right',st>0&&i===d.ans);e.classList.toggle('wrong',st>0&&i!==d.ans);});
    vis(why,st>0);if(st>0&&fw)confetti(el);};}};

T.tally={n:()=>1,build(el,d){header(el,d);
  const b=h('div','body');if(d.q)b.appendChild(h('div','q',md(d.q)));const w=h('div','tally');const cnt=d.opts.map(()=>0);
  const bars=d.opts.map((o,i)=>{const e=h('div','bar no-adv',`<div class="lab"><span>${o.e||''}</span><span>${md(o.t)}</span></div><div class="track"><div class="fill"></div></div><div class="n">0</div>`);
    e.onclick=ev=>{ev.stopPropagation();cnt[i]=Math.max(0,cnt[i]+(ev.shiftKey?-1:1));upd();};w.appendChild(e);return e;});
  function upd(){const mx=Math.max(5,...cnt);bars.forEach((e,i)=>{e.querySelector('.fill').style.width=(100*cnt[i]/mx)+'%';e.querySelector('.n').textContent=cnt[i];});}
  b.appendChild(w);b.appendChild(h('div','tnote','Ask for hands, tap a bar once per hand (Shift-tap to undo).'));el.appendChild(b);return()=>{};}};

T.timer={n:()=>1,build(el,d){header(el,d);
  const b=h('div','body');const task=h('div','task');
  d.task.forEach((t,i)=>{const e=h('div','item');e.innerHTML=`<div class="e">${t.e||(i+1)+'.'}</div><div class="t">${md(t.t||t)}</div>`;task.appendChild(e);});
  b.appendChild(task);const tm=h('div','timer no-adv');let left=d.secs,iv=null;
  const fmt=x=>Math.floor(x/60)+':'+String(x%60).padStart(2,'0');
  tm.innerHTML=`<div class="tt">${fmt(left)}</div><div class="tl">${md(d.label||'tap to start / pause')}</div>`;
  tm.onclick=ev=>{ev.stopPropagation();if(iv){clearInterval(iv);iv=null;tm.classList.remove('run');return;}
    if(left<=0){left=d.secs;tm.classList.remove('done');}
    tm.classList.add('run');iv=setInterval(()=>{left--;tm.querySelector('.tt').textContent=fmt(Math.max(left,0));
      if(left<=0){clearInterval(iv);iv=null;tm.classList.remove('run');tm.classList.add('done');beep();}},1000);};
  b.appendChild(tm);el.appendChild(b);el._cleanup=()=>{if(iv)clearInterval(iv);};return()=>{};}};

T.flow={n:d=>d.steps.length+1+(d.hi!=null?1:0)+(d.note&&d.hi==null?1:0),build(el,d){header(el,d);
  const b=h('div','body vc');if(d.q)b.appendChild(h('div','q',md(d.q)));const ss=[],ar=[];
  const two=d.steps.length>5,cut=Math.ceil(d.steps.length/2);   // long flows wrap onto two rows
  let f=h('div','flow'+(two?' two':''));const rows=[f];
  d.steps.forEach((s,i)=>{if(two&&i===cut){f=h('div','flow two');rows.push(f);}
    if(i){const a=h('div','farrow','➜');f.appendChild(a);ar.push(a);}
    const e=h('div','fstep');if(s.c)e.style.borderTopColor=s.c;
    e.innerHTML=`<div class="e">${s.e||''}</div><div class="t">${md(s.t)}</div>${s.s?`<div class="s">${md(s.s)}</div>`:''}`;f.appendChild(e);ss.push(e);});
  rows.forEach(r=>b.appendChild(r));let lp=null;if(d.loop){lp=h('div','loopback',md(d.loop));b.appendChild(lp);}
  let nt=null;if(d.note){nt=h('div','note',md(d.note));b.appendChild(nt);}el.appendChild(b);
  const N=d.steps.length;
  return st=>{ss.forEach((e,i)=>{vis(e,i<st);e.classList.toggle('hi',d.hi===i&&st>N);e.classList.toggle('dim',d.hi!=null&&d.hi!==i&&st>N);});
    ar.forEach((a,i)=>vis(a,i+1<st));if(lp)vis(lp,st>=N);if(nt)vis(nt,st>N);};}};

T.orbit={n:d=>d.items.length+(d.groups?1:0)+(d.final?1:0)+1,build(el,d){header(el,d);
  const b=h('div','body');const o=h('div','orbit');const N=d.items.length,R=d.r||210;
  o.appendChild(h('div','ocenter',md(d.center)));
  const ns=d.items.map((it,i)=>{const a=-Math.PI/2+2*Math.PI*i/N;const e=h('div','onode');
    e.style.left=(Math.cos(a)*R*1.45)+'px';e.style.top=(Math.sin(a)*R)+'px';
    e.innerHTML=`<div class="e">${it.e}</div><div class="t">${md(it.t)}</div>`;o.appendChild(e);return e;});
  b.appendChild(o);let lg=null,fn=null;
  if(d.groups){lg=h('div','legend');Object.values(d.groups).forEach(g=>lg.appendChild(h('span',null,`<i style="background:${g.c}"></i>${md(g.t)}`)));b.appendChild(lg);}
  if(d.final){fn=h('div','final',md(d.final));b.appendChild(fn);}el.appendChild(b);
  return st=>{const grp=d.groups&&st>N;ns.forEach((e,i)=>{vis(e,i<st);e.style.borderColor=grp?d.groups[d.items[i].g].c:'var(--blue)';
      e.style.background=grp?d.groups[d.items[i].g].c+'18':'#fff';});
    if(lg)vis(lg,grp);if(fn)vis(fn,st>N+(d.groups?1:0));};}};

T.myth={n:()=>2,build(el,d){header(el,d);
  const w=h('div','myth');const m=h('div','mcard m',`<span class="tag">❌ MYTH</span>“${md(d.myth)}”`);
  const st=h('div','stamp','BUSTED');m.appendChild(st);const f=h('div','mcard f',`<span class="tag">✅ FACT</span>${md(d.fact)}`);
  w.appendChild(m);w.appendChild(f);el.appendChild(w);
  return s=>{vis(st,s>0);vis(f,s>0);};}};

T.exam={n:()=>2,build(el,d){header(el,d);
  const w=h('div','exam');w.appendChild(h('div',null,'<span class="badge">📝 WRITE THIS IN THE EXAM</span>'));
  w.appendChild(h('div','eq',md(d.q)));const a=h('div','ea',md(d.a));w.appendChild(a);el.appendChild(w);
  return s=>vis(a,s>0);}};

T.table={n:d=>d.rows.length+1,build(el,d){header(el,d);
  const b=h('div','body');if(d.q)b.appendChild(h('div','q',md(d.q)));const t=h('table','t');
  t.innerHTML='<tr>'+d.head.map(x=>`<th>${md(x)}</th>`).join('')+'</tr>';
  const rs=d.rows.map(r=>{const tr=h('tr');tr.innerHTML=r.map(x=>`<td>${md(x)}</td>`).join('');t.appendChild(tr);return tr;});
  b.appendChild(t);el.appendChild(b);return st=>rs.forEach((r,i)=>vis(r,i<st));}};

T.image={n:d=>(d.points||[]).length+1,build(el,d){header(el,d);
  const b=h('div','body imgwrap'+(d.points&&d.points.length?' side':''));const fg=h('figure','img');
  fg.innerHTML=`<img src="${d.src}" alt="">`+(d.cap?`<figcaption>${md(d.cap)}</figcaption>`:'');b.appendChild(fg);
  const ps=(d.points||[]).map((x,i)=>{const e=h('div','item',`<div class="e" style="font-size:40px">${i+1}</div><div class="t" style="font-size:30px">${md(x)}</div>`);return e;});
  if(ps.length){const c=h('div','pts');ps.forEach(e=>c.appendChild(e));b.appendChild(c);}el.appendChild(b);
  return st=>ps.forEach((e,i)=>vis(e,i<st));}};

/* ---------- animated diagrams: cycle (ring of phases) and diagram (boxes + arrows) ---------- */
let uid=0;const PAL=['#185FA5','#0F6E56','#854F0B','#993C1D','#0C2B4A','#5B3FA0'];
function markers(id,cols){return '<defs>'+[...new Set(cols)].map(c=>`<marker id="${id}${c.slice(1)}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="${c}"/></marker>`).join('')+'</defs>';}
function drawIn(p){try{const L=p.getTotalLength();p.style.transition='none';p.style.strokeDasharray=L;p.style.strokeDashoffset=L;
  p.getBoundingClientRect();p.style.transition='stroke-dashoffset .9s ease, opacity .2s';p.style.strokeDashoffset=0;
  setTimeout(()=>{p.style.strokeDasharray='';p.style.strokeDashoffset='';},1000);}catch(e){}}
function nodeHTML(n,c){const sh=n.shape||'box';
  const inner=(sh==='person'?figSVG({color:c,mood:n.mood||'happy',pose:n.pose||'stand',acc:n.acc,scale:.55}):'')+
    `<div class="t">${md(n.t||'')}</div>${n.s?`<div class="s">${md(n.s)}</div>`:''}`;
  const st=`left:${n.x-n.w/2}px;top:${n.y-n.h/2}px;width:${n.w}px;height:${n.h}px;`+
    (['store','ext'].includes(sh)?`border-color:${c};`:`background:${c};`)+(n.fs?`font-size:${n.fs}px;`:'');
  return `<div class="dnode ${sh}" data-id="${n.id||''}" style="${st}">${inner}</div>`;}

T.cycle={n:d=>d.items.length+2,build(el,d){header(el,d);
  const b=h('div','body');if(d.q)b.appendChild(h('div','q',md(d.q)));const wrap=h('div','dgwrap');b.appendChild(wrap);
  const W=1480,H=700,N=d.items.length,id='cy'+(uid++),ac=d.ac||'#55606B';
  const cx=W/2,cy=d.q?410:350,rx=d.rx||(N>4?560:500),ry=d.ry||(d.q?205:250),bw=d.w||(N>5?250:290),bh=d.h||(N>5?110:125);
  const ang=i=>(-90+360*i/N)*Math.PI/180,P=a=>[cx+rx*Math.cos(a),cy+ry*Math.sin(a)],gap=d.gap||(N>4?0.3:0.36);
  let svg=`<svg class="dg" viewBox="0 0 ${W} ${H}">${markers(id,[ac])}`;
  for(let i=0;i<N;i++){if(d.open&&i===N-1)break;const [x1,y1]=P(ang(i)+gap),[x2,y2]=P(ang(i+1)-gap);
    svg+=`<path class="arc" d="M${x1},${y1} A${rx},${ry} 0 0 1 ${x2},${y2}" fill="none" stroke="${ac}" stroke-width="6" marker-end="url(#${id}${ac.slice(1)})"/>`;}
  svg+=`<path id="${id}p" d="M${cx},${cy-ry} A${rx},${ry} 0 1 1 ${cx-0.01},${cy-ry}" fill="none" stroke="none"/>`;
  if(!d.open)svg+=`<circle class="dot" r="14" fill="${COL.gold}" stroke="#fff" stroke-width="3"><animateMotion dur="${d.dur||7}s" repeatCount="indefinite"><mpath href="#${id}p"/></animateMotion></circle>`;
  wrap.innerHTML=svg+'</svg>';
  d.items.forEach((it,i)=>{const [x,y]=P(ang(i));wrap.insertAdjacentHTML('beforeend',nodeHTML(Object.assign({x,y,w:bw,h:bh},it),it.c||PAL[i%PAL.length]));});
  let ctr=null;if(d.center){ctr=h('div','dcenter',md(d.center));ctr.style.left=cx+'px';ctr.style.top=cy+'px';wrap.appendChild(ctr);}
  el.appendChild(b);const ns=[...wrap.querySelectorAll('.dnode')],arcs=[...wrap.querySelectorAll('.arc')],dot=wrap.querySelector('.dot');
  return (st,fw)=>{ns.forEach((e,i)=>{vis(e,i<st);e.classList.toggle('now',i===st-1&&st<=N);});
    arcs.forEach((a,i)=>{const on=i+1<st;if(on&&!a.classList.contains('on')&&fw)drawIn(a);a.classList.toggle('on',on);});
    if(dot)dot.classList.toggle('on',st>N);if(ctr)vis(ctr,st>N);};}};

T.diagram={n:d=>(d.steps?d.steps.length:d.nodes.length)+(d.note?1:0),build(el,d){header(el,d);
  const b=h('div','body');const wrap=h('div','dgwrap');b.appendChild(wrap);const W=1480,H=700,id='dg'+(uid++);
  const N={};d.nodes.forEach((n,i)=>N[n.id]=Object.assign({w:260,h:110,shape:'box',_c:n.c||PAL[i%PAL.length]},n));
  const steps=d.steps||d.nodes.map(n=>[n.id]);const listed=new Set(steps.flat());
  const clip=(n,tx,ty)=>{const dx=tx-n.x,dy=ty-n.y;if(!dx&&!dy)return[n.x,n.y];
    if(n.shape==='circle'){const r=Math.min(n.w,n.h)/2,L=Math.hypot(dx,dy);return[n.x+dx/L*r,n.y+dy/L*r];}
    const t=Math.min((n.w/2+4)/Math.abs(dx||1e-9),(n.h/2+4)/Math.abs(dy||1e-9));return[n.x+dx*t,n.y+dy*t];};
  const cols=(d.edges||[]).map(e=>e.c||'#55606B');let svg=`<svg class="dg" viewBox="0 0 ${W} ${H}">${markers(id,cols.length?cols:['#55606B'])}`;
  const E=(d.edges||[]).map((e,k)=>{const a=N[e.f],z=N[e.t];if(!a||!z)return null;const eid=e.id||(e.f+'>'+e.t),c=e.c||'#55606B';
    const mx=(a.x+z.x)/2,my=(a.y+z.y)/2,dx=z.x-a.x,dy=z.y-a.y,L=Math.hypot(dx,dy)||1,cv=e.curve||0,qx=mx-dy/L*cv,qy=my+dx/L*cv;
    const [x1,y1]=clip(a,cv?qx:z.x,cv?qy:z.y),[x2,y2]=clip(z,cv?qx:a.x,cv?qy:a.y);
    const pd=cv?`M${x1},${y1} Q${qx},${qy} ${x2},${y2}`:`M${x1},${y1} L${x2},${y2}`,mk=`url(#${id}${c.slice(1)})`;
    svg+=`<path id="${id}e${k}" class="edge" d="${pd}" fill="none" stroke="${c}" stroke-width="5" ${e.dash?'stroke-dasharray="12 10"':''} marker-end="${mk}" ${e.both?`marker-start="${mk}"`:''}/>`;
    if(e.flow!==false&&!e.dash)svg+=`<circle class="dot" r="9" fill="${COL.gold}" stroke="#fff" stroke-width="2"><animateMotion dur="${Math.max(1.4,L/240).toFixed(1)}s" repeatCount="indefinite"><mpath href="#${id}e${k}"/></animateMotion></circle>`;
    const nx=cv?-dy/L*Math.sign(cv):0,ny=cv?dx/L*Math.sign(cv):0;return {eid,e,k,lx:(cv?(mx+qx)/2:mx)+nx*18,ly:(cv?(my+qy)/2:my)+ny*18,side:nx<-0.35?'L':nx>0.35?'R':''};}).filter(Boolean);
  wrap.innerHTML=svg+'</svg>';
  d.nodes.forEach(n=>wrap.insertAdjacentHTML('beforeend',nodeHTML(N[n.id],N[n.id]._c)));
  E.forEach(x=>{if(x.e.label){const l=h('div','elabel'+(x.side?' '+x.side:''),md(x.e.label));l.style.left=x.lx+'px';l.style.top=x.ly+'px';l.dataset.id=x.eid;wrap.appendChild(l);}});
  let nt=null;if(d.note){nt=h('div','punch',md(d.note));nt.style.cssText+='position:absolute;left:0;right:0;bottom:0;margin:0';wrap.appendChild(nt);}
  el.appendChild(b);const paths=[...wrap.querySelectorAll('.edge')],dots=[...wrap.querySelectorAll('.dot')];
  return (st,fw)=>{const k=Math.min(st,steps.length-1),shown=new Set(steps.slice(0,k+1).flat()),now=new Set(steps[k]||[]);
    wrap.querySelectorAll('.dnode').forEach(e=>{vis(e,shown.has(e.dataset.id));e.classList.toggle('now',now.has(e.dataset.id)&&st<steps.length);});
    E.forEach((x,i)=>{const on=listed.has(x.eid)?shown.has(x.eid):(shown.has(x.e.f)&&shown.has(x.e.t));const p=wrap.querySelector('#'+id+'e'+x.k);
      if(on&&!p.classList.contains('on')&&fw&&!x.e.dash)drawIn(p);p.classList.toggle('on',on);
      const dt=p.nextElementSibling;if(dt&&dt.classList.contains('dot'))dt.classList.toggle('on',on);
      const l=wrap.querySelector(`.elabel[data-id="${x.eid}"]`);if(l)vis(l,on);});
    if(nt)vis(nt,st>=steps.length);};}};

/* scene: actors + beats. Each beat clears speech bubbles, then applies its actions.
   actions: ['say',id,text] ['think',id,text] ['mood',id,m] ['pose',id,p] ['move',id,x,y] ['show',id] ['hide',id]
            ['hold',id,emoji] ['sweat',id,bool] ['fx',id,'shake|bounce|pulse|spin'] ['label',id,text] ['emo',id,emoji] */
T.scene={n:d=>d.beats.length,build(el,d){header(el,d);
  const sc=h('div','scene');if(d.bg)sc.style.background=d.bg;const cap=h('div','caption');el.appendChild(sc);el.appendChild(cap);
  const nodes={};
  Object.entries(d.actors).forEach(([id,a])=>{const e=h('div','actor');sc.appendChild(e);nodes[id]=e;});
  function stateAt(k){const st={};Object.entries(d.actors).forEach(([id,a])=>st[id]=Object.assign({hidden:false},a,{bub:null}));
    for(let i=0;i<=k;i++){Object.values(st).forEach(a=>a.bub=null);(d.beats[i].do||[]).forEach(ac=>{const [op,id,v,w]=ac,a=st[id];if(!a)return;
      if(op==='say')a.bub={t:v,k:'say'};else if(op==='think')a.bub={t:v,k:'think'};else if(op==='mood')a.mood=v;else if(op==='pose')a.pose=v;
      else if(op==='move'){a.x=v;if(w!=null)a.y=w;}else if(op==='show')a.hidden=false;else if(op==='hide')a.hidden=true;
      else if(op==='hold')a.hold=v;else if(op==='sweat')a.sweat=v;else if(op==='label')a.label=v;else if(op==='emo')a.e=v;});}
    return st;}
  function render(k,fw){const st=stateAt(k);
    Object.entries(st).forEach(([id,a])=>{const e=nodes[id];
      const inner=(a.kind==='emoji')?`<div class="emo" style="font-size:${a.size||110}px">${a.e}</div>`
        :(a.kind==='text')?`<div class="emo" style="font-size:${a.size||40}px;font-weight:800;color:${a.color||COL.navy};white-space:nowrap">${md(a.e)}</div>`
        :figSVG(a);
      const key=inner+'|'+(a.label||'');
      if(e._key!==key){e.innerHTML=inner+(a.label?`<div class="lbl">${md(a.label)}</div>`:'');e._key=key;}
      e.querySelectorAll('.bubble').forEach(x=>x.remove());
      if(a.bub){const bb=h('div','bubble'+(a.bub.k==='think'?' think':'')+(a.x>1000?' r':''),md(a.bub.t));
        if(a.bubSize)bb.style.fontSize=a.bubSize+'px';e.appendChild(bb);}
      e.classList.toggle('gone',!!a.hidden);e.classList.toggle('txt',a.kind==='text');
      // position: x = centre, y = feet
      e.style.left=a.x+'px';e.style.top=a.y+'px';
    });
    const bt=d.beats[k];cap.innerHTML=bt.cap?`<span>${md(bt.cap)}</span>`:'';cap.style.display=bt.cap?'flex':'none';const L=(bt.cap||'').length;cap.classList.toggle('long',L>60&&L<=95);cap.classList.toggle('xlong',L>95);
    if(fw)(bt.do||[]).forEach(ac=>{if(ac[0]==='fx'){const e=nodes[ac[1]];const cl='fx-'+ac[2];e.classList.remove(cl);void e.offsetWidth;e.classList.add(cl);
      setTimeout(()=>e.classList.remove(cl),2200);}});
  }
  // first paint without transition
  Object.values(nodes).forEach(e=>e.style.transition='none');render(0,false);
  setTimeout(()=>Object.values(nodes).forEach(e=>e.style.transition=''),60);
  return (st,fw)=>render(st,fw);}};

/* ---------------- effects ---------------- */
function confetti(el){const cs=[COL.gold,COL.blue,COL.teal,COL.coral,'#7cc4ff'];
  for(let i=0;i<60;i++){const c=h('div','confetti');c.style.left=Math.random()*1600+'px';c.style.background=cs[i%5];
    c.style.animationDelay=(Math.random()*.6)+'s';el.appendChild(c);setTimeout(()=>c.remove(),2600);}}
function beep(){try{const a=new (window.AudioContext||window.webkitAudioContext)();[0,.35,.7].forEach(t=>{const o=a.createOscillator();
  const g=a.createGain();o.frequency.value=880;o.connect(g);g.connect(a.destination);g.gain.value=.15;o.start(a.currentTime+t);o.stop(a.currentTime+t+.22);});}catch(e){}}

const scriptAt=(d,st)=>{const x=d.script;if(!x)return '';if(Array.isArray(x))return x[Math.min(st,x.length-1)]&&st<x.length?x[st]:'';return st===0?x:'';};
/* when a slide has no written script, build a cue from the slide content itself */
const plain=x=>String(x==null?'':x).replace(/<br>/g,' ').replace(/<[^>]+>/g,'').replace(/\*\*/g,'').trim();
function autoScript(d,st){const P=plain,sub=(t,x)=>P(t)+(x?' — '+P(x):'');try{switch(d.type){
  case 'title':return `Introduce the session: ${P(d.title)}. ${P(d.sub)}`;
  case 'big':{const l=d.reveal?d.lines[st]:d.lines.map(x=>x.t||x).join(' ');return `Say it slowly and pause: “${P(l&&(l.t||l))}”`;}
  case 'scene':{const b=d.beats[st];const said=(b.do||[]).filter(x=>x[0]==='say'||x[0]==='think').map(x=>`${P((d.actors[x[1]]||{}).label||x[1])}: “${P(x[2])}”`);
    return `Tell the story: ${P(b.cap)}${said.length?' — '+said.join(' · '):''}`+(st===d.beats.length-1?' → Ask the class: what went wrong / what is the lesson?':'');}
  case 'reveal':{const N=d.items.length;if(st===0)return d.q?`Ask the class: ${P(d.q)} — take 2–3 answers, then reveal.`:`Introduce: ${P(d.title)}.`;
    if(st<=N){const it=d.items[st-1];return `Reveal and explain: ${sub(it.t,it.s)}.`;}return `Land the key line: ${P(d.punch)}`;}
  case 'cards':{const N=d.cards.length;if(st===0)return 'Students guess each card before you flip it (tap a card, or click to flip in order).';
    if(st<=N){const c=d.cards[st-1];return `Ask: “${P(c.f)}?” → Flip: ${sub(c.b,c.s)}.`;}return `Land the key line: ${P(d.punch)}`;}
  case 'sort':{if(st===0)return `Explain the game: ${P(d.q||'class shouts the answer, then I reveal')}. Bins: ${d.bins.map(b=>P(b.t)).join(' / ')}.`;
    const it=d.items[Math.ceil(st/2)-1];return st%2?`Ask: “${P(it.t)}” — ${P(d.ask||'which bin?')} Let them shout.`
      :`Answer: ${P(d.bins.find(b=>b.id===it.bin).t)}${it.w?' — '+P(it.w):''}. Explain why in one sentence.`;}
  case 'poll':return st===0?`Read the question: ${P(d.q)} — hands up for A, B, C, D (tap to count).`:`Answer: ${'ABCD'[d.ans]} — ${P(d.opts[d.ans])}. Why: ${P(d.why)}`;
  case 'tally':return `Ask: ${P(d.q||d.title)} — hands up for each, tap once per hand. Ask 1–2 students to tell their story.`;
  case 'timer':return `Give the task (${Math.round(d.secs/60)} min): ${d.task.map(t=>P(t.t||t)).join(' · ')} — tap the timer to start; walk around; then take 3 answers.`;
  case 'flow':{const N=d.steps.length;if(st===0)return `Introduce the sequence: ${P(d.title)}.`;if(st<=N){const x=d.steps[st-1];return `Step ${st}: ${sub(x.t,x.s)}.`;}
    return d.hi!=null?`Point to “${P(d.steps[d.hi].t)}”. ${P(d.note)}`:`Land it: ${P(d.note)}`;}
  case 'orbit':{const N=d.items.length;if(st===0)return `Centre: ${P(d.center)} — let's add its parts one by one.`;if(st<=N)return `Add: ${P(d.items[st-1].t)} — give one Model College example.`;
    if(d.groups&&st===N+1)return `Group them: ${Object.values(d.groups).map(g=>P(g.t)).join(' vs ')}.`;return `Land it: ${P(d.final)}`;}
  case 'cycle':{const N=d.items.length;if(st===0)return `Introduce the cycle: ${P(d.title)}.`;if(st<=N){const x=d.items[st-1];return `Phase ${st}: ${sub(x.t,x.s)}.`;}
    return `Close the loop — it repeats. ${P(d.center)}`;}
  case 'diagram':{const steps=d.steps||d.nodes.map(n=>[n.id]);if(st>=steps.length)return `Land it: ${P(d.note)}`;
    const ns=steps[st].map(id=>d.nodes.find(n=>n.id===id)).filter(Boolean),es=(d.edges||[]).filter(e=>steps[st].includes(e.id||(e.f+'>'+e.t))&&e.label);
    return 'Point to: '+[...ns.map(n=>sub(n.t,n.s)),...es.map(e=>'arrow “'+P(e.label)+'”')].join(' · ');}
  case 'myth':return st===0?`Ask: who believes this? “${P(d.myth)}” — hands up.`:`Bust it: ${P(d.fact)}`;
  case 'exam':return st===0?`Ask: how would you answer “${P(d.q)}” in the exam? Give 30 seconds.`:'Reveal the model answer; underline the key words; students copy it.';
  case 'table':return st===0?`Introduce the table: ${d.head.map(P).join(' · ')}.`:`Row ${st}: ${d.rows[st-1].map(P).join(' — ')}.`;
  case 'image':return st===0?`Show the picture: ${P(d.cap||d.title)}.`:`Point ${st}: ${P(d.points[st-1])}.`;
 }}catch(e){}return '';}
const titleOf=s=>String(s.title||s.q||(s.lines&&(s.lines[0].t||s.lines[0]))||s.type).replace(/<br>/g,' ');
/* ---------------- cue sheet / teacher script (?cues) ---------------- */
if(!window.STUDENT&&/[?&]cues/.test(location.search)){document.body.className='cues';
  let t=0,html=`<div class="cuesheet"><h1>${md(D.meta.title)} — teacher script</h1><p>${md(D.meta.sub||'')} · Planned ${S.reduce((a,s)=>a+(s.min||0),0).toFixed(0)} min · ▶ = click</p>`;
  S.forEach((s,i)=>{const t0=t;t+=s.min||0;
    html+=`<h3>${i+1}. ${md(titleOf(s))}</h3><div class="m">${s.type} · min ${Math.round(t0)}–${Math.round(t)}</div>`;
    {const n=T[s.type].n(s),L=s.script?(Array.isArray(s.script)?s.script:[s.script]):Array.from({length:n},(_,k)=>autoScript(s,k));html+='<div class="scr">'+L.map((x,k)=>x?`<p>${k?'<b>▶</b> ':''}${md(x)}</p>`:'').join('')+'</div>';}
    if(s.say&&s.say.length)html+='<div class="m">Must cover:</div><ul>'+s.say.map(x=>`<li>${md(x)}</li>`).join('')+'</ul>';});
  document.body.innerHTML=html+'</div>';return;}

/* ---------------- presenter window (?presenter) — opened with P, shown on the teacher's laptop ---------------- */
if(!window.STUDENT&&/[?&]presenter/.test(location.search)){document.body.className='presenter';
  let st={cur:0,step:0,t0:null},tk={};const key='ticks:'+D.meta.id,PS=[];S.reduce((a,s,i)=>{PS[i]=a;return a+(s.min||0);},0);
  const send=cmd=>{try{window.opener&&window.opener.postMessage({deck:D.meta.id,cmd},'*');}catch(e){}};
  function render(){try{tk=JSON.parse(localStorage.getItem(key)||'{}');}catch(e){}
    const d=S[st.cur],n=T[d.type].n(d),el2=st.t0?(Date.now()-st.t0)/60000:0,plan=PS[st.cur],late=st.t0&&el2>plan+(d.min||0)+1;
    const nx=st.step<n-1?(scriptAt(d,st.step+1)||autoScript(d,st.step+1)||'(next click on this slide)'):(st.cur<S.length-1?`New slide ${st.cur+2}: ${titleOf(S[st.cur+1])}`:'End of session');
    const t=tk[st.cur]||{};
    document.body.innerHTML=`<div class="pv"><div class="pv-top"><span>Slide ${st.cur+1}/${S.length} · ${md(titleOf(d))}</span>
      <span class="${late?'late':'ok'}">⏱ ${el2.toFixed(1)} min · plan ${plan.toFixed(0)}–${(plan+(d.min||0)).toFixed(0)}</span></div>
      <div class="pv-step">click ${st.step+1} of ${n}</div>
      <div class="pv-now">${scriptAt(d,st.step)?md(scriptAt(d,st.step)):'<span class="auto">auto cue</span>'+md(autoScript(d,st.step))}</div>
      <div class="pv-next"><b>NEXT ▸</b> ${md(nx)}</div>
      <div class="pv-h">Must cover on this slide (tap to tick)</div><ul>${(d.say||[]).map((x,j)=>`<li data-j="${j}" class="${t[j]?'ok':''}">${md(x)}</li>`).join('')}</ul>
      <div class="pv-btn"><button id="pb">◀ back</button><button id="nb">next ▶</button></div>
      <div class="dim" style="font-size:14px;margin-top:10px">Keep this window on your laptop; the slides window goes on the projector. ← → also work here.</div></div>`;
    document.getElementById('pb').onclick=()=>send('prev');document.getElementById('nb').onclick=()=>send('next');
    document.querySelectorAll('li[data-j]').forEach(li=>li.onclick=()=>{tk[st.cur]=tk[st.cur]||{};tk[st.cur][li.dataset.j]=!tk[st.cur][li.dataset.j];
      try{localStorage.setItem(key,JSON.stringify(tk));}catch(e){}render();});}
  addEventListener('message',e=>{const m=e.data;if(m&&m.deck===D.meta.id&&m.state){st=m.state;render();}});
  addEventListener('keydown',e=>{if(['ArrowRight',' ','PageDown','Enter'].includes(e.key)){e.preventDefault();send('next');}
    else if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){e.preventDefault();send('prev');}});
  setInterval(render,10000);render();send('hello');return;}

/* ---------------- runtime ---------------- */
const stage=$('#stage');let cur=0,step=0,inst=null,el=null,t0=null,ticks={},auto=null;
try{ticks=JSON.parse(localStorage.getItem('ticks:'+D.meta.id)||'{}');}catch(e){}
const plannedStart=[];S.reduce((a,s,i)=>{plannedStart[i]=a;return a+(s.min||0);},0);
const nOf=i=>T[S[i].type].n(S[i]);

function fit(){const k=Math.min(innerWidth/1600,innerHeight/900);stage.style.transform=`scale(${k})`;}
addEventListener('resize',fit);fit();

function show(i,s,fw){if(el){if(el._cleanup)el._cleanup();el.remove();}
  cur=Math.max(0,Math.min(S.length-1,i));const d=S[cur];el=h('div','slide');stage.insertBefore(el,$('#foot'));
  inst=T[d.type].build(el,d);fitBody(el);step=s==='end'?nOf(cur)-1:(s||0);inst(step,fw);chrome();history.replaceState(null,'','#'+(cur+1));}
/* if a slide's content is taller/wider than the screen (long lists, many steps), shrink it to fit — nothing is ever cut off */
function fitBody(el){const b=el.querySelector(':scope > .body');if(!b||el.querySelector('.actor'))return;
  const jc=b.style.justifyContent;b.style.justifyContent='flex-start';
  const cw=b.clientWidth,ch=b.clientHeight,sw=b.scrollWidth,sh=b.scrollHeight;b.style.justifyContent=jc;
  const k=Math.min(1,cw/sw,ch/sh);if(k>0.985)return;
  Object.assign(b.style,{right:'auto',bottom:'auto',width:cw/k+'px',height:ch/k+'px',transformOrigin:'0 0',scale:String(k)});}
function go(st,fw){step=st;inst(step,fw);chrome();}
function next(){stopAuto();if(!t0)t0=Date.now();if(step<nOf(cur)-1)go(step+1,true);else if(cur<S.length-1)show(cur+1,0,true);}
function prev(){stopAuto();if(step>0)go(step-1,false);else if(cur>0)show(cur-1,'end',false);}
let pw=null;function pushState(){try{if(pw&&!pw.closed)pw.postMessage({deck:D.meta.id,state:{cur,step,t0}},'*');}catch(e){}}
function chrome(){const N=nOf(cur);$('#dots').innerHTML=N>1?Array.from({length:N},(_,i)=>`<i class="${i<=step?'on':''}"></i>`).join(''):'';
  $('#cnt').textContent=`${D.meta.short||''}  ·  ${cur+1} / ${S.length}`;$('#prog').style.width=(100*(cur+1)/S.length)+'%';teacher();pushState();}

function teacher(){const p=$('#teacher');if(!p.classList.contains('on'))return;const d=S[cur];
  const el2=t0?(Date.now()-t0)/60000:0,plan=plannedStart[cur],late=t0&&el2>plan+(d.min||0)+1;
  try{ticks=JSON.parse(localStorage.getItem('ticks:'+D.meta.id)||'{}');}catch(e){}
  const tk=ticks[cur]||{},sc=scriptAt(d,step)||autoScript(d,step);
  let html=(sc?`<div class="tnow">▶ ${md(sc)}</div>`:'')+`<h4><span>🎙 SAY THIS — slide ${cur+1}: ${md(d.title||'')}</span><span class="${late?'late':'time-ok'}">⏱ plan ${plan.toFixed(0)}–${(plan+(d.min||0)).toFixed(0)} min · now ${el2.toFixed(1)} min</span></h4><ul>`;
  (d.say||[]).forEach((x,j)=>html+=`<li data-j="${j}" class="${tk[j]?'ok':''}">${md(x)}</li>`);html+='</ul>';
  if(cur===S.length-1){const miss=[];S.forEach((s,i)=>(s.say||[]).forEach((x,j)=>{if(!(ticks[i]||{})[j])miss.push(`${i+1}: ${x}`);}));
    html+=`<h4 style="margin-top:18px"><span>⚠ Not ticked this session (${miss.length})</span></h4><ul>`+miss.slice(0,40).map(x=>`<li>${md(x)}</li>`).join('')+'</ul>';}
  html+='<div class="keys">P presenter window (laptop) · Tap a point to tick it · T hide · G overview · F fullscreen · A autoplay scene · ←/→ step</div>';
  p.innerHTML=html;p.querySelectorAll('li[data-j]').forEach(li=>li.onclick=ev=>{ev.stopPropagation();const j=li.dataset.j;
    ticks[cur]=ticks[cur]||{};ticks[cur][j]=!ticks[cur][j];try{localStorage.setItem('ticks:'+D.meta.id,JSON.stringify(ticks));}catch(e){}teacher();});}
setInterval(()=>{if($('#teacher').classList.contains('on')&&t0)teacher();},15000);

function overview(){const o=$('#ov');o.classList.toggle('on');if(!o.classList.contains('on'))return;
  o.innerHTML=S.map((s,i)=>`<div data-i="${i}" class="${i===cur?'cur':''}"><small>${i+1} · ${s.type}${s.chap?' · '+s.chap:''}</small>${md(s.title||(s.lines&&(s.lines[0].t||s.lines[0]))||s.q||'')}</div>`).join('');
  o.querySelectorAll('div').forEach(x=>x.onclick=ev=>{ev.stopPropagation();o.classList.remove('on');show(+x.dataset.i,0,true);});}
function stopAuto(){if(auto){clearInterval(auto);auto=null;}}
function autoplay(ms){stopAuto();auto=setInterval(()=>{if(step<nOf(cur)-1)go(step+1,true);else stopAuto();},ms||(S[cur].auto||3200));}
/* presenter window: if the browser blocks the pop-up, say so and offer a button (a click is always allowed) */
const presURL=()=>location.href.split('#')[0].split('?')[0]+'?presenter';
function openPresenter(){let w=null;try{w=window.open(presURL(),'it242presenter','width=1000,height=780');}catch(e){}
  if(w){pw=w;try{w.focus();}catch(e){}setTimeout(pushState,600);setTimeout(pushState,1500);return;}
  let m=$('#pblock');if(!m){m=h('div','no-adv');m.id='pblock';document.body.appendChild(m);}
  m.innerHTML=`<b>The browser blocked the presenter window.</b><br>Click the button, or allow pop-ups for this file (icon at the right of the address bar).<br>
    <button id="pbgo">Open presenter window</button> <button id="pbx">close</button>
    <div class="dim">Or open this link on the laptop: <a href="${presURL()}" target="it242presenter">presenter</a></div>`;
  m.style.display='block';$('#pbgo').onclick=e=>{e.stopPropagation();m.style.display='none';openPresenter();};
  $('#pbx').onclick=e=>{e.stopPropagation();m.style.display='none';};}
window.DECKAPI={show,next,prev,autoplay,nOf:()=>nOf(cur),openPresenter};

addEventListener('keydown',e=>{const k=e.key;
  if(['ArrowRight',' ','PageDown','Enter'].includes(k)){e.preventDefault();next();}
  else if(['ArrowLeft','PageUp','Backspace'].includes(k)){e.preventDefault();prev();}
  else if(window.STUDENT&&'tTpP'.includes(k)){}
  else if(k==='t'||k==='T'){$('#teacher').classList.toggle('on');teacher();}
  else if(k==='g'||k==='G')overview();
  else if(k==='p'||k==='P')openPresenter();
  else if(k==='f'||k==='F'){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();}
  else if(k==='a'||k==='A'){auto?stopAuto():autoplay();}
  else if(k==='Home')show(0,0);else if(k==='End')show(S.length-1,0);});
addEventListener('message',e=>{const m=e.data;if(!m||m.deck!==D.meta.id)return;if(m.cmd==='next')next();else if(m.cmd==='prev')prev();else if(m.cmd==='hello'){if(!pw)pw=e.source;pushState();}});
stage.addEventListener('click',e=>{if(e.target.closest('.no-adv,#teacher,#ov'))return;next();});
const hm=(location.hash||'').slice(1).split('.'),start=parseInt(hm[0])||1;
show(start-1,0,false);if(hm[1]){const n=nOf(cur);go(hm[1]==='e'?n-1:Math.min(n-1,parseInt(hm[1])||0),true);}
})();
