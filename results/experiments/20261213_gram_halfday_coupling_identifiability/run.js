console.log(JSON.stringify((() => {
  function* perm(z){if(!z.length){yield [];return;}for(let i=0;i<z.length;i++)for(const p of perm(z.filter((_,k)=>k!==i)))yield [z[i],...p];}
  const a=[-4,-2,0,2,4], b=[-3,-1,1,3,5], g=new Map();
  function moments(p){
    const s=a.map((x,i)=>x+p[i]);
    if (s.some(x=>x===0) || [...p].sort((a,b)=>a-b).join()!==b.join()) throw Error("support");
    return {cross:a.reduce((n,x,i)=>n+x*p[i],0),sum:s.reduce((n,x)=>n+x,0),sq:s.reduce((n,x)=>n+x*x,0),positive:s.filter(x=>x>0).length,p};
  }
  for(const p of perm(b)){
    const o=moments(p);const h=g.get(o.cross)||[];h.push(o);g.set(o.cross,h);
  }
  let best=null,spread=-1,groupsVariant=0;
  for(const [k,h] of [...g].sort((a,b)=>a[0]-b[0])){
    const m=Math.min(...h.map(x=>x.positive)), M=Math.max(...h.map(x=>x.positive));
    if (M>m) groupsVariant++;
    if (M-m>spread){spread=M-m;best=[h.find(x=>x.positive===m),h.find(x=>x.positive===M)];}
  }
  if(best[0].sum!==best[1].sum || best[0].sq!==best[1].sq || best[0].cross!==best[1].cross)throw Error("moments");
  return {perms:[...g.values()].flat().length,groups:g.size,groupsVariant,spreadOverFive:spread,best,mixPositiveOverTen:best[0].positive+best[1].positive};
})(), null, 2));
