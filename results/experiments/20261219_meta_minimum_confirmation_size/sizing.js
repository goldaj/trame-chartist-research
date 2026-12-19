// node sizing.js
const sumZ=1.6448536269514722+0.8416212335729143;
function raw(p,q,d){return (sumZ*sumZ*d*p*(1-p))/(4*q*(1-q)*(p-.60)**2);}
const results=[.62,.63,.65].map(p=>{
 const x=[raw(p,.50,1),raw(p,.35,1),raw(p,.50,2),raw(p,.35,2)];
 if (!(x[0]<x[1] && Math.abs(x[2]-2*x[0])<1e-8 && x[3]>x[2])) throw Error("monotonicity");
 if (Math.abs(x[0]-sumZ**2*p*(1-p)/(p-.60)**2)>1e-8) throw Error("equal allocation");
 return [p,...x.map(Math.ceil)];
});
if (!results.slice(1).every((a,i)=>a.slice(1).every((v,k)=>v<results[i][k+1]))) throw Error("score monotonicity");
console.log(JSON.stringify(results));