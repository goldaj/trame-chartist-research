function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function code(a){let net=sum(a),tot=sum(a.map(Math.abs));return tot===0?0:Math.sign(net)*(2*Math.abs(net)>tot?2:1)}
function fields(a){return [code(a),code(a.slice(0,4)),code(a.slice(4)),code(a.map(Math.sign))]}
let fixtures=0;for(let i=0;i<5**8;i++){let w=[],k=i;for(let j=0;j<8;j++){w.push(k%5-2);k=Math.floor(k/5)}
let a=fields(w),b=fields(w.slice().reverse()),z=fields(w.map(x=>-x));A(a[0]===b[0]&&a[1]===b[2]&&a[2]===b[1]&&a[3]===b[3],"reverse");A(String(z)===String(a.map(x=>-x)),"reflection");A(String(a)===String(fields(w.map(x=>3*x))),"scale");fixtures++}
const rr=rows.map((z,i)=>i?Math.log(z.c/rows[i-1].c):0);
function key(t){let w=rr.slice(t-7,t+1),f=fields(w),rot=fields([w[7],...w.slice(0,7)]),lag=fields(rr.slice(t-8,t)),x=+(rows[t].c>rows[t-1].c),rank=rows.slice(t-8,t).filter(z=>z.c<rows[t].c).length;
let joint=q=>25*x+5*(q[1]+2)+q[2]+2;
return [x,9*x+rank,5*x+f[3]+2,5*x+f[0]+2,5*x+f[2]+2,joint(f),joint(rot),joint(lag)]}
let cases=[];for(let t=10;t<rows.length-1;t++){cases.push({k:key(t),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let names=["LAST","RANK","SIGN-EFF","EFF","RECENT","HALVES","ROT","LAG"],sizes=[2,18,10,10,10,50,50,50];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsRANK:cmp(1),vsSIGN:cmp(2),vsROT:cmp(6),vsLAG:cmp(7)}});out.push({lo,hi,n:y.length,joint_vs_rot:te.filter(x=>x.k[5]!==x.k[6]).length,joint_vs_lag:te.filter(x=>x.k[5]!==x.k[7]).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));