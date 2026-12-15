const X=[-1,-1,1,1],y=[0,0,1,1],q=[.25,.25,.75,.75];
const avg=a=>a.reduce((s,x)=>s+x,0)/a.length;
function projection(c,floor,z){
  const a=X.map(x=>c*x),mu=avg(a),sd=Math.sqrt(avg(a.map(w=>(w-mu)**2))),scale=Math.max(floor,sd);
  const u=a.map(v=>(v-mu)/scale), b=avg(u.map((v,i)=>v*(y[i]-q[i])))/(avg(u.map(v=>v*v))+.1);
  return .5*((z*c-mu)/scale)*b;
}
function go(){
  return [.001,.01,.1,.25,1,100].map(c=>{
    const d=projection(c,1,1), r=projection(c,0,1),a=Math.min(1,c);
    if(Math.abs(d-.125*a*a/(a*a+.1))>1e-14||Math.abs(r-.125/1.1)>1e-14||projection(c,1,-1)!==-d)throw Error('fixture');
    if(X.some(z=>Math.sign(c*z)!==z))throw Error('token');
    return {encoding:c,delta_floor:d,p_floor:.49+d,up_floor:.49+d>.5,delta_standardized:r,p_standardized:.49+r,up_standardized:.49+r>.5};
  });
}

console.log(JSON.stringify(go(),null,2));
