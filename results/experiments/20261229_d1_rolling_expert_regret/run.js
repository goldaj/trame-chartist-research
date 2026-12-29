function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}














const names=["LAST","COUNT8","CLOSELOCATION","GAPBODY","RANGEVOL","TREND20","VOLUMESHIFT","WEEKDAY"];
const sizes=[2,18,6,9,8,6,8,7];
function feature(i,rs){let r=rs[i],prev=rs[i-1],s=+(r.c>prev.c),n=0;for(let j=i-7;j<=i;j++)n+=+(rs[j].c>rs[j-1].c);
let range=r.h-r.l,cl=range?Math.min(2,Math.floor(3*(r.c-r.l)/range)):1;
let gap=Math.sign(r.o-prev.c)+1,body=Math.sign(r.c-r.o)+1;
let hist=rs.slice(i-20,i),rangeMed=hist.map(z=>(z.h-z.l)/z.c).sort((a,b)=>a-b)[9],volMed=hist.map(z=>z.v).sort((a,b)=>a-b)[9];
let highR=(range/r.c>rangeMed),highV=(r.v>volMed),rank=hist.filter(z=>z.c<r.c).length,trend=rank<7?0:rank<14?1:2,vs=r.v>prev.v;
return [s,9*s+n,3*s+cl,3*gap+body,4*s+2*+highR+ +highV,3*s+trend,4*s+2*+vs+ +highV,new Date(r.d).getUTCDay()]}
let cases=[];for(let i=20;i<rows.length-1;i++){let k=feature(i,rows);A(k.every((v,j)=>Number.isInteger(v)&&v>=0&&v<sizes[j]),"alphabet");if(i%31===0)A(JSON.stringify(k)===JSON.stringify(feature(i,rows.slice(0,i+1))),"prefix");cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}
function decode(c,f){let probs=c.k.map((v,j)=>f[j][v]),bits=probs.map(p=>+(p>.5)),v=sum(bits),sig=sum(bits.map((b,j)=>b*(1<<j))),conf=probs.map(p=>Math.abs(p-.5));return {...c,bits,v,sig,probs,conf}}

// update only after the outcome of the current target has been recorded
function rollingPredict(rtr,te,w,mode,delay=0){
  let history=rtr.slice(),out=[];
  for(let z of te){
    let sample=history.slice(0,history.length-delay).slice(-w);
    let cn=[0,0],correct=Array.from({length:8},()=>[0,0]);
    for(let x of sample){cn[x.y]++;for(let j=0;j<8;j++)correct[j][x.y]+=+(x.bits[j]===x.y)}
    let score=correct.map(a=>((a[0]+1)/(cn[0]+2)+(a[1]+1)/(cn[1]+2))/2);
    let chosen=score.indexOf(Math.max(...score));
    let weights=score.map(s=>Math.exp(8*(s-.5)));
    out.push(mode==="HARD"?z.bits[chosen]:+(sum(weights.map((p,j)=>p*(2*z.bits[j]-1)))>0));
    history.push(z)
  }return out
}
function staticSelect(rtr,te){let c=[0,0],a=Array.from({length:8},()=>[0,0]);for(let z of rtr){c[z.y]++;for(let j=0;j<8;j++)a[j][z.y]+=+(z.bits[j]===z.y)}let score=a.map(b=>((b[0]+1)/(c[0]+2)+(b[1]+1)/(c[1]+2))/2),j=score.indexOf(Math.max(...score));return te.map(z=>z.bits[j])}
let out=[];
for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1);let tr=cases.filter(x=>x.d<bound),f=fit(tr),rtr=cases.filter(x=>x.d>=bound&&x.d<start).map(z=>decode(z,f)),te=cases.filter(x=>x.d>=start&&x.d<end).map(z=>decode(z,f));let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);
let all=[...names.map((_,j)=>te.map(z=>z.bits[j])),te.map(z=>z.v===4?z.bits[0]:+(z.v>4)),staticSelect(rtr,te)],an=[...names,"VOTE","STATIC"];
for(let w of [30,90,365])for(let mode of ["HARD","SOFT"]){an.push(mode+w);all.push(rollingPredict(rtr,te,w,mode))}
an.push("HARD30-DELAY");all.push(rollingPredict(rtr,te,30,"HARD",1));
let altered=te.map((z,i)=>i===Math.floor(te.length/2)?{...z,y:1-z.y}:z),j=Math.floor(te.length/2);for(let w of [30,90,365])for(let mode of ["HARD","SOFT"]){A(JSON.stringify(rollingPredict(rtr,te,w,mode).slice(0,j+1))===JSON.stringify(rollingPredict(rtr,altered,w,mode).slice(0,j+1)),"future label invariance")}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{const ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:an[j],ba:ba(ok,ix),vsLAST:compare(0),vsCOUNT:compare(1),vsSTATIC:compare(9)}});
out.push({lo,hi,n:y.length,baseTrain:tr.length,routerTrain:rtr.length,results})}return {origins:cases.length,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));