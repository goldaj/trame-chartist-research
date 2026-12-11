const W=8, vel=[-2,-1,1,2],same=(a,b)=>a*b>0;
function route(w,mode='ghost'){
 let dead=0,prev=-1;
 for(let t=0;t<w.length;t++){
  let phantom=0,removed=0,side=0,count=0;
  for(let j=1;j<t;j++){
   const i=2*j-t;if(i<0)continue;
   const a=vel[w[i]],b=vel[w[j]];
   if(Math.abs(a)!==1||Math.abs(b)!==2||!same(a,b))continue;
   const mask=(1<<i)|(1<<j);phantom|=mask;count++;side+=Math.sign(a);
   if(!(dead&mask))removed|=mask;
  }
  if(mode==='transparent'&&phantom)return [t+1,count,side,0];
  if(mode==='solid'&&removed)return [t+1,count,side,0];
  if(prev>=0&&phantom&&!removed)return [t+1,count,side,t-prev];
  if(removed)prev=t;dead|=removed;
 }
 return [0,0,0,0];
}
function geometry(w){
 const alive=new Set();let prev=-1,ghost=0,second=0,seen=0,token=[0,0,0,0],oldOnly=0,youngOnly=0,both=0;
 for(let t=0;t<w.length;t++){
  const buckets=new Map(),rm=new Set();let count=0,side=0;
  for(let i=0;i<t;i++){
   const x=(t-i)*vel[w[i]],p=buckets.get(x)??[];p.push(i);buckets.set(x,p);
  }
  for(const [x,p] of buckets)if(p.length>1){
   if(p.length!==2)throw Error('multiple');
   count++;side+=Math.sign(x);
   const [i,j]=p,ai=alive.has(i),aj=alive.has(j);
   if(ai&&aj){rm.add(i);rm.add(j);}else if(!ai&&!aj)both++;else if(!ai)oldOnly++;else youngOnly++;
  }
  if(count&&++seen===2)second=t+1;
  if(count&&!rm.size&&prev>=0&&!ghost){ghost=t+1;token=[ghost,count,side,t-prev];}
  if(rm.size)prev=t;for(const i of rm)alive.delete(i);
  alive.add(t);
 }
 return {ghost,second,token,oldOnly,youngOnly,both};
}
function run(){
 let diff=0,common=0,neither=0,only2=0,oldOnly=0,youngOnly=0,both=0,maxCount=0,nextBoth=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),a=route(w),b=geometry(w);
  if(a.some((x,i)=>x!==b.token[i]))throw Error('geometry '+id);
  if(b.ghost&&!b.second)throw Error('subset');
  if(b.ghost&&b.ghost===b.second)common++;
  if(b.ghost&&b.ghost!==b.second)diff++;
  if(!b.ghost&&!b.second)neither++;
  if(!b.ghost&&b.second)only2++;
  oldOnly+=b.oldOnly;youngOnly+=b.youngOnly;both+=b.both;
  maxCount=Math.max(maxCount,b.token[1]);nextBoth+=+(b.token[0]>0&&b.token[2]===0);
 }
 return {words:4**W,common,diff,neither,only2,oldOnly,youngOnly,both,maxCount,nextBoth};
}
console.log(JSON.stringify(run(),null,2));
