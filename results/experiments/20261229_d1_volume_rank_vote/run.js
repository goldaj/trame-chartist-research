function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}














const names=["LAST","COUNT8","VOTE","REVERSED","MAX","MIN","JOINT-COUNT","JOINT-REVERSED","LAG-VOTE","ROUTER"];
const sizes=[2,18,6,6,6,6,54,54,6];
function vote(w,v){let weights=v.map(x=>1+v.filter(z=>z<x).length),sg=w.map(q=>2*q-1),dir=x=>1+Math.sign(x),sumw=a=>sum(a.map((x,j)=>x*sg[j]));let mx=Math.max(...v),mn=Math.min(...v);
return [dir(sumw(weights)),dir(sumw(weights.slice().reverse())),dir(sum(sg.filter((_,j)=>v[j]===mx))),dir(sum(sg.filter((_,j)=>v[j]===mn))),dir(sumw([1,1,1,1,1,1,1,weights[7]]))]}
let synthetic=0,reverseDifferent=0,ties=0,legal=new Set();
for(let b=0;b<256;b++){let w=Array.from({length:8},(_,j)=>(b>>j)&1);for(let v of [Array(8).fill(1),[1,2,3,4,5,6,7,8],[8,7,6,5,4,3,2,1]]){let a=vote(w,v),r=vote(w,v.slice().reverse()),c=vote(w.map(q=>1-q),v),m=vote(w,v.map(z=>z*10+7));A(JSON.stringify(a)===JSON.stringify(m)&&a.every((z,j)=>z+c[j]===2)&&a[0]===r[1],"rank/complement");if(v.every(z=>z===1)){A(a.every(z=>z===1+Math.sign(sum(w)-4)),"uniform");ties++}legal.add(JSON.stringify(a));reverseDifferent+=+(a[0]!==a[1]);synthetic++}}
function feature(i,rs){let w=[],v=[];for(let j=i-7;j<=i;j++){w.push(+(rs[j].c>rs[j-1].c));v.push(rs[j].v)}let s=w[7],n=sum(w),a=vote(w,v);return [s,9*s+n,3*s+a[0],3*s+a[1],3*s+a[2],3*s+a[3],27*s+3*n+a[0],27*s+3*n+a[1],3*s+a[4],+(a[2]!==1&&a[3]!==1&&a[2]!==a[3])]}
let cases=[],prefix=0;for(let i=20;i<rows.length-1;i++){let k=feature(i,rows);A(k.every((v,j)=>Number.isInteger(v)&&v>=0&&v<(sizes[j]??2)),"alphabet");if(i%31===0){A(JSON.stringify(k)===JSON.stringify(feature(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}
let out=[];
for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1);let tr=cases.filter(x=>x.d<bound),f=fit(tr),te=cases.filter(x=>x.d>=start&&x.d<end);let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);
let all=names.slice(0,9).map((_,j)=>te.map(z=>+(f[j][z.k[j]]>.5)));all.push(te.map((z,i)=>z.k[9]?all[2][i]:all[0][i]));
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{const ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names[j],ba:ba(ok,ix),vsLAST:compare(0),vsCOUNT:compare(1),vsREVERSE:compare(3)}});
out.push({lo,hi,n:y.length,train:tr.length,coverage:sum(te.map(z=>z.k[9])),voteDiff:te.filter(z=>z.k[2]!==z.k[3]).length,extremeDiff:te.filter(z=>z.k[4]!==z.k[5]).length,results})}return {origins:cases.length,synthetic,reverseDifferent,closed:ties,legal:legal.size,prefix,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
