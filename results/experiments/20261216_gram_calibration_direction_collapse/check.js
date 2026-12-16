const assert=require('node:assert/strict');
const t=.62;
const rows=[-1,1].flatMap(b=>[-1,1].map(x=>({b,x,u:.62+.03*b,train:.4+.08*b+.07*x})));
const mean=a=>a.reduce((s,x)=>s+x,0)/a.length;
const intercept=mean(rows.map(a=>a.train-a.u));
const coeff=mean(rows.map(a=>(a.train-a.u)*a.x));
assert(Math.abs(intercept+.22)<1e-12&&Math.abs(coeff-.07)<1e-12);
const estimators={
 base:a=>a.u,
 intercept:a=>a.u+intercept,
 full:a=>a.u+intercept+coeff*a.x,
 centered:a=>a.u+coeff*a.x,
 half:a=>a.u+intercept/2+coeff*a.x,
 guard:a=>a.u>t?Math.max(t+1e-6,a.u+intercept+coeff*a.x):Math.min(t,a.u+intercept+coeff*a.x),
 oracle:(a,p)=>p
};
const ret={};
for(const kind of ['stationary','level_restore','feature_reverse']){
 const p=rows.map(({b,x})=>(kind==='stationary'?.4:.62)+.08*b+(kind==='feature_reverse'?-.07:.07)*x);
 const rho=mean(p); ret[kind]={};
 for(const [k,F] of Object.entries(estimators)){
  const q=rows.map((a,i)=>F(a,p[i]));
  assert(q.every(x=>x>0&&x<1));
  const forecast=q.map(z=>z>t),base=rows.map(z=>z.u>t);
  if(k==='guard')assert.deepEqual(forecast,base);
  const a=mean(p.map((x,i)=>forecast[i]?x:0))/rho,b=mean(p.map((x,i)=>forecast[i]?0:1-x))/(1-rho);
  ret[kind][k]={ba:(a+b)/2,brier:mean(p.map((x,i)=>x*(1-q[i])**2+(1-x)*q[i]**2)),
   ll:mean(p.map((x,i)=>-x*Math.log(q[i])-(1-x)*Math.log(1-q[i]))),
   up:mean(forecast.map(Number)),
   repairs:mean(p.map((x,i)=>forecast[i]===base[i]?0:forecast[i]?x:1-x)),
   harms:mean(p.map((x,i)=>forecast[i]===base[i]?0:forecast[i]?1-x:x))};
 }
}
console.log(JSON.stringify({intercept,coeff,ret},null,2));
