const tol=1e-12,bands=[0,.05,.2,.4,.5],lengths=[0,1,2,4,8];
const fit=(h,k)=>{
 let paths=[{a:.5,b:.5}];
 for(let i=0;i<k;i++)paths=paths.flatMap(({a,b})=>[false,true].map(y=>{
   const wA=a*(y?.8:.2),wB=b*(y?.2:.8);
   return {a:(1-h)*wA+h*wB,b:h*wA+(1-h)*wB};
 }));
 const mass=paths.reduce((s,x)=>s+x.a+x.b,0);
 const pi=paths.reduce((s,x)=>s+x.a,0);
 if(Math.abs(mass-1)>tol||Math.abs(pi-.5)>tol)throw Error('mass/symmetry');
 let acc=0,brier=0;
 for(const {a,b} of paths){
  const n=a+b,p=(.8*a+.2*b)/n;
  acc+=n*Math.max(p,1-p);
  brier+=n*p*(1-p);
 }
 return {h,k,patterns:paths.length,accuracy:acc,brier,fixed_accuracy:.5,fixed_brier:.25,oracle_accuracy:.8,oracle_brier:.16};
};
const table=bands.flatMap(h=>lengths.map(k=>fit(h,k)));
if(table.some(x=>x.h===.5 && (Math.abs(x.accuracy-.5)>tol||Math.abs(x.brier-.25)>tol)))throw Error('unidentifiable case');
console.log(JSON.stringify(table,null,2));
