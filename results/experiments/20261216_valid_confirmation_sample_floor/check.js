const assert=require('node:assert/strict');
function dist(n,p) {
 const a=new Float64Array(n+1),m=Math.floor((n+1)*p);
 a[m]=1;
 for(let k=m;k>0;k--)a[k-1]=a[k]*k/(n-k+1)*(1-p)/p;
 for(let k=m;k<n;k++)a[k+1]=a[k]*(n-k)/(k+1)*p/(1-p);
 let sum=0;for(let j=0;j<=n;j++)sum+=a[j];
 for(let j=0;j<=n;j++)a[j]/=sum;
 return a;
}
function tail(a,k) {let q=0;for(let j=k;j<a.length;j++)q+=a[j];return q;}
function crit(n) {
 const a=dist(n,.60);
 assert(Math.abs(tail(a,0)-1)<1e-10);
 let s=0;
 for(let k=n;k>=0;k--){
  const q=s+a[k];
  assert(q>=s);
  if(q>.05){
   assert(s<=.05&&q>.05);
   return {k:k+1,size:s,below:q};
  }
  s=q;
 }
 throw Error('no cutoff');
}
const ps=[.60,.61,.62,.65,.70];
const table=(n)=>{
 const {k,size,below}=crit(n);
 return {n,k,minimum_observed:k/n,size,below,
    power:Object.fromEntries(ps.map(p=>[p,tail(dist(n,p),k)]))};
};
const history=[56,274,365,1367].map(table);
const first80={};
for(let n=20;n<=30000;n+=20){
 const {k}=crit(n);
 for(const p of ps.slice(1)){
  if(p in first80)continue;
  const pow=tail(dist(n,p),k);
  if(pow>=.8)first80[p]={n,k,pow,previous20:n>20?tail(dist(n-20,p),crit(n-20).k):null};
 }
 if(Object.keys(first80).length===ps.length-1)break;
}
assert(Object.keys(first80).length===ps.length-1);
console.log(JSON.stringify({history,first80},null,2));
