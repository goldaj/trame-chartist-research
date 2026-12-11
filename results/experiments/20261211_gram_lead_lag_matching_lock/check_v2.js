const W=8;
function route(w,mode='main'){
 let p=[],v=[],last=0;
 for(let i=0;i<w.length;i++){
  const t=i+1;if(w[i]&1)p.push(i);if(w[i]&2)v.push(i);
  if(p.length!==v.length||p.length<1)continue;
  const d=p.map((q,j)=>q-v[j]),lim=mode==='wide'?2:1,lead=d.every(x=>x>=0&&x<=lim),lag=d.every(x=>x<=0&&x>=-lim);
  const unequal=d.some(q=>q!==0);
  if(t>=3&&(mode==='no_guard'||last)&&(mode==='unbounded'?unequal:lead!==lag)){
   return [t,lead===lag?0:lead?1:-1,d.filter(x=>x!==0).length,last?t-last:0];
  }
  if(lead&&lag)last=t;
 }
 return [0,0,0,0];
}
function audit(){
 const hist={},seen=new Map();let witness=null,different=0,reverse=0,swap=0,diffs=[0,0,0];
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),a=route(w),b=route(w,'unbounded'),c=route(w,'no_guard'),f=route(w,'wide');
  for(const [name,q] of [['main',a],['unbounded',b],['no_guard',c],['wide',f]]){hist[name]??=Array(9).fill(0);hist[name][q[0]]++;}
  different+=+(a[0]!==b[0]&&a[0]!==c[0]&&a[0]!==f[0]);reverse+=+(a[0]!==route(w.slice().reverse())[0]); for(const [i,z] of [b,c,f].entries())diffs[i]+=+(a[0]!==z[0]);
  const d=route(w.map(x=>((x&1)<<1)|((x&2)>>1)));swap+=+(a[0]!==d[0]||a[1]!==-d[1]||a[2]!==d[2]||a[3]!==d[3]);
  const k=w.slice().sort().join(''),p=seen.get(k)??[];
  p[+(a[0]>0)]??={word:w.join(''),token:a};seen.set(k,p);
  if(!witness&&p[0]&&p[1])witness=p;
 }
 if(swap||!witness)throw Error('control');
 return {words:4**W,hist,witness,different,diffs,reverse,swap};
}


console.log(JSON.stringify(audit(),null,2));
