function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4],v:+a[5]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isFinite(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

const fact=n=>{let v=1;for(let i=2;i<=n;i++)v*=i;return v};const multi=(n,a,b)=>fact(n)/(fact(a)*fact(b)*fact(n-a-b));
function comp(n){let out=[];for(let a=0;a<=n;a++)for(let b=0;b<=n-a;b++)out.push({a,b,s:n-2*a-b,w:multi(n,a,b)});return out}
let tables=new Map,comps4=comp(4),comps8=comp(8),checks=0;
for(let H of comps4)for(let L of comps4)for(let M of comps8){let a=H.a+L.a+M.a,b=H.b+L.b+M.b,k=a+","+b,row=tables.get(k)||{n:0,h:Array(9).fill(0),d:Array(17).fill(0)},w=H.w*L.w*M.w;row.n+=w;row.h[H.s+4]+=w;row.d[H.s-L.s+8]+=w;tables.set(k,row);checks++}
for(let [k,row]of tables){let [a,b]=k.split(",").map(Number);A(row.n===multi(16,a,b)&&sum(row.h)===row.n&&sum(row.d)===row.n,"mass");A(row.d.every((x,i)=>x===row.d[16-i]),"symmetry")}
function q(c,i,n){let num=2*sum(c.slice(0,i))+c[i];return Math.min(2,Math.floor(3*num/(2*n)))}
function fields(a,sign){
 const order=Array.from({length:16},(_,i)=>i).sort((i,j)=>a[j]-a[i]||i-j);
 let high=sum(order.slice(0,4).map(i=>sign[i])),low=sum(order.slice(12).map(i=>sign[i])),total=sum(sign),hist=sign.filter(x=>x===-1).length+","+sign.filter(x=>x===0).length,row=tables.get(hist);A(row&&row.h[high+4]&&row.d[high-low+8],"legal");
 return [1+Math.sign(total),1+Math.sign(high-low),1+Math.sign(4*high-total),q(row.d,high-low+8,row.n),q(row.h,high+4,row.n)]
}
let fixtures=0;for(let i=0;i<256;i++)for(let j=0;j<16;j++){let a=Array.from({length:16},(_,k)=>1+((i>>(k%8))&1)),b=Array.from({length:16},(_,k)=>((j>>(k%4))&1)?1:-1),f=fields(a,b),g=fields(a.map(x=>4*x+1),b);A(String(f)===String(g),"rank invariant");fixtures++}
const rr=rows.map((r,i)=>i?Math.log(r.c/rows[i-1].c):0);
function key(t){let ar=rr.slice(t-15,t+1),v=ar.map(Math.abs),b=ar.map(Math.sign),f=fields(v,b),rot=fields(v,[b[15],...b.slice(0,15)]),rev=fields(v,b.slice().reverse()),lag=fields(rr.slice(t-16,t).map(Math.abs),rr.slice(t-16,t).map(Math.sign)),x=+(rows[t].c>rows[t-1].c);
return [x,3*x+f[0],3*x+f[1],3*x+f[2],3*x+f[3],3*x+f[4],9*x+3*f[0]+f[4],9*x+3*f[0]+rot[4],9*x+3*f[0]+rev[4],9*x+3*f[0]+lag[4]]}
let cases=[];for(let t=17;t<rows.length-1;t++){cases.push({k:key(t),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let names=["LAST","BAG","TAIL-RAW","REST-RAW","TAIL-CDF","REST-CDF","JOINT","ROT","REVERSE","LAG"],sizes=[2,6,6,6,6,6,18,18,18,18];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});

let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsBAG:cmp(1),vsTailRaw:cmp(2),vsRestRaw:cmp(3)}});out.push({lo,hi,n:y.length,discordance:{tail:te.filter(x=>x.k[2]!==x.k[4]).length,rest:te.filter(x=>x.k[3]!==x.k[5]).length,rot:te.filter(x=>x.k[6]!==x.k[7]).length,rev:te.filter(x=>x.k[6]!==x.k[8]).length,lag:te.filter(x=>x.k[6]!==x.k[9]).length},classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,exact_compositions:checks,histograms:tables.size,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
