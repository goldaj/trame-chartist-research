function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4])}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}



function parse(v,mode,schedule=null){
let S=0,L=0,first=0,token=0,age=0,states=[],events=[],count=0;
for(let i=0;i<v.length;i++){S+=v[i];L++;if(!first&&S)first=Math.sign(S);let trig=L>=2&&first*Math.sign(S)<0,close=mode==="fixed"?L===4:mode==="schedule"?!!schedule[i]:L===8||trig;
if(close){token=Math.sign(S);events.push([i,L]);S=L=first=0;age=0;count++}else age++;
states.push([token,age,count,+(close)])}
return {states,events}
}
function all(w){let g=w.map(x=>x[0]),b=w.map(x=>x[1]),G=parse(g,"own"),B=parse(b,"own"),G4=parse(g,"fixed"),B4=parse(b,"fixed"),gb=Array(w.length).fill(0),bb=Array(w.length).fill(0);for(let z of G.events)gb[z[0]]=1;for(let z of B.events)bb[z[0]]=1;let BG=parse(b,"schedule",gb),GB=parse(g,"schedule",bb);A(JSON.stringify(BG.events)===JSON.stringify(G.events)&&JSON.stringify(GB.events)===JSON.stringify(B.events),"cross boundary identity");return [G,B,G4,B4,BG,GB]}
let fixtures=0,checks=0;
for(let u=0;u<9**4;u++){let w=[],k=u;for(let j=0;j<4;j++){let v=k%9;w.push([v%3-1,Math.floor(v/3)-1]);k=Math.floor(k/9)}let a=all(w),b=all(w.map(z=>z.map(v=>-v)));for(let t=0;t<4;t++){let q=all(w.slice(0,t+1));for(let j=0;j<6;j++){let v=a[j].states[t],r=b[j].states[t];A(String(v)===String(q[j].states.at(-1)),"prefix");A(v[0]===-r[0]&&String(v.slice(1))===String(r.slice(1)),"mirror");checks++}}fixtures+=6}
const rr=rows.slice(1).map((z,i)=>{let g=z.o-rows[i].c,b=z.c-z.o;A(g+b===z.c-rows[i].c,"telescoping");return [g,b]});
const [g,b,g4,b4,bg,gb]=all(rr);const A0=g.states,B0=b.states,C0=g4.states,D0=b4.states,E0=bg.states,F0=gb.states;
function join(x,a,b){return 36*x+4*(3*(a[0]+1)+b[0]+1)+2*a[3]+b[3]}
function key(t){let x=+(rows[t].c>rows[t-1].c),a=A0[t-1],b=B0[t-1],c=C0[t-1],d=D0[t-1],e=E0[t-1],f=F0[t-1];A([a,b,c,d,e,f].every(z=>z[2]>0),"warmup");return [x,3*x+a[0]+1,3*x+b[0]+1,join(x,a,b),join(x,c,d),join(x,a,e),join(x,f,b),join(x,A0[t-2],B0[t-2]),3*x+Math.sign(a[1]-b[1])+1,4*x+2*a[3]+b[3]]}
let cases=[];for(let t=19;t<rows.length-1;t++){let a=A0[t-1],b=B0[t-1];cases.push({k:key(t),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d,e:[a[2],b[2]],f:[a[3],b[3]],lags:[a[1],b[1]]})}
let names=["LAST","GAP-ONLY","BODY-ONLY","ASYNC","SYNC-FIX4","GAP-CLOCK","BODY-CLOCK","ASYNC-LAG","AGE-DIFF","FRESH"],sizes=[2,6,6,72,72,72,72,72,6,8];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsGap:cmp(1),vsBody:cmp(2),vsFixed:cmp(4),vsGapClock:cmp(5),vsBodyClock:cmp(6),vsLag:cmp(7)}});out.push({lo,hi,n:y.length,emissions:[0,1].map(j=>sum(te.map(x=>x.f[j]))),fresh:[0,1,2,3].map(q=>te.filter(x=>2*x.f[0]+x.f[1]===q).length),async_differences:[4,5,6,7].map(j=>te.filter(x=>x.k[3]!==x.k[j]).length),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,checks,matching_events:[g.events.length,b.events.length],windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
