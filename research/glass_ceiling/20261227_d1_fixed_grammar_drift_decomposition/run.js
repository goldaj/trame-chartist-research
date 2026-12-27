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
let windows=[],diagnostics={BAG:[],WORD:[]};
for(let [lo,hi] of [[2015,2016],[2017,2018],[2019,2020],[2020,2022]]){let te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),n=[0,0];te.forEach(x=>n[x.y]++);
let ba=names.map((_,j)=>{let ok=[0,0];te.forEach(x=>ok[x.y]+=+(predict(j,x.k[j])===2*x.y-1));return (ok[0]/n[0]+ok[1]/n[1])/2});
for(let j of [1,2]){let K=j===1?18:256,d=Array.from({length:K},(_,z)=>predict(j,j===1?z%9:z)-predict(0,j===1?Math.floor(z/9):z%2)),count=[0,1].map(()=>Array(K).fill(0));te.forEach(x=>count[x.y][j===1?9*x.k[0]+x.k[1]:x.k[2]]++);
let dist=Array.from({length:K},(_,z)=>{let x=count[0][z]/n[0],y=count[1][z]/n[1];return {u:(x+y)/2,r:x+y?(y-x)/(x+y):0}});
A(Math.abs(sum(dist.map((x,i)=>x.u*x.r*d[i]/2))-(ba[j]-ba[0]))<tiny,"BA identity");diagnostics[names[j]].push({lo,dist,d});
}
windows.push({lo,hi,n:te.length,ba:names.map((name,j)=>({name,ba:ba[j],gain:ba[j]-ba[0]}))})}
let breakdown=[];
for(let j of ["BAG","WORD"])for(let [i,k] of [[0,3],[1,2]]){let a=diagnostics[j][i],b=diagnostics[j][k];A(a.d.every((x,l)=>x===b.d[l]),"fixed dec");breakdown.push({name:j,from:a.lo,to:b.lo,...decomp(a.dist,b.dist,a.d)})}
return {fixtures:"PASS",train:tr.length,data_fnv1a64:h.toString(16),windows,breakdown}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
