const W=8, ALPH=[-2,-1,1,2], J=[0,1,2,3],ALT=[0,3,1,2];
function route(w,mode='main'){
 let state=[0,0,0,0],seen=0;
 for(let i=0;i<w.length;i++){
  const t=i+1;state[(mode==='map'?ALT:J)[i%4]]+=ALPH[w[i]];
  if(t<4)continue;
  const [a,b,c,d]=state;
  const low=Math.max(Math.min(a,b),Math.min(c,d)),high=Math.min(Math.max(a,c),Math.max(b,d));
  const gap=high-low;
  if(mode==='unguarded'&&gap>0)return [t,gap,Math.sign(a-b),0];
  const crossed=(a-b)*(c-d)<0;
  if(seen&&(mode==='rows'?crossed:gap>0))return [t,gap,Math.sign(a-b),t-seen];
  if(!gap)seen=t;
 }
 return [0,0,0,0];
}
function audit(){
 const hist={},seen=new Map();let witness=null,different=0,reverse=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),a=route(w),b=route(w,'rows'),c=route(w,'unguarded'),d=route(w,'map');
  for(const [name,q] of [['main',a],['rows',b],['unguarded',c],['map',d]]){hist[name]??=Array(9).fill(0);hist[name][q[0]]++;}
  different+=+(a[0]!==b[0]&&a[0]!==c[0]&&a[0]!==d[0]);
  reverse+=+(a[0]!==route(w.slice().reverse())[0]);
  const k=w.slice().sort().join(''),p=seen.get(k)??[];
  p[+(a[0]>0)]??={word:w.join(''),token:a};seen.set(k,p);
  if(!witness&&p[0]&&p[1])witness=p;
 }
 if(!different||!witness)throw Error('control');
 return {words:4**W,hist,witness,different,reverse};
}

console.log(JSON.stringify(audit(),null,2));
