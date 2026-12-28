function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}


const cmp=(a,b)=>a>b+1e-12?1:a<b-1e-12?-1:0;
function score(a,b,d){let n0=sum(a),n1=sum(b);A(n0>0&&n1>0,"classes");return .5*sum(a.map((x,i)=>d[i]?b[i]/n1:x/n0))}
let fixtures=0;for(let i=0;i<3**8;i++){let q=i,v=[];for(let j=0;j<8;j++){v.push(q%3);q=Math.floor(q/3)}let a=v.slice(0,4),b=v.slice(4),n0=sum(a),n1=sum(b);if(!n0||!n1)continue;let best=-1;for(let m=0;m<16;m++)best=Math.max(best,score(a,b,a.map((_,j)=>(m>>j)&1)));let opt=sum(a.map((x,j)=>Math.max(n1*x,n0*b[j])))/(2*n0*n1);A(Math.abs(best-opt)<1e-12,"cell maximum");fixtures++}
function select(groups,ref){let n=ref.length,a=Array(n).fill(0),b=a.slice();for(let g of groups)for(let i=0;i<n;i++){a[i]+=g[0][i];b[i]+=g[1][i]}
let all=[];for(let m=0;m<2**n;m++){let d=ref.map((_,i)=>(m>>i)&1),s=groups.map(g=>score(...g,d));all.push({d,m,pooled:score(a,b,d),worst:Math.min(...s),mean:sum(s)/s.length,dist:d.filter((x,i)=>x!==ref[i]).length})}
function best(k){return all.slice().sort((x,y)=>cmp(y[k],x[k])||cmp(y.pooled,x.pooled)||x.dist-y.dist||x.m-y.m)[0]}
let r=["pooled","worst","mean"].map(best);A(r.every((v,i)=>all.every(w=>cmp(v[["pooled","worst","mean"][i]],w[["pooled","worst","mean"][i]])>=0)),"exhaustive maxima");return r}
let f=select([[[2,0],[0,2]],[[0,2],[2,0]]],[0,1]);A(f[1].worst===.5&&f[1].pooled===.5&&f[1].m===0,"opposing years tie; smaller integer");
let cases=[];const u=rows.map((r,i)=>i?+(r.c>rows[i-1].c):0);
for(let t=10;t<rows.length-1;t++){let word=0;for(let j=0;j<8;j++)word=2*word+u[t-j];cases.push({d:rows[t+1].d,y:u[t+1],word,last:u[t]})}
function counts(tr,k){let a=[Array(2**k).fill(0),Array(2**k).fill(0)];for(let x of tr)a[x.y][x.word>>(8-k)]++;return a}
const names=["LAST","MAX3","MAX5","MAX8","POOL3","WORST3","MEAN3"];
let out=[];
for(let lo of [2015,2016,2017,2018,2019,2020]){
 let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),[a,b]=counts(tr,1),n0=sum(a),n1=sum(b),ref=a.map((x,i)=>+((b[i]+2)*(n0+4)>(x+2)*(n1+4))),search=[];
 let tables=[],kk=[];
 for(let k of [3,5,8]){let [a,b]=counts(tr,k),refk=a.map((_,i)=>ref[i>>(k-1)]),d=a.map((x,i)=>n0*b[i]===n1*x?refk[i]:+(n0*b[i]>n1*x));tables.push(d);kk.push(k);search.push({k,trainBA:score(a,b,d),seen:a.filter((x,i)=>x+b[i]>0).length,different:d.filter((x,i)=>x!==refk[i]).length})}
 let groups=[];for(let yr=2012;yr<lo;yr++)groups.push(counts(tr.filter(x=>x.d>=Date.UTC(yr,0,1)&&x.d<Date.UTC(yr+1,0,1)),3));
 let robust=select(groups,Array.from({length:8},(_,i)=>ref[i>>2]));A(Math.abs(robust[0].pooled-search[0].trainBA)<1e-12,"pool optimum equality");
 let ds=[te.map(x=>ref[x.last]),...tables.map((t,i)=>te.map(x=>t[x.word>>(8-kk[i])])),...robust.map(r=>te.map(x=>r.d[x.word>>5]))],y=te.map(x=>x.y),ix=y.map((_,i)=>i),rng1=rng(20261228+lo);
 function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
 let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rng1()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
 let results=names.map((name,j)=>{let ok=ds[j].map((v,i)=>+(v===y[i])),diff=ok.map((v,i)=>v-+(ds[0][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {name,ba:ba(ok,ix),raw:sum(ok)/ok.length,delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:ds[j].filter((v,i)=>v!==ds[0][i]).length}});
 out.push({lo,hi,train:tr.length,n:y.length,classes:[0,1].map(k=>y.filter(v=>v===k).length),trainLAST:score(a,b,ref),search,robust:robust.map(r=>({pooled:r.pooled,worst:r.worst,mean:r.mean,dist:r.dist})),uniqueSignatures:new Set(ds.map(d=>d.join(""))).size,results})
}
return {fixtures,annualFixture:1,windows:out};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
