function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fields(w){
 let u=w.slice(0,8).reverse().map(v=>+(w[8]>v)),n=u.reduce((a,b)=>a+b,0),turn=u.slice(1).filter((v,i)=>v!==u[i]).length,run=1;while(run<8&&u[run]===u[0])run++;
 let rot=[u[0],...u.slice(2),u[1]],rt=rot.slice(1).filter((v,i)=>v!==rot[i]).length,rr=1;while(rr<8&&rot[rr]===rot[0])rr++;
 return {u,n,turn,run,rt,rr}
}
let fixtures=0;for(let i=0;i<256;i++){let w=[0];for(let j=0;j<8;j++)w.push(w.at(-1)+((i>>j)&1?1:-1));let a=fields(w),b=fields(w.map(v=>3*v+7));A(JSON.stringify(a)===JSON.stringify(b),"scale");A(a.n===w.slice(0,8).filter(v=>v<w[8]).length,"rank identity");A(a.u[0]===+(w[8]>w[7])&&a.turn>=0&&a.turn<=7&&a.run>=1&&a.run<=8,"boundary");fixtures++}
function key(w,lag){let a=fields(w),b=fields(lag),x=a.u[0],q=w.slice(1).filter((v,i)=>v>w[i]).length;return [x,9*x+q,9*x+a.n,8*x+a.turn,8*x+a.run-1,64*x+8*a.turn+a.run-1,64*x+8*a.rt+a.rr-1,64*x+8*b.turn+b.run-1]}
let cases=[];for(let t=9;t<rows.length-1;t++){let w=rows.slice(t-8,t+1).map(z=>Math.log(z.c)),lag=rows.slice(t-9,t).map(z=>Math.log(z.c));cases.push({k:key(w,lag),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let names=["LAST","BAG","RANK","TURN","RUN","JOINT","ROT","LAG"],sizes=[2,18,18,16,16,128,128,128];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsBAG:cmp(1),vsRANK:cmp(2),vsROT:cmp(6),vsLAG:cmp(7)}});out.push({lo,hi,n:y.length,joint_vs_rev:te.filter(x=>x.k[5]!==x.k[6]).length,joint_vs_lag:te.filter(x=>x.k[5]!==x.k[7]).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));