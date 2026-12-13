console.log(JSON.stringify((()=>{
const perms=["ABC","ACB","BAC","BCA","CAB","CBA"], masks=["-","A","B","C"];
function vote(w,m){
  let z=["AB","BC","CA"].map(([a,b])=>{
    let s=0,n=0;
    for(let i=0;i<w.length;i++)if(m[i]!==a&&m[i]!==b){n++;s+=w[i].indexOf(a)<w[i].indexOf(b)?1:-1}
    return {n,d:Math.sign(s)}
  });
  if(z.some(x=>x.n===0||x.d===0))return null;
  let d=z.map(x=>x.d);
  return d.every(x=>x===d[0])?d[0]:0
}
function common(w,m){
  let v=w.filter((_,i)=>m[i]==="-");
  return v.length?vote(v,v.map(()=>"-")):null
}
const counts=Object.fromEntries([0,1,2,3].map(x=>[x,{n:0,pair:0,pair_false:0,pair_no_common:0,common:0,common_false:0,pair_unresolved:0}]));let example;
for(let a of perms)for(let b of perms)for(let c of perms){
  let w=[a,b,c],truth=vote(w,["-","-","-"]);
  for(let i of masks)for(let j of masks)for(let k of masks){
    let m=[i,j,k],x=vote(w,m),y=common(w,m),n=m.filter(a=>a==="-").length,r=counts[n];
    if(x!==vote([...w].reverse(),[...m].reverse()))throw Error("paired invariance");
    r.n++;
    r.pair_unresolved+= +(x===null);
    if(x){r.pair++;r.pair_false+= +(x!==truth);r.pair_no_common+= +(y===null);}
    if(y){r.common++;r.common_false+= +(y!==truth)}
    if(x&&x!==truth&&n===0&&!example)example={w,m,x,truth};
  }
}
return {counts,example};

})(),null,2));
