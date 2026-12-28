function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4],v:+a[5]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isFinite(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fields(pr,vol){
let imax=pr.indexOf(Math.max(...pr)),imin=pr.indexOf(Math.min(...pr)),iv=vol.indexOf(Math.max(...vol));
let ord=(a,b)=>Math.sign(a-b)+1,after=Math.sign(pr.at(-1)-pr[iv])+1;
return [iv,ord(iv,imin),ord(iv,imax),after]}
let fixtures=0;for(let p=0;p<3**4;p++)for(let v=0;v<3**4;v++){let a=[],b=[],i=p,j=v;for(let k=0;k<4;k++){a.push(i%3);b.push(j%3);i=Math.floor(i/3);j=Math.floor(j/3)}
let x=fields(a,b),y=fields(a.map(z=>3*z+7),b.map(z=>2*z+8)),q=fields(a.map(z=>-z),b);A(String(x)===String(y),"affine");A(q[0]===x[0]&&q[1]===x[2]&&q[2]===x[1]&&q[3]===2-x[3],"reflection");fixtures++}
function key(t){let w=rows.slice(t-7,t+1),p=w.map(z=>z.c),v=w.map(z=>z.v),f=fields(p,v),r=fields(p,[v[7],...v.slice(0,7)]),lag=rows.slice(t-8,t),l=fields(lag.map(z=>z.c),lag.map(z=>z.v)),x=+(rows[t].c>rows[t-1].c),rank=rows.slice(t-8,t).filter(z=>z.c<rows[t].c).length;
let order=q=>9*x+3*q[1]+q[2],joint=q=>27*x+9*q[1]+3*q[2]+q[3];return [x,9*x+rank,8*x+f[0],order(f),3*x+f[3],joint(f),joint(r),joint(l)]}
let cases=[];for(let t=10;t<rows.length-1;t++){cases.push({k:key(t),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let names=["LAST","RANK","V-AGE","ORDER","AFTER","JOINT","ROT","LAG"],sizes=[2,18,16,18,6,54,54,54];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsRANK:cmp(1),vsCOUNT:cmp(2),vsROT:cmp(6),vsLAG:cmp(7)}});out.push({lo,hi,n:y.length,joint_vs_rot:te.filter(x=>x.k[5]!==x.k[6]).length,joint_vs_lag:te.filter(x=>x.k[5]!==x.k[7]).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));