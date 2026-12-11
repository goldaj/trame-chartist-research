function run(){
function bounds(x,y,n){
 let mean=0,loose=0,rad=0;
 for(let i=1;i<n;i++){
  mean+=x[i]*(y[i]-y[i-1]);
  loose+=(y[i]===0)+(y[i-1]===0);
 }
 for(let j=0;j<n;j++)if(y[j]===0){
  const c=(j?x[j]:0)-(j+1<n?x[j+1]:0);rad+=Math.abs(c);
 }
 return {mean,loose,rad};
}

let checked=0,closures=0,activeAtClose=0,telescope=0,noInternal=0,lateEarliest=0;
function brute(x,y,n){
 const a=y.slice(0,n);let lo=99,hi=-99;
 function rec(j){
  if(j===n){let s=0;for(let i=1;i<n;i++)s+=x[i]*(a[i]-a[i-1]);lo=Math.min(lo,s);hi=Math.max(hi,s);return;}
  if(a[j])rec(j+1);else{a[j]=-1;rec(j+1);a[j]=1;rec(j+1);a[j]=0;}
 }
 rec(0);return [lo,hi];
}
for(let u=0;u<6**7;u++){
 let v=u,x=[],y=[],k=0;
 for(let i=0;i<7;i++){const j=v%6;v=Math.floor(v/6);x.push(j>=3?1:-1);y.push((j%3)-1);}
 let prev=bounds(x,y,3);
 for(let n=4;n<=7;n++){
  const q=bounds(x,y,n),[lo,hi]=brute(x,y,n);checked++;
  if(lo!==q.mean-q.rad||hi!==q.mean+q.rad)throw Error('coupling');
  if(!k&&Math.abs(prev.mean)<=prev.rad&&Math.abs(q.mean)>q.rad&&Math.abs(q.mean)<=q.loose){
   k=n;closures++;
   const has=y.slice(1,n-1).some((z,i)=>z===0&&x[i+1]!==x[i+2]);
   const same=x.slice(1,n).every(z=>z===x[1]);
   activeAtClose+=has;telescope+=same;noInternal+=!has&&!same;
  }
  prev=q;
 }
}
return {checked,closures,activeAtClose,telescope,noInternal};
}
console.log(JSON.stringify(run()));
