function need(b){if(!b)throw Error('fixture');}
const cmp=(n,d,p,q)=>Math.sign(n*q-p*d);
let cases=[];
for(let d=1;d<=6;d++)for(let n=0;n<=d;n++)for(let u=0;u<=3;u++)cases.push({n,d,u});
let r={states:cases.length,pairs:0,certified:0,ambiguous:0,nominal_can_reverse:0,witness:null};
for(const a of cases)for(const b of cases){
  const lo=cmp(b.n,b.d+b.u,a.n,a.d),hi=cmp(b.n,b.d,a.n,a.d+a.u);
  const cert=lo===hi?lo:null;
  const set=new Set();
  for(let i=0;i<=a.u;i++)for(let j=0;j<=b.u;j++)set.add(cmp(b.n,b.d+j,a.n,a.d+i));
  need(cert===null?set.size>1:set.size===1&&set.has(cert));
  r.pairs++;
  if(cert===null)r.ambiguous++;else r.certified++;
  const trend=cmp(b.n,b.d,a.n,a.d);
  if(trend!==0&&set.has(-trend)){
    r.nominal_can_reverse++;
    if(!r.witness&&trend===1&&a.n>0&&b.n>0&&a.d===b.d)r.witness={a,b,admissible:[...set]};
  }
}
need(r.witness);

console.log(JSON.stringify(r));
