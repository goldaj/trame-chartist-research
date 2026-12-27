function run(raw){
function check(x,msg){if(!x)throw Error(msg)}
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;check(hash.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {ts:Date.parse(a[0].replace(" ","T")),c:Number(a[4])}});check(rows.length===3653,"n");check(rows[0].ts===Date.UTC(2012,0,1)&&rows.at(-1).ts===Date.UTC(2021,11,31),"dates");check(rows.every((r,i)=>r.c>0&&Number.isFinite(r.c)&&(!i||r.ts-rows[i-1].ts===86400000)),"grid");
const cat=n=>n===0?0:n<=2?1:n<=6?2:3, gap=n=>n<=2?0:n<=6?1:2;
function events(c){let last=-1,prev=-1,sign=0;return c.map((v,t)=>{if(t<7)return null;let h=c.slice(t-7,t);if(v>Math.max(...h)||v<Math.min(...h)){prev=last;last=t;sign=+(v>Math.max(...h));}return prev<0?null:[sign,cat(t-last),gap(last-prev)];})}
const eps=1e-12;
function areaFeatures(c,t){let r=[];for(let j=t-7;j<=t;j++)r.push(Math.log(c[j]/c[j-1]));let sum=r.reduce((a,b)=>a+b,0),last=+(c[t]>c[t-1]),end=last*2+(sum>eps?1:0),abs=r.map(Math.abs),total=abs.reduce((a,b)=>a+b,0);
function shape(z){let area=0,cs=0,prev=0,cross=0;for(let i=0;i<7;i++){cs+=z[i];let d=cs-sum*(i+1)/8;area+=d;let s=d>eps?1:d< -eps?-1:0;if(s){if(prev&&s!==prev)cross++;prev=s}}return [+(area>eps),Math.min(2,cross)]}
let [ar,cross]=shape(r),[rev]=shape(r.slice().reverse());return [last,end,end*2+ar,end*3+cross,end*2+(total>eps&&Math.max(...abs)/total>=1/3?1:0),end*2+rev];
}
const dims=[2,4,8],end=(t,d,phase)=>t-((t-phase)%d+d)%d;
function dyFeatures(c,t){let last=+(c[t]>c[t-1]),roll=last,closed=last,shift=last;for(let d of dims){let e=end(t,d,0),s=end(t,d,d/2);roll=2*roll+ +(c[t]>c[t-d]);closed=2*closed+ +(c[e]>c[e-d]);shift=2*shift+ +(c[s]>c[s-d]);}let e=end(t,8,0),age=t-e,cat=age<=1?0:age<=3?1:2;return [last,roll,closed,shift,3*closed+cat,2*closed+ +(c[t]>c[e])]}
const c=rows.map(r=>r.c), ev=events(c),data=[];
function regime(t){let rr=[];for(let j=t-29;j<=t;j++)rr.push(Math.log(c[j]/c[j-1]));let prod=0;for(let j=1;j<rr.length;j++)prod+=Math.sign(rr[j])*Math.sign(rr[j-1]);let v=rr.map(Math.abs).sort((a,b)=>a-b),med=(v[14]+v[15])/2;return 4*+(prod>0)+2*+(Math.abs(rr.at(-1))>=med)+ +(c[t]>c[t-30])}
for(let t=60;t<c.length-1;t++){if(!ev[t]||!ev[t-7])continue;let last=+(c[t]>c[t-1]),[s,age]=ev[t],a=areaFeatures(c,t),dy=dyFeatures(c,t);data.push({d:rows[t+1].ts,y:+(c[t+1]>c[t]),f:[last,(last*2+s)*4+age,a[2],dy[2],a[1]],reg:regime(t),lag:regime(t-30)})}
function experts(start,stop){let tr=data.filter(r=>r.d<start),te=data.filter(r=>r.d>=start&&r.d<stop);check(tr.at(-1).d<te[0].d,"split");let prior=tr.reduce((s,r)=>s+r.y,0)/tr.length;let maps=Array.from({length:5},(_,j)=>{let cells=new Map();for(let r of tr){let k=r.f[j],a=cells.get(k)||[0,0];a[0]++;a[1]+=r.y;cells.set(k,a)}return cells});
return te.map(r=>({...r,p:[0,1,2,3].map(j=>{let a=maps[j].get(r.f[j]);if(!a||a[0]<20){if(j===2)a=maps[4].get(r.f[4]);if(j!==2||!a||a[0]<20)a=maps[0].get(r.f[0])}return +((a&&a[0]>=20?(a[1]+1)/(a[0]+2):prior)>prior)})}))}
let oof=[];for(let y=2015;y<=2019;y++)oof.push(...experts(Date.UTC(y,0,1),Date.UTC(y+1,0,1)));let te=experts(Date.UTC(2020,0,1),Date.UTC(2022,0,1));check(te.length===731&&oof.at(-1).d<te[0].d,"cohort");
function fresh(){return {n:[0,0],k:Array.from({length:4},()=>[0,0])}}
function update(a,r){a.n[r.y]++;for(let j=0;j<4;j++)a.k[j][r.y]+=+(r.p[j]===r.y)}
function best(a){let score=a.k.map(k=>(k[0]/a.n[0]+k[1]/a.n[1])/2);return score.indexOf(Math.max(...score))}
let g=fresh(),cells=Array.from({length:8},fresh);for(let r of oof){update(g,r);update(cells[r.reg],r)}
const global=best(g),choice=(c,g)=>Math.min(...c.n)>=40?best(c):best(g),route=cells.map(c=>choice(c,g)),perm=route.slice();
let state=20261227;function rng(){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296}
for(let j=perm.length-1;j>0;j--){let k=Math.floor(rng()*(j+1));[perm[j],perm[k]]=[perm[k],perm[j]]}check(route.slice().sort().join()===perm.slice().sort().join(),"permutation");
let names=["LAST","AGE","AREA","CLOSED","GLOBAL","ROUTER","ONLINE","LAG","PLACEBO","ORACLE"],pred=names.map(()=>[]),activ=names.map(()=>[0,0,0,0]);let og=JSON.parse(JSON.stringify(g)),oc=JSON.parse(JSON.stringify(cells));
for(let r of te){let choices=[0,1,2,3,global,route[r.reg],choice(oc[r.reg],og),route[r.lag],perm[r.reg]],before=choices.slice();choices.forEach((v,j)=>{pred[j].push(r.p[v]);activ[j][v]++});let hit=r.p.indexOf(r.y),or=hit>=0?r.y:1-r.y;pred[9].push(or);if(hit>=0)activ[9][hit]++;check(choices.join()===before.join(),"pre-score choice");update(og,r);update(oc[r.reg],r)}
function met(p,indices){let n=[0,0],k=[0,0];for(let i of indices){let y=te[i].y;n[y]++;k[y]+=+(p[i]===y)}return {n:n[0]+n[1],labels:n,correct:k,ba:(k[0]/n[0]+k[1]/n[1])/2,acc:(k[0]+k[1])/(n[0]+n[1])}}
let inds=te.map((_,i)=>i);check([0,1,2,3].every(j=>met(pred[9],inds).ba>=met(pred[j],inds).ba),"oracle");state=20261227;const samples=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let a=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((a+z)%te.length)}return ix});
let results=names.map((name,j)=>{let p=pred[j],scores=met(p,inds),vs={};for(let bi of [0,4]){let bp=pred[bi],d=p.map((v,i)=>+(v===te[i].y)-+(bp[i]===te[i].y)),ds=samples.map(ix=>{let n=[0,0],k=[0,0];for(let i of ix){n[te[i].y]++;k[te[i].y]+=d[i]}return (k[0]/n[0]+k[1]/n[1])/2}).sort((a,b)=>a-b);vs[names[bi]]={delta:scores.ba-met(bp,inds).ba,lower:ds[49],repairs:d.filter(v=>v===1).length,harms:d.filter(v=>v===-1).length,flips:p.filter((v,i)=>v!==bp[i]).length}}return {name,scores,vs,activations:activ[j]}});
return {fixtures:"PASS",data_fnv1a64:hash.toString(16),oof:oof.length,monitor:te.length,states_supported:cells.filter(c=>Math.min(...c.n)>=40).length,results};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
