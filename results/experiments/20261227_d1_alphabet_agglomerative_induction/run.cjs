function run(raw){
function check(x,msg){if(!x)throw Error(msg)}
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;check(hash.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {ts:Date.parse(a[0].replace(" ","T")),c:Number(a[4]),h:Number(a[2]),l:Number(a[3]),v:Number(a[5])}});check(rows.length===3653,"n");check(rows[0].ts===Date.UTC(2012,0,1)&&rows.at(-1).ts===Date.UTC(2021,11,31),"dates");check(rows.every((r,i)=>r.c>0&&Number.isFinite(r.c)&&(!i||r.ts-rows[i-1].ts===86400000)),"grid");
function med(a){let b=a.slice().sort((x,y)=>x-y);return (b[14]+b[15])/2}
check(rows.every(r=>r.l>0&&r.l<=r.c&&r.c<=r.h&&Number.isFinite(r.h)&&r.v>=0&&Number.isFinite(r.v)),"OHLCV");
function stateAt(r,t){let c=r[t].c,p=r[t-1].c,last=+(c>p),prev=+(p>r[t-2].c),trend=+(c>r[t-3].c),mag=+(Math.abs(Math.log(c/p))>=med(Array.from({length:30},(_,j)=>Math.abs(Math.log(r[t-30+j].c/r[t-31+j].c))))),vol=+(r[t].v>=med(r.slice(t-30,t).map(z=>z.v))),wick=+(c>(r[t].h+r[t].l)/2);return last*32+prev*16+trend*8+mag*4+vol*2+wick}
let s=stateAt(rows,31),prefix=rows.slice(0,33).map(r=>({...r}));prefix[32].c*=100;check(stateAt(prefix,31)===s,"future");
const data=[];for(let t=31;t<rows.length-1;t++){let s=stateAt(rows,t);data.push({d:rows[t+1].ts,y:+(rows[t+1].c>rows[t].c),s})}
function rngFactory(){let state=20261227;return ()=>{state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296}}
function adj(a,b){return a.some(x=>b.some(y=>{let z=x^y;return z>0&&(z&(z-1))===0}))}
function ent(n,k){if(!n||k===0||k===n)return 0;let p=k/n;return -n*(p*Math.log(p)+(1-p)*Math.log1p(-p))}
function merge(train,mode){let counts=Array.from({length:64},()=>[0,0]);for(let r of train){counts[r.s][0]++;counts[r.s][1]+=r.y}
let groups=counts.map(([n,k],i)=>({items:[i],n,k})),r=rngFactory();while(groups.length>8){let best=Infinity,bi=-1,bj=-1;for(let i=0;i<groups.length;i++)for(let j=i+1;j<groups.length;j++){let a=groups[i],b=groups[j];if(!adj(a.items,b.items))continue;let score=mode==="SUP8"?ent(a.n+b.n,a.k+b.k)-ent(a.n,a.k)-ent(b.n,b.k):mode==="UNSUP8"?a.n+b.n:r();if(score<best){best=score;bi=i;bj=j}}check(bi>=0,"adjacent");let a=groups[bi],b=groups[bj];groups[bi]={items:a.items.concat(b.items).sort((a,b)=>a-b),n:a.n+b.n,k:a.k+b.k};groups.splice(bj,1);groups.sort((a,b)=>a.items[0]-b.items[0])}
let map=Array(64).fill(-1);for(let z=0;z<groups.length;z++){let g=groups[z].items,v=[g[0]];for(let i=0;i<v.length;i++)for(let x of g)if(!v.includes(x)&&adj([v[i]],[x]))v.push(x);check(v.length===g.length,"connected");for(let x of g){check(map[x]===-1,"duplicate");map[x]=z}}check(map.every(x=>x>=0),"partition");return map;
}
let cut=Date.UTC(2020,0,1),tr=data.filter(r=>r.d<cut),te=data.filter(r=>r.d>=cut);check(te.length===731,"monitor");const prior=tr.reduce((s,r)=>s+r.y,0)/tr.length;
let names=["LAST","FULL","FIXED8","SUP8","UNSUP8","RANDOM8"],partitions=["SUP8","UNSUP8","RANDOM8"].map(m=>merge(tr,m));
let keys=[s=>s>>5,s=>s,s=>(s>>5)*4+((s>>1)&3),...partitions.map(a=>s=>a[s])];check(JSON.stringify(merge(tr,"SUP8"))===JSON.stringify(partitions[0]),"train only");
let maps=names.map((_,j)=>{let cells=new Map();for(let r of tr){let k=keys[j](r.s),a=cells.get(k)||[0,0];a[0]++;a[1]+=r.y;cells.set(k,a)}return cells});
let fallback=names.map(()=>0),pred=names.map((_,j)=>te.map(r=>{let a=maps[j].get(keys[j](r.s));if(!a||a[0]<20){fallback[j]++;a=maps[0].get(keys[0](r.s))}return +((a&&a[0]>=20?(a[1]+1)/(a[0]+2):prior)>prior)}));
let altered=te.map((r,i)=>({...r,y:te[te.length-1-i].y}));for(let j=0;j<names.length;j++)for(let i=0;i<altered.length;i++){let r=altered[i],a=maps[j].get(keys[j](r.s));if(!a||a[0]<20)a=maps[0].get(keys[0](r.s));check(pred[j][i]===+((a&&a[0]>=20?(a[1]+1)/(a[0]+2):prior)>prior),"monitor label permutation");}
function met(p,indices){let n=[0,0],k=[0,0];for(let i of indices){let y=te[i].y;n[y]++;k[y]+=+(p[i]===y)}return {n:n[0]+n[1],labels:n,correct:k,ba:(k[0]/n[0]+k[1]/n[1])/2,acc:(k[0]+k[1])/(n[0]+n[1])}}
let inds=te.map((_,i)=>i),y20=inds.filter(i=>te[i].d<Date.UTC(2021,0,1)),y21=inds.filter(i=>te[i].d>=Date.UTC(2021,0,1)),state=20261227;
function rng(){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296}
const samples=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let a=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((a+z)%te.length)}return ix});
let results=names.map((name,j)=>{let p=pred[j],scores=met(p,inds),vs={};for(let bi of [0,2]){let bp=pred[bi],d=p.map((v,i)=>+(v===te[i].y)-+(bp[i]===te[i].y)),ds=samples.map(ix=>{let n=[0,0],k=[0,0];for(let i of ix){n[te[i].y]++;k[te[i].y]+=d[i]}return (k[0]/n[0]+k[1]/n[1])/2}).sort((a,b)=>a-b);vs[names[bi]]={delta:scores.ba-met(bp,inds).ba,lower:ds[49],repairs:d.filter(v=>v===1).length,harms:d.filter(v=>v===-1).length,flips:p.filter((v,i)=>v!==bp[i]).length}}return {name,scores,years:[met(p,y20),met(p,y21)],vs,cells_supported:[...maps[j].values()].filter(a=>a[0]>=20).length,fallback:fallback[j]}});
return {fixtures:"PASS",train:tr.length,monitor:te.length,first_train:new Date(tr[0].d).toISOString(),data_fnv1a64:hash.toString(16),results};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
