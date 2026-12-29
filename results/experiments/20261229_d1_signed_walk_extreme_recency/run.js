function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}














const names=["LAST","COUNT8","EXTREME-ORDER","EXTREME-REVERSE","EXTREME-AGE","EXTREME-AGE-REV","EXTREME-TIES","EXTREME-COUNT","EXTREME-PREV","ORDER-ROUTER"];
const sizes=[2,18,6,6,18,18,18,54,6];
function mext(w){
 let p=[0];for(let q of w)p.push(p.at(-1)+2*q-1);
 let lo=Math.min(...p),hi=Math.max(...p),l=p.lastIndexOf(lo),h=p.lastIndexOf(hi),lf=p.indexOf(lo),hf=p.indexOf(hi);
 let ord=h>l?2:h===l?1:0,age=Math.min(2,Math.floor((w.length-Math.max(l,h))/3));
 let tie=lf<l&&hf<h?2:lf<l||hf<h?1:0;
 return {ord,age,tie,p,lo,hi,l,h,lf,hf}
}
let synthetic=0,reverseDifferent=0,ties=0,legal=new Set();
for(let b=0;b<256;b++){
 let w=Array.from({length:8},(_,j)=>(b>>j)&1),a=mext(w),r=mext(w.slice().reverse()),c=mext(w.map(v=>1-v));
 A(a.p.length===9&&a.lo<a.hi&&a.ord!==1,"nonconstant walk");
 A(c.lo===-a.hi&&c.hi===-a.lo&&c.l===a.h&&c.h===a.l&&c.ord===2-a.ord&&c.age===a.age&&c.tie===a.tie,"complement symmetry");
 A(r.p.every((v,k)=>v===a.p[8]-a.p[8-k]),"reversal identity");
 legal.add(a.ord*9+a.age*3+a.tie);reverseDifferent+=+(a.ord!==r.ord||a.age!==r.age);ties+=+(a.tie>0);synthetic++;
}
function feature(i,rs){
 let w=[];for(let j=i-7;j<=i;j++)w.push(+(rs[j].c>rs[j-1].c));
 let s=w[7],n=sum(w),a=mext(w),r=mext(w.slice().reverse()),pr=mext(Array.from({length:8},(_,k)=>+(rs[i-8+k].c>rs[i-9+k].c)));
 return [s,9*s+n,3*s+a.ord,3*s+r.ord,9*s+3*a.ord+a.age,9*s+3*r.ord+r.age,9*s+3*a.ord+a.tie,27*s+3*n+a.ord,3*s+pr.ord,+(a.ord===2*s)]
}
let cases=[],prefix=0;for(let i=20;i<rows.length-1;i++){let k=feature(i,rows);A(k.every((v,j)=>Number.isInteger(v)&&v>=0&&v<(sizes[j]??2)),"alphabet");if(i%31===0){A(JSON.stringify(k)===JSON.stringify(feature(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}
let out=[];
for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1);let tr=cases.filter(x=>x.d<bound),f=fit(tr),te=cases.filter(x=>x.d>=start&&x.d<end);let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);
let all=names.slice(0,9).map((_,j)=>te.map(z=>+(f[j][z.k[j]]>.5)));all.push(te.map((z,i)=>z.k[9]?all[1][i]:all[0][i]));
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{const ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names[j],ba:ba(ok,ix),vsLAST:compare(0),vsCOUNT:compare(1),vsREVERSE:compare(3)}});
out.push({lo,hi,n:y.length,train:tr.length,coverage:sum(te.map(z=>z.k[9])),tokenOrderDiff:te.filter(z=>z.k[2]!==z.k[3]).length,tokenAgeDiff:te.filter(z=>z.k[4]!==z.k[5]).length,results})}return {origins:cases.length,synthetic,reverseDifferent,ties,legal:legal.size,prefix,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
