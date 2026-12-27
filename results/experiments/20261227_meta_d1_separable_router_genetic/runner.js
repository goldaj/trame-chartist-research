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
function ba(rows,p){let n=[0,0],k=[0,0];for(let i=0;i<rows.length;i++){let y=rows[i].y;n[y]++;k[y]+=+(p[i]===y)}return(k[0]/n[0]+k[1]/n[1])/2}
let seed=20261227;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}
function evalwindow(tr,ev,period){let n=[0,0],cells=Array.from({length:8},()=>({n:[0,0],k:Array.from({length:4},()=>[0,0])}));for(let r of tr){n[r.y]++;let c=cells[r.reg];c.n[r.y]++;for(let j=0;j<4;j++)c.k[j][r.y]+=+(r.p[j]===r.y)}
let objective=cells.map(c=>c.k.map(k=>.5*(k[0]/n[0]+k[1]/n[1]))),g=Array.from({length:4},(_,j)=>objective.reduce((s,c)=>s+c[j],0)),global=g.indexOf(Math.max(...g)),eligible=cells.flatMap((c,i)=>Math.min(...c.n)>=40?[i]:[]),K=eligible.length,space=4**K,budget=Math.min(96,space);
let loc=cells.map((c,i)=>eligible.includes(i)?c.k.map(k=>.5*(k[0]/c.n[0]+k[1]/c.n[1])):null),local=loc.map(v=>v?v.indexOf(Math.max(...v)):global),exact=objective.map((v,i)=>eligible.includes(i)?v.indexOf(Math.max(...v)):global);
function decode(code){let p=Array(8).fill(global);for(let i=K-1;i>=0;i--){p[eligible[i]]=code%4;code=Math.floor(code/4)}return p}
function encode(p){return eligible.reduce((s,i)=>s*4+p[i],0)}
function fitness(p){return objective.reduce((s,c,i)=>s+c[p[i]],0)}
let optimum=-1,exCode=-1;for(let i=0;i<space;i++){let v=fitness(decode(i));if(v>optimum){optimum=v;exCode=i}}
check(Math.abs(optimum-fitness(exact))<1e-12,"separable optimum");
let eps=1e-12;
function chooseBest(candidates){return [...candidates.entries()].sort((a,b)=>Math.abs(a[1]-b[1])<eps?a[0]-b[0]:b[1]-a[1])[0]}
function search(sd,ga){seed=sd;let m=new Map();function unused(){for(let k=0;k<1000;k++){let c=Math.floor(rng()*space);if(!m.has(c))return c}for(let c=0;c<space;c++)if(!m.has(c))return c;throw Error("budget")}
function add(c){check(!m.has(c),"unique evaluation");m.set(c,fitness(decode(c)))}
for(let i=0;i<Math.min(8,budget);i++)add(unused());
while(m.size<budget){let c;if(!ga)c=unused();else{let pop=[...m.entries()].sort((a,b)=>Math.abs(a[1]-b[1])<eps?a[0]-b[0]:b[1]-a[1]).slice(0,8);function parent(){let cand=Array.from({length:3},()=>pop[Math.floor(rng()*pop.length)]);cand.sort((a,b)=>Math.abs(a[1]-b[1])<eps?a[0]-b[0]:b[1]-a[1]);return decode(cand[0][0])}let p=parent(),q=parent(),r=p.slice();for(let i of eligible){r[i]=rng()<.5?p[i]:q[i];if(rng()<.25)r[i]=Math.floor(rng()*4)}c=encode(r);if(m.has(c))c=unused()}add(c)}
let [code,v]=chooseBest(m);check(m.size===budget&&v<=optimum+eps,"budget/upper");return decode(code)}
let specs=[["LAST",null,Array(8).fill(0)],["GLOBAL",null,Array(8).fill(global)],["LOCAL",null,local],["EXACT",null,exact]];for(let sd=20261227;sd<20261233;sd++){specs.push(["GA",sd,search(sd,true)],["RANDOM",sd,search(sd,false)])}
let base=ev.map(r=>r.p[0]),baseBA=ba(ev,base);seed=20261227;let boot=Array.from({length:1000},()=>{let ix=[];while(ix.length<ev.length){let s=Math.floor(rng()*ev.length);for(let z=0;z<30&&ix.length<ev.length;z++)ix.push((s+z)%ev.length)}return ix});
let results=specs.map(([name,sd,route])=>{let p=ev.map(r=>r.p[route[r.reg]]),d=p.map((v,i)=>+(v===ev[i].y)-+(base[i]===ev[i].y)),b=boot.map(ix=>{let n=[0,0],k=[0,0];for(let i of ix){n[ev[i].y]++;k[ev[i].y]+=d[i]}return(k[0]/n[0]+k[1]/n[1])/2}).sort((a,b)=>a-b),score=ba(ev,p),fit=fitness(route);check(Math.abs(fit-ba(tr,tr.map(r=>r.p[route[r.reg]])))<eps,"additivity");
return{name,seed:sd,trainBA:fit,trainGap:optimum-fit,testBA:score,delta:score-baseBA,lower:b[49],flips:p.filter((v,i)=>v!==base[i]).length,repairs:d.filter(v=>v===1).length,harms:d.filter(v=>v===-1).length}});
return{period,train:tr.length,test:ev.length,eligible:K,space,budget,optimum,results}}
return {fixtures:"PASS",data_fnv1a64:hash.toString(16),windows:[evalwindow(oof.filter(r=>r.d<Date.UTC(2018,0,1)),oof.filter(r=>r.d>=Date.UTC(2018,0,1)),"2018–19"),evalwindow(oof,te,"2020–21")]}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
