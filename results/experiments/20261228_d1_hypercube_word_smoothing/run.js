function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n};
const names=["LAST","BAG","WORD","DIFFUSE","LOCK-LAST","LOCK-FIRST","HALF-LAST","HALF-ALL"],sizes=[2,9,256,256,256,256,256,256];
const p=[.125,.125,.125,.5,.5],lock=[0,1,128,1,0];
let kernels=p.map((q,j)=>Array.from({length:256},(_,i)=>Array.from({length:256},(_,z)=>{let x=i^z;if(x&lock[j])return 0;let k=pop(x),n=8-pop(lock[j]);return q**k*(1-q)**(n-k)})));
let fixtures=0;for(let j=0;j<5;j++)for(let i=0;i<256;i++){let row=kernels[j][i];A(Math.abs(sum(row)-1)<1e-12,"mass");for(let z=0;z<256;z++){A(row[z]===kernels[j][z][i],"sym");if(lock[j])A(((i^z)&lock[j])===0||row[z]===0,"locked");if(j===3)A(row[z]===((i^z)&1?0:1/128),"half-last");if(j===4)A(row[z]===1/256,"half-all");fixtures++}}
let u=rows.slice(1).map((r,i)=>+(r.c>rows[i].c)),cases=[];for(let t=7;t<u.length-1;t++){let w=u.slice(t-7,t+1).reduce((a,b)=>a*2+b,0);cases.push({k:[w&1,pop(w),w,w,w,w,w,w],y:u[t+1],d:rows[t+2].d})}
function fit(xs,j){
 let f=[0,1].map(y=>{let c=Array(256).fill(4/256);for(let x of xs)if(x.y===y)c[x.k[2]]++;let n=sum(c);c=c.map(v=>v/n);if(j<2){let a=Array(sizes[j]).fill(0);for(let k=0;k<256;k++)a[j===0?k&1:pop(k)]+=c[k];return a}if(j===2)return c;
 let a=Array(256).fill(0);for(let i=0;i<256;i++)for(let z=0;z<256;z++)a[z]+=c[i]*kernels[j-3][i][z];A(Math.abs(sum(a)-1)<1e-12,"fit mass");return a;
 });
 return f[1].map((v,i)=>v/(v+f[0][i]));
}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5+1e-12)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsWORD:cmp(2),vsFIRST:cmp(5)}});out.push({lo,hi,n:y.length,half_last_identity:probs[6].every((v,i)=>Math.abs(v-probs[0][i])<1e-12),half_all_uniform:probs[7].every(v=>Math.abs(v-.5)<1e-12),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));