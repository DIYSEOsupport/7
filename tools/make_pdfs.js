const { chromium } = require('playwright');
// Rebuilds pdf/seven-grill-menu.pdf and pdf/server-playbook.pdf (links stay clickable).
// Run from the repo root: node tools/make_pdfs.js
const ROOT=require('path').resolve(__dirname,'..');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:900}});
const e=[];p.on('pageerror',x=>e.push(x.message));

await p.goto('file://'+ROOT+'/index.html');await p.waitForTimeout(1500);
await p.click('#paper-open');await p.waitForTimeout(500);
await p.emulateMedia({media:'print'});
await p.pdf({path:ROOT+'/pdf/seven-grill-menu.pdf',format:'Letter',printBackground:true,scale:0.8,margin:{top:'0.4in',bottom:'0.4in',left:'0.4in',right:'0.4in'}});
const q=await b.newPage();await q.goto('file://'+ROOT+'/server_cheat_sheet.html');await q.waitForTimeout(1200);
await q.emulateMedia({media:'print'});
await q.pdf({path:ROOT+'/pdf/server-playbook.pdf',format:'Letter',printBackground:true,scale:0.92,margin:{top:'0',bottom:'0',left:'0',right:'0'}});
console.log('errors:',e.join()||'none');await b.close();})();
