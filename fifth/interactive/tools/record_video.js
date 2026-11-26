// Record story scenes to MP4.  One-time setup (in this tools folder):  npm install
//   node record_video.js ../IT242_U1_S1.html 24            → videos/IT242_U1_S1_slide24.mp4
//   node record_video.js ../IT242_U1_S1.html 2 4 my_name   → slides 2–4 as one video
// Needs Google Chrome and ffmpeg (Mac: brew install ffmpeg). Change CHROME below on Windows.
const pp=require('puppeteer-core'),path=require('path'),{execSync}=require('child_process'),fs=require('fs');
const CHROME=process.platform==='win32'?'C:/Program Files/Google/Chrome/Application/chrome.exe'
  :'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
(async()=>{const [,,html,a,z0,name0]=process.argv;const z=z0&&!isNaN(z0)?+z0:+a,name=isNaN(z0)?z0:name0;
 if(!html||!a){console.log('usage: node record_video.js <deck.html> <fromSlide> [toSlide] [name]');return;}
 const file=path.resolve(html),out=path.join(path.dirname(file),'videos');fs.mkdirSync(out,{recursive:true});
 const base=path.basename(file,'.html')+'_'+(name||('slide'+a+(z!==+a?'-'+z:'')));
 const b=await pp.launch({executablePath:CHROME,headless:'new',defaultViewport:{width:1600,height:900}});
 const p=await b.newPage();await p.goto('file://'+file+'#'+a);await new Promise(r=>setTimeout(r,800));
 const webm=path.join(out,base+'.webm');const rec=await p.screencast({path:webm});
 for(;;){await new Promise(r=>setTimeout(r,3600));
   const [cur,done]=await p.evaluate(()=>[+location.hash.slice(1),document.querySelectorAll('#dots i.on').length>=DECKAPI.nOf()]);
   if(cur>=z&&done)break;await p.keyboard.press('ArrowRight');}
 await new Promise(r=>setTimeout(r,1500));await rec.stop();await b.close();
 execSync(`ffmpeg -loglevel error -y -i "${webm}" -vf "fps=30,format=yuv420p" -c:v libx264 -crf 23 -movflags +faststart "${path.join(out,base+'.mp4')}"`);
 fs.unlinkSync(webm);console.log('saved videos/'+base+'.mp4');})();
