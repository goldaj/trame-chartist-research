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

const arms=["LAST","COUNT8","CLOSELOCATION","ROLL90-PAIR","CUSUM3-COUNT","CUSUM10-COUNT","CUSUM3-CLOSE","CUSUM10-CLOSE","CUSUM3-BOTH","CUSUM10-BOTH","CUSUM10-BOTH-D1"];
function route(history,test,kind,threshold=10,delay=0){
 let q=[0,0],active=[false,false],prev=[],out=[],ac=0,sw=0,prevChoice=0;
 const candidates=kind==="COUNT"?[1]:kind==="CLOSE"?[2]:[1,2];
 function observe(z){
   if(kind==="ROLL"){prev.push(z);if(prev.length>90)prev.shift();return}
   for(let j of candidates){if(z.bits[j]===z.bits[0])continue;
    q[j-1]=Math.max(0,q[j-1]+Math.log(z.bits[j]===z.y?1.2:.8));
    if(q[j-1]>=Math.log(threshold))active[j-1]=true;
    if(q[j-1]===0)active[j-1]=false;
   }
 }
 let queue=[];const ingest=z=>{queue.push(z);if(queue.length>delay)observe(queue.shift())};
 for(let z of history)ingest(z);
 for(let z of test){
   let choice=0;
   if(kind==="ROLL"){let n=[0,0],s=[0,0,0];for(let a of prev){n[a.y]++;for(let j=0;j<3;j++)s[j]+=((a.bits[j]===a.y)?1:0);}
      // equal-budget, 90 realized outcomes, overall accuracy witness.
      choice=s.indexOf(Math.max(...s))
   }else for(let j of candidates)if(active[j-1]&&(choice===0||q[j-1]>q[choice-1]))choice=j;
   out.push(z.bits[choice]);ac+=+(choice!==0);sw+=+(choice!==prevChoice);prevChoice=choice;ingest(z)
 }
 return {out,activation:ac,switches:sw}
}
let fixture=0;const toy=y=>({y,bits:[0,1,1]});const equal={y:1,bits:[1,1,1]};
for(let threshold of [3,10]){
 const n=Math.ceil(Math.log(threshold)/Math.log(1.2));
 const train=Array(n-1).fill(toy(1)),test=[toy(1),toy(1)];
 A(route(train,test,"COUNT",threshold).out[0]===0,"pre-update");
 A(route(train,test,"COUNT",threshold).out[1]===1,"threshold");
 A(route([...train,...Array(20).fill(equal)],test,"COUNT",threshold).out[0]===0,"agreement no evidence");
 A(route(train,test,"COUNT",threshold,1).out[1]===0,"delay gate");
 fixture+=4;
 const q=route(Array(n).fill(toy(1)),Array(30).fill(toy(0)),"COUNT",threshold);A(q.out[0]===1&&q.out.at(-1)===0,"reset");fixture++;
}
let out=[],checks=0;
for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1);let tr=cases.filter(x=>x.d<bound),f=fit(tr),rtr=cases.filter(x=>x.d>=bound&&x.d<start).map(z=>decode(z,f)),te=cases.filter(x=>x.d>=start&&x.d<end).map(z=>decode(z,f));let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);
let all=[0,1,2].map(j=>({out:te.map(z=>z.bits[j]),activation:j?te.length:0,switches:0}));
const configs=[["ROLL",10,0],["COUNT",3,0],["COUNT",10,0],["CLOSE",3,0],["CLOSE",10,0],["BOTH",3,0],["BOTH",10,0],["BOTH",10,1]];
for(let c of configs){let a=route(rtr,te,...c);all.push(a);for(let n of [0,Math.floor(te.length/2),te.length-1]){let altered=te.map((z,i)=>i===n?{...z,y:1-z.y}:z);A(JSON.stringify(a.out.slice(0,n+1))===JSON.stringify(route(rtr,altered,...c).out.slice(0,n+1)),"future label invariance");checks++;}}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((a,j)=>{const d=a.out,ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].out[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b].out[i]).length}}return{name:arms[j],ba:ba(ok,ix),activation:a.activation,switches:a.switches,vsLAST:compare(0),vsCOUNT:compare(1),vsCLOSE:compare(2),vsROLL:compare(3)}});
out.push({lo,hi,n:y.length,baseTrain:tr.length,routerTrain:rtr.length,results})}return {origins:cases.length,fixture,checks,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
