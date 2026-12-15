function run(raws,shas){const variants=["returns","OHLC","dates","rotated"];
function month(s,y,m){
const rows=s.trim().split(/\r?\n/);if(!/^\d{13},/.test(rows[0]))rows.shift();
const t0=Date.UTC(y,m-1,1),h=[];
if(rows.length!==(m===5?44640:43200))throw Error("rows");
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
 rowsOut.push({minute:j*60,day:t.getUTCDate(),y:+(dy>0),X:[a.map(q=>q.body),o,[...o,...a.flatMap(q=>q.dates)],[...o,...a.flatMap(q=>q.rotation)]]});
}
return rowsOut;
}
const avg=x=>x.reduce((s,v)=>s+v,0)/x.length;
const sig=x=>1/(1+Math.exp(-x));
const mul=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);


function close(s,y,m){
 let v=s.trim().split(/\r?\n/);if(!/^\d{13},/.test(v[0]))v.shift();
 if(v.length!==(m===5?44640:43200))throw Error("rows");
 return v.map((r,j)=>{const a=r.split(",").map(Number);if(a.length!==5||a.some(x=>!Number.isFinite(x))||a[0]!==Date.UTC(y,m-1,1)+j*60000)throw Error("grid");return a[4];});
}
function panel(y,m,i){
 const B=close(raws[i],y,m),A=close(raws[i+1],y,m);if(B.some((v,i)=>v>A[i]))throw Error("quote crossing");
 return month(raws[i],y,m).map(q=>{
  const j=q.minute,x=B[j+59]-B[j-1],z=A[j+59]-A[j-1];
  if(+(x>0)!==q.y)throw Error("target mismatch");
  return {...q,ys:[Math.sign(x),Math.sign(z),Math.sign(x+z)]};
 });
}
const may=panel(2019,5,0),jun=panel(2019,6,2);
function complete(a){const keys=[...new Set(a.map(q=>q.day))];return keys.map(d=>a.filter(q=>q.day===d&&q.ys.every(Boolean))).filter(q=>q.length===9);}
const MA=complete(may),JA=complete(jun),n=Math.min(MA.length,JA.length);
if(n<15)throw Error("fewer than 15 train days");
function fit(train){const mods=[];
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

return mods;
}

const trains=[MA.slice(-n).flat(),JA.slice(-n).flat()];trains.push(trains.flat());
const earlier=[...month(raws[8],2017,6),...month(raws[9],2018,6)];
const fits=[fit(trains[2]),fit([...trains[2],...earlier])];
let state=20261215;const rand=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return Math.floor(state*n/4294967296);};
const years={};
for(const yr of [2020,2021]){
 const orig=panel(yr,6,yr===2020?4:6),a=orig.filter(x=>x.ys[2]),days=[...new Set(a.map(q=>q.day))].map(d=>a.filter(q=>q.day===d));

 a.forEach(x=>{x.probs=fits.map(month=>month.map(f=>f(x)));x.right=x.probs.map(U=>U.map(p=>(p>.5)===(x.ys[2]>0)));});
 function ba(z,f,arm){const u=z.filter(q=>q.ys[2]>0),d=z.filter(q=>q.ys[2]<0);
   return u.length&&d.length?(avg(u.map(x=>+x.right[f][arm]))+avg(d.map(x=>+x.right[f][arm])))/2:NaN;}
 function gain(z,f){return 100*(ba(z,f,2)-ba(z,f,0));}
 const rows=[0,1].map(f=>({BA:variants.map((_,j)=>ba(a,f,j)),
 Brier:variants.map((_,j)=>avg(a.map(o=>(o.probs[f][j]-(o.ys[2]>0))**2))),gain:gain(a,f)}));
 const test=[];
 for(let n=0;n<2000;n++){
   const q=days.flatMap(()=>days[rand(days.length)]);
   const a0=gain(q,0),b0=gain(q,1);
   if(Number.isFinite(a0)&&Number.isFinite(b0))test.push([b0,b0-a0]);
 }
 const ci=[0,1].map(i=>{const x=test.map(x=>x[i]).sort((a,b)=>a-b);return [x[x.length*.025|0],x[x.length*.975|0]];});
 years[yr]={n:a.length,short:rows[0],long:rows[1],pooledGainPP95:ci[0],deltaLongShortPP95:ci[1]};
}
return {source_shas:shas,n_short:trains[2].length,n_long:trains[2].length+earlier.length,train_days:trains.map(q=>[...new Set(q.map(q=>q.day))]),train_label_flips:trains.map(q=>q.filter(a=>a.ys[0]!==a.ys[1]).length),branches:variants,years};
}
const fs=require('node:fs');const crypto=require('node:crypto');const data=process.argv.slice(2).map(p=>fs.readFileSync(p,'utf8'));const ids=data.map(s=>crypto.createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex'));console.log(JSON.stringify(run(data,ids),null,2));
