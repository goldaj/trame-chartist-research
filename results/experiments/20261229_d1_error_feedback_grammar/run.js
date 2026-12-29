function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
















const sizes=[2,18];
function feature(i,rs){let sign=j=>+(rs[j].c>rs[j-1].c),a=Array.from({length:8},(_,k)=>sign(i-7+k));let s=a[7];return [s,9*s+sum(a)]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let k=feature(i,rows);if(i%31===0){A(JSON.stringify(k)===JSON.stringify(feature(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}
function predict(f,z,j){return +(f[j][z.k[j]]>.5)}

const names=["LAST","COUNT","FLIP","ERROR-LAST","ERROR-COUNT","ERROR-RUN","ERROR-COUNT-SIGN","RETURN-COUNT","ERROR-COUNT-LAG7","ROTATE-ERROR"];
function runletter(a){let s=a.at(-1),n=0;for(let i=a.length-1;i>=0&&a[i]===s;i--)n++;return 4*s+Math.min(n,4)-1}
let fixtures=0;for(let i=0;i<256;i++){let a=Array.from({length:8},(_,k)=>(i>>k)&1),rot=[...a.slice(4),...a.slice(0,4)];A(sum(a)===sum(rot),"rotate");A(runletter(a)>=0&&runletter(a)<8,"range");A(runletter(a.map(v=>1-v))===(runletter(a)+4)%8,"inverse");fixtures++}
let windows=[];
for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),full=fit(tr);let last=cases.map(z=>predict(full,z,0)),count=cases.map(z=>predict(full,z,1)),err=cases.map((z,i)=>+(z.y!==last[i]));let cal=cases.map((v,i)=>i).filter(i=>cases[i].d>=bound&&cases[i].d<start&&i>=15),te=cases.map((v,i)=>i).filter(i=>cases[i].d>=start&&cases[i].d<end);
function features(i,e){let a=e.slice(i-8,i),lag=e.slice(i-15,i-7);A(a.length===8&&lag.length===8,"past");return [a.at(-1),sum(a),runletter(a),9*cases[i].k[0]+sum(a),cases[i].k[1]-9*cases[i].k[0],sum(lag),runletter([...a.slice(4),...a.slice(0,4)])]}
let cn=[0,0];for(let i of cal)cn[cases[i].y]++;let cells=[2,9,8,18,9,9,8].map(n=>Array.from({length:n},()=>({n:0,weight:0})));
for(let i of cal){let z=cases[i],f=features(i,err),w=(err[i]===1?1:-1)/cn[z.y];f.forEach((v,j)=>{cells[j][v].n++;cells[j][v].weight+=w})}
let table=cells.map(a=>a.map(v=>v.n>=12&&v.weight>0)),all=names.map(()=>[]),active=names.map(()=>0),prefixChecks=0;
for(let i of te){let z=cases[i],f=features(i,err);if(i%31===0){A(JSON.stringify(f)===JSON.stringify(features(i,err.slice(0,i))),"error prefix");let future=err.slice();future[i]=1-future[i];A(JSON.stringify(f)===JSON.stringify(features(i,future)),"current label");prefixChecks++}let flags=f.map((v,j)=>table[j][v]);let ps=[last[i],count[i],1-last[i],...flags.map(v=>v?1-last[i]:last[i])];ps.forEach((v,j)=>{all[j].push(v);active[j]+=+(v!==last[i])})}
let y=te.map(i=>cases[i].y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{let ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names[j],ba:ba(ok,ix),active:active[j],vsLAST:compare(0),vsCOUNT:compare(1),vsERRCOUNT:compare(4),vsRETURN:compare(7),vsLAG:compare(8),vsROTATE:compare(9)}});
windows.push({lo,hi,n:y.length,train:tr.length,cal:cal.length,prefixChecks,selected:table.map(a=>a.filter(Boolean).length),results})}return{origins:cases.length,fixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
