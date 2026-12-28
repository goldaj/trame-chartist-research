function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}








function ord(a){return a.reduce((r,x)=>4*r+a.filter(y=>y<x).length,0)}
let legal=new Set;for(let v=0;v<256;v++){let a=Array.from({length:4},(_,i)=>(v>>(2*i))&3);legal.add(ord(a))}
let O=[...legal].sort((a,b)=>a-b),index=new Map(O.map((x,i)=>[x,i]));A(O.length===75,"weak orders");
function frac(a){let [w,x,y,z]=a.map(BigInt),n=(w-y)*(x-z),d=(w-z)*(x-y);if(d<0n){n=-n;d=-d}return [n,d]}
function emit(a){let [n,d]=frac(a);if(d===0n)return [5,11];if(n<0n)return [0,n< -d?0:n===-d?1:2];if(n===0n)return[1,3];if(n<d)return[2,2n*n<d?4:2n*n===d?5:6];if(n===d)return[3,7];return[4,n<2n*d?8:n===2n*d?9:10]}
function keys(a,b,l){let [c,f]=emit(a),[_,g]=emit(b),o=index.get(ord(a));return[l,75*l+o,6*l+c,12*l+f,12*l+g,900*l+12*o+f]}
const names=["LAST","ORDER","COARSE","FINE","FINE-LAG","ORDER-FINE"],sizes=[2,150,12,24,24,1800];
let fixtures=0,legalFine=new Set,coarseByOrder=new Map,fineDistinct=0;for(let v=0;v<625;v++){let x=v,a=[];for(let i=0;i<4;i++){a.push(BigInt(x%5+1));x=Math.floor(x/5)}let c=emit(a),k=ord(a);A(JSON.stringify(c)===JSON.stringify(emit(a.map(q=>3n*q+17n))),"affine");let denominator=a.reduce((r,q)=>r*(q+1n),1n),b=a.map(q=>q*(denominator/(1n+q)));A(JSON.stringify(c)===JSON.stringify(emit(b)),"projective");A(JSON.stringify(c)===JSON.stringify(emit(a.slice().reverse())),"reversal");if(coarseByOrder.has(k))A(coarseByOrder.get(k)===c[0],"coarse order alias");coarseByOrder.set(k,c[0]);legalFine.add(c[1]);fixtures++}
const cases=[];for(let t=4;t<rows.length-1;t++){let a=rows.slice(t-3,t+1).map(x=>x.c),b=rows.slice(t-4,t).map(x=>x.c);cases.push({k:keys(a,b,+(rows[t].c>rows[t-1].c)),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo),all=[];function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j=0;j<names.length;j++){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of tr)a[x.y][x.k[j]]++;let p=te.map(x=>{let k=x.k[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)});A(p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");all.push({d:p.map(x=>+(x>.5)),p,trainSupport:a[0].filter((x,k)=>x+a[1][k]>0).length,unseen:te.filter(x=>a[0][x.k[j]]+a[1][x.k[j]]===0).length})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}return {name:names[j],ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,trainSupport:a.trainSupport,unseen:a.unseen,vsLAST:compare(0),vsORDER:compare(1),vsCOARSE:compare(2),vsLAG:compare(4)}});out.push({lo,hi,n:y.length,train:tr.length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}
return{fixtures,weakOrders:O.length,coarseOrderCoverage:coarseByOrder.size,fineCodesSynthetic:[...legalFine].sort((a,b)=>a-b),windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
