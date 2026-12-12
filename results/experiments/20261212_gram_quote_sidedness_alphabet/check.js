const q=[];for(let b=0;b<=4;b++)for(let a=b;a<=4;a++)q.push([b,a]);
function sign(q,r){
  const b=r[0]-q[0],a=r[1]-q[1];
  return [b,a,a+b,a-b].map(Math.sign);
}
function series(p,f){return p.slice(1).map((r,i)=>f(sign(p[i],r)).join()).join(';')}
const side=x=>x.slice(0,2), center=x=>x.slice(2);
const hits=[],lr=new Map(),rl=new Map();
function add(to,k,v){if(!to.has(k))to.set(k,new Set);to.get(k).add(v)}
for(const x of q)for(const y of q){
  const s=sign(x,y),l=side(s).join(),r=center(s).join();
  add(lr,l,r);add(rl,r,l);hits.push([l,r]);
  if(sign(x.map(u=>u*11+19),y.map(u=>u*11+19)).join()!==s.join())throw Error('scale');
  if(sign(y,x).join()!==s.map(v=>-v).join())throw Error('time reversal');
}
const a=[[0,1],[0,2],[0,2]];
const b=[[0,1],[1,3],[1,3]];
if(series(a,center)!==series(b,center)||series(a,side)===series(b,side))throw Error('witness');
console.log(JSON.stringify({pairs:hits.length,sideStates:lr.size,midWidthStates:rl.size,
  jointStates:new Set(hits.map(x=>x.join('|'))).size,
  ambiguousBySide:hits.filter(([l])=>lr.get(l).size>1).length,
  ambiguousByMidWidth:hits.filter(([,r])=>rl.get(r).size>1).length,
  distinctSideCandidatesByMidWidth:[...rl.entries()].map(([k,v])=>[k,v.size]),
  witness:{a,b}},null,2));