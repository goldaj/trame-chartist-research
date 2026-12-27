function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const s=rows.slice(1).map((r,i)=>+(r.c>rows[i].c));
const cases=[];for(let t=7;t<s.length-1;t++)cases.push({w:s.slice(t-7,t+1),y:s[t+1],d:rows[t+2].d});

const names=["LAST","BAG","BAGINV","BAGTURN","BAGJOINT","JOINTLAST"],sizes=[2,9,27,27,81,162];
const sum=w=>w.reduce((a,b)=>a+b,0),word=i=>Array.from({length:8},(_,j)=>(i>>(7-j))&1),key=w=>w.reduce((a,b)=>2*a+b,0);
function stat(w){let k=sum(w),inv=0,turn=0;for(let i=0;i<8;i++){if(i&&w[i]!==w[i-1])turn++;for(let j=i+1;j<8;j++)inv+=+(w[i]===1&&w[j]===0)}return {k,inv,turn}}
let words=Array.from({length:256},(_,i)=>word(i)),stats=words.map(stat);
function midrank(k,x,field){let a=stats.filter(z=>z.k===k);return(a.filter(z=>z[field]<x).length+.5*a.filter(z=>z[field]===x).length)/a.length}
let table=words.map((w,i)=>{let {k,inv,turn}=stats[i],rv=stat(w.slice().reverse()),co=stat(w.map(v=>1-v));A(inv===k*7-w.reduce((s,v,j)=>s+j*v,0)-k*(k-1)/2,"identity");A(rv.inv+inv===k*(8-k)&&rv.turn===turn&&co.inv+inv===k*(8-k)&&co.turn===turn,"reverse");
let ri=Math.min(2,Math.floor(3*midrank(k,inv,"inv"))),rt=Math.min(2,Math.floor(3*midrank(k,turn,"turn")));return [w[7],k,k*3+ri,k*3+rt,k*9+ri*3+rt,k*18+ri*6+rt*2+w[7]]});
for(let k=0;k<=8;k++)for(let field of ["inv","turn"]){let a=stats.filter(x=>x.k===k);let r=a.reduce((s,x)=>s+midrank(k,x[field],field),0)/a.length;A(Math.abs(r-.5)<1e-12,"midrank")}

const modes=["NOMINAL","LEGAL","EQUAL-MASS"],legal=names.map((_,j)=>new Set(table.map(x=>x[j])));
A(legal.map(x=>x.size).join()==="2,9,23,21,57,80","support");
function fit(xs){let f=names.map((_,j)=>[0,1].map(()=>Array(sizes[j]).fill(0)));for(let x of xs)table[key(x.w)].forEach((k,j)=>f[j][x.y][k]++);return f.flatMap((pair,j)=>modes.map(mode=>pair.map(a=>{let b=a.map((v,k)=>v+(mode==="NOMINAL"?.5:legal[j].has(k)?(mode==="LEGAL"?.5:.5*sizes[j]/legal[j].size):0));let s=sum(b),z=b.map(v=>v/s);A(Math.abs(sum(z)-1)<1e-12,"norm");if(mode!=="NOMINAL")A(z.every((v,k)=>legal[j].has(k)||v===0),"legal");return z})))}
let windows=[];
for(const [lo,hi] of [[2015,2016],[2016,2017],[2017,2018],[2018,2019],[2019,2020],[2020,2022]]){let tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),f=fit(tr);A(tr.at(-1).d<te[0].d,"split");let pp=f.map((a,j)=>te.map(x=>{let k=table[key(x.w)][Math.floor(j/3)];return a[1][k]/(a[1][k]+a[0][k])})),dec=f.map((a,j)=>te.map(x=>{let k=table[key(x.w)][Math.floor(j/3)];return +(a[1][k]>a[0][k])}));for(let j of [0,3])A(dec[j].join()===dec[j+1].join()&&dec[j].join()===dec[j+2].join(),"fixture fully realizable");
let ix=te.map((_,i)=>i),ba=(d,ix)=>{let n=[0,0],k=[0,0];for(let i of ix){n[y[i]]++;k[y[i]]+=d[i]}return(k[0]/n[0]+k[1]/n[1])/2};let seed=20261227+lo;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}let boots=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let j=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((j+z)%te.length)}return ix});
function cmp(d,b){let delta=d.map((v,i)=>+(v===y[i])-+(b[i]===y[i])),bt=boots.map(ii=>ba(delta,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(delta,ix),lower:bt[Math.floor(bt.length*.05)],flips:d.filter((v,i)=>v!==b[i]).length,repairs:delta.filter(v=>v===1).length,harms:delta.filter(v=>v===-1).length}}
let results=dec.map((d,j)=>{let b=Math.floor(j/3)*3,df=pp[j].map((v,k)=>Math.abs(v-pp[b][k]));return{name:names[Math.floor(j/3)]+"-"+modes[j%3],ba:ba(d.map((v,i)=>+(v===y[i])),ix),vsLAST:cmp(d,dec[0]),vsNOMINAL:cmp(d,dec[b]),scoreDistinct:df.filter(v=>v>1e-12).length,maxScoreDifference:Math.max(...df)}});windows.push({lo,hi,train:tr.length,test:te.length,results});}
return {fixtures:"PASS",data_fnv1a64:h.toString(16),possibleTokens:legal.map(x=>x.size),windows}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));