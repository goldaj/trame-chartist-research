const W=8,ALPH=[-2,-1,1,2];
function route(w,linear=false){
 const path=[0],eff=[0];let loc=0,total=0,n=0,app=0,ung=0,loop=0,displ=0,last=null;
 for(let i=0;i<w.length;i++){
    const k=i+1,x=ALPH[w[i]],weight=linear?x:x*Math.abs(x);
    loc+=x;total+=weight;const j=path.indexOf(loc);
    if(j>=0){path.length=j+1;eff.length=j+1;if(!loop)loop=k;}
    else{path.push(loc);eff.push(eff.at(-1)+weight);}
    const remain=eff.at(-1);
    if(total*remain>0&&k>=2&&!app)app=k;
    if(total*loc<0&&!displ)displ=k;
    if(total*remain<0&&loop){
      if(!ung)ung=k;
      if(app&&!n){n=k;last={loc,total,remain,app,loop,removed:k-path.length+1};}
    }
 }
 return {n,app,ung,loop,displ,last};
}
function other(w){
 let loc=0,total=0,ind=0,totalErased=0,prior=0,firstOpp=0,same=0,front=0,steps=[];
 const points=[0],cost=[0];let discrepancy=null,pos=0;
 for(let i=0;i<w.length;i++){
   const k=i+1,x=ALPH[w[i]],v=x*Math.abs(x);loc+=x;total+=v;
   if(points.includes(loc)){
     const j=points.indexOf(loc),drop=cost.at(-1)+v-cost[j];
     points.length=j+1;cost.length=j+1;totalErased+=drop;
     if(!firstOpp&&prior&&drop*prior<0){firstOpp=k;steps.push(drop);}
     if(drop&&!prior){prior=drop;steps.push(drop);}
   }else{points.push(loc);cost.push(cost.at(-1)+v);}
   const rem=cost.at(-1);
   if(Math.sign(rem)!==Math.sign(loc))discrepancy??={prefix:w.slice(0,k),rem,loc};
   if(k>=2&&Math.sign(rem)===Math.sign(total)&&rem) same=k;
   if(!front&&total*loc<0)front=k;
   pos+=+(Math.abs(totalErased)%2!==0);
 }
 return {firstOpp,front,discrepancy,pos,steps};
}
function audit(){
 let n=0,r=0,d=0,un=0,odd=0,counts=Array(W+1).fill(0),extWitness=null,variant=null;
 for(let i=0;i<4**W;i++){
   const w=Array.from({length:W},(_,j)=>(i>>2*j)&3),p=other(w),q=route(w);
   n++;r+=+(p.front!==q.n);d+=+(p.discrepancy!==null);odd+=p.pos;
   counts[p.firstOpp]++;un+=+(p.firstOpp!==q.n);
   if(p.firstOpp)variant??={w:w.join(''),...p,old:q.n};
 }
 for(let i=0;i<4**10;i++){
    const w=Array.from({length:10},(_,j)=>(i>>2*j)&3),p=other(w);
    if(p.discrepancy){extWitness=p.discrepancy;break;}
 }
 return {n,r,d,odd,counts,un,extWitness,variant};
}
console.log(JSON.stringify(audit(),null,2));
