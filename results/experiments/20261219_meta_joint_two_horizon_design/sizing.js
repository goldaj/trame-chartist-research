// node sizing.js
const sumZ=1.6448536269514722+1.2815515655446004;
const sizes=[.62,.63,.65].map(p=>{
 const n=sumZ**2*p*(1-p)/(p-.60)**2;
 return [p,Math.ceil(n),Math.ceil(2*n)];
});
const power=[.80,.90].map(p=>[p,Math.round((2*p-1)*100),Math.round(p*p*100)]);
if(JSON.stringify(power)!=="[[0.8,60,64],[0.9,80,81]]")throw Error("power");
console.log(JSON.stringify({sizes,power}));