function tokenize(rows, step=60) {
  if(!Number.isSafeInteger(step)||step<=0) throw Error("bad step");
  let previous=null, start=null, quiet=0;
  let phases=[2,3].map(k=>({k,r:0,events:[]}));
  return rows.map(([t,s])=>{
    if(!Number.isSafeInteger(t)||t%step||![0,1,-1].includes(s)||(previous!==null&&t<=previous))
      throw Error("bad timestamp or symbol");
    const gap=previous!==null&&t-previous!==step;
    if(start===null||gap){
      start=t;quiet=0;
      phases=[2,3].map(k=>({k,r:0,events:[]}));
    }
    previous=t;
    if(!s) quiet++;
    const views=phases.map(p=>{
      p.r+=s;
      if(Math.abs(p.r)===p.k){p.events.push([t,Math.sign(p.r)]);p.r=0}
      return {k:p.k,residual:p.r,count:p.events.length,
              age:p.events.length?t-p.events.at(-1)[0]:null,
              times:p.events.map(x=>x[0]-start),signs:p.events.map(x=>x[1])};
    });
    return {t,start,quiet,gap,views};
  });
}
function checks(){
  const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  const a=[[60,1],[120,0],[180,1],[240,1]],b=a.filter(x=>x[0]!==120);
  const u=tokenize(a),v=tokenize(b);
  if(u.at(-1).views[1].count!==1||v.at(-1).views[1].count!==0||!v[1].gap||u[1].gap)throw Error("gap");
  if(!eq(u.at(-1).views.map(x=>x.times),[[120],[180]]))throw Error("clock");
  for(let n=0;n<=a.length;n++)if(!eq(tokenize(a.slice(0,n)),u.slice(0,n)))throw Error("prefix");
  const mirrored=tokenize(a.map(([t,x])=>[t,-x]));
  if(!eq(mirrored.at(-1).views.map(x=>x.signs),[[-1],[-1]]))throw Error("mirror");
  for(const z of [[[55,1]],[[60,1],[60,-1]],[[60,2]]]){
    let rejected=false;try{tokenize(z)}catch{rejected=true}if(!rejected)throw Error("invalid accepted");
  }
  return "causal token checks passed";
}
console.log(checks());
