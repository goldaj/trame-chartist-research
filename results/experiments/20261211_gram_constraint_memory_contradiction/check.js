const W=8,ALPH=[-2,-1,1,2],CYC=[[0,3],[1,4],[2,5],[0,1,2],[3,4,5]];
function cert(w){
 let lo=0,which=0;
 for(let j=0;j<CYC.length;j++){
  const r=CYC[j].reduce((x,k)=>x+w[k],0);
  if(r<lo){lo=r;which=j+1;}
 }
 return [lo,which];
}
function route(w,mode='main'){
 const tight=Array(6).fill(Infinity),recent=tight.slice();let prev=0;
 for(let i=0;i<w.length;i++){
  const t=i+1,k=i%6,d=ALPH[w[i]];tight[k]=Math.min(tight[k],d);recent[k]=d;
  const [a,p]=cert(tight),[b]=cert(recent);
  if(mode==='recent'&&b<0)return [t,-b,0,0];
  if(mode==='historic'&&a<0)return [t,-a,p,0];
  if(t>=7&&prev&&a<0&&b===0)return [t,-a,p,t-prev];
  if(a<0&&b<0)prev=t;
 }
 return [0,0,0,0];
}
function audit(){
 const hist={},seen=new Map();let witness=null,different=0,reverse=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),a=route(w),b=route(w,'recent'),c=route(w,'historic');
  for(const [name,q] of [['main',a],['recent',b],['historic',c]]){hist[name]??=Array(9).fill(0);hist[name][q[0]]++;}
  different+=+(a[0]>0&&a[0]!==b[0]&&a[0]!==c[0]);reverse+=+(a[0]!==route(w.slice().reverse())[0]);
  const k=w.slice().sort().join(''),p=seen.get(k)??[];
  p[+(a[0]>0)]??={word:w.join(''),token:a};seen.set(k,p);
  if(!witness&&p[0]&&p[1])witness=p;
 }
 if(!different||!witness)throw Error('control');
 return {words:4**W,hist,witness,different,reverse};
}

console.log(JSON.stringify(audit(),null,2));
