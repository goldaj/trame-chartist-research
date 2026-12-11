const W=8,FREE=[6,5,7,3];
function transition(F,c){
 const out=new Set();
 function visit(used,next){
  if(used===7){out.add(next);return;}
  const free=(~used)&7,b=free&-free;
  if((free&(b*2))&&b<4)visit(used|b|(b*2),next);
  visit(used|b,next|b);
 }
 for(const inMask of F)if(!(inMask&~c))visit(inMask|(~c&7),0);
 return out;
}
function cut(w){
 let F=new Set([0]),n0=0,balance=0;
 for(let i=0;i<w.length;i++){
  const c=FREE[w[i]];
  F=transition(F,c);
  for(let r=0;r<3;r++)if(c&(1<<r))balance+=(r+i)%2?-1:1;
  if(n0&&!balance&&!F.has(0))return {n:i+1,n0,openFrontier:F.size,empty:!F.size};
  if(!n0&&!balance&&F.has(0)&&i>0)n0=i+1;
 }
 return null;
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0;
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=cut(w);
   counts[q?.n??0]++;rev+=+(q?.n!==cut(w.slice().reverse())?.n);
   const k=w.slice().sort((x,y)=>x-y).join('');
   const g=patterns.get(k)??[null,null];patterns.set(k,g);
   g[+(q!==null)]??={w:w.join(''),q};
   if(!witness&&g[0]&&g[1])witness={key:k,control:g[0],cut:g[1]};
 }
 return {counts,witness,rev};}
const r=audit(); if(r.counts.join()!=='64126,0,0,0,0,0,384,272,754'||r.rev!==2532)throw Error('fixture');console.log(JSON.stringify(r));
