const sign = Math.sign;
function* tuples(n, domain, prefix = []) {
  if (!n) { yield prefix; return; }
  for (const v of domain) yield* tuples(n - 1, domain, [...prefix, v]);
}
let byLength = {};
let pairs = [0,0];
let lengthThree = [];
for (let n = 1; n <= 5; n++) {
  let nominal=0, certified=0, flips=0, cornerCount=0;
  let coef = Array.from({length:n}, (_,i)=>2*i-n+1);
  let margin = coef.reduce((r,c)=>r+Math.abs(c),0);
  for (let a of tuples(n,[1,2,3])) {
    let v = coef.reduce((r,c,i)=>r+2*a[i]*c,0);
    const corners = [...tuples(n,[-1,1])].map(e=>v+coef.reduce((r,c,i)=>r+c*e[i],0));
    if (Math.min(...corners)!==v-margin || Math.max(...corners)!==v+margin) throw Error("corner");
    cornerCount += corners.length;
    const valid = Math.abs(v)>margin;
    nominal += v!==0;
    certified += valid;
    flips += 0<Math.abs(v) && Math.abs(v)<margin;
    if(n===3) lengthThree.push([sign(v),valid]);
  }
  byLength[n]=[nominal,certified,flips,cornerCount];
}
for(const [a,aa] of lengthThree) for(const [b,bb] of lengthThree) if(a*b===-1){
  pairs[0]++;
  pairs[1]+=aa&&bb;
}
const metrics={byLength,pairs};
console.log(JSON.stringify(metrics));
