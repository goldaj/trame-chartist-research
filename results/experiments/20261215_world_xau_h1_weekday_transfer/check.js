"use strict";
function run(O,from,to){
const z=(p)=>1/(1+Math.exp(-p)),sum=(a)=>a.reduce((s,v)=>s+v,0),mean=(a)=>sum(a)/a.length;
const rows=[],pins={},missing=[];let flat=0;
function tok(a){let d=0;for(let i=0;i<a.length;i++){d+=a[i];if(Math.abs(d)>=.0004)return [Math.sign(d),(i+1)/a.length];}return [0,0];}
const rot=(a)=>[a[0],...a.slice(2,-1),a[1],a.at(-1)];
for(const d of Object.keys(O).sort()){
 const {lines,sha}=O[d],v=lines.trim().split(/\r?\n/).map(x=>x.split(",").map(Number)), t=Date.parse(d+"T06:00:00Z");
 if(pins[d.slice(0,7)]&&pins[d.slice(0,7)]!==sha)throw Error(d+" sha");
 pins[d.slice(0,7)]=sha;
 if(v.length!==720||v.some(([u,o,h,l,c],i)=>u!==t+i*60000||l>Math.min(o,c)||h<Math.max(o,c)||o<=0||c<=0)){missing.push(d);continue;}
 const Q=Array.from({length:12},(_,i)=>v.slice(i*60,i*60+60).map(x=>Math.log(x[4])));
 for(let i=4;i<12;i++){
   const L=Q.slice(i-4,i);const r=L.map(p=>p.at(-1)-p[0]);
   const a=L.slice(1).map(p=>p.slice(1).map((w,j)=>w-p[j]));
   const R=Q[i].at(-1)-Q[i-1].at(-1);flat+=R===0;
   rows.push({d,y:Number(R>0),arms:[[...r,...r.map(Math.abs)],[...r,...r.map(Math.abs),...a.flatMap(tok)],[...r,...r.map(Math.abs),...a.flatMap(v=>tok(rot(v)))]]});
 }
}
const A=rows.filter(x=>x.d>=from&&x.d<to),B=rows.filter(x=>x.d>="2021-07-01");
const models=[];
for(let c=0;c<3;c++){
 const L=A.map(r=>r.arms[c]),k=L[0].length;
 const mu=L[0].map((_,j)=>mean(L.map(q=>q[j]))),sd=mu.map((u,j)=>Math.max(1e-10,Math.sqrt(mean(L.map(q=>(q[j]-u)**2)))));
 const scale=x=>[1,...x.map((v,j)=>(v-mu[j])/sd[j])],X=L.map(scale),Y=A.map(r=>r.y),C=sum(Y);
 let U=Array(k+1).fill(0);
 for(let it=0;it<800;it++){const G=Array(k+1).fill(0);for(let i=0;i<X.length;i++){
   const e=(z(sum(X[i].map((v,j)=>v*U[j])))-Y[i])*.5/(Y[i]?C:Y.length-C);
   X[i].forEach((v,j)=>G[j]+=e*v);
 }U=U.map((v,j)=>v-.1*(G[j]+(j?.1*v:0)));}
 models.push(x=>z(sum(scale(x).map((v,j)=>v*U[j]))));
}
const y=B.map(x=>x.y),w=B.map((x)=>[mean(A.map(v=>v.y)),...models.map((f,j)=>f(x.arms[j]))]);
const H=[0,1,2,3].map(j=>w.map((q,i)=>Number((q[j]>.5)===Boolean(y[i]))));
const groups=[...new Set(B.map(x=>x.d))].map(d=>B.map((x,i)=>x.d===d?i:-1).filter(i=>i>=0));
function ba(h,I){let p=0,n=0,f=0,g=0;for(const i of I){if(y[i]){p++;f+=h[i];}else{n++;g+=h[i];}}return p&&n?.5*(f/p+g/n):null;}
let rng=20261215;const rand=()=>((rng=(Math.imul(1664525,rng)+1013904223)|0)>>>0)/4294967296;
const samples=Array.from({length:2000},()=>Array.from({length:groups.length},()=>groups[Math.floor(rand()*groups.length)]).flat()).filter(s=>ba(H[1],s)!==null);
const idx=B.map((_,i)=>i);
const scores=H.map((h,j)=>{const D=samples.map(i=>100*(ba(h,i)-ba(H[1],i))).sort((a,b)=>a-b);return {ba:ba(h,idx),brier:mean(w.map((p,i)=>(p[j]-y[i])**2)),fix:sum(h.map((v,i)=>+(v>H[1][i]))),harm:sum(h.map((v,i)=>+(v<H[1][i]))),ci_pp:[D[Math.floor(D.length*.025)],D[Math.floor(D.length*.975)]]};});
return {raw:{H,y,groups},n_train:A.length,n_test:B.length,train_up:sum(A.map(x=>x.y)),test_up:sum(y),flat,missing,pins,days:groups.length,scores:Object.fromEntries(["majority","simple","grammar","rotation"].map((k,i)=>[k,scores[i]]))};
}

function all(O){
const W={short:run(O,"2021-01-01","2021-07-01"),old:run(O,"2020-07-01","2021-01-01"),long:run(O,"2020-01-01","2021-07-01")};
const R=W.short.raw, y=R.y, groups=R.groups;
function ba(h,I){let p=0,n=0,f=0,g=0;for(const i of I){if(y[i]){p++;f+=h[i];}else{n++;g+=h[i];}}return p&&n?.5*(f/p+g/n):null;}
let rng=20261215;const rand=()=>((rng=(Math.imul(1664525,rng)+1013904223)|0)>>>0)/4294967296;
const samples=Array.from({length:2000},()=>Array.from({length:groups.length},()=>groups[Math.floor(rand()*groups.length)]).flat()).filter(s=>ba(R.H[1],s)!==null);
for(const [k,v] of Object.entries(W)){
 if(String(v.raw.y)!==String(y)||JSON.stringify(v.raw.groups)!==JSON.stringify(groups))throw Error("different cohort");
 for(const [j,name] of ["majority","simple","grammar","rotation"].entries()){
   const d=samples.map(I=>100*(ba(v.raw.H[j],I)-ba(R.H[j],I))).sort((a,b)=>a-b);
   v.scores[name].ci_pp_vs_short=[d[Math.floor(d.length*.025)],d[Math.floor(d.length*.975)]];
 }
}
for(const v of Object.values(W))delete v.raw;
return W;}

function transfer(O){
 const L=Object.keys(O).sort(),train=L.filter(d=>d<"2021-07-01"),test=L.filter(d=>d>="2021-07-01");
 const time=d=>new Date(d+"T00:00:00Z");
 if(train.length!==36||test.length!==24)throw Error("wrong cohort");
 for(const d of L){
   const t=time(d),Y=t.getUTCFullYear(),m=t.getUTCMonth(),n=t.getUTCDate();
   const first=1+(2-new Date(Date.UTC(Y,m,1)).getUTCDay()+7)%7;
   const good=d<"2021-07-01"?[first,first+14]:[first+1,first+2,first+15,first+16];
   if(!good.includes(n))throw Error("non-frozen date");
 }
 const res=all(O);
 if(res.long.n_test!==192 || res.long.n_train!==288 ||res.short.n_train!==96 ||res.old.n_train!==96) throw Error("not comparable");
 return {dates:L,results:res};
}
console.log(JSON.stringify(transfer(JSON.parse(require("node:fs").readFileSync(process.argv[2],"utf8"))),null,2));
