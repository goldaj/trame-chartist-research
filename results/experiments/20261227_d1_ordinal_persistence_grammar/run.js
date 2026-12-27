function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function bars(w){let levels=[...new Set(w)].sort((a,b)=>a-b),rank=w.map(x=>levels.indexOf(x)),p=w.map((_,i)=>i),birth=rank.slice(),live=w.map(()=>false),out=[];
function root(i){while(p[i]!==i)i=p[i];return i}
for(let k=0;k<levels.length;k++){for(let i=0;i<w.length;i++)if(rank[i]===k)live[i]=true;
for(let i=0;i<w.length-1;i++)if(live[i]&&live[i+1]){let a=root(i),b=root(i+1);if(a===b)continue;if(birth[a]>birth[b]||(birth[a]===birth[b]&&a>b))[a,b]=[b,a];let life=k-birth[b];if(life>0)out.push(life);p[b]=a;}}
return out.sort((a,b)=>a-b)}
function fields(w){let a=bars(w),b=bars(w.map(x=>-x)),mx=x=>x.length?x.at(-1):0;return [a.length+b.length,Math.sign(mx(a)-mx(b))+1]}
let fixtures=0,distinct=0;for(let i=0;i<256;i++){let w=[0];for(let j=0;j<8;j++)w.push(w.at(-1)+((i>>j)&1?1:-1));let a=bars(w),b=bars(w.map(x=>-x));
A(JSON.stringify(a)===JSON.stringify(bars(w.map(x=>3*x+5))),"rank invariant");
A(JSON.stringify(a)===JSON.stringify(bars(w.slice().reverse())),"time reversal");
let f=fields(w),g=fields(w.map(x=>-x));A(f[0]===g[0]&&f[1]+g[1]===2,"reflection");A(f[0]<9,"count");let r=fields([w[0],...w.slice(1,8).reverse(),w[8]]);distinct+=+(f[0]!==r[0]||f[1]!==r[1]);fixtures++}A(distinct>0,"order witness");
function key(w){let x=+(w[8]>w[7]),[n,a]=fields(w),[m,b]=fields([w[0],...w.slice(1,8).reverse(),w[8]]),rank=w.slice(0,8).filter(v=>v<w[8]).length;return [x,9*x+n,3*x+a,27*x+3*n+a,27*x+3*m+b,9*x+rank]}
let cases=[];for(let t=8;t<rows.length-1;t++){let w=rows.slice(t-8,t+1).map(z=>z.c);cases.push({k:key(w),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let names=["LAST","BARCOUNT","IMBALANCE","JOINT","REVERSE-INNER","LAST-RANK"],sizes=[2,18,6,54,54,18];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261227+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length)}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsReverse:cmp(4),vsRank:cmp(5)}});out.push({lo,hi,n:y.length,token_discordance:te.filter(x=>x.k[3]!==x.k[4]).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures:{fixtures,distinct},windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
