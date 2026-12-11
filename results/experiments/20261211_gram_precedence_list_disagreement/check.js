const W=8;
function route(w){
 const l=[],h=[0,0,0,0];
 let n=0,app=0,ung=0,opp=0,count=0,lag=0,last=null;
 for(let i=0;i<w.length;i++){
   const k=i+1,x=w[i],p=l.indexOf(x);h[x]++;
   if(p<0)l.push(x);else if(p>0)[l[p-1],l[p]]=[l[p],l[p-1]];
   if(l.length<3||(!l.some(z=>z<2)||!l.some(z=>z>=2)))continue;
   const a=x>>1,b=l[0]>>1,c=h[2]+h[3]-h[0]-h[1];
   if(c&&(c>0)!==!!a&&!count)count=k;
   if(a!==b){if(!ung)ung=k;if(app&&!n){n=k;lag=k-app;last={a,b,head:l[0],pos:p};}}
   else if(!app)app=k;
 }
 return {n,app,ung,count,lag,last};
}
function audit(){
 let counts=Array(W+1).fill(0),reversal=0,ung=0,count=0,witness=null,seen=new Map(),unseen=0;
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=route(w);
   counts[q.n]++;reversal+=+(q.n!==route(w.slice().reverse()).n);
   ung+=+(q.n!==q.ung);count+=+(q.n!==q.count);
   unseen+=+(q.n>0&&q.last.pos<0);
   const k=w.slice().sort((x,y)=>x-y).join(''),p=seen.get(k)??[];
   p[+(q.n>0)]??={w:w.join(''),...q};seen.set(k,p);
   if(!witness&&p[0]&&p[1])witness=p;
 }return {counts,reversal,ung,count,witness,unseen};
}
console.log(JSON.stringify(audit(),null,2));
