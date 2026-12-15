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

const M=month(raws[0],2019,5),J=month(raws[1],2019,6);
function complete(a){const keys=[...new Set(a.map(q=>q.day))];return keys.map(d=>a.filter(q=>q.day===d)).filter(q=>q.length===9);}
const MA=complete(M),JA=complete(J),n=Math.min(MA.length,JA.length);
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
const trains=[MA.slice(-n).flat(),JA.slice(-n).flat()], fits=trains.map(fit);
let state=20261215;const rand=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return Math.floor(state*n/4294967296);};

const years={};
function close(s){
 let v=s.trim().split(/\r?\n/);if(!/^\d{13},/.test(v[0]))v.shift();
 if(v.length!==43200)throw Error("rows");
 return v.map((r,j)=>{const a=r.split(",").map(Number);if(a.length!==5||a.some(x=>!Number.isFinite(x))||a[0]!==Date.UTC(2021,5,1)+j*60000)throw Error("grid");return a[4];});
}
const B=close(raws[2]),A=close(raws[3]);
if(B.some((v,i)=>v>A[i]))throw Error('ask below bid');
const orig=month(raws[2],2021,6);
for(const q of orig){
 const j=q.minute, x=B[j+59]-B[j-1],z=A[j+59]-A[j-1];
 if(+(x>0)!==q.y)throw Error("target mismatch");
 q.Y=[Math.sign(x),Math.sign(z),Math.sign(x+z)];
 q.pred=fits.map(mods=>mods.map(f=>f(q)>.5));
}
const v=orig.filter(q=>q.Y.every(Boolean)),groups=[...new Set(v.map(q=>q.day))].map(d=>v.filter(q=>q.day===d));
const dy=(z,fit,arm,k)=>{const p=z.filter(q=>q.Y[k]>0),n=z.filter(q=>q.Y[k]<0);if(!p.length||!n.length)return NaN;
 return (avg(p.map(q=>+q.pred[fit][arm]))+avg(n.map(q=>+!q.pred[fit][arm])))/2;};
const R=[];
for(let f=0;f<2;f++){
 const A=[0,1,2].map(k=>variants.map((_,j)=>dy(v,f,j,k)));
 const gains=A.map(q=>100*(q[2]-q[0]));let bs=[];
 for(let n=0;n<2000;n++){const q=groups.flatMap(()=>groups[rand(groups.length)]),G=[0,1].map(k=>100*(dy(q,f,2,k)-dy(q,f,0,k)));if(G.every(Number.isFinite))bs.push(G[1]-G[0]);}
 bs.sort((a,b)=>a-b);
 R.push({BA:A,deltaPP:gains,ask_minus_bid_pp:gains[1]-gains[0],diffCI95:[bs[bs.length*.025|0],bs[bs.length*.975|0]]});
}
years[2021]={n:v.length,flat_excluded:orig.length-v.length,three_targets:["bid","ask","mid"],
bid_ask_flip:v.filter(q=>q.Y[0]!==q.Y[1]).length,
bid_mid_flip:v.filter(q=>q.Y[0]!==q.Y[2]).length,
bidTargetWeightOnFlips:v.filter(q=>q.Y[0]!==q.Y[1]).reduce((s,q)=>s+.5/v.filter(a=>a.Y[0]===q.Y[0]).length,0),
model_arms:variants,May:R[0],June:R[1]};
return {source_shas:shas,complete_days:{May:MA.length,June:JA.length},n_train:9*n,selected_days:trains.map(t=>[...new Set(t.map(q=>q.day))]),years};
}
const fs=require('node:fs');const crypto=require('node:crypto');const data=process.argv.slice(2).map(p=>fs.readFileSync(p,'utf8'));const ids=data.map(s=>crypto.createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex'));console.log(JSON.stringify(run(data,ids),null,2));
