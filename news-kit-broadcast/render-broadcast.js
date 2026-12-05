// usage: node render-broadcast.js <outPrefix>  -> <prefix>-1..5.png (2160x2700) and <prefix>-story-1..4.jpg (native 1080x1920)
const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',args:['--no-sandbox','--allow-file-access-from-files']});const out=process.argv[2];
async function shot(s,story){const p=await b.newPage({viewport:{width:1080,height:story?1920:1350},deviceScaleFactor:story?1:2});
p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+path.join(__dirname,'broadcast.html')+`?s=${s}&f=${story?'story':'feed'}`);await p.waitForFunction(()=>window.done);await p.waitForTimeout(500);
const over=await p.evaluate(()=>{const f=[...document.querySelectorAll('.main,.fill,.tick')].filter(e=>e.scrollHeight>e.clientHeight+2||e.scrollWidth>e.clientWidth+2).map(e=>e.className+' '+e.scrollHeight+'/'+e.clientHeight+' w'+e.scrollWidth);return f});
if(over.length)console.log('OVERFLOW',s,story,over);
await p.screenshot(story?{path:`${out}-story-${s}.jpg`,quality:95,type:'jpeg'}:{path:`${out}-${s}.png`});await p.close();}
for(let s=1;s<=5;s++)await shot(s,false);for(let s=1;s<=4;s++)await shot(s,true);await b.close();})();
