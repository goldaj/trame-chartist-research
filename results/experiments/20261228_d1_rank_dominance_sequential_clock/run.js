function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

const EPS=1e-12,T=new Map;
function ku(w){let k=0,u=0;for(let i=0;i<w.length;i++)if(w[i]===1){k++;u+=i+1}return [k,u-k*(k+1)/2]}
for(let n=1;n<=8;n++){let groups=Array.from({length:n+1},()=>[]);for(let i=0;i<2**n;i++){let [k,u]=ku(Array.from({length:n},(_,j)=>(i>>j)&1));groups[k].push(u)}
for(let k=0;k<=n;k++)for(let u of new Set(groups[k]))T.set([n,k,u].join("/"),[groups[k].filter(v=>Math.abs(2*v-k*(n-k))>=Math.abs(2*u-k*(n-k))).length,groups[k].length])}
function info(w){let u=w.filter(x=>x>EPS),d=w.filter(x=>x<-EPS).map(x=>-x),diff=0;
for(let a of u)for(let b of d)diff+=+(a>b+EPS)- +(b>a+EPS);
let vote=Math.sign(diff),z=w.map(Math.abs).sort((a,b)=>a-b),ok=w.length>=4&&u.length>=2&&d.length>=2&&u.length+d.length===w.length&&z.slice(1).every((v,i)=>v-z[i]>EPS);
if(!ok)return [vote,null];let U=0;for(let a of u)for(let b of d)U+=+(a>b);return [vote,T.get([w.length,u.length,U].join("/"))]}
function parse(seq,m){let w=[],last=0,out=[],events=[];for(let i=0;i<seq.length;i++){w.push(seq[i]);let [v,p]=info(w),hit=!!(m&&p&&m*p[0]<=p[1]),emit=hit||w.length===8;let n=w.length,invalid=!p;if(emit){events.push([i,n,v,+hit,+invalid]);last=v;w=[]}out.push([last,w.length,+emit,+hit,+(emit&&invalid)])}
A(sum(events.map(x=>x[1]))+w.length===seq.length,"duration");A(events.every(e=>e[1]<=8&&(e[1]===8||e[3])&&!(e[3]&&e[4])),"valid closure");return [out,events]}
let fixtures=0,checks=0;
for(let [alph,n] of [[[-2,-1,1,2],6],[[-1,0,1],8]])for(let q=0;q<alph.length**n;q++){let z=q,w=[];for(let j=0;j<n;j++){w.push(alph[z%alph.length]);z=Math.floor(z/alph.length)}for(let m of [5,10,0]){let [a,e]=parse(w,m),[b,f]=parse(w.map(x=>-x),m);A(JSON.stringify(a.map(x=>[-x[0],...x.slice(1)]))===JSON.stringify(b),"reflection");A(JSON.stringify(e.map(x=>[x[0],x[1],-x[2],...x.slice(3)]))===JSON.stringify(f),"reflect events");for(let j=1;j<=n;j++){let [q,g]=parse(w.slice(0,j),m);A(JSON.stringify(a.slice(0,j))===JSON.stringify(q)&&JSON.stringify(e.filter(x=>x[0]<j))===JSON.stringify(g),"prefix");checks++}}fixtures++}
const rr=rows.map((z,i)=>i?Math.log(z.c/rows[i-1].c):0);
let F=[5,10,0].map(m=>[[0,0,0,0,0],...parse(rr.slice(1),m)[0]]);
function key(t){let x=+(rows[t].c>rows[t-1].c),a=F[0][t],b=F[1][t],c=F[2][t],roll=info(rr.slice(t-7,t+1))[0],lag=F[0][t-1][0];return {k:[x,3*x+c[0]+1,3*x+roll+1,8*x+a[1],8*x+b[1],3*x+a[0]+1,3*x+b[0]+1,24*x+8*(a[0]+1)+a[1],3*x+lag+1],state:[a,b,c]}}
let cases=[];for(let t=18;t<rows.length-1;t++){cases.push({...key(t),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let names=["LAST","FIX8","ROLL8","AGE20","AGE10","DYN20","DYN10","JOINT20","LAG20"],sizes=[2,6,6,16,16,6,6,48,6];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsFIX:cmp(1),vsROLL:cmp(2),vsLAG:cmp(8)}});out.push({lo,hi,n:y.length,dyn_vs_fix:te.filter(x=>x.k[5]!==x.k[1]).length,dyn_vs_roll:te.filter(x=>x.k[5]!==x.k[2]).length,dyn_vs_lag:te.filter(x=>x.k[5]!==x.k[8]).length,closures:[0,1,2].map(j=>sum(te.map(x=>x.state[j][2]))),threshold_hits:[0,1,2].map(j=>sum(te.map(x=>x.state[j][3]))),invalid_forced:[0,1,2].map(j=>sum(te.map(x=>x.state[j][4]))),ages:[0,1,2].map(j=>Array.from({length:8},(_,k)=>te.filter(x=>x.state[j][1]===k).length)),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,prefix_checks:checks,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));