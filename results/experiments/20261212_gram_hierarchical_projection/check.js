const clip=(x)=>Math.min(8,Math.max(0,x));
const split=(a,b,m)=>{
  const x=clip(a),y=clip(b);
  return x+y ? [m*x/(x+y),m*y/(x+y)] : [m/2,m/2];
};
const go=()=>{
  let t={n:0,strict:0,disagree:0,raw_tie:0,flat_tie:0,simplex:0,projected_max_err:0};
  for(let a=-4;a<=12;a++)for(let b=-4;b<=12;b++)for(let c=-4;c<=12;c++){
    const d=8-a-b-c;
    if(d<-4 || d>12)continue;
    t.n++;
    t.simplex+=[a,b,c,d].every(x=>0<=x&&x<=8);
    const pos=clip(a+b);
    const naive=Math.sign(clip(a)+clip(b)-clip(c)-clip(d));
    const direct=Math.sign(pos-4);
    t.raw_tie+=direct===0;
    t.flat_tie+=naive===0;
    const projected=[...split(a,b,pos),...split(c,d,8-pos)];
    if(projected.some(v=>v<0))throw Error("negative");
    const error=Math.max(Math.abs(projected.reduce((n,x)=>n+x,0)-8),Math.abs(projected[0]+projected[1]-pos));
    if(error>1e-12)throw Error("not preserved");
    t.projected_max_err=Math.max(t.projected_max_err,error);
    if(direct&&naive){
      t.strict++;
      t.disagree+=direct!==naive;
      if(direct>naive&&!t.witness)t.witness=[a,b,c,d];
    }
  }
  return t;
};
console.log(JSON.stringify(go()));
