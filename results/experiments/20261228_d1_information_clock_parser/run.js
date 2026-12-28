function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4],v:+a[5]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isFinite(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

function parse(seq,prev,P,mode){
 let bits=0,net=0,n=0,last=null;let states=[],tokens=[];
 for(let i=0;i<seq.length;i++){let x=seq[i],pr=P[prev][x];A(pr>0&&pr<=1,"probability");bits-=Math.log2(pr);net+=2*x-1;n++;let close=mode==="fixed"?n===4:n>=8||(n>=2&&bits>=4);
 if(close){last={i,net:Math.sign(net),n};tokens.push(last);bits=net=n=0}states.push(last);prev=x}return {states,tokens}}
let fixtures=0;let U=[[.5,.5],[.5,.5]],P=[[.2,.8],[.7,.3]],flip=[[P[1][1],P[1][0]],[P[0][1],P[0][0]]];
for(let j=0;j<256;j++){let seq=Array.from({length:8},(_,i)=>(j>>i)&1),a=parse(seq,0,P,"info").tokens;
 for(let n=1;n<=8;n++)A(JSON.stringify(parse(seq.slice(0,n),0,P,"info").tokens)===JSON.stringify(a.filter(t=>t.i<n)),"prefix");
 A(JSON.stringify(parse(seq,0,U,"info").tokens)===JSON.stringify(parse(seq,0,U,"fixed").tokens),"uniform=fixed");
 let b=parse(seq.map(x=>1-x),1,flip,"info").tokens;A(a.length===b.length&&a.every((t,i)=>t.i===b[i].i&&t.net===-b[i].net&&t.n===b[i].n),"relabel");fixtures++}
A(parse(Array(8).fill(0),0,[[.99,.01],[.99,.01]],"info").tokens[0].n===8,"cap");
A(parse([1,0,1],0,U,"info").tokens.length===0,"no flush");
let u=rows.map((r,i)=>i?+(r.c>rows[i-1].c):0),start=rows.findIndex(r=>r.d===Date.UTC(2013,0,1)),ct=[[1,1],[1,1]],mg=[1,1],calN=0;
for(let i=2;i<start;i++){ct[u[i-1]][u[i]]++;mg[u[i]]++;calN++}
const norm=a=>a.map(x=>x/sum(a));P=ct.map(norm);let m=norm(mg),rev=P.map(a=>[a[1],a[0]]),seq=u.slice(start);
let ss=[parse(seq,u[start-1],P,"info"),parse(seq,u[start-1],P,"fixed"),parse(seq,u[start-1],[m,m],"info"),parse(seq,u[start-1],rev,"info")];
let cases=[];for(let t=start+18;t<rows.length-1;t++){let j=t-start,x=u[t],z=ss.map(s=>s.states[j]),lag=ss[0].states[j-1];A(z.concat(lag).every(s=>s&&s.i<=j),"warmup");let age=s=>j-s.i===0?0:j-s.i<=3?1:2,code=s=>63*x+21*(s.net+1)+3*(s.n-2)+age(s);
 let k=[x,3*x+age(z[0]),7*x+z[0].n-2,3*x+z[0].net+1,...z.map(code),code(lag)];cases.push({k,y:u[t+1],d:rows[t+1].d,close:z.map(s=>s.i===j),length:z.map(s=>s.n)})}
let names=["LAST","AGE","LEN","NET","JOINT","FIXED","IID","REVERSE","INFO-LAG"],sizes=[2,6,14,6,126,126,126,126,126];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsFixed:cmp(5)}});out.push({lo,hi,n:y.length,joint_vs_controls:[5,6,7,8].map(j=>te.filter(x=>x.k[4]!==x.k[j]).length),closures:[0,1,2,3].map(j=>te.filter(x=>x.close[j]).length),meanLengths:[0,1,2,3].map(j=>{let z=te.filter(x=>x.close[j]);return sum(z.map(x=>x.length[j]))/z.length}),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,prefixChecks:fixtures*8,calibrationPairs:calN,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));