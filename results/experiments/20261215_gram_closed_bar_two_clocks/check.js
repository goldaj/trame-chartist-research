function run(){
 let n=0; const result={label:{match:0,mutates:0,false_availability:0},
  nominal_close:{match:0,mutates:0,false_availability:0},proven_receipt:{match:0,mutates:0,false_availability:0}};
 for(const state of ["impossible_before_close","tie_before","tie_after","late"])
  for(const a of [-1,1]) for(const b of [-1,1]){
   n++; const wanted=state==="tie_before"?["A",a]:null;
   const predict=(rule,partial)=>rule==="label"?["B",partial]:
    rule==="nominal_close"?["A",a]:state==="tie_before"?["A",a]:null;
   for(const [k,v] of Object.entries(result)){
    const o=predict(k,b),inv=predict(k,-b);
    v.match+=+(JSON.stringify(o)===JSON.stringify(wanted));
    v.mutates+=+(JSON.stringify(o)!==JSON.stringify(inv));
    v.false_availability+=+(o!==null&&o[0]!==wanted?.[0]);
   }
  }
 if(n!==16||result.proven_receipt.match!==n||result.proven_receipt.mutates)throw Error("fixture");
 return {n,result};
}

console.log(JSON.stringify(run(),null,2));
