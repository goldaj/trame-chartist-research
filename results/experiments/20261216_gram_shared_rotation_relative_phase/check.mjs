const assert=x=>{if(!x)throw Error("assertion failed")};
const rot=(s,i)=>s.slice(i)+s.slice(0,i);
const canon=s=>[...s].map((_,i)=>rot(s,i)).sort()[0];
const period=s=>[...s].findIndex((_,i)=>rot(s,i+1)===s)+1;
const gcd=(a,b)=>b?gcd(b,a%b):a;
function pair(a,b){return [...a].map((_,i)=>rot(a,i)+"|"+rot(b,i)).sort()[0];}
function bag(a,b){return [0,1,2,3].map(z=>[...a].filter((x,i)=>2*+x+(+b[i])===z).length).join(",");}
function run(){
 let out={},fx=null;
 for(let n=2;n<=8;n++){
 const base=Array.from({length:2**n},(_,i)=>i.toString(2).padStart(n,"0"));
 const groups=new Map();let invariance=0;
 for(const a of base)for(const b of base){
  const k=canon(a)+"|"+canon(b),p=pair(a,b);
  if(!groups.has(k))groups.set(k,{set:new Set(),bag:new Map(),g:gcd(period(a),period(b))});
  const v=groups.get(k);v.set.add(p);
  assert(pair(rot(a,1),rot(b,1))===p);invariance++;
  const h=bag(a,b);let q=v.bag.get(h);
  if(!q)v.bag.set(h,{a,b,p});
  else if(q.p!==p&&!fx)fx={n,margins:k,histogram:h,first:q,second:{a,b,p}};
 }
 let classes=0,x=0,amb=0,mm=0;
 for(const v of groups.values()){
  assert(v.set.size===v.g);classes+=v.set.size;
  if(v.g>1){x++;amb+=v.g;}
  mm=Math.max(mm,v.g);
 }
 out[n]={pairs:base.length**2,invariance,independent:groups.size,joint:classes,ambiguous_marginal_groups:x,joint_classes_in_ambiguous_margins:amb,max_classes_per_margins:mm};
 }
 assert(fx);return {out,fx};
}
console.log(JSON.stringify(run(),null,2));
