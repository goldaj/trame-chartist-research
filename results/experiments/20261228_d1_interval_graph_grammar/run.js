function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fields(w){
const meet=(a,b)=>Math.max(a.l,b.l)<=Math.min(a.h,b.h);
let d=w.slice(0,-1).filter(a=>meet(a,w.at(-1))).length,k=Math.max(...w.map(a=>w.filter(b=>b.l<=a.l&&a.l<=b.h).length))-1,r=0;
for(let i=w.length-2;i>=0&&meet(w[i],w[i+1]);i--)r++;
return [d,k,r]}
const ints=[];for(let l=0;l<=2;l++)for(let h=l;h<=2;h++)ints.push({l,h});
let fixtures=0;for(let a of ints)for(let b of ints)for(let c of ints)for(let d of ints){let w=[a,b,c,d],v=fields(w),rot=fields([c,a,b,d]);A(v[0]===rot[0]&&v[1]===rot[1],"order invariance");A(String(v)===String(fields(w.map(z=>({l:3*z.l+7,h:3*z.h+7})))),"affine invariance");let mx=0;for(let m=1;m<16;m++){let q=w.filter((_,i)=>m&(1<<i));if(Math.max(...q.map(z=>z.l))<=Math.min(...q.map(z=>z.h)))mx=Math.max(mx,q.length)}A(mx===v[1]+1,"clique");fixtures++}
function key(t){let w=rows.slice(t-7,t+1),f=fields(w),r=fields([w[6],...w.slice(0,6),w[7]]),l=fields(rows.slice(t-8,t)),x=+(rows[t].c>rows[t-1].c);
A(f[0]===r[0]&&f[1]===r[1],"rotation");
return [x,8*x+f[0],8*x+f[1],8*x+f[2],64*x+8*f[0]+f[2],64*x+8*r[0]+r[2],64*x+8*l[0]+l[2]]}
let cases=[];for(let t=9;t<rows.length-1;t++){cases.push({k:key(t),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let names=["LAST","DEGREE","CLIQUE","RUN","JOINT","ROT","LAG"],sizes=[2,16,16,16,128,128,128];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsROT:cmp(5),vsLAG:cmp(6)}});out.push({lo,hi,n:y.length,joint_vs_rot:te.filter(x=>x.k[4]!==x.k[5]).length,joint_vs_lag:te.filter(x=>x.k[4]!==x.k[6]).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));