function run(){
 const m=[1,3,4],g=[0],W=8;
 for(let n=1;n<=64;n++){
  const s=new Set(m.filter(q=>q<=n).map(q=>g[n-q]));
  let x=0;while(s.has(x))x++;g.push(x);
 }
 const cache=new Map();
 function win(a,b,c){
  const k=(a*13+b)*13+c;
  if(cache.has(k))return cache.get(k);
  let u=false;
  for(const z of m)if((a>=z&&!win(a-z,b,c))||(b>=z&&!win(a,b-z,c))||(c>=z&&!win(a,b,c-z))){u=true;break;}
  cache.set(k,u);return u;
 }
 for(let a=0;a<=12;a++)for(let b=0;b<=12;b++)for(let c=0;c<=12;c++)
  if(win(a,b,c)!==Boolean(g[a]^g[b]^g[c]))throw Error('direct mismatch');
 for(let n=0;n+7<g.length;n++)if(g[n+7]!==g[n])throw Error('period');
 let matched=0,parityOnly=0,mainOnly=0,main=0,pc=0;
 for(let i=0;i<4**W;i++){
  const h=[0,0,0];let prev=false,p=0,k=0,pPrev=false;
  for(let n=1;n<=W;n++){
   h[(n-1)%3]+=1+((i>>(2*(n-1)))&3);
   const v=h.reduce((a,b)=>a+b),x=win(...h),wt=g[v]>0,pooledParity=Boolean(v&1);
   if(n>=4&&!k&&prev&&!x&&wt)k=n;
   if(n>=4&&!p&&pPrev&&!x&&pooledParity)p=n;
   prev=x&&wt;pPrev=x&&pooledParity;
  }
  main+=k>0;pc+=p>0;matched+=k>0&&k===p;parityOnly+=p>0&&p!==k;mainOnly+=k>0&&p!==k;
 }
 return {exactStates:cache.size,period:g.slice(0,7),main,pc,matched,parityOnly,mainOnly};
}
console.log(JSON.stringify(run()));
