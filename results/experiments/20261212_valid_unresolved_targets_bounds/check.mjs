function ba(n0,n1,c0,c1){return (c0/n0+c1/n1)/2;}
function bounds(n0,n1,c0,c1,m0,m1){
  if(!(n0>0&&n1>0))throw Error('both observed classes required');
  return [ba(n0+m1,n1+m0,c0,c1),ba(n0+m0,n1+m1,c0+m0,c1+m1)];
}
function brute(n0,n1,c0,c1,m0,m1){
  let lo=1,hi=0;
  for(let a=0;a<=m0;a++)for(let b=0;b<=m1;b++){
    // a/b: missing labels that agree with the respective frozen prediction.
    const z=ba(n0+a+(m1-b),n1+b+(m0-a),c0+a,c1+b);
    lo=Math.min(lo,z);hi=Math.max(hi,z);
  }
  return [lo,hi];
}
let checked=0;
for(let n0=1;n0<=4;n0++)for(let n1=1;n1<=4;n1++)
for(let c0=0;c0<=n0;c0++)for(let c1=0;c1<=n1;c1++)
for(let m0=0;m0<=4;m0++)for(let m1=0;m1<=4;m1++){
  const x=bounds(n0,n1,c0,c1,m0,m1),y=brute(n0,n1,c0,c1,m0,m1);
  if(x[0]!==y[0]||x[1]!==y[1])throw Error('bound not sharp');
  checked++;
}
const out={checked,examples:[0,7,10,18].map(m=>({missing:m,
  bounds:bounds(90,90,57,57,Math.floor(m/2),Math.ceil(m/2))}))};

console.log(JSON.stringify(out));
