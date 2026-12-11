const H=[];
for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i!==j){const q=[1,1,1,1];q[i]=2;q[j]=0;H.push(q);}
for(let i=0;i<4;i++){const q=[0,0,0,0];q[i]=4;H.push(q);}
function tail(h){return [h[1]+h[2]+h[3],h[2]+h[3],h[3]];}
function route(ids,mode='main'){
 let h=H[ids[0]],v=tail(h),known=0,startSign=0;
 for(let i=1;i<ids.length;i++){
  const t=i+1,c=tail(H[ids[i]]),d=v.map((x,j)=>c[j]-x),pos=d.some(x=>x>0),neg=d.some(x=>x<0);
  const a=pos&&neg,sg=pos===neg?0:pos?1:-1,m=Math.sign(d[1]),s=Math.sign(d.reduce((a,b)=>a+b,0));
  const closure=mode==='middle'?m*startSign<0:mode==='mean'?s*startSign<0:a;
  if(t>=3&&(mode==='no_guard'||known)&&closure)return [t,Math.max(...d),-Math.min(...d),known?t-known:0];
  if(sg){known=t;startSign=sg;}
 }
 return [0,0,0,0];
}
function audit(){
 const hist={},seen=new Map();let witness=null,different=0,reverse=0;
 for(let id=0;id<16**4;id++){
  const w=Array.from({length:4},(_,i)=>(id>>4*i)&15),a=route(w),b=route(w,'middle'),c=route(w,'mean'),f=route(w,'no_guard');
  for(const [name,q] of [['main',a],['middle',b],['mean',c],['no_guard',f]]){hist[name]??=Array(5).fill(0);hist[name][q[0]]++;}
  different+=+(a[0]>0&&a[0]!==b[0]&&a[0]!==c[0]);reverse+=+(a[0]!==route(w.slice().reverse())[0]);
  const k=w.slice().sort((x,y)=>x-y).join(','),p=seen.get(k)??[];
  p[+(a[0]>0)]??={word:w,token:a};seen.set(k,p);
  if(!witness&&p[0]&&p[1])witness=p;
 }
 if(!different||!witness)throw Error('control');
 return {words:16**4,hist,witness,different,reverse};
}

console.log(JSON.stringify(audit(),null,2));
