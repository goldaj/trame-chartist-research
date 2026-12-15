function run() {
 const signs=[-1,1];
 const symbols={fast:({f,age})=>[f,age],slow:({visible,age})=>[visible,age],
                concatenated:({f,visible,age})=>[f,visible,age],
                relation:({f,visible,age})=>age===0?f*visible:"unknown"};
 const cell=Object.fromEntries(Object.keys(symbols).map(k=>[k,new Map()]));
 let n=0,naive=0,reported=0,staleWrong=0,staleReported=0,prefix=0;
 for(const f of signs)for(const slow of signs)for(const past of signs)for(const age of [0,1,2]){
   const y=f*slow; const visible=age===0?slow:age===1?past:null;
   const args={f,visible,age};
   n++;
   for(const [name,rule] of Object.entries(symbols)){
     const code=JSON.stringify(rule(args)); const row=cell[name].get(code)??[0,0];
     row[Number(y>0)]++; cell[name].set(code,row);
   }
   if((visible===null?1:f*visible)===y)naive++;
   if(visible!==null)reported++;
   if(age===1){staleReported++;staleWrong+=Number(f*visible!==y);}
   if(age>0){
     const mutated={...args,visible:age===1?past:null,slow:-slow};
     if(!Object.values(symbols).every(fn=>JSON.stringify(fn(args))===JSON.stringify(fn(mutated))))throw Error("suffix leak");
     prefix++;
   }
 }
 const scores=Object.fromEntries(Object.entries(cell).map(([k,v])=>[k,{alphabet:v.size,oracle:[...v.values()].reduce((s,r)=>s+Math.max(...r),0)}]));
 if(n!==24||prefix!==16||scores.relation.oracle!==scores.concatenated.oracle||scores.fast.oracle!==n/2)throw Error("fixture");
 return {n,scores,naive,reported,staleWrong,staleReported,prefix};
}

console.log(JSON.stringify(run(),null,2));
