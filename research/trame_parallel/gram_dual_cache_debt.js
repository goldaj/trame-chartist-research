/* node research/trame_parallel/gram_dual_cache_debt.js : fixtures only */
const W=8;
function farthest(s){
 const cache=[];let miss=0;
 for(let i=0;i<s.length;i++){
  const x=s[i];if(cache.includes(x))continue;miss++;
  if(cache.length===2){
   const ns=cache.map(c=>{const p=s.indexOf(c,i+1);return p<0?Infinity:p});
   cache.splice(ns[0]>=ns[1]?0:1,1);
  }
  cache.push(x);
 }
 return miss;
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0,checks=0;
 function cut(s,verify=false){
  let states=new Map([[0,0]]),fifo=[],lru=[],f=0,l=0,k=0,row=null;
  for(let i=0;i<s.length;i++){
   const x=s[i],bit=1<<x,newStates=new Map();
   const add=(m,c)=>newStates.set(m,Math.min(newStates.get(m)??Infinity,c));
   for(const [m,c] of states){
    if(m&bit)add(m,c);
    else if(!m||(m&(m-1))===0)add(m|bit,c+1);
    else for(let j=0;j<4;j++)if(m&(1<<j))add((m^(1<<j))|bit,c+1);
   }
   states=newStates;const opt=Math.min(...states.values());
   if(verify){checks++;if(opt!==farthest(s.slice(0,i+1)))throw Error("opt mismatch");}
   if(!fifo.includes(x)){f++;if(fifo.length===2)fifo.shift();fifo.push(x)}
   const j=lru.indexOf(x);if(j<0){l++;if(lru.length===2)lru.shift();}else lru.splice(j,1);lru.push(x);
   if(!k&&Math.min(f,l)>opt){k=i+1;row=[f,l,opt]}
  }
  return {k,row,f,l};
 }
 for(let id=0;id<4**W;id++){
  const s=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=cut(s,true);
  counts[q.k]++;rev+=+(q.k!==cut(s.slice().reverse()).k);
  const key=s.slice().sort().join("")+":"+q.f+":"+q.l;
  if(!patterns.has(key))patterns.set(key,[null,null]);
  const g=patterns.get(key);g[+(q.k>0)]??={s:s.join(""),q};
  if(!witness&&g[0]&&g[1])witness={key,control:g[0],cut:g[1]};
 }
 if(!witness)throw Error("no meaningful collision");
 return {W,checks,words:4**W,counts,rev,witness};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
