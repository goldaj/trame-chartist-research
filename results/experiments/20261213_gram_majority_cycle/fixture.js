console.log(JSON.stringify((()=>{
const P=["ABC","ACB","BAC","BCA","CAB","CBA"];
function cycle(w){
  if(w.length%2!==1 || !w.every(p=>P.includes(p)))return 0;
  let m=["AB","BC","CA"].map(([x,y])=>w.filter(p=>p.indexOf(x)<p.indexOf(y)).length>w.length/2);
  return m.every(x=>x===m[0])?(m[0]?1:-1):0;
}
function emit(w){
  if(w.length===3)return {stage:"amorce",value:cycle(w)};
  if(w.length===5){let v=cycle(w);return {stage:"certificat",value:v===cycle(w.slice(0,3))?v:0}}
  return null;
}
const stats={total:0,cycleFinal:0,seal:0,reverseChanges:0,missing:0};
const rankSums=new Map(), bags=new Map();
for(const a of P)for(const b of P)for(const c of P){
  const prefix=[a,b,c], first=emit(prefix).value;
  for(const d of P)for(const e of P){
    const w=[...prefix,d,e], q=emit(w).value;
    if(emit(w.slice(0,3)).value!==first||emit(w.slice(0,4))!==null)throw Error("prefix");
    const swap=w.map(x=>x.replace(/[BC]/g,c=>c==="B"?"C":"B"));
    if(emit(swap).value!==-q)throw Error("relabel");
    if(emit([...prefix,d,null]).value!==0)throw Error("mask");
    stats.total++;stats.cycleFinal+=+(cycle(w)!==0);stats.seal+=+(q!==0);
    stats.reverseChanges+=+(emit([...w].reverse()).value!==q);
    stats.missing++;
    const sums=[..."ABC"].map(c=>w.reduce((s,x)=>s+x.indexOf(c),0)).join(",");
    for(const [map,k] of [[rankSums,sums],[bags,[...w].sort().join("/")]]){
       if(!map.has(k))map.set(k,{});
       map.get(k)[q!==0]??=w;
    }
  }
}
return {stats,rankCollision:[...rankSums].find(([k,v])=>v.true&&v.false),bagCollision:[...bags].find(([k,v])=>v.true&&v.false)};
})(),null,2));
