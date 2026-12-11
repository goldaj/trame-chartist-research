const W=8;
function part(w,loss,upper=false){
 const z=[],estimate=x=>loss===2?x.reduce((p,q)=>p+q,0)/x.length:x.slice().sort((p,q)=>p-q)[Math.floor((x.length-(upper?0:1))/2)];
 for(const x of w){
  z.push([x]);while(z.length>=2&&estimate(z.at(-2))>estimate(z.at(-1))){const y=z.pop();z.at(-1).push(...y);}
 }
 let p=0;return z.map(b=>p+=b.length);
}
function route(w,mode='main'){
 let seen=0;
 for(let t=3;t<=w.length;t++){
  const p=w.slice(0,t),a=part(p,2),b=part(p,1,mode==='upper'),diff=a.length!==b.length||a.some((x,i)=>x!==b[i]);
  if((seen||mode==='no_guard')&&diff&&(mode==='any'||a.length===b.length)){
   const wrong=a.filter(x=>!b.includes(x)).length;
   return [t,wrong,a.length,seen?t-seen:0];
  }
  if(!diff)seen=t;
 }
 return [0,0,0,0];
}
function audit(){
 const hist={},seen=new Map();let witness=null,different=0,reverse=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),a=route(w),b=route(w,'upper'),c=route(w,'any'),f=route(w,'no_guard');
  for(const [name,q] of [['main',a],['upper',b],['any',c],['no_guard',f]]){hist[name]??=Array(9).fill(0);hist[name][q[0]]++;}
  different+=+(a[0]>0&&a[0]!==b[0]&&a[0]!==c[0]);reverse+=+(a[0]!==route(w.slice().reverse())[0]);
  const k=w.slice().sort().join(''),p=seen.get(k)??[];
  p[+(a[0]>0)]??={word:w.join(''),token:a};seen.set(k,p);
  if(!witness&&p[0]&&p[1])witness=p;
 }
 if(!witness)throw Error('control');
 return {words:4**W,hist,witness,different,reverse};
}
console.log(JSON.stringify(audit(),null,2));
