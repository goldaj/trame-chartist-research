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
function audit(){
 let counts=Array(W+1).fill(0),reversal=0,ung=0,displ=0,linear=0,witness=null,seen=new Map(),zeroNet=0;
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=route(w);
   counts[q.n]++;reversal+=+(q.n!==route(w.slice().reverse()).n);
   ung+=+(q.n!==q.ung);displ+=+(q.n!==q.displ);linear+=+(route(w,true).n>0);
   zeroNet+=+(q.n>0&&q.last.loc===0);
   const k=w.slice().sort((x,y)=>x-y).join(''),p=seen.get(k)??[];
   p[+(q.n>0)]??={w:w.join(''),...q};seen.set(k,p);
   if(!witness&&p[0]&&p[1])witness=p;
 }return {counts,reversal,ung,displ,linear,witness,zeroNet};
}
console.log(JSON.stringify(audit(),null,2));
