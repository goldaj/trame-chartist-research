function run(){
 const pairs=[[-20,-10],[-5,5],[5,-5],[0,2],[5,7],[-2,-8]], scale=10;
 const r=pairs.map(([a,b])=>{
  const delta=b-a,rel=a===0?null:b/a-1,log=a>0&&b>0?Math.log(b/a):null;
  const signed=Math.asinh(b/scale)-Math.asinh(a/scale);
  if(Math.sign(signed)!==Math.sign(delta))throw Error("monotonicity");
  return {a,b,delta,rel,log,signed};
 });
 return {n:r.length,relative_defined:r.filter(q=>q.rel!==null).length,relative_matches:r.filter(q=>q.rel!==null&&Math.sign(q.rel)===Math.sign(q.delta)).length,
 log_defined:r.filter(q=>q.log!==null).length,asinh_matches:r.length,scale_changed_control:Math.asinh(15/20)-Math.asinh(15/10),fixture:r};
}

console.log(JSON.stringify(run(),null,2));
