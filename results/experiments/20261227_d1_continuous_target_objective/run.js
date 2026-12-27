function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=a=>a.reduce((x,y)=>x+y,0);function key(w){return [w[7],sum(w),w.reduce((a,b)=>a*2+b,0)]}let all=Array.from({length:256},(_,i)=>key(Array.from({length:8},(_,j)=>(i>>(7-j))&1)));let sizes=[2,9,256],names=["LAST","BAG","WORD"],pri=sizes.map((n,j)=>{let a=Array(n).fill(0);for(let x of all)a[x[j]]+=4/256;return a});

let s=rows.slice(1).map((r,i)=>+(r.c>rows[i].c)),ret=rows.slice(1).map((r,i)=>Math.log(r.c/rows[i].c)),cases=[];for(let t=7;t<s.length-1;t++){let w=s.slice(t-7,t+1);cases.push({k:key(w),y:s[t+1],r:ret[t+1],d:rows[t+2].d})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function median(a){let b=a.slice().sort((x,y)=>x[0]-y[0]),half=sum(b.map(x=>x[1]))/2,m=0;for(let [x,w] of b){m+=w;if(m>=half)return x}throw Error("median")}
function fit(xs,j){let n=[0,1].map(y=>xs.filter(x=>x.y===y).length),a=Array.from({length:sizes[j]},()=>[]),mag=xs.map(x=>Math.abs(x.r)).sort((a,b)=>a-b),m=mag[Math.floor(mag.length/2)];A(m>0,"positive magnitude");for(let x of xs)a[x.k[j]].push([x.r,1/(n[x.y]+4),1,x.y]);
return a.map((cs,k)=>{let p=pri[j][k];let f=[0,1].map(y=>(p+cs.filter(x=>x[3]===y).length)/(n[y]+4));
let q=cs.concat([[-m,p/(n[0]+4),p,0],[m,p/(n[1]+4),p,1]]);
let mean=sum(q.map(x=>x[0]*x[1])),clip=sum(q.map(x=>Math.sign(x[0])*Math.min(Math.abs(x[0]),m)*x[1])),raw=sum(q.map(x=>x[0]*x[2])),md=median(q.map(x=>[x[0],x[1]]));
return [+(f[1]>f[0]),+(mean>0),+(clip>0),+(raw>0),+(md>0)]})}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let dec=[],infos=[];
for(let j=0;j<3;j++){let p=fit(tr,j);for(let z=0;z<5;z++){dec.push(te.map(x=>p[x.k[j]][z]));infos.push({alphabet:names[j],objective:["CLASS","BAL-MEAN","BAL-CLIP","RAW-MEAN","BAL-MEDIAN"][z],support:new Set(tr.map(x=>x.k[j])).size})}}
let y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261227+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=infos.map((a,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {...a,ba:ba(ok,ix),vsLast:cmp(0),vsClass:cmp(Math.floor(j/5)*5)}});out.push({lo,hi,n:y.length,train:tr.length,train_zeros:tr.filter(x=>x.r===0).length,test_zeros:te.filter(x=>x.r===0).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
