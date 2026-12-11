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
function small(w,tie=0) {
 let last=w[0],x=w[0],best=[Math.abs(3-x),INF,INF,Math.abs(x)];
 let a=0,b=3,d=0,f=0,seen=0,n=0,gap=0,nt=0,lag=0;
 if(x<=1){d+=x;a=x;}else{d+=3-x;b=x;}
 for(let i=1;i<w.length;i++){
   const k=i+1;x=w[i];
   const p=best.map(y=>y+Math.abs(last-x));
   p[last]=Math.min(p[last],...best.map((y,j)=>y+Math.abs(j-x)));
   best=p;last=x;
   const la=Math.abs(a-x),lb=Math.abs(b-x);nt+=+(la===lb);
   if(la<lb||(la===lb&&tie===0)){d+=la;a=x;}else{d+=lb;b=x;}
   const b0=Math.min(...best);if(k<3)continue;
   if(d===b0&&b0>0&&!seen)seen=k;
   if(d>b0&&seen&&!n){n=k;gap=d-b0;f=nt;lag=k-seen;}
 }
 return {n,gap,f,lag};
}
function audit(){
 let dif=0,mirror=0,nt=0,agree=0,only=0,offset=0,witness=null,counts={};
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=route(w),p=small(w),u=small(w,1);
   dif+=+(q.n!==p.n||q.cost!==p.gap||q.lag!==p.lag);
   mirror+=+(u.n!==small(w.map(x=>3-x)).n);
   nt+=+(p.n>0&&p.f===0);agree+=+(p.n>0&&p.n===u.n);
   only+=+(p.n>0&&!u.n); offset+=+(p.n>0&&u.n>0&&p.n!==u.n);
   if(p.n>0)counts[p.gap]=(counts[p.gap]??0)+1;
   if(p.n>0&&p.f===0)witness??={w:w.join(''),...p};
 }return {dif,mirror,nt,agree,only,offset,counts,witness};
}
console.log(JSON.stringify(audit(),null,2));
