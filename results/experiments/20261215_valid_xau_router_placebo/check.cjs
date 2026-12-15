function run(raws,shas){const variants=["returns","OHLC","dates","rotated"];
function month(s,y,m){
const rows=s.trim().split(/\r?\n/);if(!/^\d{13},/.test(rows[0]))rows.shift();
const t0=Date.UTC(y,m-1,1),h=[];
if(rows.length!==((m===5||m===7)?44640:43200))throw Error("rows");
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
 if(v.length!==((m===5||m===7)?44640:43200))throw Error("rows");
 return v.map((r,j)=>{const a=r.split(",").map(Number);if(a.length!==5||a.some(x=>!Number.isFinite(x))||a[0]!==Date.UTC(y,m-1,1)+j*60000)throw Error("grid");return a[4];});
}
function panel(y,m,i){
 const B=close(raws[i],y,m),A=close(raws[i+1],y,m);if(B.some((v,i)=>v>A[i]))throw Error("quote crossing");
 return month(raws[i],y,m).map(q=>{
  const j=q.minute,x=B[j+59]-B[j-1],z=A[j+59]-A[j-1];
  if(+(x>0)!==q.y)throw Error("target mismatch");
  return {...q,spread:(A[j-1]-B[j-1])/B[j-1],ys:[Math.sign(x),Math.sign(z),Math.sign(x+z)]};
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

const M=fit(trains[2]),logit=p=>Math.log(p/(1-p));
function predict(q) {
 q.probs=[M[0](q),M[2](q)];
 q.pred=q.probs.map(p=>p>.5);
 const f=q.probs.map(x=>Math.abs(logit(x)));
 q.Z=[...f,+q.pred[1],q.spread,...[0,3,6].map(i=>q.X[1][i]-q.X[1][i+1])];
 q.y=+(q.ys[2]>0);
 q.disagreement=q.pred[0]!==q.pred[1];
 return q;
}
const T=panel(2020,6,4).filter(q=>q.ys[2]).map(predict).filter(q=>q.disagreement);

function router(k){
 const xs=T.map(q=>q.Z.slice(0,k)),m=xs[0].map((_,i)=>avg(xs.map(x=>x[i]))),
 d=m.map((v,i)=>Math.sqrt(avg(xs.map(x=>(x[i]-v)**2)))||1);
 const sc=x=>[1,...x.map((v,i)=>(v-m[i])/d[i])];
 const x=xs.map(sc), y=T.map(q=>+(q.pred[1]===Boolean(q.y)));
 let w=x[0].map(()=>0);
 for(let it=0;it<1600;it++){
   let g=w.map((v,i)=>i===0?0:0.1*v);
   for(let k=0;k<x.length;k++){let e=(sig(mul(w,x[k]))-y[k])/x.length;for(let i=0;i<g.length;i++)g[i]+=e*x[k][i];}
   w=w.map((v,i)=>v-0.18*g[i]);
 }
 return q=>sig(mul(w,sc(q.Z.slice(0,k))))>.5;
}
const basic=router(3),world=router(7);
const mods={
 returns:q=>q.pred[0],dates:q=>q.pred[1],
 margin:q=>q.Z[1]>q.Z[0]?q.pred[1]:q.pred[0],
 router:q=>q.disagreement&&basic(q)?q.pred[1]:q.pred[0],
 spread:q=>q.disagreement&&world(q)?q.pred[1]:q.pred[0]
};
const N=Object.keys(mods);
function assess(E){
for(const q of E){
 q.right=Object.fromEntries(N.map(k=>[k,mods[k](q)===Boolean(q.y)]));
 q.right.oracle=q.right.returns||q.right.dates;
}
function ba(z,k){let u=z.filter(x=>x.y),d=z.filter(x=>!x.y);return u.length&&d.length?(avg(u.map(x=>+x.right[k]))+avg(d.map(x=>+x.right[k])))/2:NaN;}
const days=[...new Set(E.map(q=>q.day))].map(d=>E.filter(q=>q.day===d));
let state=20261215;const rand=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return Math.floor(state*n/4294967296);};
const S=Array.from({length:2000},()=>days.flatMap(()=>days[rand(days.length)]));
const results={};
for(const k of [...N,"oracle"]){
 const v=S.map(q=>100*(ba(q,k)-ba(q,"returns"))).filter(Number.isFinite).sort((a,b)=>a-b);
 results[k]={ba:ba(E,k),fixes:E.filter(q=>q.right[k]&&!q.right.returns).length,harms:E.filter(q=>!q.right[k]&&q.right.returns).length,deltaPP95:[v[v.length*.025|0],v[v.length*.975|0]]};
}
return {n:E.length,test_disagreement:E.filter(x=>x.disagreement).length,results};}

const J=panel(2021,6,6).filter(q=>q.ys[2]).map(predict);
const L=panel(2021,7,8).filter(q=>q.ys[2]).map(predict);
const june=assess(J),july=assess(L);
const A=[...J.map(q=>({...q,month:6})),...L.map(q=>({...q,month:7}))];
const all=[0,1].map(k=>A.filter(x=>x.y===k).length);
const w=q=>.5/all[q.y];
const in0=T.map(q=>q.Z[0]).sort((a,b)=>a-b),mid=in0[in0.length>>1];
const real=A.map(q=>q.right.router!==q.right.returns);
if(real.filter(Boolean).length!==12)throw Error("replay regression");
const score=sel=>A.reduce((s,q,i)=>s+w(q)*+(sel[i]?q.right.dates:q.right.returns),0);
const b=score(A.map(()=>false)),actual=score(real);
let state=20261215;const rng=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return Math.floor(state*n/4294967296);};
const nulls={};
for(const match of [false,true]){
 const g=new Map();
 A.forEach((q,i)=>{
    if(!q.disagreement)return;
    const k=JSON.stringify([q.month,q.pred[0],match&&(q.Z[0]<mid)]);
    (g.get(k)??g.set(k,[]).get(k)).push(i);
 });
 const cells=[...g.values()];
 let pool=[];
 for(let v=0;v<256;v++){
    let p=A.map(()=>false);
    for(const a of cells){
      let j=rng(a.length);
      for(let i=0;i<a.length;i++)p[a[i]]=real[a[(i+j)%a.length]];
    }
    if(p.filter(Boolean).length!==12)throw Error("count");
    pool.push(score(p));
 }
 pool.sort((a,b)=>a-b);
 nulls[match?"plus_margin":"sign"]={n_cells:cells.length,nontrivial:cells.filter(a=>a.some(i=>real[i])&&a.some(i=>!real[i])).length,
  median:pool[128],q05_95:[pool[12],pool[243]],better_or_equal:pool.filter(x=>x>=actual-1e-12).length};
}
return {source_shas:shas,n:A.length,disagreed:A.filter(q=>q.disagreement).length,changes:real.filter(Boolean).length,
  baseline:b,actual,deltaPP:100*(actual-b),train_median_margin:mid,nulls};
}
const fs=require('node:fs');const crypto=require('node:crypto');const data=process.argv.slice(2).map(p=>fs.readFileSync(p,'utf8'));const ids=data.map(s=>crypto.createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex'));console.log(JSON.stringify(run(data,ids),null,2));
