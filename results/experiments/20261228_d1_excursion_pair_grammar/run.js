function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fields(w){
 let a=0,b=0,ia=0,ja=0,ib=0,jb=0;
 for(let i=0;i<8;i++)for(let j=i+1;j<9;j++){let v=w[j]-w[i];if(v>a){a=v;ia=i;ja=j}if(-v>b){b=-v;ib=i;jb=j}}
 let dom=Math.sign(a-b)+1,ord=Math.sign(ja-jb)+1,rel=a===0||b===0?1:ja<ib?0:jb<ia?2:1;
 return {a,b,ia,ja,ib,jb,dom,ord,rel,span:Math.sign(w[8]-w[0])+1}
}
let fixtures=0,relationCounts=[0,0,0];
for(let i=0;i<256;i++){
 let w=[0];for(let j=0;j<8;j++)w.push(w.at(-1)+((i>>j)&1?1:-1));let a=fields(w),b=fields(w.map(x=>-x)),c=fields(w.map(x=>3*x+2));
 A(a.a===b.b&&a.b===b.a&&a.ia===b.ib&&a.ja===b.jb&&a.ib===b.ia&&a.jb===b.ja&&a.dom+b.dom===2&&a.ord+b.ord===2&&a.rel+b.rel===2,"vertical reflection");
 A(c.a===3*a.a&&c.b===3*a.b&&a.dom===c.dom&&a.ord===c.ord&&a.rel===c.rel&&a.ia===c.ia&&a.ja===c.ja&&a.ib===c.ib&&a.jb===c.jb,"scale");
 let mi=w[0],ma=w[0],up=0,dn=0;for(let j=1;j<9;j++){up=Math.max(up,w[j]-mi);dn=Math.max(dn,ma-w[j]);mi=Math.min(mi,w[j]);ma=Math.max(ma,w[j])}
 A(up===a.a&&dn===a.b,"independent prefix");relationCounts[a.rel]++;fixtures++;
}
function key(w,lag){let x=+(w[8]>w[7]),a=fields(w),b=fields([w[0],...w.slice(1,8).reverse(),w[8]]),c=fields(lag);return [x,3*x+a.span,3*x+a.dom,3*x+a.ord,3*x+a.rel,9*x+3*a.dom+a.ord,9*x+3*b.dom+b.ord,9*x+3*c.dom+c.ord]}
let cases=[];for(let t=9;t<rows.length-1;t++){let w=rows.slice(t-8,t+1).map(z=>Math.log(z.c)),lag=rows.slice(t-9,t).map(z=>Math.log(z.c));cases.push({k:key(w,lag),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let names=["LAST","RANGE","DOM","ORDER","REL","JOINT","REV","LAG"],sizes=[2,6,6,6,6,18,18,18];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsREV:cmp(6),vsLAG:cmp(7)}});out.push({lo,hi,n:y.length,joint_vs_rev:te.filter(x=>x.k[5]!==x.k[6]).length,joint_vs_lag:te.filter(x=>x.k[5]!==x.k[7]).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,relationCounts,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));