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
function audit(){
 const hist={},seen=new Map();let witness=null,differentBoth=0,reverse=0,reflect=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),a=route(w),b=route(w,'solid'),c=route(w,'transparent');
  for(const [name,q] of [['ghost',a],['solid',b],['transparent',c]]){hist[name]??=Array(9).fill(0);hist[name][q[0]]++;}
  differentBoth+=+(a[0]>0&&a[0]!==b[0]&&a[0]!==c[0]);
  reverse+=+(a[0]!==route(w.slice().reverse())[0]);
  const d=route(w.map(x=>3-x));reflect+=+(a[0]!==d[0]||a[2]!==-d[2]||a[1]!==d[1]||a[3]!==d[3]);
  const k=w.slice().sort().join(''),p=seen.get(k)??[];
  p[+(a[0]>0)]??={word:w.join(''),token:a};seen.set(k,p);
  if(!witness&&p[0]&&p[1])witness=p;
 }
 if(reflect||!differentBoth||!witness)throw Error('control');
 return {words:4**W,hist,witness,differentBoth,reverse,reflect};
}

console.log(JSON.stringify(audit(),null,2));
