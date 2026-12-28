function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4],v:+a[5]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isFinite(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

function stream(r,v,mode){
 let tokens=[],states=[],a=0,b=0,n=0,last=null;for(let i=0;i<r.length;i++){a+=r[i];b+=Math.sign(r[i])*v[i];n++;
 let flag=mode==="fixed"?n===4:n>=8||(n>=2&&Math.sign(a)*Math.sign(b)===-1);if(flag){last={i,a:Math.sign(a),b:Math.sign(b),n};tokens.push(last);a=b=n=0}states.push(last)}return{tokens,states}}
let fixtures=0;for(let j=0;j<8**5;j++){let q=j,r=[],v=[];for(let t=0;t<5;t++){let d=q%8;q=Math.floor(q/8);r.push([-2,-1,1,2][d>>1]);v.push(1+(d%2))}
let s=stream(r,v,"dyn").tokens;for(let i=1;i<=5;i++)A(JSON.stringify(stream(r.slice(0,i),v.slice(0,i),"dyn").tokens)===JSON.stringify(s.filter(z=>z.i<i)),"prefix invariant");
let z=stream(r,v.map(x=>2*x),"dyn").tokens,w=stream(r.map(x=>-x),v,"dyn").tokens;A(JSON.stringify(s)===JSON.stringify(z),"scale");A(s.length===w.length&&s.every((t,i)=>t.i===w[i].i&&t.a===-w[i].a&&t.b===-w[i].b&&t.n===w[i].n),"reflection");
let prev=-1;for(let t of s){A(t.i-prev===t.n&&t.n>=2&&t.n<=8&&t.a*t.b===-1,"closure");prev=t.i}fixtures++}
A(stream(Array(8).fill(1),Array(8).fill(1),"dyn").tokens[0].n===8,"cap");A(stream(Array(8).fill(1),Array(8).fill(1),"fixed").tokens.length===2,"fixed");
let r=rows.slice(2).map((z,i)=>Math.log(z.c/rows[i+1].c)),v=rows.slice(2).map(z=>z.v);
let ss=[stream(r,v,"dyn"),stream(r,v,"fixed"),stream(r,v.map(()=>1),"dyn"),stream(r,rows.slice(1,-1).map(z=>z.v),"dyn")];
let cases=[];for(let t=18;t<rows.length-1;t++){let j=t-2,z=ss.map(s=>s.states[j]);A(z.every(s=>s&&s.i<=j),"warmup");let x=+(r[j]>0),age=s=>j-s.i===0?0:j-s.i<=3?1:2,code=s=>27*x+9*(s.a+1)+3*(s.b+1)+age(s);
 let k=[x,3*x+z[0].a+1,3*x+z[0].b+1,3*x+age(z[0]),...z.map(code),9*x+3*(z[0].a+1)+z[0].b+1];cases.push({k,y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d,close:z.map(s=>s.i===j),length:z.map(s=>s.n)})}
let names=["LAST","PRICE","PRESS","AGE","JOINT","FIXED","UNIT","LAG","JOINT-AGELESS"],sizes=[2,6,6,6,54,54,54,54,18];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsFixed:cmp(5)}});out.push({lo,hi,n:y.length,dyn_vs_fixed:te.filter(x=>x.k[4]!==x.k[5]).length,dyn_vs_unit:te.filter(x=>x.k[4]!==x.k[6]).length,dyn_vs_lag:te.filter(x=>x.k[4]!==x.k[7]).length,closures:[0,1,2,3].map(j=>te.filter(x=>x.close[j]).length),meanLengths:[0,1,2,3].map(j=>{let z=te.filter(x=>x.close[j]);return sum(z.map(x=>x.length[j]))/z.length}),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,prefixChecks:fixtures*5,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));