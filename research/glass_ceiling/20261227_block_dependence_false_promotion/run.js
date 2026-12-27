function run(){
const z=1.6448536269514722,A=(x,m)=>{if(!x)throw Error(m)};
function dist(m,p){
 const a=new Float64Array(m+1),k=Math.floor((m+1)*p);a[k]=1;
 for(let j=k;j>0;j--)a[j-1]=a[j]*j/(m-j+1)*(1-p)/p;
 for(let j=k;j<m;j++)a[j+1]=a[j]*(m-j)/(j+1)*p/(1-p);
 const s=a.reduce((s,v)=>s+v,0);for(let j=0;j<=m;j++)a[j]/=s;
 const mean=a.reduce((s,v,j)=>s+v*j,0),variance=a.reduce((s,v,j)=>s+v*(j-mean)**2,0);
 A(Math.abs(a.reduce((s,v)=>s+v,0)-1)<1e-12&&Math.abs(mean-m*p)<1e-8&&Math.abs(variance-m*p*(1-p))<1e-6,"moments");return a;
}
function lower(p,n){let q=z*z/n;return(p+q/2-z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n)))/(1+q)}
let out=[];
for(let [n,bs] of [[720,[1,2,12,30,60,120]],[17520,[1,2,24,120,240]]])for(let B of bs){
 const m=n/B;A(Number.isInteger(m)&&n%2===0&&(B===1||B%2===0),"balanced");
 const d0=dist(m,.60),tail=new Float64Array(m+1);tail[m]=d0[m];for(let j=m-1;j>=0;j--)tail[j]=tail[j+1]+d0[j];
 A(tail.every((v,j)=>j===0||v<=tail[j-1]+1e-15),"tail monotonic");
 const flags=Array.from({length:m+1},(_,k)=>[k/m>=.60,lower(k/m,n)>.60,lower(k/m,m)>.60,tail[k]<=.05]);
 const crit=[0,1,2,3].map(i=>flags.findIndex(x=>x[i]));
 for(let p of [.55,.60]){
  const a=dist(m,p),risks=[0,1,2,3].map(i=>a.reduce((s,v,k)=>s+(flags[k][i]?v:0),0));
  A(risks[3]<=.05+1e-12,"exact calibration");
  if(B===1)A(Math.abs(risks[1]-risks[2])<1e-12,"independent parity");
  out.push({n,B,m,p,sd:Math.sqrt(p*(1-p)/m),critK:crit,raw60:risks[0],naiveWilson:risks[1],blockWilson:risks[2],exact:risks[3]})
 }
}
return {fixtures:"PASS",scenarios:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2))
