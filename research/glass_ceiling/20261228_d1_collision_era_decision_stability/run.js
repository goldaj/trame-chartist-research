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
const train=cases.filter(x=>x.d<Date.UTC(2020,0,1)),epochs=[2012,2014,2016,2018].map(y=>train.filter(x=>x.d>=Date.UTC(y,0,1)&&x.d<Date.UTC(y+2,0,1)));
function score(a,b,K,N){return (b*K+4)*(N[0]+4)-(a*K+4)*(N[1]+4)}
let exact=0;
for(let n0=1;n0<=8;n0++)for(let n1=1;n1<=8;n1++)for(let a=0;a<=n0;a++)for(let b=0;b<=n1;b++)for(let K of [2,12,24,36,46,84,108]){
let v=BigInt(b*K+4)*BigInt(n0+4)-BigInt(a*K+4)*BigInt(n1+4);A(Math.sign(Number(v))===Math.sign(score(a,b,K,[n0,n1])),"exact");exact++}
function fit(g,j,K){let N=[0,0],F=[Array(j===0?2:108).fill(0),Array(j===0?2:108).fill(0)];for(let x of g){N[x.y]++;F[x.y][x.k[j]]++}let z=F[0].map((a,q)=>score(a,F[1][q],K,N));return {F,z}}
let L=fit(train,0,2).z,EL=epochs.map(g=>fit(g,0,2).z),out=[];
for(let i=0;i<supports.length;i++){let s=[...supports[i]],j=4+i,full=fit(train,j,s.length),parts=epochs.map(g=>fit(g,j,s.length)),loo=epochs.map((_,k)=>fit(epochs.filter((_,q)=>q!==k).flat(),j,s.length)),Lloo=epochs.map((_,k)=>fit(epochs.filter((_,q)=>q!==k).flat(),0,2).z);
let diff=s.filter(q=>(full.z[q]>0)!==(L[Math.floor(q/54)]>0)),present=(r,q)=>r.F[0][q]+r.F[1][q]>0,seen=diff.filter(q=>present(full,q)),allseen=diff.filter(q=>parts.every(r=>present(r,q))),absolute=allseen.filter(q=>parts.every(r=>r.z[q]!==0&&(r.z[q]>0)===(full.z[q]>0))),relative=allseen.filter(q=>parts.every((r,k)=>r.z[q]!==0&&EL[k][Math.floor(q/54)]!==0&&(r.z[q]>0)!==(EL[k][Math.floor(q/54)]>0))),support=absolute.filter(q=>parts.every(r=>Math.min(r.F[0][q],r.F[1][q])>=5)),loos=seen.filter(q=>loo.every(r=>present(r,q)&&r.z[q]!==0&&(r.z[q]>0)===(full.z[q]>0))),loor=seen.filter(q=>loo.every((r,k)=>present(r,q)&&r.z[q]!==0&&Lloo[k][Math.floor(q/54)]!==0&&(r.z[q]>0)!==(Lloo[k][Math.floor(q/54)]>0)));
let count=(g,qs)=>g.filter(x=>qs.includes(x.k[j])).length;
out.push({name:names[2*i+1].replace("-NOMINAL",""),legal:s.length,full_differences:diff.length,seen_differences:seen.length,seen_every_era:allseen.length,absolute_stable:absolute.length,relative_stable:relative.length,min5_per_class_every_era:support.length,loo_absolute:loos.length,loo_relative:loor.length,full_different_train:count(train,diff),absolute_train:count(train,absolute),relative_train:count(train,relative),stable_train:count(train,support),loo_absolute_train:count(train,loos),loo_relative_train:count(train,loor),era_support_totals:epochs.map(g=>count(g,diff))})}
return {train:train.length,era_sizes:epochs.map(g=>g.length),exact_fixtures:exact,legal_sizes:supports.map(s=>s.size),last_orientation:L.map(v=>v>0),era_last_orientation:EL.map(a=>a.map(v=>v>0)),results:out}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
