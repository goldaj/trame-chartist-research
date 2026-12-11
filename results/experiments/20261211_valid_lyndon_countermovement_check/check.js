const W=8;
function part(s){
 let i=0,out=[];
 while(i<s.length){
  let j=i+1,k=i;
  while(j<s.length&&s[k]<=s[j]){k=s[k]<s[j]?i:k+1;j++;}
  while(i<=k){i+=j-k;out.push(i);}
 }
 return out;
}
function route(w,mode='main'){
 let last=0;
 let prevA=part(w.slice(0,2)),prevB=part(w.slice(0,2).map(x=>x>>1));
 for(let t=3;t<=w.length;t++){
  const p=w.slice(0,t),a=part(p),b=part(p.map(x=>mode==='amp'?+(x===0||x===3):x>>1));
  if(t===3&&mode==='amp')prevB=part(w.slice(0,2).map(x=>+(x===0||x===3)));
  const u=a.length-prevA.length,v=b.length-prevB.length;
  const hit=mode==='disagree'?u!==v:u*v<0;
  if((mode==='unconditional'||last)&&hit)return [t,u,v,last?t-last:0];
  if(a.length===b.length&&a.every((x,j)=>x===b[j]))last=t;
  prevA=a;prevB=b;
 }
 return [0,0,0,0];
}
const cache=new Map();
function brute(s){
 if(cache.has(s))return cache.get(s);
 const lyn=x=>{for(let k=1;k<x.length;k++)if(x>=x.slice(k))return false;return true;};
 function walk(i,prev,ends){
  if(i===s.length)return ends;
  for(let j=i+1;j<=s.length;j++){
    const u=s.slice(i,j);if((prev===null||prev>=u)&&lyn(u)){const r=walk(j,u,ends.concat(j));if(r)return r;}
  }
 }
 const r=walk(0,null,[]);if(!r)throw Error('partition');
 cache.set(s,r);return r;
}
function test(){
 let checked=0,closures=0,fineMerge=0,signMerge=0,addNotOne=0,maxLoss=0,legacy={};
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3);
  for(const z of [w,w.map(x=>x>>1)]){
   const b=brute(z.join('')),a=part(z);
   if(a.join(',')!==b.join(','))throw Error('independent decomposition');
   checked++;
  }
  const a=route(w);
  if(a[0]){closures++;fineMerge+=+(a[1]<0);signMerge+=+(a[2]<0);addNotOne+=+(Math.max(a[1],a[2])!==1);maxLoss=Math.max(maxLoss,-Math.min(a[1],a[2]));const k=a[1]+','+a[2];legacy[k]=(legacy[k]??0)+1;}
 }
 return {checked,closures,fineMerge,signMerge,addNotOne,maxLoss,legacy};
}
console.log(JSON.stringify(test(),null,2));
