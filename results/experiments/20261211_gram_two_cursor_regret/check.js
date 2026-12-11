const W=8, INF=100;
function route(w, tie=0){
 let f=Array(16).fill(INF);f[3]=0;let a=0,b=3,g=0,n=0,threshold=0,lag=0,seen=0,tieCount=0,cost=0,alt=0,p=0,q=3,rank=0;
 for(let i=0;i<w.length;i++){
   const k=i+1,x=w[i],next=Array(16).fill(INF);
   for(let j=0;j<16;j++){
     const l=j>>2,r=j&3,y=f[j],s=Math.abs(l-x),t=Math.abs(r-x);
     next[4*x+r]=Math.min(next[4*x+r],y+s);
     next[4*l+x]=Math.min(next[4*l+x],y+t);
   }f=next;
   if(i&1){alt+=Math.abs(q-x);q=x;}else{alt+=Math.abs(p-x);p=x;}
   const l=Math.abs(a-x),r=Math.abs(b-x);tieCount+=+(l===r);
   if(l<r||(l===r&&tie===0)){g+=l;a=x;}else{g+=r;b=x;}
   const best=Math.min(...f);if(k<3)continue;
   if(!threshold&&g>best)threshold=k;
   if(!rank&&alt>best)rank=k;
   if(seen&&!n&&g>best){n=k;lag=k-seen;cost=g-best;}
   if(!seen&&g===best&&best>0)seen=k;
 }
 return {n,threshold,rank,lag,seen,cost,tieCount};
}
function audit(){
 let counts=Array(W+1).fill(0),reversal=0,ung=0,ties=0,alt=0,witness=null,seen=new Map(),fixed=0;
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=route(w);
   counts[q.n]++;reversal+=+(q.n!==route(w.slice().reverse()).n);
   ung+=+(q.n!==q.threshold);alt+=+(q.n!==q.rank);ties+=+(q.n!==route(w,1).n);
   const k=w.slice().sort((x,y)=>x-y).join(''),p=seen.get(k)??[];
   p[+(q.n>0)]??={w:w.join(''),...q};seen.set(k,p);
   if(!witness&&p[0]&&p[1])witness=p;
 }return {counts,reversal,ung,ties,alt,witness};
}
console.log(JSON.stringify(audit(),null,2));
