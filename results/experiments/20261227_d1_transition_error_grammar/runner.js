function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const enc=w=>w.reduce((s,v)=>2*s+v,0);let seen=new Set;
for(let k=0;k<16;k++){let a=[3,2,1,0].map(j=>(k>>j)&1),b=a.slice(1).map((v,i)=>v^a[i]);A(b.every((v,i)=>v===((1-a[i+1])^(1-a[i]))),"flip");seen.add(a[3]*8+enc(b));for(let y of [0,1])A((a[3]^(y^a[3]))===y,"mapping")}A(seen.size===16,"bijection");
let s=rows.map((r,t)=>+(t>0&&r.c>rows[t-1].c)),b=s.map((v,t)=>t?v^s[t-1]:0),cases=[];
for(let t=34;t<rows.length-1;t++){let n=1;while(n<4&&b[t-n]===b[t])n++;let r=b[t]*4+n-1,word=enc(b.slice(t-2,t+1));cases.push({d:rows[t+1].d,y:s[t+1],now:s[t],ch:b[t+1],k:[s[t],enc(s.slice(t-2,t+1)),s[t]*4+enc(b.slice(t-1,t+1)),s[t]*8+word,s[t]*8+r,r,word]})}
let names=["LAST","SIGNS3","TRANS2","TRANS3","RUN","POOL-RUN","POOL3","ONLINE-POOL3"],out=[];
for(let [lo,hi] of [[2015,2016],[2016,2017],[2017,2018],[2018,2019],[2019,2020],[2020,2022]]){let tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),counts=[2,8,8,16,16,8,8].map(n=>[Array(n).fill(.5),Array(n).fill(.5)]),prior=[.5,.5];
for(let x of tr){x.k.forEach((v,j)=>counts[j][j<5?x.y:x.ch][v]++);prior[x.y]++}
let sum=a=>a.reduce((s,v)=>s+v,0),prob=counts.slice(0,5).map(c=>c.map(a=>a.map(v=>v/sum(a)))),dec=prob.map((p,j)=>te.map(x=>+(p[1][x.k[j]]>p[0][x.k[j]])));
A(dec[1].every((v,i)=>v===dec[2][i]),"parity");
function pooled(c,j,p,online){let z=[];for(let x of te){let k=x.k[j],q=c[1][k]/(c[0][k]+c[1][k]),up=x.now?1-q:q;z.push(+(up>p[1]/sum(p)));if(online){c[x.ch][k]++;p[x.y]++}}return z}
dec.push(pooled(counts[5],5,prior,false),pooled(counts[6],6,prior,false),pooled(counts[6].map(a=>a.slice()),6,prior.slice(),true));
let ix=te.map((_,i)=>i),ba=(d,ix)=>{let n=[0,0],k=[0,0];for(let i of ix){n[y[i]]++;k[y[i]]+=d[i]}return(k[0]/n[0]+k[1]/n[1])/2};let seed=20261227+lo;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}let boots=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let j=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((j+z)%te.length)}return ix});
function cmp(d,b){let delta=d.map((v,i)=>+(v===y[i])-+(b[i]===y[i])),bt=boots.map(ii=>ba(delta,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(delta,ix),lower:bt[Math.floor(bt.length*.05)],flips:d.filter((v,i)=>v!==b[i]).length,repairs:delta.filter(v=>v===1).length,harms:delta.filter(v=>v===-1).length}}
out.push({lo,hi,train:tr.length,test:te.length,results:dec.map((d,j)=>({name:names[j],ba:ba(d.map((v,i)=>+(v===y[i])),ix),vsLAST:cmp(d,dec[0]),vsSIGNS3:cmp(d,dec[1])}))});}
return {fixtures:"PASS",data_fnv1a64:h.toString(16),windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2))
