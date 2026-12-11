const W=8,ALPH=[-2,-1,1,2], R=[[1,2],[3,4],[7,8]];
function route(w){
 let n=0,app=0,ung=0,split=0,lag=0,values=null,x=[0,0,0];
 for(let i=0;i<w.length;i++){
   const k=i+1,u=ALPH[w[i]];x=x.map((p,j)=>R[j][0]*p+u*R[j][1]**i);
   if(k<3)continue;
   const [f,m,l]=x.map(Math.sign);
   if(f&&l&&f!==l&&!split)split=k;
   if(f&&m&&f===l&&m===-f){
     if(!ung)ung=k;
     if(!n&&app){n=k;lag=k-app;values=x;}
   }
   if(!app&&f&&f===m&&m===l)app=k;
 }
 return {n,app,ung,split,lag,values};
}
function audit(){
 let counts=Array(W+1).fill(0),reversal=0,ung=0,anySplit=0,witness=null,seen=new Map();
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=route(w);
   counts[q.n]++;reversal+=+(q.n!==route(w.slice().reverse()).n);
   ung+=+(q.n!==q.ung);anySplit+=+(q.n!==q.split);
   const k=w.slice().sort((x,y)=>x-y).join(''),p=seen.get(k)??[];
   p[+(q.n>0)]??={w:w.join(''),...q};seen.set(k,p);
   if(!witness&&p[0]&&p[1])witness=p;
 }return {counts,reversal,ung,anySplit,witness};
}
console.log(JSON.stringify(audit(),null,2));
