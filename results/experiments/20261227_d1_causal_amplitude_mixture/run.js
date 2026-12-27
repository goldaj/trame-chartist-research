function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
const median=a=>a.slice().sort((x,y)=>x-y)[Math.floor(a.length/2)];
let s=rows.slice(1).map((r,i)=>+(r.c>rows[i].c)),amp=rows.slice(1).map((r,i)=>Math.abs(Math.log(r.c/rows[i].c))),cases=[];for(let t=8;t<s.length-1;t++){let hist=amp.slice(t-7,t+1);cases.push({x:s[t],y:s[t+1],d:rows[t+2].d,g:amp[t+1],v:sum(hist)/8,l:sum(amp.slice(t-8,t))/8})}
function model(tr,vc,gm,vm){let f=[0,1].map(y=>{let a=Array(8).fill(.5);for(let z of tr)if(z.y===y)a[4*z.x+2*+(z.g>gm)+ +(z[vc]>vm)]++;let n=sum(a);return a.map(v=>v/n)});let j=[0,1].map(y=>f[y].map(v=>v/2));
function mass(y,x,g=null,v=null){let n=0;for(let a of [0,1])for(let b of [0,1])if((g===null||g===a)&&(v===null||v===b))n+=j[y][4*x+2*a+b];return n}
function p(x,g=null,v=null){let a=mass(1,x,g,v);return a/(a+mass(0,x,g,v))}
function pg(x,v=null){let a=mass(0,x,1,v)+mass(1,x,1,v);return a/(a+mass(0,x,0,v)+mass(1,x,0,v))}
let fixtures=0;for(let x of [0,1]){let h=pg(x);A(Math.abs((1-h)*p(x,0)+h*p(x,1)-p(x))<1e-14,"total law");fixtures++}
return {p,pg,fixtures}
}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let gm=median(tr.map(x=>x.g)),vm=median(tr.map(x=>x.v)),lm=median(tr.map(x=>x.l));let a=model(tr,"v",gm,vm),b=model(tr,"l",gm,lm);
A(tr.every(x=>x.d<te[0].d),"train separation");let probs=Array.from({length:8},()=>[]),ga=[],gt=[];
for(let z of te){let x=z.x,v=+(z.v>vm),l=+(z.l>lm),g=+(z.g>gm);
let h=a.pg(x,v),hl=b.pg(x,l),h0=a.pg(x);
let p=[a.p(x),a.p(x,null,v),(1-h)*a.p(x,0)+h*a.p(x,1),a.p(x,+(h>.5)),(1-h0)*a.p(x,0)+h0*a.p(x,1),(1-hl)*b.p(x,0)+hl*b.p(x,1),b.p(x,null,l),a.p(x,g)];
A(Math.abs(p[0]-p[4])<1e-14,"no information identity");p[4]=p[0]; // exact tie handling for known identity; raw error asserted
for(let j=0;j<p.length;j++)probs[j].push(p[j]);ga.push(h);gt.push(g)
}
let names=["LAST","DIRECT","MIX","HARD","NO-INFO","LAG-MIX","LAG-DIRECT","ORACLE-G"],y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5))),r=rng(20261227+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsDirect:cmp(1),vsLag:cmp(5)}});let gn=[0,1].map(k=>gt.filter(v=>v===k).length),gok=[0,1].map(k=>gt.filter((v,i)=>v===k&&+(ga[i]>.5)===k).length);out.push({lo,hi,n:y.length,train:tr.length,classes:[0,1].map(k=>y.filter(v=>v===k).length),amplitude_ba:.5*(gok[0]/gn[0]+gok[1]/gn[1]),amplitude_accuracy:sum(gok)/y.length,fixtures:a.fixtures+b.fixtures,results})}return {fixtures:"PASS",windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
