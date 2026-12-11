const W=8;
function tree(w,last){
 let ds=Array(w.length).fill(0);
 function visit(l,r,d){
  if(l>=r)return;
  let k=l;
  for(let j=l+1;j<r;j++)if(w[j]>w[k]||(last&&w[j]===w[k]))k=j;
  ds[k]=d;visit(l,k,d+1);visit(k+1,r,d+1);
 }
 visit(0,w.length,0);
 return [ds.reduce((a,b)=>a+b),ds.reduce((a,b,i)=>a+b*w[i],0),ds];
}
function route(w,mode='main'){
 let seen=0;
 for(let t=3;t<=w.length;t++){
  const p=w.slice(0,t),a=tree(p,false),b=tree(p,true);
  const diverse=a[2].some((x,i)=>x!==b[2][i]),gap=a[1]-b[1],eq=a[0]===b[0];
  const hit=mode==='shape'?diverse:mode==='noguard'?eq&&gap!==0:mode==='weight'?gap!==0:eq&&gap!==0;
  if((mode==='noguard'||seen)&&hit)return [t,gap,Math.abs(a[0]-b[0]),seen?t-seen:0];
  if(!diverse)seen=t;
 }
 return [0,0,0,0];
}
function audit(){
 const hist={},seen=new Map();let witness=null,different=0,reverse=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),a=route(w),b=route(w,'shape'),c=route(w,'weight'),f=route(w,'noguard');
  for(const [name,q] of [['main',a],['shape',b],['weight',c],['noguard',f]]){hist[name]??=Array(9).fill(0);hist[name][q[0]]++;}
  different+=+(a[0]>0&&a[0]!==b[0]&&a[0]!==c[0]);reverse+=+(a[0]!==route(w.slice().reverse())[0]);
  const k=w.slice().sort().join(''),p=seen.get(k)??[];
  p[+(a[0]>0)]??={word:w.join(''),token:a};seen.set(k,p);
  if(!witness&&p[0]&&p[1])witness=p;
 }
 if(!witness)throw Error('control');
 return {words:4**W,hist,witness,different,reverse};
}
console.log(JSON.stringify(audit(),null,2));
