const A=[1,2,3],perm=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function occ(d){
  const half=Math.floor(d.reduce((a,b)=>a+b)/2);
  let t=0,pos=0;
  d.forEach((v,i)=>{if(i%2===0)pos+=Math.max(0,Math.min(v,half-t));t+=v;});
  return pos;
}
const t={words:0,simple:0,strict:0,simple_alt:0,strict_alt:0,example:null};
for(let m=0;m<729;m++){
  const d=Array.from({length:6},(_,i)=>A[Math.floor(m/3**i)%3]);
  const s=new Set(),h=new Set();
  for(const p of perm)for(const q of perm){
    const c=p.flatMap((j,i)=>[d[2*j],d[2*q[i]+1]]);
    const key=c.join("");
    if(key===d.join("")) continue;
    if(d.reduce((a,b)=>a+b)!==c.reduce((a,b)=>a+b))throw Error("duration");
    s.add(key);
    if(occ(d)===occ(c))h.add(key);
    else if(!t.example)t.example=[d,c,occ(d),occ(c)];
  }
  t.words++;
  t.simple+=s.size>0;
  t.strict+=h.size>0;
  t.simple_alt+=s.size;
  t.strict_alt+=h.size;
}
if(t.strict>=t.simple||t.strict_alt>=t.simple_alt)throw Error("non-discriminating restriction");
console.log(JSON.stringify(t));