import fs from "node:fs"; import zlib from "node:zlib"; import path from "node:path"; import os from "node:os";
// Usage: node scripts/amdahl-p.mjs FILE... (share of a backup and a restore spent in zlib)
const files = process.argv.slice(2);
const med = a => a.sort((x,y)=>x-y)[a.length>>1];
for (const f of files) {
  const size = fs.statSync(f).size; const R = 7; const t = {rd:[],gz:[],wr:[],gu:[],rd2:[],wr2:[]};
  const out = path.join(os.tmpdir(), "p_test.gz"), out2 = path.join(os.tmpdir(), "p_test.raw");
  for (let i=0;i<R;i++){
    let a=performance.now(); const b=fs.readFileSync(f); let c=performance.now(); t.rd.push(c-a);
    const g=zlib.gzipSync(b,{level:6}); a=performance.now(); t.gz.push(a-c);
    fs.writeFileSync(out,g); c=performance.now(); t.wr.push(c-a);
    a=performance.now(); const g2=fs.readFileSync(out); c=performance.now(); t.rd2.push(c-a);
    const u=zlib.gunzipSync(g2); a=performance.now(); t.gu.push(a-c);
    fs.writeFileSync(out2,u); c=performance.now(); t.wr2.push(c-a);
  }
  const m=Object.fromEntries(Object.entries(t).map(([k,v])=>[k,med(v)]));
  const backup=m.rd+m.gz+m.wr, restore=m.rd2+m.gu+m.wr2;
  console.log(JSON.stringify({file:path.basename(f),MB:+(size/1e6).toFixed(2),ms:Object.fromEntries(Object.entries(m).map(([k,v])=>[k,+v.toFixed(2)])),p_backup:+(m.gz/backup).toFixed(3),p_restore:+(m.gu/restore).toFixed(3)}));
}
fs.rmSync(path.join(os.tmpdir(),"p_test.gz"),{force:true}); fs.rmSync(path.join(os.tmpdir(),"p_test.raw"),{force:true});
