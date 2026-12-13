// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");
const atomic=x=>Array.from({length:x.length-1},(_,i)=>i+1).every(i=>x<x.slice(i)+x.slice(0,i));
function slow(w){
 const good=[];
 for(let m=0;m<2**(w.length-1);m++){
  const g=[];let start=0;
  for(let i=1;i<=w.length;i++)if(i===w.length||(m>>(i-1))&1){
    g.push(w.slice(start,i));start=i;
  }
  if(g.every((x,j)=>atomic(x)&&(!j||g[j-1]>=x)))good.push(g);
 }
 assert.equal(good.length,1);return good[0][0];
}
function fast(w){
 let j=1,k=0;
 while(j<w.length&&w[k]<=w[j]){
  if(w[k]<w[j])k=0;else k++;
  j++;
 }
 return w.slice(0,j-k);
}
const prefixes=[];
for(let l=1;l<8;l++)for(let i=0;i<2**l;i++)prefixes.push(i.toString(2).padStart(l,"0"));
const G={};
for(let h=8;h<=12;h++){
 G[h]=new Map(prefixes.map(p=>[p,new Set()]));
 for(let i=0;i<2**h;i++){
  const w=i.toString(2).padStart(h,"0"),f=fast(w);
  if(h===8)assert.equal(f,slow(w));
  for(let k=1;k<=7;k++)G[h].get(w.slice(0,k)).add(f);
 }
}
function fixed(p,h){
 const S=G[h].get(p),f=S.values().next().value;
 return S.size===1&&f.length<=p.length?f:null;
}
const base=prefixes.filter(p=>fixed(p,8));const hmetrics={};let sample=null;
for(let h=8;h<=12;h++){
 const ok=base.filter(p=>fixed(p,h)===fixed(p,8)),lost=base.filter(p=>!ok.includes(p));
 hmetrics[h]={certified:prefixes.filter(p=>fixed(p,h)).length,kept_of_8:ok.length,lost_from_8:lost.length};
 if(lost.length&&!sample){const p=lost[0];sample={prefix:p,certificate8:fixed(p,8),otherH:h,options:[...G[h].get(p)]};}
}
const common=base.filter(p=>[9,10,11,12].every(h=>fixed(p,h)===fixed(p,8)));
console.log(JSON.stringify({scanned_prefixes:prefixes.length,certified8:base.length,by_horizon:hmetrics,common8through12:common.length,lost:base.length-common.length,sample},null,2));