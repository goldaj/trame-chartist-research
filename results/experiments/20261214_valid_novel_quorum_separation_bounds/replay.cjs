function oracle(H,D,exact){
 return [H,D].map((x,i)=>{
  const w=x.class_n.map(n=>50/n), out={};
  for(const [k,q] of Object.entries(x.rules)){
   const lim=[Math.min(...w),Math.max(...w)].map(a=>x.base+a*q.fix);
   const exactCeil=i===0&&k==='all_3'?x.base+exact.overall.fix.reduce((s,n,j)=>s+n*w[j],0):null;
   out[k]={remaining_candidate_dates:q.switches,fix:q.fix,harm:q.harm,range:lim,exact:exactCeil,target_possible:(exactCeil??lim[1])>=60};
  }
  return {base:x.base,rules:out};
 });
}
const fs=require('node:fs');const a=process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p)));console.log(JSON.stringify(oracle(...a),null,2));
