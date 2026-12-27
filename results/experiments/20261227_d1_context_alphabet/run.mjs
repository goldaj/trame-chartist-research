function run(csv){
const assert=(v,m)=>{if(!v)throw Error(m)};
const fnv=s=>{let h=14695981039346656037n;for(let i=0;i<s.length;i++){h=BigInt.asUintN(64,(h^BigInt(s.charCodeAt(i)))*1099511628211n)}return h.toString(16).padStart(16,"0")};
const lines=csv.trimEnd().split("\n");assert(lines.length===3654,"line count");assert(lines[0]==="datetime_utc,open,high,low,close,volume","header");const day=86400000;
const data=lines.slice(1).map((l,i)=>{let [dt,o,h,lo,c,v]=l.split(",");const date=dt.slice(0,10);assert(Date.parse(date+"T00:00:00Z")===Date.UTC(2012,0,1)+i*day,"date gap");assert(Number.isFinite(+c)&&+c>0,"invalid close");return {date,p:+c}});
assert(data.at(-1).date==="2021-12-31","reserve boundary");const price=data.map(d=>d.p);
const sign=(p,i)=> +(p[i]>p[i-1]);
const feature=(p,t,d)=>{assert(t>=8&&t<p.length,"context missing");const c=2*sign(p,t-2)+sign(p,t-1);const k=d==="switch"?((c===0||c===3)?8:1):d;return {c,x:Math.log(p[t]/p[t-k])/Math.sqrt(k)}};
const symbol=(x,pair)=>x<=pair[0]?0:x<=pair[1]?1:2;
const sample=[1,2,1,2,1,2,1,2,4,8,2];assert(feature(sample,8,1).x!==feature(sample,8,8).x,"duration fixture");const changed=sample.slice();changed[9]=2000;changed[10]=0.1;for(const d of [1,3,8,"switch"])assert(JSON.stringify(feature(sample,8,d))===JSON.stringify(feature(changed,8,d)),"future invariance");
assert(symbol(0,[-1,1])!==symbol(0,[1,2]),"context symbol");assert(symbol(1,[1,2])===0&&symbol(2,[1,2])===1&&symbol(Number.MAX_VALUE,[1,2])===2,"boundary case");
let missing=false;try{feature(sample,7,1)}catch{missing=true}assert(missing,"missing context");
const isTrain=r=>r.target<="2019-12-31";const quantile=(sorted,q)=>sorted[Math.floor(q*(sorted.length-1))];
const cells=(rows,pairs,labels)=>{let n=Array(12).fill(0),y=Array(12).fill(0);rows.forEach((r,i)=>{const a=r.c*3+symbol(r.x,pairs[r.c]);n[a]++;y[a]+=labels?labels[i]:r.y});return {n,y}};
const nll=(n,y)=>{const p=(y+1)/(n+2);return -y*Math.log(p)-(n-y)*Math.log1p(-p)};
const pairsFor=(rows,grid,base,mode,labels)=>{const fixed=Array.from({length:4},()=>base),pairs=[];for(let i=0;i<grid.length;i++)for(let j=i+1;j<grid.length;j++)if(grid[i]<grid[j])pairs.push([grid[i],grid[j]]);if(mode==="FIXE")return {thresholds:fixed,reverts:0};
let thresholds=fixed.map(x=>x.slice()),reverts=0;
if(mode==="GLOBAL"){let best=Infinity,chosen=null;for(const p of pairs){const a=cells(rows,[p,p,p,p],labels);if(a.n.some(x=>x<20))continue;const score=a.n.reduce((s,n,i)=>s+nll(n,a.y[i]),0);if(score<best){best=score;chosen=p}}return {thresholds:chosen?[chosen,chosen,chosen,chosen]:fixed,reverts:chosen?0:4}}
for(let c=0;c<4;c++){let best=Infinity,chosen=null;for(const p of pairs){const a=cells(rows,[p,p,p,p],labels);const ns=a.n.slice(c*3,c*3+3),ys=a.y.slice(c*3,c*3+3);if(ns.some(n=>n<20))continue;const score=ns.reduce((s,n,i)=>s+nll(n,ys[i]),0);if(score<best){best=score;chosen=p}}if(chosen)thresholds[c]=chosen;else reverts++}
return {thresholds,reverts}};
assert(pairsFor([{c:0,x:0,y:1}],[-1,0,1],[-1,1],"CONTEXT").reverts===4,"fallback");
const metrics=(r,pred,probs)=>{let n=[0,0],correct=[0,0],ll=0;for(let i=0;i<r.length;i++){const y=r[i].y;n[y]++;correct[y]+=+(pred[i]===y);if(probs)ll-=y?Math.log(probs[i]):Math.log1p(-probs[i])}assert(n.every(x=>x>0),"missing class");return {n:r.length,labels:n,correct,ba:(correct[0]/n[0]+correct[1]/n[1])/2,acc:(correct[0]+correct[1])/r.length,logloss:probs?ll/r.length:null}};
const all=[];let rowsBase;for(const d of [1,3,8,"switch"]){const rows=Array.from({length:price.length-9},(_,j)=>{const t=j+8;const {c,x}=feature(price,t,d);return {target:data[t+1].date,c,x,y:+(price[t+1]>price[t]),momentum:sign(price,t),tie:price[t+1]===price[t]}});const train=rows.filter(isTrain),test=rows.filter(r=>!isTrain(r));assert(test.length===731,"test size");assert(train.at(-1).target==="2019-12-31"&&test[0].target==="2020-01-01","training cutoff");rowsBase={train,test};
const sorted=train.map(r=>r.x).sort((a,b)=>a-b),base=[quantile(sorted,1/3),quantile(sorted,2/3)],grid=Array.from({length:7},(_,i)=>quantile(sorted,(i+1)/8)),prior=train.reduce((a,r)=>a+r.y,0)/train.length;
for(const mode of ["FIXE","GLOBAL","CONTEXT","DECALÉ"]){const labels=mode==="DECALÉ"?train.map((_,i)=>train[(i+137)%train.length].y):undefined;const fit=pairsFor(train,grid,base,mode,labels),a=cells(train,fit.thresholds);const probs=test.map(r=>{const i=r.c*3+symbol(r.x,fit.thresholds[r.c]);return a.n[i]?(a.y[i]+1)/(a.n[i]+2):prior});const pred=probs.map(p=>+(p>prior));all.push({d,mode,prior,reverts:fit.reverts,m:metrics(test,pred,probs),byYear:[2020,2021].map(y=>{const indices=test.map((r,i)=>r.target.startsWith(y+"")?i:-1).filter(i=>i>=0);return {year:y,...metrics(indices.map(i=>test[i]),indices.map(i=>pred[i]),indices.map(i=>probs[i]))}}),pred,probs})}}
const {train,test}=rowsBase;const prior=train.reduce((a,r)=>a+r.y,0)/train.length;const reference={prior:metrics(test,test.map(()=>+(prior>.5)),test.map(()=>prior)),momentum:metrics(test,test.map(r=>r.momentum))};
let state=20261227;const rnd=()=>{state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296};const samples=[];for(let k=0;k<1000;k++){let idx=[];while(idx.length<test.length){const a=Math.floor(rnd()*test.length);for(let j=0;j<30&&idx.length<test.length;j++)idx.push((a+j)%test.length)}samples.push(idx)}
const out=all.map(a=>{const b=all.find(z=>z.d===a.d&&z.mode==="FIXE");let repairs=0,harms=0;for(let i=0;i<test.length;i++){if(a.pred[i]!==b.pred[i]){if(a.pred[i]===test[i].y)repairs++;else harms++}}const dist=samples.map(idx=>{let n=[0,0],diff=[0,0];for(const i of idx){let y=test[i].y;n[y]++;diff[y]+=(+(a.pred[i]===y))-(+(b.pred[i]===y))}return (diff[0]/n[0]+diff[1]/n[1])/2}).sort((a,b)=>a-b);return {d:a.d,mode:a.mode,reverts:a.reverts,metric:a.m,years:a.byYear,changes:repairs+harms,repairs,harms,delta:a.m.ba-b.m.ba,lower:dist[49]}});
return {input_fingerprint_fnv1a64:fnv(csv),cohort_fingerprint_fnv1a64:fnv(test.map(r=>r.target+":"+r.y).join("\n")),train_n:train.length,test_n:test.length,train_prior:prior,ties_train:train.filter(r=>r.tie).length,ties_test:test.filter(r=>r.tie).length,fixtures:"PASS",reference,arms:out}
}

// Standalone reproduction (Node.js; pass the pre-2022 truncated CSV, never full source).
import {readFileSync} from 'node:fs';
if(process.argv.length!==3) throw Error('Usage: node run.mjs pre2022.csv');
process.stdout.write(JSON.stringify(run(readFileSync(process.argv[2],'utf8')),null,2)+'\n');
