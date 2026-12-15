// Node.js. Equal-weight composite with a distinct economic polarity for one component.
const V=[-2,-1,0,1,2], sign=Math.sign;
function fill(k){return k===0?[[]]:fill(k-1).flatMap(p=>V.map(x=>[...p,x]));}
function go(k){
 const M=[new Map(),new Map(),new Map()];
 const out={n:0,headlineSignErrors:0,strictOpposites:0,certifiedMissing:0,certificateErrors:0};
 for(const [d,...rest] of fill(k)){
  const s=rest.reduce((a,x)=>a+x,0),p=d+s,g=sign(s);
  out.n++;out.headlineSignErrors+=sign(p)!==g;out.strictOpposites+=p*s<0;
  const cert=sign(p-2)===sign(p+2);out.certifiedMissing+=cert;
  out.certificateErrors+=cert&&sign(p)!==g;
  [String(p),[p,sign(d)].join(':'),[p,d].join(':')].forEach((key,i)=>{
   if(!M[i].has(key))M[i].set(key,new Map());
   const m=M[i].get(key);m.set(g,(m.get(g)||0)+1);
  });
 }
 out.ambiguous=M.map(m=>Array.from(m.values()).filter(d=>d.size>1).reduce((a,d)=>a+[...d.values()].reduce((x,y)=>x+y,0),0));
 if(out.ambiguous[2]||out.certificateErrors)throw Error('fixture');
 return out;
}
console.log(JSON.stringify({k4:go(4),k5:go(5)},null,2));
