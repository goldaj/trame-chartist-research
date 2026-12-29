function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}














const names=["LAST","COUNT8","P7","COUNT28","REL0","REL6","REL3","JOINT0","EXT0","REL0-INVERSE"];
const sizes=[2,18,10,58,6,6,6,30,6,6];
function rel(c,p){return 1+Math.sign(7*c[p]-sum(c))}
function ext(c){return c[0]<Math.min(...c.slice(1))?0:c[0]>Math.max(...c.slice(1))?2:1}
let synthetic=0,legal=new Set();
for(let b=0;b<78125;b++){let c=Array.from({length:7},(_,j)=>Math.floor(b/5**j)%5),r=c.slice(1).concat(c[0]),inv=c.map(x=>4-x);
 A(c.every((x,j)=>rel(c,j)+rel(inv,j)===2)&&rel(c,0)===rel(r,6)&&ext(c)+ext(inv)===2,"complement rotation");
 legal.add(JSON.stringify([c[0],sum(c),rel(c,0),ext(c)]));synthetic++;
}
function feature(i,rs){let sign=j=>+(rs[j].c>rs[j-1].c);let s=sign(i),count=sum(Array.from({length:8},(_,k)=>sign(i-k)));let c=Array.from({length:7},(_,p)=>sum(Array.from({length:4},(_,j)=>sign(i+1-7*(j+1)+p))));let tot=sum(c);A(tot===sum(Array.from({length:28},(_,j)=>sign(i-j))),"partition");return [s,9*s+count,5*s+c[0],29*s+tot,3*s+rel(c,0),3*s+rel(c,6),3*s+rel(c,3),15*s+3*c[0]+rel(c,0),3*s+ext(c),3*s+2-rel(c,0)]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let k=feature(i,rows);A(k.every((v,j)=>Number.isInteger(v)&&v>=0&&v<sizes[j]),"alphabet");if(i%31===0){A(JSON.stringify(k)===JSON.stringify(feature(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}
let out=[];
for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1);let tr=cases.filter(x=>x.d<bound),f=fit(tr),te=cases.filter(x=>x.d>=start&&x.d<end);let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);
let all=names.map((_,j)=>te.map(z=>+(f[j][z.k[j]]>.5)));A(all[4].every((v,i)=>v===all[9][i]),"relative inverse parity");
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{const ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names[j],ba:ba(ok,ix),vsLAST:compare(0),vsCOUNT:compare(1),vsP7:compare(2),vsCOUNT28:compare(3),vsREL6:compare(5),vsREL3:compare(6)}});
out.push({lo,hi,n:y.length,train:tr.length,different6:te.filter(z=>z.k[4]!==z.k[5]).length,different3:te.filter(z=>z.k[4]!==z.k[6]).length,results})}return {origins:cases.length,synthetic,legal:legal.size,prefix,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
