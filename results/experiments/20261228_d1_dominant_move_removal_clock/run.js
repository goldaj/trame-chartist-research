function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

function sign(x,scale){return Math.abs(x)<=1e-12*scale?0:Math.sign(x)}
function parse(r,mode){let net=0,tot=0,len=0,maxv=0,token=0,lastlen=0,emissions=0,states=[],triggers=0;for(let x of r){let v=mode==="unit"?Math.sign(x):x;net+=v;tot+=Math.abs(v);len++;if(Math.abs(v)>Math.abs(maxv))maxv=v;
let removed=mode==="last"?v:maxv,sg=sign(net,tot),res=sign(net-removed,tot);
let trig=len>=2&&sg*res===-1,close=mode==="fixed"?len===4:len===8||trig;
if(close){token=3*(sg+1)+res+1;lastlen=len;if(trig&&mode!=="fixed")triggers++;len=0;net=tot=maxv=0;emissions++}
states.push([lastlen,token,len,emissions,triggers])}
return states}
let fixtures=0,checks=0;
for(let u=0;u<5**6;u++){let w=[],k=u;for(let j=0;j<6;j++){w.push(k%5-2);k=Math.floor(k/5)}
for(let mode of ["max","last","unit","fixed"]){let a=parse(w,mode),b=parse(w.map(x=>-x),mode);for(let t=0;t<6;t++){A(String(a[t])===String(parse(w.slice(0,t+1),mode).at(-1)),"prefix");A(a[t][0]===b[t][0]&&a[t][2]===b[t][2]&&a[t][3]===b[t][3]&&a[t][4]===b[t][4]&&(!a[t][0]||a[t][1]+b[t][1]===8),"reflection");checks++}fixtures++}}
const rr=rows.slice(1).map((z,i)=>Math.log(z.c/rows[i].c));
const max=parse(rr,"max"),fixed=parse(rr,"fixed"),last=parse(rr,"last"),unit=parse(rr,"unit");
function key(t){let x=+(rows[t].c>rows[t-1].c),a=max[t-1],b=fixed[t-1],c=last[t-1],d=unit[t-1],lag=max[t-2];A([a,b,c,d,lag].every(z=>z[0]>=2&&z[0]<=8),"warmup");
let joint=q=>72*x+9*(q[0]-1)+q[1];
return [x,8*x+a[2],8*x+a[0]-1,9*x+a[1],joint(a),joint(b),joint(c),joint(d),joint(lag)]}
let cases=[];for(let t=10;t<rows.length-1;t++){cases.push({k:key(t),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d,e:[max[t-1][3],fixed[t-1][3],last[t-1][3],unit[t-1][3]],trig:[max[t-1][4],last[t-1][4],unit[t-1][4]]})}
let names=["LAST","AGE","LENGTH","EMIT","JOINT","FIXED","LAST-REMOVE","UNIT","LAG"],sizes=[2,16,16,18,144,144,144,144,144];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});

let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsAGE:cmp(1),vsLENGTH:cmp(2),vsFIXED:cmp(5),vsLASTREMOVE:cmp(6),vsUNIT:cmp(7),vsLAG:cmp(8)}});out.push({lo,hi,n:y.length,joint_vs_fixed:te.filter(x=>x.k[4]!==x.k[5]).length,joint_vs_last:te.filter(x=>x.k[4]!==x.k[6]).length,joint_vs_unit:te.filter(x=>x.k[4]!==x.k[7]).length,joint_vs_lag:te.filter(x=>x.k[4]!==x.k[8]).length,emissions:te.at(-1).e.map((v,j)=>v-te[0].e[j]),triggers:te.at(-1).trig.map((v,j)=>v-te[0].trig[j]),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,checks,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
