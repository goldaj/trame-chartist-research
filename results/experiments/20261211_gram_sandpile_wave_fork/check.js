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
function audit(){
 const hist={},seen=new Map();let witness=null,different=0,reverse=0,mirror=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),a=route(w),b=route(w,'effort'),c=route(w,'ungated'),f=route(w,'first_avalanche');
  for(const [name,q] of [['main',a],['effort',b],['ungated',c],['first',f]]){hist[name]??=Array(9).fill(0);hist[name][q[0]]++;}
  different+=+(a[0]>0&&a[0]!==b[0]);reverse+=+(a[0]!==route(w.slice().reverse())[0]);
  const d=route(w.map(x=>3-x));mirror+=+(a[0]!==d[0]||a[1]!==d[1]||a[2]!==d[2]||a[3]!==-d[3]||a[4]!==d[4]);
  const k=w.slice().sort().join(''),p=seen.get(k)??[];
  p[+(a[0]>0)]??={word:w.join(''),token:a};seen.set(k,p);
  if(!witness&&p[0]&&p[1])witness=p;
 }
 if(mirror||!different||!witness)throw Error('control');
 return {words:4**W,hist,witness,different,reverse,mirror};
}

console.log(JSON.stringify(audit(),null,2));
