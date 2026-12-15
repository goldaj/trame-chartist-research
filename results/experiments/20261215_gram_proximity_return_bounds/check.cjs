function run(){
function paths(vals,n){let q=[[]];for(let j=0;j<n;j++)q=q.flatMap(p=>vals.map(v=>[...p,v]));return q;}
const jit=paths([-1,0,1],5);
const R={certain:0,possible:0,ambiguous:0,outsideThenInsideCertain:0,earlyLateNonUnique:0,discreteExactCertified:0,noPotential:0,errors:0};
for(const z of paths([-2,-1,0,1,2],5)){
 let x=0,A=z.map(d=>(x+=d));
 let reach=new Set([0]);let outForced=false,rule=false;
 for(let j=0;j<5;j++){
   const choices=[-1,0,1].map(e=>Math.abs(A[j]+e)<=1);
   const n=new Set();
   for(const p of reach)for(const inside of choices)n.add(p>=2?p:p===0?(inside?0:1):(inside?j+2:1));
   reach=n;
   if(outForced&&choices.every(Boolean))rule=true;
   if(choices.every(q=>!q))outForced=true;
 }
 let got=[...reach].filter(x=>x>=2).map(x=>x-1);if(reach.has(0)||reach.has(1))got.push(0);
 got.sort((a,b)=>a-b);
 let truth=new Set();
 for(const noise of jit){
  let out=false,ret=0;
  for(let j=0;j<5;j++){
   const inBand=Math.abs(A[j]+noise[j])<=1;
   if(out&&inBand){ret=j+1;break;}
   if(!inBand)out=true;
  }
  truth.add(ret);
 }
 if(got.length!==truth.size||got.some(x=>!truth.has(x)))R.errors++;
 const plausible=got.some(Boolean),certain=!got.includes(0);
 R.certain+=+certain;R.possible+=+plausible;R.ambiguous+=+(plausible&&!certain);
 R.earlyLateNonUnique+=+(got.filter(Boolean).length>1);
 R.discreteExactCertified+=+(certain&&got.length===1);
 R.noPotential+=+!plausible;
 R.outsideThenInsideCertain+=+rule;
 if(rule!==certain)throw Error("unexpected counterexample");
}
if(R.errors)throw Error("automaton mismatch");
return {total:3125,scenariosPerPath:243,R};
}
console.log(JSON.stringify(run(),null,2));
