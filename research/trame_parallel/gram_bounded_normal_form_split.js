const cache=new Map();
function norm(w){
 const key=w.join(','), prior=cache.get(key); if(prior)return prior;
 let out=new Set();
 for(let i=0;i+1<w.length;i++){const sum=w[i]+w[i+1];if(Math.abs(sum)>2)continue;
 const v=w.slice(0,i).concat(sum?[sum]:[],w.slice(i+2));
 for(let k of norm(v))out.add(k);}
 if(!out.size)out.add(key);cache.set(key,out);return out;
}
function audit(){
const counts=Array(9).fill(0);let witnesses=[];let distinct=0,max=0;
for(let j=0;j<4**8;j++){const w=Array.from({length:8},(_,i)=>[-2,-1,1,2][Math.floor(j/4**i)%4]);let b=0,seen=false;
for(let i=2;i<=8;i++){const p=w.slice(0,i), q=norm(p);if(q.size>1&&seen){b=i;if(!witnesses.length)witnesses=[p,[...q]];max=Math.max(max,q.size);break;}if(q.size===1&&[...q][0]!==p.join(','))seen=true;}
counts[b]++;}
return {counts,witnesses,max,cache:cache.size};
}
const result=audit(); if (result.counts.join()!=='31856,0,0,4096,5632,6272,6240,5960,5480' || result.max!==2) throw Error('fixture'); if (typeof console!=='undefined') console.log(JSON.stringify(result));