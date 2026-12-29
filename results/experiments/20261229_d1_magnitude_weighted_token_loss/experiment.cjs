function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}














const names=["LAST","COUNT8","LAST-MEAN","COUNT-MEAN","LAST-CLIP","COUNT-CLIP","LAST-RANKMAG","COUNT-RANKMAG","LAST-EVENTMED","COUNT-EVENTMED"];
const sizes=[2,18];
function feature(i,rs){
 let s=+(rs[i].c>rs[i-1].c),count=0;for(let j=i-7;j<=i;j++)count+=+(rs[j].c>rs[j-1].c);
 return [s,9*s+count]
}
let cases=[];for(let i=20;i<rows.length-1;i++){let k=feature(i,rows);A(k.every((v,j)=>Number.isInteger(v)&&v>=0&&v<sizes[j]),"alphabet");if(i%31===0)A(JSON.stringify(k)===JSON.stringify(feature(i,rows.slice(0,i+1))),"prefix");cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),r:(rows[i+1].c-rows[i].c)/rows[i].c,k})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}

let out=[];
for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1);let tr=cases.filter(x=>x.d<bound),f=fit(tr),te=cases.filter(x=>x.d>=start&&x.d<end);let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);
let all=names.slice(0,2).map((_,j)=>te.map(z=>+(f[j][z.k[j]]>.5)));
let magn=tr.map(z=>Math.abs(z.r)).sort((a,b)=>a-b),mid=magn[Math.floor(.5*(magn.length-1))],cap=magn[Math.floor(.9*(magn.length-1))],nc=[tr.filter(z=>z.y===0).length,tr.filter(z=>z.y===1).length];
function rankmag(v){let a=0,b=magn.length;while(a<b){let k=(a+b)>>1;if(magn[k]<v)a=k+1;else b=k}return (a+.5)/magn.length}
for(let kind=0;kind<4;kind++) for(let j=0;j<2;j++){
 let tot=Array(sizes[j]).fill(0),wt=Array(sizes[j]).fill(0);
 for(let z of tr){let v=Math.abs(z.r),w=1/nc[z.y],amp=kind===0?v:kind===1?Math.min(v,cap):kind===2?rankmag(v):+(v>=mid);tot[z.k[j]]+=w*(z.y?1:-1)*amp;wt[z.k[j]]+=w*amp;}
 all.push(te.map((z,i)=>wt[z.k[j]]===0?all[j][i]:+(tot[z.k[j]]>0)))
}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{const ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names[j],ba:ba(ok,ix),vsLAST:compare(0),vsCOUNT:compare(1)}});
out.push({lo,hi,n:y.length,train:tr.length,results})}return {origins:cases.length,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));