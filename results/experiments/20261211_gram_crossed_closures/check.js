const W=8;
function route(w){
 let n=0,app=0,ung=0,end=0,lag=0,firstConflict=0;
 const a=[0,0],stack=[];
 for(let i=0;i<w.length;i++){
   const k=i+1,x=w[i],kind=+(x===0||x===3),op=x>=2;
   if(op){a[kind]++;if(!firstConflict)stack.push(kind);}
   else{if(a[kind]===0)break;a[kind]--;
     if(!firstConflict){if(stack.at(-1)!==kind)firstConflict=k;else stack.pop();}}
   if(a[0]||a[1])continue;
   if(!end)end=k;
   if(firstConflict&&!ung){ung=k;if(app){n=k;lag=k-app;}}
   if(!app&&!firstConflict)app=k;
 }
 return {n,app,ung,end,lag,firstConflict};
}
function audit(){
 let counts=Array(W+1).fill(0),reversal=0,ung=0,balanced=0,witness=null,seen=new Map(),lenAge={};
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=route(w);
   counts[q.n]++;reversal+=+(q.n!==route(w.slice().reverse().map(x=>3-x)).n);
   ung+=+(q.n!==q.ung);balanced+=+(q.n!==q.end);
   if(q.n)lenAge[[q.n,q.lag]]=(lenAge[[q.n,q.lag]]||0)+1;
   const k=w.slice().sort((x,y)=>x-y).join(''),p=seen.get(k)??[];
   p[+(q.n>0)]??={w:w.join(''),...q};seen.set(k,p);
   if(!witness&&p[0]&&p[1])witness=p;
 }return {counts,reversal,ung,balanced,witness,lenAge};
}
console.log(JSON.stringify(audit(),null,2));
