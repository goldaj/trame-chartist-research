function run(){
function paths(vals,n){let q=[[]];for(let j=0;j<n;j++)q=q.flatMap(p=>vals.map(v=>[...p,v]));return q;}
const S=paths([-2,-1,0,1,2],6),jitter=paths([-1,0,1],6),res={};
function advance(state,d,k){
 let armed=state&1,count=state>>1;
 if(d>k)return 2*count+1;
 if(d<=1&&armed)return 2*(count+1);
 return state;
}
for(const k of [1,2]){
 const r={certainCount:0,possibleMoreThanOne:0,certainMoreThanOne:0,naiveOvercountClean:0,naiveOvercountSomePerturbation:0,errors:0};
 for(const w of S){
  let x=0,A=w.map(d=>(x+=d));
  let states=new Set([0]);
  for(const z of A){const u=new Set();for(const q of states)for(const e of [-1,0,1])u.add(advance(q,Math.abs(z+e),k));states=u;}
  const got=new Set([...states].map(q=>q>>1));
  const truth=new Set();let naiveAny=false;
  for(const E of jitter){
    let out=false,naive=0,s=0;
    for(let i=0;i<6;i++){
      let d=Math.abs(A[i]+E[i]);
      if(d>k)out=true;if(out&&d<=1)naive++;
      s=advance(s,d,k);
    }
    const count=s>>1;truth.add(count);naiveAny||=naive>count;
  }
  let x0=0,nn=0,flag=false;
  for(const y of A){let d=Math.abs(y);if(d>k)flag=true;if(flag&&d<=1)nn++;x0=advance(x0,d,k);}
  if(got.size!==truth.size||[...got].some(x=>!truth.has(x)))r.errors++;
  r.certainCount+=+(got.size===1);r.possibleMoreThanOne+=+([...got].some(x=>x>1));r.certainMoreThanOne+=+([...got].every(x=>x>1));
  r.naiveOvercountClean+=+(nn>(x0>>1));r.naiveOvercountSomePerturbation+=+naiveAny;
 }
 res[k]=r;
}
if(Object.values(res).some(x=>x.errors))throw Error("automaton mismatch");
return {total:S.length,perturbationsPerPath:jitter.length,res};
}
console.log(JSON.stringify(run(),null,2));
