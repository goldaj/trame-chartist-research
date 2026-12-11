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
const EDGES=[[0,1],[1,2],[2,0],[1,0],[2,1],[0,2]];
function impossible(edges){
 let q=[0,0,0];
 for(let i=0;i<3;i++){
  const n=q.slice();
  for(let j=0;j<EDGES.length;j++){
   const [u,v]=EDGES[j];n[v]=Math.min(n[v],q[u]+edges[j]);
  }
  if(n.every((x,j)=>x===q[j]))return false;
  q=n;
 }
 return true;
}
function test(){
 let checked=0,alias=0,unguardedDifferent=0,closed=0,age1=0,recentRecoveries=0,extra7=0,extra8=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),tight=Array(6).fill(Infinity),recent=tight.slice();
  const a=route(w);let g=0,u=0,prev;
  for(let i=0;i<W;i++){
   const t=i+1,k=i%6,d=ALPH[w[i]];tight[k]=Math.min(tight[k],d);recent[k]=d;
   const h=impossible(tight),r=impossible(recent);
   if(h!==(cert(tight)[0]<0)||r!==(cert(recent)[0]<0))throw Error('bf');
   checked+=2;
   if(t>=7&&!r&&prev)g||=t;
   if(t>=7&&!r&&h)u||=t;
   prev=r;
  }
  alias+=+(a[0]===g);recentRecoveries+=+(g>0);closed+=+(a[0]>0);age1+=+(a[0]>0&&a[3]===1);
  unguardedDifferent+=+(u!==a[0]);extra7+=+(u!==a[0]&&u===7);extra8+=+(u!==a[0]&&u===8);
 }
 if(alias!==4**W||age1!==closed)throw Error('alias');
 return {words:4**W,checked,alias,unguardedDifferent,extra7,extra8,closed,age1,recentRecoveries};
}
console.log(JSON.stringify(test(),null,2));
