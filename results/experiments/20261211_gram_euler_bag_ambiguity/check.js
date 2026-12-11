const W=8;
function outcome(w,n){
 const a=new Uint8Array(n*n);
 for(let i=1;i<w.length;i++)a[w[i-1]*n+w[i]]++;
 let branching=false;
 for(let i=0;i<n;i++)branching||=a.slice(i*n,(i+1)*n).filter(x=>x>0).length>1;
 if(!branching)return [1,0];
 function count(x,r){
  if(!r)return 1;
  let m=0;
  for(let y=0;y<n;y++)if(a[x*n+y]){a[x*n+y]--;m+=count(y,r-1);a[x*n+y]++;if(m>=2)return 2;}
  return m;
 }
 return [count(w[0],w.length-1),1];
}
function route(w,mode='main'){
 let seen=0;
 for(let t=3;t<=w.length;t++){
  const p=w.slice(0,t),[x,b]=outcome(p,4);
  const closed=mode==='branch'?b===1:x===2&&(mode==='fine'||outcome(p.map(q=>q>>1),2)[0]===1);
  if(seen&&closed)return [t,t-seen,p.at(-1),x];
  if(x===1)seen=t;
 }
 return [0,0,0,0];
}
function audit(){
 const hist={},seen=new Map();let witness=null,different=0,reverse=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),a=route(w),b=route(w,'branch'),c=route(w,'fine');
  for(const [name,q] of [['main',a],['branch',b],['fine',c]]){hist[name]??=Array(9).fill(0);hist[name][q[0]]++;}
  different+=+(a[0]>0&&a[0]!==b[0]&&a[0]!==c[0]);reverse+=+(a[0]!==route(w.slice().reverse())[0]);
  const k=w.slice().sort().join(''),p=seen.get(k)??[];
  p[+(a[0]>0)]??={word:w.join(''),token:a};seen.set(k,p);
  if(!witness&&p[0]&&p[1])witness=p;
 }
 if(!witness)throw Error('control');
 return {words:4**W,hist,witness,different,reverse};
}
console.log(JSON.stringify(audit(),null,2));
