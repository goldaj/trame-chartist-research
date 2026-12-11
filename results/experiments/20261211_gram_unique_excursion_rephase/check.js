const W=8,A=[-2,-1,1,2];
function route(w,mode='main'){
 let prefix=[0],s=0,seen=0;
 for(let i=0;i<w.length;i++){
  const t=i+1;s+=A[w[i]];
  if(t>=4&&s===0){
   const min=Math.min(...prefix),idx=prefix.indexOf(min),n=prefix.filter(x=>x===min).length;
   const hit=mode==='balance'?true:mode==='unique'?n===1:mode==='move'?idx>0:n===1&&idx>0;
   if(hit&&(mode==='no_prior'||seen))return [t,idx,-min,n];
  }
  if(t>=2&&s>0)seen=t;
  prefix.push(s);
 }
 return [0,0,0,0];
}
function audit(){
 const hist={},seen=new Map();let witness=null,different=0,reverse=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),a=route(w),b=route(w,'balance'),c=route(w,'unique'),f=route(w,'move'),e=route(w,'no_prior');
  for(const [name,q] of [['main',a],['balance',b],['unique',c],['move',f],['no_prior',e]]){hist[name]??=Array(9).fill(0);hist[name][q[0]]++;}
  different+=+(a[0]>0&&a[0]!==b[0]&&a[0]!==c[0]&&a[0]!==f[0]);reverse+=+(a[0]!==route(w.slice().reverse())[0]);
  const k=w.slice().sort().join(''),p=seen.get(k)??[];
  p[+(a[0]>0)]??={word:w.join(''),token:a};seen.set(k,p);
  if(!witness&&p[0]&&p[1])witness=p;
 }
 return {words:4**W,hist,witness,different,reverse};
}
console.log(JSON.stringify(audit(),null,2));
