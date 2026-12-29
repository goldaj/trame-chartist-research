function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}














const names=["LAST","COUNT8","A-MAX","S-MAX","L-MAX","A-VOTE","S-VOTE","L-VOTE","JOINT-MAX","JOINT-VOTE"];
const sizes=[2,18,4,4,4,4,4,4,8,8];
function ranks(prices,kind){let z=prices.slice(1).map((p,i)=>{let q=prices[i];return {n:BigInt(Math.abs(p-q)),d:BigInt(kind===0?q:kind===1?p+q:Math.min(p,q)),sign:+(p>q),i}});z.sort((a,b)=>{let c=a.n*b.d-b.n*a.d;return c<0n?-1:c>0n?1:a.i-b.i});return z}
function votes(z){return +(sum(z.map((a,i)=>a.sign*(i+1)))>z.length*(z.length+1)/4)}
let synthetic=0,legal=new Set();
for(let b=0;b<625;b++){let q=b,prices=[];for(let i=0;i<4;i++){prices.push(1+q%5);q=Math.floor(q/5)}let s=ranks(prices,1),l=ranks(prices,2);A(s.every((v,i)=>v.i===l[i].i),"monotone fixture");legal.add(s.map(v=>v.i).join(""));synthetic++}
function feature(i,rs){let p=rs.slice(i-8,i+1).map(z=>z.c),a=[0,1,2].map(j=>ranks(p,j)),s=+(p[8]>p[7]),count=a[0].reduce((n,z)=>n+z.sign,0),m=a.map(z=>z.at(-1).sign),v=a.map(votes);A(a[1].every((z,j)=>z.i===a[2][j].i),"symmetry");return [s,9*s+count,...m.map(z=>2*s+z),...v.map(z=>2*s+z),4*s+2*m[0]+m[1],4*s+2*v[0]+v[1]]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let k=feature(i,rows);A(k.every((v,j)=>Number.isInteger(v)&&v>=0&&v<sizes[j]),"alphabet");if(i%31===0){A(JSON.stringify(k)===JSON.stringify(feature(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}
let out=[];
for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1);let tr=cases.filter(x=>x.d<bound),f=fit(tr),te=cases.filter(x=>x.d>=start&&x.d<end);let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);
let all=names.map((_,j)=>te.map(z=>+(f[j][z.k[j]]>.5)));A(all[3].every((v,i)=>v===all[4][i])&&all[6].every((v,i)=>v===all[7][i]),"symmetric parity");
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{const ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names[j],ba:ba(ok,ix),vsLAST:compare(0),vsCOUNT:compare(1),vsAMAX:compare(2),vsAVOTE:compare(5)}});
out.push({lo,hi,n:y.length,train:tr.length,differentMax:te.filter(z=>z.k[2]!==z.k[3]).length,differentVote:te.filter(z=>z.k[5]!==z.k[6]).length,results})}return {origins:cases.length,synthetic,legal:legal.size,prefix,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
