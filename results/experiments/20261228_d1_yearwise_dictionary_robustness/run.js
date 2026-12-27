function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=a=>a.reduce((x,y)=>x+y,0);function key(w){return [w[7],sum(w),w.reduce((a,b)=>a*2+b,0)]}let all=Array.from({length:256},(_,i)=>key(Array.from({length:8},(_,j)=>(i>>(7-j))&1)));let sizes=[2,9,256],names=["LAST","BAG","WORD"],pri=sizes.map((n,j)=>{let a=Array(n).fill(0);for(let x of all)a[x[j]]+=4/256;return a});

let s=rows.slice(1).map((r,i)=>+(r.c>rows[i].c)),ret=rows.slice(1).map((r,i)=>Math.log(r.c/rows[i].c)),cases=[];for(let t=7;t<s.length-1;t++){let w=s.slice(t-7,t+1);cases.push({k:key(w),y:s[t+1],r:ret[t+1],d:rows[t+2].d})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

const median=a=>{let b=a.slice().sort((x,y)=>x-y),i=b.length>>1;return b.length%2?b[i]:(b[i-1]+b[i])/2};
function fit(xs,j){let counts=Array(sizes[j]).fill(0);let f=[0,1].map(y=>{let a=pri[j].slice();for(let x of xs)if(x.y===y){a[x.k[j]]++;counts[x.k[j]]++}let n=sum(a);return a.map(v=>v/n)});return {p:f[1].map((v,i)=>v/(v+f[0][i])),counts}}
const mean=a=>sum(a)/a.length;
let fixtures=0;for(let i=1;i<=9;i++){let p=Array.from({length:i},(_,k)=>(k+1)/(i+1));A(Math.abs(mean(p)-mean(p.concat(p)))<1e-12&&median(p)===median(p.concat(p)),"duplicate annual table list");fixtures++}
const arms=["POOLED","EQUAL","MEDIAN","RECENT","CONSENSUS","CONTROL-PAST"];
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){
 let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),years=Array.from({length:lo-2012},(_,i)=>2012+i);
 let pooled=names.map((_,j)=>fit(tr,j)),yearly=names.map((_,j)=>years.map(yr=>fit(tr.filter(x=>new Date(x.d).getUTCFullYear()===yr),j)));
 let probs=[],active=[];
 for(let j=0;j<3;j++){
   let c=[0,0],pt=Array.from({length:6},()=>[]);
   for(let x of te){
     let vals=yearly[j].map(z=>z.p[x.k[j]]);
     pt[0].push(pooled[j].p[x.k[j]]);pt[1].push(mean(vals));pt[2].push(median(vals));pt[3].push(vals.at(-1));
     for(let q=0;q<2;q++){
       let v=vals.filter((_,k)=>yearly[j][k].counts[x.k[j]]>=5&&(!q||years[k]%2===1));
       let ok=v.length>=3&&v.every(z=>(z>.5)===(v[0]>.5));if(ok)c[q]++;
       let prob=ok?mean(v):pooled[0].p[x.k[0]];
       pt[4+q].push(prob);
     }
   }
   for(let a of pt)probs.push(a);active.push({name:names[j],consensus:c[0],odd:c[1]});
 }
 let y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
 function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
 let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
 let results=probs.map((p,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}
 return {name:names[Math.floor(j/6)]+"-"+arms[j%6],ba:ba(ok,ix),balanced_nll:ba(p.map((v,i)=>-Math.log(y[i]?v:1-v)),ix),vsLast:cmp(0),vsPool:cmp(Math.floor(j/6)*6)}});
 for(let j=0;j<3;j++){if(!active[j].consensus)A(results[6*j+4].vsLast.flips===0,"fallback");if(!active[j].odd)A(results[6*j+5].vsLast.flips===0,"fallback")}
 out.push({lo,hi,n:y.length,train:tr.length,active,results});
}
return {fixtures,windows:out}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
