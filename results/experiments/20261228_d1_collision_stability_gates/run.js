function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}



function pair(w,mode){let seen=new Set(),repeat=false;for(let i=1;i<w.length;i++){let a=w[i-1]+1,b=w[i]+1,k=mode==="undirected"?3*Math.min(a,b)+Math.max(a,b):mode==="vertex"?b:3*a+b;if(seen.has(k))repeat=true;seen.add(k)}return {repeat,distinct:seen.size}}
function parse(r,mode,schedule=null){
let w=[],states=[],events=[],lastlen=0,token=0,emissions=0,triggers=0;
for(let i=0;i<r.length;i++){if(mode==="delayed"&&i===0){states.push([0,0,0,0,0]);continue}
w.push(r[i]);let n=w.length,match=pair(w,mode),trig=n>=3&&match.repeat;
let close=mode==="fixed"?n===4:mode==="delayed"?!!schedule[i-1]:n===8||trig;
if(close){let k=pair(w,"directed").distinct;token=3*(Math.sign(sum(w))+1)+(k<=2?0:k<=4?1:2);lastlen=n;if(trig&&mode!=="fixed")triggers++;events.push({i,len:n,trig});w=[];emissions++}
states.push([lastlen,token,w.length,emissions,triggers])}
return {states,events}
}
function all(w){let any=parse(w,"directed"),max=parse(w,"undirected"),anti=parse(w,"vertex"),fixed=parse(w,"fixed"),schedule=Array(w.length).fill(0);for(let z of any.events)schedule[z.i]=1;let delayed=parse(w,"delayed",schedule);return [any,max,anti,fixed,delayed]}
let fixtures=0,checks=0;
for(let u=0;u<3**8;u++){let w=[],k=u;for(let j=0;j<8;j++){w.push(k%3-1);k=Math.floor(k/3)}
let a=all(w);A(JSON.stringify(a[4].events.map(x=>[x.i,x.len]))===JSON.stringify(a[0].events.filter(x=>x.i+1<w.length).map(x=>[x.i+1,x.len])),"exact delayed lengths");
for(let j=0;j<5;j++){for(let t=0;t<8;t++){A(String(a[j].states[t])===String(all(w.slice(0,t+1))[j].states.at(-1)),"prefix");checks++}fixtures++}}
const rr=rows.slice(1).map((z,i)=>Math.sign(z.c-rows[i].c));
const [any,max,anti,fixed,delayed]=all(rr);
let A0=any.states,M0=max.states,B0=anti.states,F0=fixed.states,D0=delayed.states;
A(JSON.stringify(delayed.events.map(x=>[x.i,x.len]))===JSON.stringify(any.events.filter(x=>x.i+1<rr.length).map(x=>[x.i+1,x.len])),"market exact durations");
function key(t){let x=+(rows[t].c>rows[t-1].c),a=A0[t-1],b=M0[t-1],anti=B0[t-1],c=F0[t-1],d=D0[t-1],lag=A0[t-2];A([a,b,anti,c,d,lag].every(z=>z[0]>=3&&z[0]<=8),"warmup");
let joint=q=>54*x+9*(q[0]-3)+q[1];
return [x,8*x+a[2],6*x+a[0]-3,9*x+a[1],joint(a),joint(b),joint(anti),joint(c),joint(d),joint(lag)]}
let cases=[];for(let t=19;t<rows.length-1;t++){cases.push({k:key(t),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d,e:[A0[t-1][3],M0[t-1][3],B0[t-1][3],F0[t-1][3],D0[t-1][3]],trig:[A0[t-1][4],M0[t-1][4],B0[t-1][4],D0[t-1][4]]})}
const legal=[...Array(5)].map(()=>new Set());function field(w){let k=pair(w,"directed").distinct;return 9*(w.length-3)+3*(Math.sign(sum(w))+1)+(k<=2?0:k<=4?1:2)}
let trigger_checks=0,cap_only=0;
for(let n=0;n<3**8;n++){let w=[],k=n;for(let t=0;t<8;t++){w.push(k%3-1);k=Math.floor(k/3)}
 let a=all(w);for(let z=0;z<4;z++){let ev=a[z].events[0];A(ev!=null,"event");legal[z].add(field(w.slice(0,ev.len)))}let first=a[0].events[0],v=w.slice(0,first.len),q=pair(v,"directed");A(q.distinct===first.len-(first.trig?2:1),"collision count invariant");if(!first.trig)cap_only++;trigger_checks++;for(let len=3;len<=8;len++)legal[4].add(field(w.slice(0,len)))}
let supports=[...legal,legal[0]].map(s=>new Set([...s,...[...s].map(x=>x+54)]));
let names=["LAST",...["DIRECTED","UNDIRECTED","VERTEX","FIX4","CLOCK-LAG","TOKEN-LAG"].flatMap(n=>[n+"-NOMINAL",n+"-LEGAL"])],sizes=[2,...Array(12).fill(108)],source=[0,...[4,5,6,7,8,9].flatMap(j=>[j,j])];
for(let r of cases)for(let q=0;q<supports.length;q++)A(supports[q].has(r.k[4+q]),"legal coverage");
function fit(g,j,K,s){let N=[0,0],F=[Array(j===0?2:108).fill(0),Array(j===0?2:108).fill(0)];for(let x of g){N[x.y]++;F[x.y][x.k[j]]++}let z=F[0].map((a,q)=>(F[1][q]*K+4)*(N[0]+4)-(a*K+4)*(N[1]+4));let p=F[0].map((a,q)=>{if(!s.has(q))return null;let b=(F[1][q]+4/K)/(N[1]+4),c=(a+4/K)/(N[0]+4);return b/(b+c)});return {F,z,p}}
let out=[];
for(let lo of [2019,2020]){let hi=lo===2020?2022:2020,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),epochs=[2012,2014,2016,2018].map(y=>tr.filter(x=>x.d>=Date.UTC(y,0,1)&&x.d<Date.UTC(y+2,0,1)));let L=fit(tr,0,2,new Set([0,1])),EL=epochs.map(g=>fit(g,0,2,new Set([0,1]))),ps=[te.map(x=>L.p[x.k[0]])],names=["LAST"],metadata=[];
for(let i=0;i<supports.length;i++){let s=supports[i],j=i+4,full=fit(tr,j,s.size,s),E=epochs.map(g=>fit(g,j,s.size,s)),diff=[...s].filter(q=>(full.z[q]>0)!==(L.z[Math.floor(q/54)]>0));let support=diff.filter(q=>E.every(r=>Math.min(r.F[0][q],r.F[1][q])>=5)),abs=support.filter(q=>E.every(r=>r.z[q]!==0&&(r.z[q]>0)===(full.z[q]>0))),rel=support.filter(q=>E.every((r,k)=>r.z[q]!==0&&EL[k].z[Math.floor(q/54)]!==0&&(r.z[q]>0)!==(EL[k].z[Math.floor(q/54)]>0)));
let m=["DIRECTED","UNDIRECTED","VERTEX","FIX4","CLOCK-LAG","TOKEN-LAG"][i];names.push(...["FULL","SUPPORT","ABS","REL"].map(v=>m+"-"+v));ps.push(te.map(x=>full.p[x.k[j]]));
for(let a of [support,abs,rel])ps.push(te.map(x=>a.includes(x.k[j])?full.p[x.k[j]]:L.p[x.k[0]]));
metadata.push({name:m,differences:diff.length,support:support.length,absolute:abs.length,relative:rel.length,activation:[support,abs,rel].map(a=>te.filter(x=>a.includes(x.k[j])).length)})
}
let y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=ps.map(p=>p.map(v=>+(v>.5))),r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,ba:ba(ok,ix),balanced_nll:ba(ps[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsFull:cmp(j?1+4*Math.floor((j-1)/4):0),vsSupport:cmp(j?2+4*Math.floor((j-1)/4):0)}});
out.push({lo,hi,n:y.length,train:tr.length,epoch_sizes:epochs.map(g=>g.length),metadata,results})}return {fixtures,checks,trigger_checks,windows:out}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
