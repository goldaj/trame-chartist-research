const W=8;
function part(s){
 let i=0,out=[];
 while(i<s.length){
  let j=i+1,k=i;
  while(j<s.length&&s[k]<=s[j]){k=s[k]<s[j]?i:k+1;j++;}
  while(i<=k){i+=j-k;out.push(i);}
 }
 return out;
}
function route(w,mode='main'){
 let last=0;
 let prevA=part(w.slice(0,2)),prevB=part(w.slice(0,2).map(x=>x>>1));
 for(let t=3;t<=w.length;t++){
  const p=w.slice(0,t),a=part(p),b=part(p.map(x=>mode==='amp'?+(x===0||x===3):x>>1));
  if(t===3&&mode==='amp')prevB=part(w.slice(0,2).map(x=>+(x===0||x===3)));
  const u=a.length-prevA.length,v=b.length-prevB.length;
  const hit=mode==='disagree'?u!==v:u*v<0;
  if((mode==='unconditional'||last)&&hit)return [t,u,v,last?t-last:0];
  if(a.length===b.length&&a.every((x,j)=>x===b[j]))last=t;
  prevA=a;prevB=b;
 }
 return [0,0,0,0];
}
function audit(){
 const hist={},seen=new Map();let witness=null,different=0,reverse=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),a=route(w),b=route(w,'amp'),c=route(w,'disagree'),f=route(w,'unconditional');
  for(const [name,q] of [['main',a],['amp',b],['disagree',c],['unconditional',f]]){hist[name]??=Array(9).fill(0);hist[name][q[0]]++;}
  different+=+(a[0]>0&&a[0]!==b[0]&&a[0]!==c[0]);reverse+=+(a[0]!==route(w.slice().reverse())[0]);
  const k=w.slice().sort().join(''),p=seen.get(k)??[];
  p[+(a[0]>0)]??={word:w.join(''),token:a};seen.set(k,p);
  if(!witness&&p[0]&&p[1])witness=p;
 }
 return {words:4**W,hist,witness,different,reverse};
}
console.log(JSON.stringify(audit(),null,2));
