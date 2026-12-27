function run(raw){
let A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
let data=[];for(let t=15;t<rows.length-1;t++)data.push({d:rows[t+1].d,s:+(rows[t].c>rows[t-1].c),y:+(rows[t+1].c>rows[t].c)});
function count(a,ix){let n=[0,0],k=[0,0];for(let i of ix){let r=a[i];n[r.s]++;k[r.s]+=r.y}return {n,k}}
function summary(a){let {n,k}=count(a,a.map((_,i)=>i)),prior=(k[0]+k[1])/(n[0]+n[1]);return {prior,orientation:n.map((x,i)=>+((k[i]+.5)/(x+1)>prior)),delta:k[1]/n[1]-k[0]/n[0]}}
let fx=[{s:0,y:0},{s:0,y:1},{s:1,y:0},{s:1,y:1}];A(summary(fx).delta===0&&summary(fx.concat(fx)).delta===0,"null");let sig=Array.from({length:10},(_,i)=>({s:i%2,y:i%2}));A(summary(sig).orientation.join()==="0,1"&&summary(sig).delta===1,"deterministic");
const nm=["LAST","PERSIST","REVERSE","CONSTANT","PREFIX","ERA","BLOCK-GATE"], windows=[];
function sampler(n,seed){function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}return Array.from({length:1000},()=>{let ix=[];while(ix.length<n){let s=Math.floor(rng()*n);for(let z=0;z<30&&ix.length<n;z++)ix.push((s+z)%n)}return ix})}
for(let [lo,hi] of [[2015,2016],[2016,2017],[2017,2018],[2018,2019],[2019,2020],[2020,2022]]){let tr=data.filter(v=>v.d<Date.UTC(lo,0,1)),te=data.filter(v=>v.d>=Date.UTC(lo,0,1)&&v.d<Date.UTC(hi,0,1));A(tr.at(-1).d<te[0].d,"split");let fit=summary(tr),constant=+(fit.prior>.5),pref=[0,7,14,30,90,180,365].map(n=>summary(tr.slice(n)).orientation),agree=pref.filter(p=>p.join()===fit.orientation.join()).length,era=[];for(let y=2012;y<lo;y++)era.push(summary(tr.filter(v=>v.d>=Date.UTC(y,0,1)&&v.d<Date.UTC(y+1,0,1))).orientation);
let eraRule=[0,1].map(s=>{let sum=era.reduce((a,b)=>a+b[s],0);return sum*2===era.length?constant:+(sum*2>era.length)});
let trainBt=sampler(tr.length,20261227+lo).map(ix=>{let {n,k}=count(tr,ix);return k[1]/n[1]-k[0]/n[0]}).filter(Number.isFinite).sort((a,b)=>a-b),lower=trainBt[24],upper=trainBt[975];
let rule=[fit.orientation,[0,1],[1,0],[constant,constant],agree===7?fit.orientation:[constant,constant],eraRule,lower>0?[0,1]:upper<0?[1,0]:[constant,constant]];
A(tr.every(v=>v.d<te[0].d),"prefix");
let y=te.map(v=>v.y),pred=rule.map(p=>te.map(v=>p[v.s])),base=pred[0],ix=te.map((_,i)=>i);
function ba(d,ix){let n=[0,0],k=[0,0];for(let i of ix){n[y[i]]++;k[y[i]]+=d[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let bts=sampler(te.length,20261228+lo);
let results=nm.map((name,j)=>{let p=pred[j],d=p.map((v,i)=>+(v===y[i])-+(base[i]===y[i])),bt=bts.map(ii=>ba(d,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {name,orientation:rule[j],ba:ba(p.map((v,i)=>+(v===y[i])),ix),delta:ba(d,ix),lower:bt[49],repairs:d.filter(v=>v===1).length,harms:d.filter(v=>v===-1).length,flips:p.filter((v,i)=>v!==base[i]).length}});
windows.push({lo,hi,train:tr.length,test:te.length,prefixAgree:agree,yearOrientations:era,prefixOrientations:pref,trainEffect:fit.delta,trainLower:lower,trainUpper:upper,results})}
return {fixtures:"PASS",data_fnv1a64:h.toString(16),windows}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));