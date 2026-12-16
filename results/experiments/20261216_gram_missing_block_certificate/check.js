const vals=[-1,0,1];
const point=w=>[Math.sign(w.reduce((s,x)=>s+x,0)),+(w.includes(-1)&&w.includes(1))];
const blank=()=>({cases:0,zero:[0,0],carry:[0,0],cert:[0,0],cert_errors:[0,0]});
const out=Object.fromEntries(["arbitrary","persist","reverse"].map(k=>[k,blank()]));
const cov=new Map();let totalPatterns=0;
for(let a=0;a<6;a++)for(let b=a+1;b<6;b++){
 const count=[0,0];
 for(let code=0;code<81;code++){
  const o=Array.from({length:4},(_,i)=>vals[Math.floor(code/3**i)%3]);
  const ss=[new Set(),new Set()];
  for(const x of vals)for(const y of vals)point([...o,x,y]).forEach((v,i)=>ss[i].add(v));
  const sum=o.reduce((s,v)=>s+v,0);
  const known0=Math.abs(sum)>2?Math.sign(sum):null;
  const known1=o.includes(-1)&&o.includes(1)?1:null;
  const analytic=[known0,known1];
  for(let i=0;i<2;i++){
   const k=ss[i].size===1?[...ss[i]][0]:null;
   if(k!==analytic[i])throw Error("certificate");
   count[i]+=+(k!==null);
  }
  totalPatterns++;
  for(const x of vals)for(const y of vals){
   const truth=point([...o,x,y]);
   for(const u of vals)for(const v of vals){
    const pre=point([...o,u,v]);
    for(const k of ["arbitrary",...(u===x&&v===y?["persist"]:[]),...(u===-x&&v===-y?["reverse"]:[])]){
     const f=out[k];f.cases++;
     const z=point(o);
     for(let i=0;i<2;i++){
      f.zero[i]+=+(z[i]!==truth[i]);
      f.carry[i]+=+(pre[i]!==truth[i]);
      f.cert[i]+=+(analytic[i]!==null);
      f.cert_errors[i]+=+(analytic[i]!==null&&analytic[i]!==truth[i]);
     }
    }
   }
  }
 }
 cov.set(a+","+b,count.join(","));
}
if(new Set(cov.values()).size!==1)throw Error("mask asymmetry");
console.log(JSON.stringify({totalPatterns,known_per_mask:[...cov.values()][0].split(",").map(Number),metric_order:["sum_sign","coexist"],results:out},null,2));
