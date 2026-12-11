import fs from 'node:fs';
function audit(j){
 const a=j.scores.cut.days,b=j.scores.cross.days,k=Object.keys(a).sort();
 const x=k.map(d=>b[d].ba-a[d].ba);
 if(x.length!==4||x.some(v=>!Number.isFinite(v)||v===0))throw Error("blocks");
 const avg=z=>z.reduce((a,b)=>a+b,0)/z.length;
 const obs=avg(x), perm=[];
 for(let i=0;i<2**x.length;i++)perm.push(avg(x.map((v,k)=>(i&(1<<k))?v:-v)));
 return {date_deltas_pct:Object.fromEntries(k.map((d,i)=>[d,100*x[i]])),observed_pct:100*obs,
   total_sign_patterns:perm.length,desc_lower_tail:perm.filter(v=>v<=obs+1e-12).length/perm.length,
   desc_upper_tail:perm.filter(v=>v>=obs-1e-12).length/perm.length,
   minimum_ideal_one_sided:[4,5,8].map(n=>({blocks:n,p:2**(-n)}))};
}
console.log(JSON.stringify(audit(JSON.parse(fs.readFileSync(process.argv[2],"utf8"))),null,2));