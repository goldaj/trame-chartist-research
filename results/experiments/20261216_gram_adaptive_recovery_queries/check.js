function first(w){
 let hi=w[0],lo=w[0],down=false;
 for(let j=1;j<w.length;j++){
  const x=w[j];
  if(!down){hi=Math.max(hi,x);if(hi-x>=2){lo=x;down=true;}}
  else {lo=Math.min(lo,x);if(x-lo>=2)return j;}
 }
 return -1;
}
function ohlc(w){return [w[0],Math.max(...w),Math.min(...w),w.at(-1)];}
const N=3**8;
const groups=new Map();
for(let n=0;n<N;n++){
 const w=[0];
 for(let j=0;j<8;j++)w.push(w.at(-1)+Math.floor(n/3**j)%3-1);
 const k=ohlc(w).join(":");
 if(!groups.has(k))groups.set(k,[]);
 groups.get(k).push({w,f:first(w)});
}
const options=g=>new Set(g.map(x=>x.f));
function split(g,j){
 const m=new Map();
 for(const x of g){const k=x.w[j];if(!m.has(k))m.set(k,[]);m.get(k).push(x);}
 return [...m.values()];
}
const ts={};
function explore(g,used,kind,n){
 if(options(g).size===1||n===2){
  const one=options(g);
  ts[kind].paths+=g.length;
  if(one.size===1){const f=[...one][0];ts[kind].identified+=g.length;ts[kind].closed+=(f>=0?g.length:0);}
  ts[kind].queries+=n*g.length;
  return;
 }
 let pick=-1, best=Infinity;
 const J=kind==="fixed"?[[3],[5]][n]:[1,2,3,4,5,6,7];
 for(const j of J)if(!used.includes(j)){
  const worst=Math.max(...split(g,j).map(z=>options(z).size));
  if(worst<best){best=worst;pick=j;}
 }
 if(pick===-1)throw Error("missing index");
 for(const u of split(g,pick)){
  if(!u.every(x=>x.w[pick]===u[0].w[pick]))throw Error("mixed observations");
  if(![...options(u)].every(x=>options(g).has(x)))throw Error("uncertainty expanded");
  explore(u,[...used,pick],kind,n+1);
 }
}
for(const kind of ["fixed","adapt"]){
 ts[kind]={identified:0, closed:0,queries:0,paths:0};
 for(const g of groups.values())explore(g,[],kind,0);
 if(ts[kind].paths!==N)throw Error("path strayed");
}
console.log(JSON.stringify({groups:groups.size,results:ts},null,2));
