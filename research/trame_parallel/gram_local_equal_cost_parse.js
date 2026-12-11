const C=6,W=9;
function front(w){
 const dict=new Set(),a=w.slice(0,C),b=w.slice(C);
 for(let i=0;i<C;i++)for(let l=2;l<=3;l++)if(i+l<=C)dict.add(a.slice(i,i+l).join(''));
 let ways=Array.from({length:W+1},()=>[0,0,0,0,0]),p=0;
 ways[0][0]=1;
 for(let i=2;i<=W;i++){
  for(let l=2;l<=3;l++)if(i>=l&&dict.has(b.slice(i-l,i).join('')))
   for(let z=1;z<=4;z++)ways[i][z]+=ways[i-l][z-1];
  const total=ways[i].slice(2).reduce((a,b)=>a+b,0);
  if(p&&ways[i].slice(2).some(x=>x>=2))return {i,p,ways:ways[i],dict:[...dict].sort(),size:dict.size};
  if(total===1&&!p)p=i;
 }
 return null;
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0;
 for(let id=0;id<2**(C+W);id++){
  const w=Array.from({length:C+W},(_,i)=>(id>>i)&1),q=front(w);counts[q?.i??0]++;
  const next=w.slice(0,C).concat(w.slice(C).reverse());rev+=+(q?.i!==front(next)?.i);
  const key=w.slice(0,C).join('')+'|'+w.slice(C).reduce((a,b)=>a+b,0);
  if(!patterns.has(key))patterns.set(key,[null,null]);
  const g=patterns.get(key);g[+(q!==null)]??={w:w.join(""),q};
  if(!witness&&g[0]&&g[1])witness={key,control:g[0],cut:g[1]};
 }
 return {counts,witness,rev};
}
const r=audit(); if(r.counts.join()!=='19310,0,0,0,0,6432,0,3968,572,2486'||r.rev!==13604)throw Error('fixture');console.log(JSON.stringify(r));
