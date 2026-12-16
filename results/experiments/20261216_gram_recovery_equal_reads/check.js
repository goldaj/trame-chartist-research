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
const J=[1,2,3,4,5,6,7];
function tally(groups){let n=0,f=0;
 for(const g of groups){const S=options(g);if(S.size!==1)continue;n+=g.length;if(!S.has(-1))f+=g.length;}
 return {n,f};
}
function add(a,b){return {n:a.n+b.n,f:a.f+b.f};}
const z={n:0,f:0};
function choose(c){return c.reduce((a,b)=> b.n>a.n ? b:a);}
function second(g,j){return choose(J.filter(k=>j!==k).map(k=>tally(split(g,k))));}
const fixed=[];
for(const i of J)for(const j of J)if(i<j){
 const score=[...groups.values()].map(g=>tally(split(g,i).flatMap(u=>split(u,j)))).reduce(add,z);
 fixed.push({i,j,...score});
}
fixed.sort((a,b)=>b.n-a.n||a.i-b.i||a.j-b.j);
const adaptive=[...groups.values()].map(g=>choose(J.map(j=>split(g,j).map(u=>second(u,j)).reduce(add,z)))).reduce(add,z);
function minimax(g,j=-1){
 const picks=J.filter(k=>k!==j).map(k=>({k,parts:split(g,k)}));
 picks.sort((a,b)=>Math.max(...a.parts.map(u=>options(u).size))-Math.max(...b.parts.map(u=>options(u).size)));
 const p=picks[0];
 return j<0?p.parts.map(u=>minimax(u,p.k)).reduce(add,z):tally(p.parts);
}
const min=[...groups.values()].map(g=>minimax(g)).reduce(add,z);
if (adaptive.n<fixed[0].n||adaptive.n<min.n||min.n!==4363)throw Error("unexpected");
console.log(JSON.stringify({paths:N,reads:2*N,fixed,min,adaptive},null,2));
