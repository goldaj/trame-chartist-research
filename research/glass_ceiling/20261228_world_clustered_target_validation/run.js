function run(){
const A=(x,m)=>{if(!x)throw Error(m)},m=4,comb=[1,4,6,4,1],sum=x=>x.reduce((a,b)=>a+b,0);function convolve(q,D){let a=Float64Array.of(1);for(let t=0;t<D;t++){let b=new Float64Array(a.length+q.length-1);for(let i=0;i<a.length;i++)for(let j=0;j<q.length;j++)b[i+j]+=a[i]*q[j];a=b}return a}
let out=[],checks=0;
for(let D of [365,731])for(let p of [.55,.58]){let iid=convolve([1-p,p],m*D),common=convolve([1-p,p],D);
for(let rho of [0,.25,.5,.75,1]){let q=comb.map((c,k)=>(1-rho)*c*p**k*(1-p)**(m-k)+rho*(k===0?1-p:k===m?p:0)),a=convolve(q,D),N=m*D;
let mass=sum(a),mean=a.reduce((s,v,i)=>s+i*v,0),variance=a.reduce((s,v,i)=>s+(i-mean)**2*v,0),theory=N*p*(1-p)*(1+(m-1)*rho);A(Math.abs(mass-1)<1e-10,"mass");A(Math.abs(mean-N*p)<1e-7,"mean");A(Math.abs(variance-theory)<1e-6,"variance");checks+=3;
if(rho===0){A(a.every((v,i)=>Math.abs(v-iid[i])<1e-12),"iid");checks+=a.length}if(rho===1){A(a.every((v,i)=>Math.abs(v-(i%m===0?common[i/m]:0))<1e-12),"common");checks+=a.length}
let margins=[0,Math.sqrt(Math.log(20)/(2*N)),Math.sqrt(Math.log(20)/(2*D))],thresholds=margins.map(e=>Math.ceil(N*(.60+e)-1e-12)),probs=thresholds.map(t=>sum(a.slice(t)));out.push({D,m,p,rho,N,effective:N/(1+(m-1)*rho),variance,theory,thresholds,probs})
}}return {checks,scenarios:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
