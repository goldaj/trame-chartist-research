const L=[null,[1,2],[1,4],[2,4]], n=6;
const decode=(v,b)=>Array.from({length:n},(_,i)=>Math.floor(v/b**i)%b);
const tickets=A=>A.flatMap((k,t)=>k?[[t,t+L[k][0],t+L[k][1]]]:[]);
function run(A,B,mode){
  let pending=[], out=[];
  for(let t=0;t<A.length;t++){
    pending=pending.filter(a=>a[2]>=t);
    if(A[t])pending.push([t,t+L[A[t]][0],t+L[A[t]][1]]);
    if(!B[t])continue;
    const eligible=pending.filter(a=>a[1]<=t);
    if(!eligible.length)continue;
    const a=mode==="fifo"?eligible[0]:eligible.reduce((a,b)=>a[2]<=b[2]?a:b);
    out.push([a[0],t]); pending=pending.filter(b=>a!==b);
  }
  return out;
}
function exact(A,B){
  const pool=tickets(A);
  function r(t,used){
    while(t<B.length&&!B[t])t++;
    if(t===B.length)return 0;
    let m=r(t+1,used);
    for(let i=0;i<pool.length;i++)if(!(used>>i&1)&&pool[i][1]<=t&&t<=pool[i][2])
      m=Math.max(m,1+r(t+1,used|1<<i));
    return m;
  }
  return r(0,0);
}
function eq(a,b){return JSON.stringify(a)===JSON.stringify(b)}
function assert(x){if(!x)throw Error("invariant")}
const a=[2,1,0,0,0,0], c=[1,2,0,0,0,0], b=[0,0,1,0,1,0];
assert(run(a,b,"fifo").length===1 && run(a,b,"expiry").length===2);
assert(run(c,b,"fifo").length===2 && run(c,b,"expiry").length===2);
let total=0,fifoLoss=0,expiryLoss=0,prefix=0,prefixMaxLoss=0;
for(let i=0;i<4**n;i++)for(let j=0;j<2**n;j++){
  const A=decode(i,4),B=decode(j,2);
  const x=run(A,B,"expiry"),y=run(A,B,"fifo"),z=exact(A,B);
  total++;fifoLoss+=+(y.length<z);expiryLoss+=+(x.length<z);
  assert(x.length<=z&&y.length<=z);
  for(let k=1;k<=n;k++){
    const u=A.slice(0,k),v=B.slice(0,k),w=run(u,v,"expiry");
    assert(eq(w,x.filter(a=>a[1]<k)));
    const o=exact(u,v);
    assert(w.length<=o);
    prefixMaxLoss+=+(w.length<o);prefix++;
  }
}
console.log(JSON.stringify({total,fifoLoss,expiryLoss,prefix,prefixMaxLoss,fixture:[run(a,b,"fifo"),run(a,b,"expiry"),run(c,b,"fifo")]}));
