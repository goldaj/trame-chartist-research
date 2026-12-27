function run(){
function assert(x,m){if(!x)throw Error(m)}
function rng(seed){let s=seed>>>0||1;return()=>{s^=s<<13;s^=s>>>17;s^=s<<5;return(s>>>0)/4294967296}}
const menu=[16,128,1024], p=.55;
// Conditional on the common vector, candidate count is a sum of independent binomials.
function binomial(n,p,r){if(p===0)return()=>0;if(p===1)return()=>n;
const a=new Float64Array(n+1),m=Math.floor((n+1)*p);a[m]=1;
for(let k=m;k>0;k--)a[k-1]=a[k]*k/(n-k+1)*(1-p)/p;
for(let k=m;k<n;k++)a[k+1]=a[k]*(n-k)/(k+1)*p/(1-p);
for(let k=1;k<=n;k++)a[k]+=a[k-1];
return()=>{let x=r()*a[n],lo=0,hi=n;while(lo<hi){let mid=(lo+hi)>>1;if(a[mid]>x)hi=mid;else lo=mid+1}return lo}}

assert(([1,0,1,1].filter((v,i)=>i%2===0&&v).length/2+[1,0,1,1].filter((v,i)=>i%2===1&&v).length/2)/2===.75,"BA parity");
function simulate(n,rho,s){
 const r=rng(20261227+1009*s+17*n+Math.round(rho*100)*7919), tr=new Uint8Array(n),te=new Uint8Array(n);
 let commonTr=0,commonTe=0;
 for(let i=0;i<n;i++){tr[i]=+(r()<p);te[i]=+(r()<p);commonTr+=tr[i];commonTe+=te[i]}
 let count=new Uint32Array(1024),first=new Uint8Array(n),s0=0,s1=0,s01=0;
 const tr1=binomial(commonTr,rho+(1-rho)*p,r),tr0=binomial(n-commonTr,(1-rho)*p,r);
for(let j=0;j<2;j++){let v=0;for(let i=0;i<n;i++){const c=r()<rho?tr[i]:+(r()<p);v+=c;if(j===0)first[i]=c;if(j===1){s0+=first[i];s1+=c;s01+=first[i]*c}}count[j]=v}
 for(let j=2;j<1024;j++)count[j]=tr1()+tr0();
 let corr=(s01/n-s0*s1/n/n)/Math.sqrt((s0/n)*(1-s0/n)*(s1/n)*(1-s1/n));
 let winners=menu.map(k=>{let best=0;for(let j=1;j<k;j++)if(count[j]>count[best])best=j;return best});
 const te1=binomial(commonTe,rho+(1-rho)*p,r),te0=binomial(n-commonTe,(1-rho)*p,r);const test=new Map();for(let j of new Set([0,...winners]))test.set(j,te1()+te0());
 return {commonTr:commonTr/n,commonTe:commonTe/n,candidateTr:count[0]/n,candidateTe:test.get(0)/n,corr,menus:winners.map(j=>({train:count[j]/n,test:test.get(j)/n}))}
}
let out=[];
for(let n of [732,17520])for(let rho of [0,.75,.95]){let rows=Array.from({length:24},(_,s)=>simulate(n,rho,s));assert(JSON.stringify(rows[0])===JSON.stringify(simulate(n,rho,0)),"repeat");
 let avg=a=>a.reduce((s,v)=>s+v,0)/a.length;
 out.push({n,rho,seeds:rows.length,corr:avg(rows.map(x=>x.corr)),commonTr:avg(rows.map(x=>x.commonTr)),commonTe:avg(rows.map(x=>x.commonTe)),candidateTr:avg(rows.map(x=>x.candidateTr)),candidateTe:avg(rows.map(x=>x.candidateTe)),menus:menu.map((k,i)=>({k,train:avg(rows.map(x=>x.menus[i].train)),test:avg(rows.map(x=>x.menus[i].test)),train60:rows.filter(x=>x.menus[i].train>=.60).length,test60:rows.filter(x=>x.menus[i].test>=.60).length,gap:avg(rows.map(x=>x.menus[i].train-x.menus[i].test))}))})
}
return {fixtures:"PASS",p,scenarios:out};}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
