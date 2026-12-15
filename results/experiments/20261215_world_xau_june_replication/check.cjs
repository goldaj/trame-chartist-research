function run(raws,shas){const variants=["returns","OHLC","dates","rotated"];
function month(s,y){
const rows=s.trim().split(/\r?\n/);if(!/^\d{13},/.test(rows[0]))rows.shift();
const t0=Date.UTC(y,5,1),h=[];
if(rows.length!==43200)throw Error("rows");
for(let j=0;j<rows.length;j+=5){
 const v=rows.slice(j,j+5).map((r,k)=>{const a=r.split(",").map(Number),[t,o,hi,lo,c]=a;if(a.length!==5||a.some(x=>!Number.isFinite(x))||t!==t0+(j+k)*60000||!(lo>0&&lo<=Math.min(c,o)&&hi>=Math.max(c,o)))throw Error("feed");return [o,hi,lo,c]});
 const b=[v[0][0],Math.max(...v.map(q=>q[1])),Math.min(...v.map(q=>q[2])),v[4][3]];
 (h[j/60|0]??=[]).push(b);
}
const rowsOut=[];
const info=a=>{const [o]=a[0],hi=a.map(q=>q[1]),lo=a.map(q=>q[2]),H=Math.max(...hi),L=Math.min(...lo),c=a.at(-1)[3];
const x=hi.indexOf(H),z=lo.indexOf(L);
const rr=(a,k)=>a.map((_,i)=>a[(i+12-k)%12]);
return {active:H>L,body:Math.log(c/o),ohlc:[H,L,c].map(x=>Math.log(x/o)),dates:[x/11,z/11],rotation:[rr(hi,4).indexOf(H)/11,rr(lo,4).indexOf(L)/11], close:c};};
const candles=h.map(info);
for(let j=3;j<candles.length;j++){
 const t=new Date(t0+j*3600000),hr=t.getUTCHours(),wd=t.getUTCDay(); if(hr<9||hr>=18||wd===0||wd===6)continue;
 const a=candles.slice(j-3,j),next=candles[j];if([...a,next].some(c=>!c.active))continue;
 const dy=next.close-a.at(-1).close;if(dy===0)continue;
 const o=a.flatMap(q=>q.ohlc);
 rowsOut.push({day:t.getUTCDate(),y:+(dy>0),X:[a.map(q=>q.body),o,[...o,...a.flatMap(q=>q.dates)],[...o,...a.flatMap(q=>q.rotation)]]});
}
return rowsOut;
}
const avg=x=>x.reduce((s,v)=>s+v,0)/x.length;
const sig=x=>1/(1+Math.exp(-x));
const mul=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
const samples=raws.map((s,i)=>month(s,2019+i)),train=samples[0],mods=[];
for(let j=0;j<4;j++){
 const x=train.map(r=>r.X[j]),ms=x[0].map((_,i)=>avg(x.map(z=>z[i]))),sd=ms.map((m,i)=>Math.sqrt(avg(x.map(z=>(z[i]-m)**2)))||1);
 const transform=r=>[1,...r.map((v,i)=>(v-ms[i])/sd[i])],z=x.map(transform);let w=z[0].map(()=>0);
 for(let it=0;it<1600;it++){
   let g=w.map((v,i)=>i===0?0:0.1*v);
   for(let k=0;k<z.length;k++){let e=(sig(mul(w,z[k]))-train[k].y)/z.length;for(let i=0;i<g.length;i++)g[i]+=e*z[k][i];}
   w=w.map((v,i)=>v-0.18*g[i]);
 }
 mods.push(r=>sig(mul(w,transform(r.X[j]))));
}
let state=20261215;const rand=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return Math.floor(state*n/4294967296);};
const years={};
for(let i=1;i<=2;i++){
 const a=samples[i],days=[...new Set(a.map(q=>q.day))].map(d=>a.filter(q=>q.day===d));
 a.forEach(q=>{q.probs=mods.map(f=>f(q));q.hit=q.probs.map(p=>(p>.5)===Boolean(q.y));});
 const ba=(q,j)=>{let u=q.filter(r=>r.y),d=q.filter(r=>!r.y);return u.length&&d.length?(avg(u.map(x=>+x.hit[j]))+avg(d.map(x=>+x.hit[j])))/2:NaN;};
 const deltas=mods.map(()=>[]);
 for(let z=0;z<2000;z++){
   const q=days.flatMap(()=>days[rand(days.length)]),b=ba(q,0);
   if(Number.isFinite(b))for(let j=0;j<4;j++)deltas[j].push(100*(ba(q,j)-b));
 }
 years[2019+i]={n:a.length,days:days.length,up:a.filter(r=>r.y).length, arms:Object.fromEntries(variants.map((v,j)=>{let q=deltas[j].sort((a,b)=>a-b);return [v,{BA:ba(a,j),Brier:avg(a.map(r=>(r.probs[j]-r.y)**2)),deltaPP95:[q[q.length*.025|0],q[q.length*.975|0]]}];}))};
}
return {source_shas:shas,n_train:train.length,years,configuration:{steps:1600,lr:.18,L2:.1,bootstrap:2000,seed:20261215}};
}
const fs=require('node:fs');const crypto=require('node:crypto');const data=process.argv.slice(2).map(p=>fs.readFileSync(p,'utf8'));const ids=data.map(s=>crypto.createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex'));console.log(JSON.stringify(run(data,ids),null,2));
