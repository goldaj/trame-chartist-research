function first(w){
 let v=0, seen=1, edges=0, rep=false, hit=0, ret=0;
 const r=[1,2,4,8,16];
 for(let i=0;i<w.length;i++){
  const u=(v+w[i]+5)%5,e=1<<(5*v+u);
  rep ||= Boolean(edges&e);edges|=e;r[v]|=1<<u;seen|=1<<u;v=u;
  if(seen.toString(2).split("1").length-1<4)continue;
  if(!ret&&v===0)ret=i+1;
  if(!hit&&!rep){
   const f=r.slice();
   for(let p=0;p<5;p++)for(let q=0;q<5;q++)if(f[q]&(1<<p))f[q]|=f[p];
   if(f.every((x,j)=>!(seen&(1<<j))||x===seen))hit=i+1;
  }
 }
 return [hit,ret];
}
function audit(){
 const alphabet=[-2,-1,1,2], counts={n:0,hit:0,ret:0,mismatch:0}, grp=new Map();
 for(let j=0;j<4096;j++){
  const w=Array.from({length:6},(_,i)=>alphabet[(j>>(2*i))&3]), pair=first(w);
  if(JSON.stringify(pair)!==JSON.stringify(first(w.map(x=>-x))))throw Error("reflection");
  for(let k=1;k<=6;k++)if(pair[0]&&k>=pair[0]&&first(w.slice(0,k))[0]!==pair[0])throw Error("irreversible boundary");
  counts.n++;counts.hit+=pair[0]>0;counts.ret+=pair[1]>0;counts.mismatch+=pair[0]!==pair[1];
  const key=w.slice().sort((a,b)=>a-b).join(",");
  const p=grp.get(key)||new Set();p.add(pair[0]);grp.set(key,p);
 }
 return {...counts,mixed_histograms:[...grp.values()].filter(x=>x.size>1).length};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
