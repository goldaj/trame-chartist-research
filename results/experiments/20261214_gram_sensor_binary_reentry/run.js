const N=6, types={G:[[-2,-1],[-1,0,1],[1,2]],A:[[-2,-1,-1],[0,1],[1,2]],B:[[-2,-1],[-1,0],[1,1,2]]};
function policy(kind,budget,fixed){
 const enc=(z,h,r)=>(h*7+r)*25+z+12, init=new Map([[enc(0,0,0),1]]), memo=new Map();
 function step(p,i,Z){
  const n=new Map();
  for(let [state,w] of p)for(const d of Z){
   const z=state%25-12, c=Math.floor(state/25);let r=c%7,h=Math.floor(c/7),t=z+d;
   if(!h&&Math.abs(t)>=4)h=i+1+(t<0?6:0);
   if(h&&!r&&(h-1)%6<i&&Math.abs(t)<=1)r=i+1;
   if(r)t=0; // the target tuple is now closed
   const j=enc(t,h,r);n.set(j,(n.get(j)||0)+w);
  }
  return new Map([...n].sort((a,b)=>a[0]-b[0]));
 }
 function leaf(p){
  const L=new Map();
  for(const [k,v] of p){const c=+(Math.floor(k/25)%7!==0);L.set(c,(L.get(c)||0)+v);}
  let n=0,e=0; for(const v of L.values())n+=v;
  for(const v of L.values())e+=v*Math.log2(n/v);
  return {r:[L.size===1&&L.keys().next().value?n:0,e],label:L.size===1?L.keys().next().value:null};
 }
 function solve(p,i,b){
  if(i===N){if(b)throw Error('unused');return leaf(p);}
  const key=[i,b,...[...p].flat()].join(',');
  if(memo.has(key))return memo.get(key);
  let R=0,E=0,a=[];
  for(const Z of types[kind[i]]){
   const offer=b>0, wait=b<N-i;
   const stay=wait?solve(step(p,i,Z),i+1,b).r:null;
   let buy=null;
   if(offer){
    buy=[0,0];for(const d of Z){const u=solve(step(p,i,[d]),i+1,b-1).r;buy[0]+=u[0];buy[1]+=u[1];}
   }
   const take=offer&&(!wait||buy[0]>stay[0]||buy[0]===stay[0]&&buy[1]<stay[1]-1e-10);
   const v=take?buy:stay; R+=v[0];E+=v[1];a.push(take);
  }
  const ans={r:[R,E],a};memo.set(key,ans);return ans;
 }
 const opt=fixed?null:solve(init,0,budget);
 let nr=0,correct=0,cert=0;const digits=kind.split('').map(s=>types[s].flatMap((a,k)=>a.map(d=>({d,k}))));
 const cache=new Map();
 for(let n=0;n<7**N;n++){
  let b=budget,p=init,z=0,h=0,r=0,K=0;
  for(let i=0;i<N;i++){
   const j=(Math.floor(n/7**i)%7),{d,k}=digits[i][j],s=types[kind[i]][k];
   const ck=K+','+i;
   let take=fixed?i<budget:solve(p,i,b).a[k];
   K=K*11+(take?4+j:k+1);
   if(take)b--;
   if(!cache.has(K+','+(i+1)))cache.set(K+','+(i+1),step(p,i,take?[d]:s));
   p=cache.get(K+','+(i+1));
   z+=d;if(!h&&Math.abs(z)>=4)h=i+1+(z<0?6:0);
   if(h&&!r&&(h-1)%6<i&&Math.abs(z)<=1)r=i+1;
  }
  if(b)throw Error('unused');
  if(r)nr++;
  const c=leaf(p).label;
  if(c!==null){
   if(c!==+!!r)throw Error('false certification');
   cert++;if(r)correct++;
  }
 }
 if(nr!==3998||opt&&correct!==opt.r[0])throw Error('bad replay');
 return {kind,budget,fixed,total:7**N,returns:nr,cert,correct,memo:memo.size,entropy:opt?opt.r[1]/(7**N):null}
}
for(const k of ['GGGGGG','ABABAB'])for(const b of [2,3])for(const f of [true,false])console.log(JSON.stringify(policy(k,b,f)));
