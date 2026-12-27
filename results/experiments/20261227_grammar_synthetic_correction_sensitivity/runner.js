function run(){
const assert=(x,m)=>{if(!x)throw Error(m)};
let seed=20261227;
function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}
const sc=[["NUL",.2,.55,false],["FAIBLE",.1,.45,false],["CIBLE",.2,.375,false],["RARE",.05,.15,false],["FORT",.2,.325,false],["DRIFT",.2,.375,true]],sizes=[["J1",2904,731,30],["H1",8751,2920,24]];
function gen(n,c,q1){let q0=(.55-c*q1)/(1-c);assert(q0>0&&q0<1,"q0");let a=[];for(let i=0;i<n;i++){let b=+(rng()<.5),g=0;for(let j=0;j<16;j++)if(rng()<c)g|=1<<j;let y=rng()<((g&1)?q1:q0)?b:1-b;a.push({b,g,y})}return a}
function pr(r,j){return j<0?r.b:(r.g&(1<<j))?1-r.b:r.b}
function ba(a,j){let n=[0,0],k=[0,0];for(let r of a){n[r.y]++;k[r.y]+=+(pr(r,j)===r.y)}return(k[0]/n[0]+k[1]/n[1])/2}
function select(tr){let best=-1,score=ba(tr,-1);for(let j=0;j<16;j++){let n=[0,0];for(let r of tr)if(r.g&(1<<j))n[r.y]++;if(Math.min(...n)<20)continue;let v=ba(tr,j);if(v>score){best=j;score=v}}return best}
let check=gen(100,.2,.375);assert(check.every(r=>pr(r,-1)===r.b&&pr(r,0)===(r.g&1?1-r.b:r.b)),"label/flip");
function bootstrap(te,ids,block){let n=te.length;
let pref=Array.from({length:2+2*ids.length},()=>new Int32Array(2*n+1));
for(let i=0;i<2*n;i++){let r=te[i%n];for(let j=0;j<pref.length;j++){let v=j<2?+(r.y===j):+(r.y===(j-2)%2&&pr(r,ids[Math.floor((j-2)/2)])===r.y);pref[j][i+1]=pref[j][i]+v}}
let abs=ids.map(()=>[]),delta=ids.map(()=>[]);
for(let k=0;k<400;k++){let sums=Array(pref.length).fill(0),j=0;while(j<n){let start=Math.floor(rng()*n),len=Math.min(block,n-j);for(let z=0;z<pref.length;z++)sums[z]+=pref[z][start+len]-pref[z][start];j+=len}
let v=ids.map((_,z)=>(sums[2+2*z]/sums[0]+sums[3+2*z]/sums[1])/2);assert(v.every(Number.isFinite),"bootstrap classes");v.forEach((s,z)=>{abs[z].push(s);delta[z].push(s-v[0])})}
return ids.map((_,j)=>({lower:abs[j].sort((a,b)=>a-b)[19],deltaLower:delta[j].sort((a,b)=>a-b)[19]}))}
let runs=[],names=["BASE","KNOWN","SELECT","DISTRACTOR"];
for(let [scenario,c,q,drift] of sc)for(let [horizon,ntr,nte,block] of sizes)for(let sd=20261227;sd<20261243;sd++){seed=sd;let tr=gen(ntr,c,q),choice=select(tr),te=gen(nte,c,drift?.55:q);assert(choice===select(tr),"train selection invariant");let ids=[-1,0,choice,1],base=ba(te,-1),b=bootstrap(te,ids,block);runs.push({scenario,horizon,seed:sd,selected:choice,expectedDelta:c*(1-2*(drift?.55:q)),scores:ids.map((id,j)=>({name:names[j],ba:ba(te,id),delta:ba(te,id)-base,...b[j]}))})}
let summary=[];for(let [scenario,c,q,drift] of sc)for(let [horizon] of sizes){let rs=runs.filter(r=>r.scenario===scenario&&r.horizon===horizon),n=rs.length;
summary.push({scenario,horizon,n,expectedDelta:rs[0].expectedDelta,correctSelection:rs.filter(r=>r.selected===0).length,noSelection:rs.filter(r=>r.selected<0).length,arms:names.map((name,j)=>{let a=rs.map(r=>r.scores[j]);return{name,meanBA:a.reduce((s,r)=>s+r.ba,0)/n,meanDelta:a.reduce((s,r)=>s+r.delta,0)/n,positiveBound:a.filter(r=>r.deltaLower>0).length,sixtyPoint:a.filter(r=>r.ba>=.6).length,sixtyBound:a.filter(r=>r.ba>=.6&&r.lower>=.6).length}})})}
return {fixtures:"PASS",runs,summary}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
