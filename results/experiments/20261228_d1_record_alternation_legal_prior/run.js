function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4])}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}



function rec(w){let p=0,lo=0,hi=0,last=0,changes=0;for(let v of w){p+=v;let s=p>hi?1:p<lo?-1:0;if(s){if(last&&last!==s)changes++;last=s;hi=Math.max(hi,p);lo=Math.min(lo,p)}}return {last,changes,p}}
function parse(r,mode,schedule=null){
let w=[],states=[],events=[],lastlen=0,token=0,emissions=0,triggers=0;
for(let i=0;i<r.length;i++){if(mode==="delayed"&&i===0){states.push([0,0,0,0,0]);continue}
w.push(r[i]);let n=w.length,match=rec(mode==="unit"?w.map(Math.sign):w),trig=n>=3&&match.changes>=(mode==="one"?1:2);
let close=mode==="fixed"?n===4:mode==="delayed"?!!schedule[i-1]:n===8||trig;
if(close){let k=rec(w);token=3*(Math.sign(k.p)+1)+k.last+1;lastlen=n;if(trig&&mode!=="fixed"&&mode!=="delayed")triggers++;events.push({i,len:n,trig});w=[];emissions++}
states.push([lastlen,token,w.length,emissions,triggers])}
return {states,events}
}
function all(w){let any=parse(w,"two"),max=parse(w,"one"),anti=parse(w,"unit"),fixed=parse(w,"fixed"),schedule=Array(w.length).fill(0);for(let z of any.events)schedule[z.i]=1;let delayed=parse(w,"delayed",schedule);return [any,max,anti,fixed,delayed]}
let fixtures=0,checks=0;
for(let u=0;u<3**8;u++){let w=[],k=u;for(let j=0;j<8;j++){w.push(k%3-1);k=Math.floor(k/3)}
let a=all(w),mirror=all(w.map(v=>-v));A(JSON.stringify(a[4].events.map(x=>[x.i,x.len]))===JSON.stringify(a[0].events.filter(x=>x.i+1<w.length).map(x=>[x.i+1,x.len])),"exact delayed lengths");
for(let j=0;j<5;j++){for(let t=0;t<8;t++){A(String(a[j].states[t])===String(all(w.slice(0,t+1))[j].states.at(-1)),"prefix");A(a[j].states[t][0]===mirror[j].states[t][0]&&(!a[j].states[t][0]||a[j].states[t][1]+mirror[j].states[t][1]===8),"reflection");checks++}fixtures++}}
const rr=rows.slice(1).map((z,i)=>z.c-rows[i].c);
const [any,max,anti,fixed,delayed]=all(rr);
let A0=any.states,M0=max.states,B0=anti.states,F0=fixed.states,D0=delayed.states;
A(JSON.stringify(delayed.events.map(x=>[x.i,x.len]))===JSON.stringify(any.events.filter(x=>x.i+1<rr.length).map(x=>[x.i+1,x.len])),"market exact durations");
function key(t){let x=+(rows[t].c>rows[t-1].c),a=A0[t-1],b=M0[t-1],anti=B0[t-1],c=F0[t-1],d=D0[t-1],lag=A0[t-2];A([a,b,anti,c,d,lag].every(z=>z[0]>=3&&z[0]<=8),"warmup");
let joint=q=>54*x+9*(q[0]-3)+q[1];
return [x,8*x+a[2],6*x+a[0]-3,9*x+a[1],joint(a),joint(b),joint(anti),joint(c),joint(d),joint(lag)]}
let cases=[];for(let t=19;t<rows.length-1;t++){cases.push({k:key(t),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d,e:[A0[t-1][3],M0[t-1][3],B0[t-1][3],F0[t-1][3],D0[t-1][3]],trig:[A0[t-1][4],M0[t-1][4],B0[t-1][4],D0[t-1][4]]})}

function possibleFields(length,mode){
  const pair=[0,2,3,4,5,6,8].filter(x=>x===4||x%3!==1); // net -/0/+, last side +/-; plus all zero
  // Enumerate all (net,last side) without allowing last=0/nonzero net.
  const allPairs=[0,2,3,4,5,6,8];
  if(mode==="FIX4")return length===4?allPairs:[];
  if(mode==="UNIT")return length>=6?allPairs:[];
  if(mode==="CLOCK")return allPairs;
  if(mode==="ONE")return length===3||length===8?allPairs:[0,8];
  if(mode==="OWN")return length===8?allPairs:[0,8];
  throw Error("mode")
}
let supports=["OWN","ONE","UNIT","FIX4","CLOCK","OWN"].map(mode=>new Set(Array.from({length:6},(_,i)=>i+3).flatMap(n=>possibleFields(n,mode).flatMap(k=>[9*(n-3)+k,54+9*(n-3)+k]))));
let trigger_checks=0,cap_only=0;
for(let u=0;u<3**8;u++){let w=[],k=u;for(let j=0;j<8;j++){w.push(k%3-1);k=Math.floor(k/3)}
 let z=all(w);for(let j=0;j<5;j++)for(let q of z[j].states)if(q[0]){A(supports[j].has(9*(q[0]-3)+q[1]),"fixture envelope");trigger_checks++}
 if(!z[0].events[0].trig)cap_only++;
}
let names=["LAST",...["TWO-SWITCH","ONE-SWITCH","UNIT-CLOCK","FIX4","CLOCK-LAG","TOKEN-LAG"].flatMap(n=>[n+"-NOMINAL",n+"-LEGAL"])],sizes=[2,...Array(12).fill(108)],source=[0,...[4,5,6,7,8,9].flatMap(j=>[j,j])];
for(let r of cases)for(let q=0;q<supports.length;q++)A(supports[q].has(r.k[4+q]),"legal coverage");
function fit(xs,j){let s=j>0&&j%2===0?supports[(j-2)/2]:null,n=s?s.size:sizes[j];let f=[0,1].map(y=>{let a=Array.from({length:sizes[j]},(_,k)=>s&&!s.has(k)?0:4/n);for(let x of xs)if(x.y===y)a[x.k[source[j]]]++;let z=sum(a);return a.map(v=>v/z)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[source[j]]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});


let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[source[j]])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsNominal:cmp(j>0&&j%2===0?j-1:j),prob_shift_nominal:j>0&&j%2===0?Math.max(...probs[j].map((p,i)=>Math.abs(p-probs[j-1][i]))):0}});out.push({lo,hi,n:y.length,any_vs_max:te.filter(x=>x.k[4]!==x.k[5]).length,any_vs_anti:te.filter(x=>x.k[4]!==x.k[6]).length,any_vs_clock:te.filter(x=>x.k[4]!==x.k[8]).length,clock_vs_token:te.filter(x=>x.k[8]!==x.k[9]).length,emissions:te.at(-1).e.map((v,j)=>v-te[0].e[j]),triggers:te.at(-1).trig.map((v,j)=>v-te[0].trig[j]),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,checks,exact_delay_pairs:delayed.events.length,trigger_checks,cap_only,legal_sizes:supports.map(s=>s.size),windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
