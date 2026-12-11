const H=[];
for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i!==j){const q=[1,1,1,1];q[i]=2;q[j]=0;H.push(q);}
for(let i=0;i<4;i++){const q=[0,0,0,0];q[i]=4;H.push(q);}
const T=H.map(h=>[h[0],h[0]+h[1],h[0]+h[1]+h[2]]);
const norm=x=>x.reduce((p,q)=>p+Math.abs(q),0);
function route(w,mode='main'){
 const a=T[w[0]],b=T[w[1]],d=b.map((v,i)=>v-a[i]),L=norm(d);
 if(!L)return [0,0,0,0];
 for(let i=2;i<4;i++){
  const z=T[w[i]],x=z.map((v,j)=>v-a[j]),y=b.map((v,j)=>v-z[j]),n=norm(x),m=norm(y);
  if(!n||!m)continue;
  const det=Math.abs(d[0]*x[1]-d[1]*x[0])+Math.abs(d[0]*x[2]-d[2]*x[0])+Math.abs(d[1]*x[2]-d[2]*x[1]);
  const excess=n+m-L,mean=x.reduce((p,q)=>p+q,0),bet=d.reduce((p,q)=>p+q,0);
  const close=mode==='linear'?(!excess&&!det):mode==='geo'?(!excess):mode==='mean'?(mean>Math.min(0,bet)&&mean<Math.max(0,bet)):(!excess&&det>0);
  if(close)return [i+1,det,n,m];
 }
 return [0,0,0,0];
}
function audit(){
 const hist={},seen=new Map();let witness=null,different=0,reverse=0;
 for(let id=0;id<16**4;id++){
  const w=Array.from({length:4},(_,i)=>(id>>4*i)&15),a=route(w),b=route(w,'geo'),c=route(w,'mean'),f=route(w,'linear');
  for(const [name,q] of [['main',a],['geo',b],['mean',c],['linear',f]]){hist[name]??=Array(5).fill(0);hist[name][q[0]]++;}
  different+=+(a[0]>0&&a[0]!==c[0]&&a[0]!==f[0]);reverse+=+(a[0]!==route(w.slice().reverse())[0]);
  const k=w.slice().sort((x,y)=>x-y).join(','),p=seen.get(k)??[];
  p[+(a[0]>0)]??={word:w,token:a};seen.set(k,p);
  if(!witness&&p[0]&&p[1])witness=p;
 }
 if(!witness)throw Error('control');
 return {words:16**4,hist,witness,different,reverse};
}
console.log(JSON.stringify(audit(),null,2));
