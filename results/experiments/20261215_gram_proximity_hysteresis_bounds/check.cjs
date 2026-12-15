function run(){
function paths(vals,n){let q=[[]];for(let j=0;j<n;j++)q=q.flatMap(p=>vals.map(v=>[...p,v]));return q;}
const jit=paths([-1,0,1],5),res={};
for(const exit of [1,2,3]){
 const R={certain:0,possible:0,ambiguous:0,date_unique:0,date_multiple:0,errors:0};
 for(const z of paths([-2,-1,0,1,2],5)){
    let x=0,A=z.map(d=>(x+=d)),reach=new Set([0]),force=false,proof=false;
    for(let i=0;i<5;i++){
      const n=new Set(), cond=[-1,0,1].map(e=>{let b=Math.abs(A[i]+e);return b<=1?0:b>exit?2:1;});
      for(const q of reach)for(const e of cond)n.add(q>=2?q:q===0?(e===2?1:0):(e===0?i+2:1));
      reach=n;
      if(force&&cond.every(x=>x===0))proof=true;
      if(cond.every(x=>x===2))force=true;
    }
    const got=new Set([...reach].map(q=>q<2?0:q-1));
    const truth=new Set();
    for(const n of jit){
      let out=false,ret=0;
      for(let i=0;i<5;i++){const x=Math.abs(A[i]+n[i]);if(out&&x<=1){ret=i+1;break;}if(x>exit)out=true;}
      truth.add(ret);
    }
    if(got.size!==truth.size||[...got].some(x=>!truth.has(x)))R.errors++;
    const can=[...got].some(Boolean),sure=!got.has(0);
    if(proof!==sure)throw Error("fuzz witness");
    R.certain+=+sure;R.possible+=+can;R.ambiguous+=+(can&&!sure);
    R.date_unique+=+(sure&&got.size===1);R.date_multiple+=+([...got].filter(Boolean).length>1);
 }
 res[exit]=R;
}
for(const k of ['possible','certain'])if(res[1][k]<res[2][k]||res[2][k]<res[3][k])throw Error("coverage");
return {total:3125,scenariosPerPath:243,exit:res};
}
console.log(JSON.stringify(run(),null,2));
