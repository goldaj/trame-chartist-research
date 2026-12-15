"use strict";
function run(O,at){
const z=(p)=>1/(1+Math.exp(-p)),sum=(a)=>a.reduce((s,v)=>s+v,0),mean=(a)=>sum(a)/a.length;
const rows=[],pins={},missing=[], G={};let flat=0;
function tok(a){let d=0;for(let i=0;i<a.length;i++){d+=a[i];if(Math.abs(d)>=.0004)return [Math.sign(d),(i+1)/a.length];}return [0,0];}
const rot=(a)=>[a[0],...a.slice(2,-1),a[1],a.at(-1)];
for(const d of Object.keys(O).sort()){
 const {lines,sha}=O[d],v=lines.trim().split(/\r?\n/).map(x=>x.split(",").map(Number)), t=Date.parse(d+"T06:00:00Z");
 if(pins[d.slice(0,7)]&&pins[d.slice(0,7)]!==sha)throw Error(d+" sha");
 pins[d.slice(0,7)]=sha;
 if(v.length!==720||v.some(([u,o,h,l,c],i)=>u!==t+i*60000||l>Math.min(o,c)||h<Math.max(o,c)||o<=0||c<=0)){missing.push(d);continue;}
 const Q=Array.from({length:12},(_,i)=>v.slice(i*60,i*60+60).map(x=>Math.log(x[4])));

 G[d]=Q;
}
const i=at-6;
for(const d of Object.keys(G).sort()){
 const u=Date.parse(d+"T00:00:00Z"), wd=new Date(u).getUTCDay();
 if(wd!==3)continue;
 const d1=new Date(u+86400000).toISOString().slice(0,10);
 if(!G[d1])continue;
 const Q=G[d],L=Q.slice(i-4,i);const r=L.map(p=>p.at(-1)-p[0]);
 const a=L.slice(1).map(p=>p.slice(1).map((w,j)=>w-p[j]));
 const R=G[d1][i-1].at(-1)-Q[i-1].at(-1);flat+=R===0;
 const g=d;
 rows.push({d,g,y:Number(R>0),arms:[[...r,...r.map(Math.abs)],[...r,...r.map(Math.abs),...a.flatMap(tok)],[...r,...r.map(Math.abs),...a.flatMap(v=>tok(rot(v)))]]});
}
const A=rows.filter(x=>x.d<"2019-01-01"),B=rows.filter(x=>x.d>="2019-01-01");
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
const groups=[...new Set(B.map(x=>x.g))].map(d=>B.map((x,i)=>x.g===d?i:-1).filter(i=>i>=0));
function ba(h,I){let p=0,n=0,f=0,g=0;for(const i of I){if(y[i]){p++;f+=h[i];}else{n++;g+=h[i];}}return p&&n?.5*(f/p+g/n):null;}
let rng=20261215;const rand=()=>((rng=(Math.imul(1664525,rng)+1013904223)|0)>>>0)/4294967296;
const samples=Array.from({length:2000},()=>Array.from({length:groups.length},()=>groups[Math.floor(rand()*groups.length)]).flat()).filter(s=>ba(H[1],s)!==null);
const idx=B.map((_,i)=>i);
const scores=H.map((h,j)=>{const D=samples.map(i=>100*(ba(h,i)-ba(H[1],i))).sort((a,b)=>a-b);return {ba:ba(h,idx),brier:mean(w.map((p,i)=>(p[j]-y[i])**2)),fix:sum(h.map((v,i)=>+(v>H[1][i]))),harm:sum(h.map((v,i)=>+(v<H[1][i]))),ci_pp:[D[Math.floor(D.length*.025)],D[Math.floor(D.length*.975)]]};});
return {Y:y,n_train:A.length,n_test:B.length,train_up:sum(A.map(x=>x.y)),test_up:sum(y),flat,missing,pins,days:groups.length,scores:Object.fromEntries(["majority","simple","grammar","rotation"].map((k,i)=>[k,scores[i]]))};
}


function frozen(O){
   const E=[];for(const y of [2017,2018,2019])for(let m=0;m<12;m++){
      const d0=new Date(Date.UTC(y,m,1)).getUTCDay(),f=1+(3-d0+7)%7;
      for(const d of [f+7,f+21]){
         if((m===11&&d>=23&&d<=26)||(m===10&&d+1>=22&&d+1<=28))continue;
         for(const z of [d,d+1])E.push(new Date(Date.UTC(y,m,z)).toISOString().slice(0,10));
      }
   }
   if(E.sort().join()!==Object.keys(O).sort().join())throw Error("frozen dates differ");
   const out={};for(const h of [15,16,17]){const v=run(O,h);if(v.n_train!==46||v.n_test!==22||v.days!==22)throw Error("cohort incomplete");out[h]=v;}
   for(const v of Object.values(out)){v.label_changes_vs_16=v.Y.filter((y,i)=>y!==out[16].Y[i]).length;}
   for(const v of Object.values(out))delete v.Y;
   return {dates:E,results:out};
}

console.log(JSON.stringify(frozen(JSON.parse(require("node:fs").readFileSync(process.argv[2],"utf8"))),null,2));
