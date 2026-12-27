function run(raw){
function check(x,msg){if(!x)throw Error(msg)}
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;check(hash.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {ts:Date.parse(a[0].replace(" ","T")),c:Number(a[4])}});check(rows.length===3653,"n");check(rows[0].ts===Date.UTC(2012,0,1)&&rows.at(-1).ts===Date.UTC(2021,11,31),"dates");check(rows.every((r,i)=>r.c>0&&Number.isFinite(r.c)&&(!i||r.ts-rows[i-1].ts===86400000)),"grid");
function parse(bits,leaves){let dict=new Map(leaves.map((x,i)=>[x,i])),open="",last=-1,tokens=[],counts=leaves.map(()=>0),states=[];for(let i=0;i<bits.length;i++){open+=String(bits[i]);if(dict.has(open)){last=dict.get(open);counts[last]++;tokens.push(open);open=""}else check(leaves.some(x=>x.startsWith(open)),"prefix");let age=open.length===0?0:open.length===1?1:open.length<=3?2:3;states.push(last<0?null:(bits[i]*8+last)*4+age)}
check(tokens.join("")+open===bits.join(""),"reconstruct");return {states,counts,tokens:tokens.length,open:open.length}}
function rngFactory(){let state=20261227;return ()=>{state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296}}
function learn(bits,mode){let leaves=["0","1"],rng=rngFactory();while(leaves.length<8){let p=parse(bits,leaves),inds=leaves.map((_,i)=>i).filter(i=>leaves[i].length<8),best=inds[0];if(mode==="RANDOM")best=inds[Math.floor(rng()*inds.length)];else for(let i of inds)if(p.counts[i]>p.counts[best])best=i;let word=leaves[best];leaves.splice(best,1,word+"0",word+"1");leaves.sort()}return leaves}
let fixture=[0,1,1,0,1,0,0,1,1,1,0,1,0,0,1,0,1,1,0,0],tree=learn(fixture,"FREQ"),p=parse(fixture,tree),q=parse(fixture.concat([0,1]),tree);check(JSON.stringify(p.states)===JSON.stringify(q.states.slice(0,fixture.length)),"future");
let bits=rows.slice(1).map((r,i)=>+(r.c>rows[i].c)),trainBits=bits.slice(0,rows.filter(r=>r.ts<Date.UTC(2020,0,1)).length-1);
const trees=[Array.from({length:8},(_,i)=>i.toString(2).padStart(3,"0")),learn(trainBits,"FREQ"),learn(trainBits.slice().reverse(),"FREQ"),learn(trainBits,"RANDOM")];
for(let a of trees){check(a.length===8&&a.every((x,i)=>a.every((y,j)=>i===j||!y.startsWith(x)))&&Math.abs(a.reduce((s,x)=>s+2**(-x.length),0)-1)<1e-12,"Kraft")}
const parsed=trees.map(a=>parse(bits,a)),data=[];
for(let t=30;t<rows.length-1;t++){let i=t-1;check(parsed.every(a=>a.states[i]!==null),"warmup");data.push({d:rows[t+1].ts,y:bits[i+1],f:[bits[i],...parsed.map(a=>a.states[i]),parsed[1].states[i]]})}
let cut=Date.UTC(2020,0,1),tr=data.filter(r=>r.d<cut),te=data.filter(r=>r.d>=cut);check(te.length===731,"monitor");const prior=tr.reduce((s,r)=>s+r.y,0)/tr.length;
let names=["LAST","FIX3","FREQ8","REVERSE8","RANDOM8","ONLINE-FREQ"],maps=names.map((_,j)=>{let cells=new Map();for(let r of tr){let k=r.f[j],a=cells.get(k)||[0,0];a[0]++;a[1]+=r.y;cells.set(k,a)}return cells});
let fallback=names.map(()=>0),pred=names.map(()=>[]);for(let r of te){let old=maps[5].get(r.f[5])?.slice()||[0,0];for(let j=0;j<names.length;j++){let a=maps[j].get(r.f[j]);if(!a||a[0]<20){fallback[j]++;a=maps[0].get(r.f[0])}pred[j].push(+((a&&a[0]>=20?(a[1]+1)/(a[0]+2):prior)>prior))}let b=maps[5].get(r.f[5])||[0,0];b[0]++;b[1]+=r.y;maps[5].set(r.f[5],b);check(b[0]===old[0]+1&&b[1]===old[1]+r.y,"after score")}
function met(p,indices){let n=[0,0],k=[0,0];for(let i of indices){let y=te[i].y;n[y]++;k[y]+=+(p[i]===y)}return {n:n[0]+n[1],labels:n,correct:k,ba:(k[0]/n[0]+k[1]/n[1])/2,acc:(k[0]+k[1])/(n[0]+n[1])}}
let inds=te.map((_,i)=>i),y20=inds.filter(i=>te[i].d<Date.UTC(2021,0,1)),y21=inds.filter(i=>te[i].d>=Date.UTC(2021,0,1)),state=20261227;
function rng(){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296}
const samples=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let a=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((a+z)%te.length)}return ix});
let results=names.map((name,j)=>{let p=pred[j],scores=met(p,inds),vs={};for(let bi of [0,1]){let bp=pred[bi],d=p.map((v,i)=>+(v===te[i].y)-+(bp[i]===te[i].y)),ds=samples.map(ix=>{let n=[0,0],k=[0,0];for(let i of ix){n[te[i].y]++;k[te[i].y]+=d[i]}return (k[0]/n[0]+k[1]/n[1])/2}).sort((a,b)=>a-b);vs[names[bi]]={delta:scores.ba-met(bp,inds).ba,lower:ds[49],repairs:d.filter(v=>v===1).length,harms:d.filter(v=>v===-1).length,flips:p.filter((v,i)=>v!==bp[i]).length}}return {name,scores,years:[met(p,y20),met(p,y21)],vs,fallback:fallback[j]}});
return {fixtures:"PASS",train:tr.length,monitor:te.length,data_fnv1a64:hash.toString(16),stream_bits:bits.length,tree_equals_fixed:trees.map(a=>a.join()===trees[0].join()),token_counts:parsed.map(x=>({completed:x.tokens,open_suffix:x.open})),results};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
