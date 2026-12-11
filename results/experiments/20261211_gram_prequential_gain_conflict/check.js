const W=8,strong=k=>+(k===0||k===3);
function route(w,mode='main'){
 let p=w[0]>>1,n=1,m=[0,0],v=[0,0],bits=0,old=0;
 for(let i=1;i<w.length;i++){
  const t=i+1,c=strong(w[i-1]),a=w[i]>>1;
  const pu=(p+1)/(n+2),pc=(m[c]+1)/(v[c]+2);
  bits+=Math.log2((a?pc:1-pc)/(a?pu:1-pu));
  p+=a;n++;m[c]+=a;v[c]++;
  const cc=strong(w[i]),d0=2*p-n,d1=2*m[cc]-v[cc],opp=d0*d1<0;
  if(t>=3&&(mode==='no_prior'||old)&&(mode==='conflict_only'?opp:bits>1e-10&&(mode==='gain_only'||opp))){
   return [t,bits,Math.sign(d1),old?t-old:0];
  }
  if(bits< -1e-10)old=t;
 }
 return [0,0,0,0];
}
function audit(){
 const hist={},seen=new Map();let witness=null,different=0,reverse=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),a=route(w),b=route(w,'gain_only'),c=route(w,'conflict_only'),f=route(w,'no_prior');
  for(const [name,q] of [['main',a],['gain_only',b],['conflict_only',c],['no_prior',f]]){hist[name]??=Array(9).fill(0);hist[name][q[0]]++;}
  different+=+(a[0]>0&&a[0]!==b[0]&&a[0]!==c[0]);reverse+=+(a[0]!==route(w.slice().reverse())[0]);
  const k=w.slice().sort().join(''),p=seen.get(k)??[];
  p[+(a[0]>0)]??={word:w.join(''),token:a};seen.set(k,p);
  if(!witness&&p[0]&&p[1])witness=p;
 }
 if(!witness)throw Error('control');
 return {words:4**W,hist,witness,different,reverse};
}
console.log(JSON.stringify(audit(),null,2));
