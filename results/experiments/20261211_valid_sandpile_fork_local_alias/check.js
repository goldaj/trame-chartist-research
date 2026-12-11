const W=8;
function step(h,x){
 h[x]++;let n=0,fork=false,pool=0,left=0,right=0;
 for(;;){
  const v=h.map(q=>q>=2?1:0),m=v.reduce((x,y)=>x+y,0);
  if(!m)return [n,fork,pool,left,right];
  n++;fork||=m>=2;pool+=m;left+=v[0];right+=v[3];
  for(let i=0;i<4;i++)h[i]+=(v[i-1]??0)+(v[i+1]??0)-2*v[i];
 }
}
function route(w,mode='fork'){
 let h=[0,0,0,0],seen=0;
 for(let i=0;i<w.length;i++){
  const t=i+1,[waves,fork,eff,left,right]=step(h,w[i]);
  if(mode==='first_avalanche'?waves>0:mode==='ungated'?fork:seen&&(mode==='effort'?eff>=3:fork)){
   return [t,waves,eff,right-left,seen?t-seen:0];
  }
  if(waves===1)seen=t;
 }
 return [0,0,0,0,0];
}
function local(h,x){
 const alive=h[x]===1,A=h[x-1]??0,B=h[x+1]??0;
 return [alive&&Boolean(A&&B),alive&&!A&&!B];
}
function serial(h,x){
 h[x]++;let n=0,left=0,right=0;
 for(;;){
  const k=h.findLastIndex(i=>i>=2);if(k<0)return [n,left,right];
  h[k]-=2;n++;
  if(k===0)left++;else h[k-1]++;
  if(k===3)right++;else h[k+1]++;
 }
}
function run(){
 let pairs=0,forks=0,singles=0,unguardedDifferent=0,matched=0,closures=0;
 for(let id=0;id<16;id++)for(let x=0;x<4;x++){
  const h=Array.from({length:4},(_,i)=>(id>>i)&1),p=h.slice(),q=h.slice(),a=step(p,x),b=serial(q,x),l=local(h,x);
  if(a[1]!==l[0]||(a[0]===1)!==l[1]||[a[2],a[3],a[4],...p].some((v,i)=>v!==[...b,...q][i]))throw Error('transition '+id+':'+x);
  pairs++;forks+=l[0];singles+=l[1];
 }
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),h=[0,0,0,0];
  let prev=0,k=0,u=0;
  for(let i=0;i<W;i++){
   const x=w[i],l=local(h,x);
   if(l[0]){u||=i+1;if(prev)k||=i+1;}
   if(l[1])prev=i+1;
   serial(h,x);
  }
  if(k!==route(w)[0])throw Error('word '+id);
  matched++;closures+=+(k>0);unguardedDifferent+=+(k!==u);
 }
 return {pairs,forks,singles,matched,closures,unguardedDifferent};
}
console.log(JSON.stringify(run(),null,2));
