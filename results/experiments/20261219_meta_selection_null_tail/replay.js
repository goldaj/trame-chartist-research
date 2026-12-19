function tail(n,t){
 let logChoose=0;
 for(let j=1;j<=t;j++)logChoose+=Math.log(n-j+1)-Math.log(j);
 let term=Math.exp(logChoose-n*Math.LN2), sum=term;
 for(let i=t;i<n;i++){term*=(n-i)/(i+1);sum+=term;}
 return sum;
}
function replay(){
 if(tail(2,2)!==0.25)throw Error('n=2');
 const ks=[1,20,100,1000];
 return [100,364,8760].map(n=>{
   const t=Math.floor((3*n+4)/5),p=tail(n,t);
   const v=ks.map(k=>-Math.expm1(k*Math.log1p(-p)));
   if(Math.abs(p-v[0])>p*1e-14||v.some((x,i)=>i>0&&x<v[i-1]))throw Error('invariant');
   return {n,t,p,v};
 });
}
console.log(JSON.stringify(replay(),null,2));
