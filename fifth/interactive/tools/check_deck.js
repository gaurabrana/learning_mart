// Checks a session content file before building.  node tools/check_deck.js u2_s1.js
// Errors (✖) stop the build; warnings (⚠) are advice.
const fs=require('fs'),vm=require('vm');
const file=process.argv[2];const errs=[],warns=[];
const ctx={window:{}};vm.createContext(ctx);
try{vm.runInContext(fs.readFileSync(file,'utf8'),ctx,{filename:file});}
catch(e){console.log(`✖ ${file}: JavaScript syntax error — ${e.message}\n  (usually a missing comma, bracket or quote; an apostrophe inside '…' must be written \\')`);process.exit(1);}
const D=ctx.window.DECK;
if(!D||!D.meta||!Array.isArray(D.slides)){console.log('✖ file must set window.DECK = {meta:{…}, slides:[…]}');process.exit(1);}
['id','title','short'].forEach(k=>{if(!D.meta[k])errs.push(`meta.${k} is missing`);});
const NEED={title:['title'],big:['lines'],scene:['actors','beats'],reveal:['items'],cards:['cards'],sort:['bins','items'],
  poll:['q','opts','ans','why'],tally:['opts'],timer:['task','secs'],flow:['steps'],orbit:['center','items'],
  myth:['myth','fact'],image:['src'],cycle:['items'],diagram:['nodes'],exam:['q','a'],table:['head','rows']};
const POSES=['stand','wave','up','point','pointL','shrug','facepalm','think','type','hold','hands','sit','thinking','celebrate','explain','typing','holding','sitting','standing','waving','pointing'];
const MOODS=['happy','big','sad','neutral','shocked','angry','confused','worried','think','thinking','curious','calm','smile','smiling','excited','joy','laugh','surprised','scared','nervous','upset','mad','puzzled'];
const OPS=['say','think','mood','pose','move','show','hide','hold','sweat','fx','label','emo'];
let mins=0;const noScript=[];
D.slides.forEach((s,i)=>{const at=`slide ${i+1} (${s.type}${s.title?': '+s.title:''})`;
  if(!NEED[s.type]){errs.push(`${at}: unknown type "${s.type}" — use one of ${Object.keys(NEED).join(', ')}`);return;}
  NEED[s.type].forEach(k=>{if(s[k]==null)errs.push(`${at}: missing "${k}"`);});
  if(s.min==null)warns.push(`${at}: no "min" (planned minutes)`);else mins+=s.min;
  if(!s.say||!s.say.length)warns.push(`${at}: no "say" points for the teacher panel`);
  if(s.type==='diagram'&&s.nodes){const ids=new Set(s.nodes.map(n=>n.id));const eids=new Set((s.edges||[]).map(e=>e.id||(e.f+'>'+e.t)));
    s.nodes.forEach(n=>{if(n.x==null||n.y==null)errs.push(`${at}: node "${n.id}" needs x and y`);else if(n.x<0||n.x>1480||n.y<0||n.y>700)warns.push(`${at}: node "${n.id}" is outside the 1480×700 area`);});
    (s.edges||[]).forEach(e=>{if(!ids.has(e.f)||!ids.has(e.t))errs.push(`${at}: edge ${e.f}→${e.t} uses a node id that does not exist`);});
    (s.steps||[]).flat().forEach(x=>{if(!ids.has(x)&&!eids.has(x))errs.push(`${at}: step item "${x}" is not a node id or edge id (edge id = "from>to" or its id)`);});}
  if(s.script&&Array.isArray(s.script)&&NEED[s.type]){const n=({title:()=>1,tally:()=>1,timer:()=>1,reveal:x=>x.items.length+1+(x.punch?1:0),cards:x=>x.cards.length+1+(x.punch?1:0),sort:x=>2*x.items.length+1,poll:()=>2,
    flow:x=>x.steps.length+1+(x.hi!=null?1:0)+(x.note&&x.hi==null?1:0),orbit:x=>x.items.length+(x.groups?1:0)+(x.final?1:0)+1,myth:()=>2,exam:()=>2,
    table:x=>x.rows.length+1,image:x=>(x.points||[]).length+1,scene:x=>x.beats.length,big:x=>x.reveal?x.lines.length:1,cycle:x=>x.items.length+2,
    diagram:x=>(x.steps?x.steps.length:x.nodes.length)+(x.note?1:0)})[s.type];
    if(n){try{const k=n(s);if(s.script.length!==k)errs.push(`${at}: script has ${s.script.length} lines but the slide has ${k} clicks — exactly one line per click, or the presenter goes out of step`);}catch(e){}}}
  if(!s.script)noScript.push(i+1);
  if(Array.isArray(s.script)){const FILL=/^\s*(this (row|item|step|point|card|phase)\s*:)|explain how it supports|^\s*for this (point|row|item)\b|connect .{1,40} to the .{0,30}example\s*\.?\s*$|explain (this|the) (row|item|point|step)|\b(todo|tbd|lorem|placeholder)\b|^\s*\.\.\.\s*$/i;
    s.script.forEach((l,k)=>{if(!String(l).trim()||FILL.test(l))errs.push(`${at}: script entry ${k+1} is filler ("${String(l).slice(0,50)}…") — write what the teacher actually says about what is on screen at that click`);});
    const clean=x=>String(x||'').replace(/<[^>]+>|\*\*/g,'').replace(/[^a-z0-9]/gi,'').toLowerCase();
    const onSlide=[s.punch,s.note,s.final,s.center].map(clean).filter(Boolean);
    s.script.forEach((l,k)=>{if(onSlide.includes(clean(l)))warns.push(`${at}: script entry ${k+1} only repeats the slide text — add the why or an example`);});
    const seen={};s.script.forEach((l,k)=>{const key=String(l).trim().toLowerCase();if(key&&seen[key]!=null)errs.push(`${at}: script entries ${seen[key]+1} and ${k+1} are identical — each click needs its own line`);else seen[key]=k;});}
  // timing: is each item explained one click BEFORE it appears?
  if(Array.isArray(s.script)){const L=({reveal:x=>x.items.map(o=>o.t),cards:x=>x.cards.map(o=>o.f+' '+(o.b||'')),flow:x=>x.steps.map(o=>o.t),
      table:x=>x.rows.map(r=>r[0]),cycle:x=>x.items.map(o=>o.t),orbit:x=>x.items.map(o=>o.t),image:x=>x.points||[]})[s.type];
    if(L){const STOP=new Set('this that with from they their there what when which will have into each your about only also than then them these those were been more most'.split(' '));
      const kw=t=>[...new Set(String(t).replace(/<[^>]+>|\*\*/g,'').toLowerCase().match(/[a-z]{4,}/g)||[])].filter(w=>!STOP.has(w));
      const has=(line,ws)=>line!=null&&ws.some(w=>String(line).toLowerCase().includes(w));
      let early=0,ok=0;L(s).forEach((t,k)=>{const ws=kw(t);if(!ws.length)return;const now=has(s.script[k+1],ws),before=s.script.slice(0,k+1).some(l=>has(l,ws));
        if(now)ok++;else if(before)early++;});
      if(early>=2&&early>ok)errs.push(`${at}: script runs ONE CLICK EARLY — entry ${1} already explains item 1 before it is revealed. Each entry must talk about what is on screen now (see "What is on screen at each entry" in PROMPT.md)`);}}
  if(s.type==='image'&&s.src&&!fs.existsSync(require('path').resolve(require('path').dirname(file),s.src)))errs.push(`${at}: image file not found: ${s.src}`);
  if(s.type==='poll'&&s.opts&&(s.ans<0||s.ans>=s.opts.length))errs.push(`${at}: ans must be 0–${s.opts.length-1} (0 = A)`);
  if(s.type==='poll'&&s.opts&&s.opts.length>4)errs.push(`${at}: max 4 options`);
  if(s.type==='sort'&&s.bins&&s.items)s.items.forEach(it=>{if(!s.bins.some(b=>b.id===it.bin))errs.push(`${at}: item "${it.t}" has bin "${it.bin}" but bins are ${s.bins.map(b=>b.id)}`);});
  if(s.type==='cards'&&s.cards&&s.cards.length>8)warns.push(`${at}: more than 8 cards will be cramped`);
  if(s.type==='reveal'&&s.items&&s.items.length>(s.cols?4:5))warns.push(`${at}: many items — consider splitting`);
  if(s.type==='orbit'&&s.groups)s.items.forEach(it=>{if(!s.groups[it.g])errs.push(`${at}: item "${it.t}" has group "${it.g}" not in groups`);});
  if(s.type==='scene'&&s.actors&&s.beats){
    Object.entries(s.actors).forEach(([id,a])=>{if(a.x==null||a.y==null)errs.push(`${at}: actor "${id}" needs x and y`);
      if(!a.kind){if(a.pose&&!POSES.includes(a.pose))errs.push(`${at}: actor "${id}" pose "${a.pose}" — use ${POSES}`);
        if(a.mood&&!MOODS.includes(a.mood))errs.push(`${at}: actor "${id}" mood "${a.mood}" — use ${MOODS}`);}
      if(a.x>1560||a.x<40)if(!s.beats.some(b=>(b.do||[]).some(d=>d[0]==='move'&&d[1]===id)))warns.push(`${at}: actor "${id}" is off-screen (x=${a.x}) and never moves in`);});
    // layout: things the chatbot cannot see
    const ents=Object.entries(s.actors);
    ents.forEach(([id,a])=>{const txt=String(a.e||'').replace(/<[^>]+>|\*\*/g,'');
      const w=a.kind==='text'?txt.length*(a.size||40)*0.55:a.kind==='emoji'?Math.max(a.size||110,String(a.label||'').length*15):Math.max(190,String(a.label||'').length*15);
      const moves=s.beats.some(b=>(b.do||[]).some(d=>d[0]==='move'&&d[1]===id));
      if(!moves&&(a.x-w/2<0||a.x+w/2>1600))warns.push(`${at}: actor "${id}" is cut off at the ${a.x<800?'left':'right'} edge — move x to ${Math.round(a.x<800?w/2+20:1580-w/2)}`);
      if(a.kind==='text'&&a.y>130&&a.y<470){const near=ents.filter(([qid,q])=>!q.kind&&Math.abs(q.x-a.x)<120+txt.length*(a.size||40)*0.28);
        const speaks=near.some(([qid])=>s.beats.some(b=>(b.do||[]).some(d=>(d[0]==='say'||d[0]==='think')&&d[1]===qid)));
        if(near.length&&a.y>250)warns.push(`${at}: text "${id}" at y=${a.y} overlaps a person's head — use y 80–130 (or y ≥ 470 on the ground)`);
        else if(speaks)warns.push(`${at}: text "${id}" at y=${a.y} can collide with a speech bubble — use y 80–130`);}});
    const texts=ents.filter(([,a])=>a.kind==='text').map(([id,a])=>{const n=String(a.e||'').replace(/<[^>]+>|\*\*/g,'').length*(a.size||40)*0.55;return {id,l:a.x-n/2,r:a.x+n/2,y:a.y};});
    texts.forEach((t,k)=>texts.slice(k+1).forEach(u=>{if(Math.abs(t.y-u.y)<50&&t.l<u.r&&u.l<t.r)warns.push(`${at}: texts "${t.id}" and "${u.id}" overlap — shorten, use a smaller size, or move one`);}));
    const people=ents.filter(([,a])=>!a.kind);
    people.forEach(([i,a],k)=>people.slice(k+1).forEach(([j,b2])=>{if(Math.abs(a.x-b2.x)<170&&Math.abs(a.y-b2.y)<100)warns.push(`${at}: people "${i}" and "${j}" are closer than 170px — spread their x values`);}));
    s.beats.forEach((b,j)=>{(b.do||[]).forEach(d=>{const w=`${at} beat ${j+1}`;
      if(!OPS.includes(d[0]))errs.push(`${w}: unknown action "${d[0]}" — use ${OPS}`);
      else if(!s.actors[d[1]])errs.push(`${w}: action "${d[0]}" uses actor "${d[1]}" which is not in actors`);
      if(d[0]==='pose'&&!POSES.includes(d[2]))errs.push(`${w}: pose "${d[2]}" — use ${POSES}`);
      if(d[0]==='mood'&&!MOODS.includes(d[2]))errs.push(`${w}: mood "${d[2]}" — use ${MOODS}`);
      if((d[0]==='say'||d[0]==='think')&&String(d[2]).length>60)warns.push(`${w}: bubble "${d[2]}" is long (>60 chars) — shorten it`);});
      if(b.cap&&b.cap.length>120)warns.push(`${at} beat ${j+1}: caption is very long (>120 chars) — shorten it`);});}
});
if(noScript.length)warns.push(`${noScript.length} slide(s) have no "script" for the teacher: ${noScript.join(', ')}`);
const tgt=D.meta.min||50;if(mins&&(mins<tgt-6||mins>tgt+2))warns.push(`planned minutes add up to ${mins.toFixed(1)} — aim for about ${tgt-2}–${tgt}${D.meta.min?' (meta.min)':''}`);
warns.forEach(w=>console.log('⚠ '+w));errs.forEach(e=>console.log('✖ '+e));
console.log(`${file}: ${D.slides.length} slides, ${mins.toFixed(1)} min, ${errs.length} error(s), ${warns.length} warning(s)`);
process.exit(errs.length?1:0);
