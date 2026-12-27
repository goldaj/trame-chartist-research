function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const s=rows.slice(1).map((r,i)=>+(r.c>rows[i].c));
const cases=[];for(let t=7;t<s.length-1;t++){let w=s.slice(t-7,t+1);cases.push({k:[w[7],w.reduce((a,b)=>a+b,0),w.reduce((a,b)=>a*2+b,0)],y:s[t+1],d:rows[t+2].d})}
const sizes=[2,9,256],names=["LAST","BAG","WORD"],sum=a=>a.reduce((a,b)=>a+b,0),tiny=1e-12;
function fit(xs,j){let f=[0,1].map(()=>Array(sizes[j]).fill(.5));xs.forEach(x=>f[x.y][x.k[j]]++);return f.map(a=>{let z=sum(a);return a.map(v=>v/z)})}
function decomp(a,b,d){let compose=0,assoc=0,unmatched=0,massA=0,massB=0,shared=0,discordantShared=0,discordant=0;
for(let i=0;i<a.length;i++){let {u:ua,r:ra}=a[i],{u:ub,r:rb}=b[i];if(d[i])discordant++;
if(ua>0&&ub>0){shared++;if(d[i])discordantShared++;compose+=(ub-ua)*(ra+rb)*d[i]/4;assoc+=(ua+ub)*(rb-ra)*d[i]/4}
else{unmatched+=(ub*rb-ua*ra)*d[i]/2;massA+=ua;massB+=ub}}
let delta=sum(b.map((z,i)=>(z.u*z.r-a[i].u*a[i].r)*d[i]/2));A(Math.abs(compose+assoc+unmatched-delta)<tiny,"decomposition identity");return {compose,assoc,unmatched,delta,massA,massB,shared,discordantShared,discordant}}
const D=(u,r)=>u.map((v,i)=>({u:v,r:r[i]})),fx=[.25,.25,.25,.25],rx=[.5,-.5,.5,-.5],dd=[2,0,-2,0];
let a=D(fx,rx),b=D([.4,.4,.1,.1],rx),c=D(fx,rx.map(x=>-x));A(Math.abs(decomp(a,b,dd).assoc)<tiny,"pure composition");A(Math.abs(decomp(a,c,dd).compose)<tiny,"pure association");let e=D([.5,.5,0,0],rx),f=D([0,0,.5,.5],rx),g=decomp(e,f,dd);A(g.shared===0&&Math.abs(g.unmatched-g.delta)<tiny,"disjoint");A(decomp(a,a,dd).delta===0,"identity");
const tr=cases.filter(x=>x.d<Date.UTC(2015,0,1)),model=names.map((_,j)=>fit(tr,j)),predict=(j,k)=>model[j][1][k]>model[j][0][k]?1:-1;
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
let periods=[];
for(let [lo,hi] of [[2015,2016],[2017,2018],[2019,2020],[2020,2022]]){let te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),nb=Math.floor(te.length/30);A(te.every((x,i)=>!i||x.d-te[i-1].d===86400000),"contiguity");periods.push({lo,blocks:Array.from({length:nb},(_,i)=>te.slice(i*30,i*30+30)),removed:te.length-nb*30})}
let outputs=[];
for(let [ia,ib] of [[0,3],[1,2]]){let pa=periods[ia],pb=periods[ib],blocks=pa.blocks.concat(pb.blocks),na=pa.blocks.length,nb=pb.blocks.length,r=rng(20261227+pa.lo),N=na+nb;
let perms=Array.from({length:1000},()=>{let a=Array.from({length:N},(_,i)=>i);for(let i=N-1;i>0;i--){let j=Math.floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a});
for(let j of [1,2]){let K=j===1?18:256,d=Array.from({length:K},(_,z)=>predict(j,j===1?z%9:z)-predict(0,j===1?Math.floor(z/9):z%2));
let pre=blocks.map(b=>{let count=[0,1].map(()=>Array(K).fill(0));let n=[0,0];for(let x of b){count[x.y][j===1?9*x.k[0]+x.k[1]:x.k[2]]++;n[x.y]++}return {count,n}});
function distribution(indices){let count=[0,1].map(()=>Array(K).fill(0)),n=[0,0];for(let i of indices){for(let y of [0,1]){n[y]+=pre[i].n[y];for(let z=0;z<K;z++)count[y][z]+=pre[i].count[y][z]}}A(n[0]+n[1]===indices.length*30&&n.every(v=>v>0),"sizes");return Array.from({length:K},(_,z)=>{let x=count[0][z]/n[0],y=count[1][z]/n[1];return {u:(x+y)/2,r:x+y?(y-x)/(x+y):0}})}
let orig=Array.from({length:N},(_,i)=>i),observed=decomp(distribution(orig.slice(0,na)),distribution(orig.slice(na)),d);
let sims=perms.map(p=>decomp(distribution(p.slice(0,na)),distribution(p.slice(na)),d)),fields=["assoc","compose","delta"];
let result={};for(let k of fields){let s=sims.map(a=>Math.abs(a[k])).sort((a,b)=>a-b),threshold=Math.abs(observed[k]);result[k]={observed:observed[k],p95:s[Math.ceil(.95*s.length)-1],p:(1+s.filter(v=>v>=threshold-1e-14).length)/(s.length+1)}}
outputs.push({name:names[j],from:pa.lo,to:pb.lo,na,nb,removedA:pa.removed,removedB:pb.removed,observed,result})}}
return {fixtures:"PASS",train:tr.length,permutationsPerContrast:1000,outputs}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
