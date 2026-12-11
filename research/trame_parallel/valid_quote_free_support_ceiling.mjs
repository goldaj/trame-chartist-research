import fs from 'node:fs';
function enumClass(n,E,ba){
 const ans=[];
 for(let n0=1;n0<=Math.floor(n/2);n0++){
  const n1=n-n0,out=2*(1-ba);
  if(n0===n1){if(Math.abs(E/n0-out)<1e-12)throw Error("balanced underdetermined");continue;}
  const e0=Math.round((out-E/n1)/(1/n0-1/n1)),e1=E-e0;
  if(e0<0||e0>n0||e1<0||e1>n1)continue;
  if(Math.abs(e0/n0+e1/n1-out)<1e-12)ans.push({n0,n1,e0,e1});
 }
 return ans;
}
function audit(j){
 const {base:ba,n,reported_errors:E}=j.H;
 const days=(2021-2019)*12+12-4+1,rows=enumClass(n,E,ba).map(r=>{
  const {n0,n1,e0,e1}=r;
  const ceil=(K)=>ba+.5*(Math.min(K,e0)/n0+Math.min(Math.max(0,K-e0),e1)/n1);
  let required=0;while(required<=E&&ceil(required)<.60)required++;
  return {...r,minimum_perfect_corrections:required,ceiling20h:ceil(days*20),ceiling24h:ceil(days*24)};
 });
 if(rows.length===0||rows.some(r=>r.ceiling20h>r.ceiling24h))throw Error("calculation");
 return {dates_upper_bound:days,base:ba,base_n:n,raw_errors:E,max_20h:days*20,max_24h:days*24,solutions:rows};
}
console.log(JSON.stringify(audit(JSON.parse(fs.readFileSync(process.argv[2],'utf8'))),null,2));