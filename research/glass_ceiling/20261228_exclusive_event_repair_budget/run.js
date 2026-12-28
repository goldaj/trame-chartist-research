// Aggregates only. Inputs are old, verified result JSON arrays; no prices.
function run(h,d,c){
 const cases=[...h.windows.map(w=>({name:"H1-"+w.name,classes:w.classes,base:w.results[0].ba,oracle:w.results.at(-1),selected:w.attribution[1]})),...d.windows.map((w,i)=>({name:"D1-"+w.lo,classes:c.windows[i].classes,base:w.results[0].ba,oracle:w.results.at(-1),selected:w.attribution[1]}))];
 const result=[];
 for(const a of cases){
  let [n0,n1]=a.classes,D=2*n0*n1,b=Math.round(a.base*D);if(Math.abs(a.base-b/D)>1e-12)throw Error("exact baseline numerator");
  let W=[n1,n0],target=Math.ceil(3*D/5),gap=Math.max(0,target-b),[r0,r1]=a.oracle[a.name.startsWith("H1")?"vsLAST":"vsLast"].repairs;
  let avail=r0*W[0]+r1*W[1],full=(b+avail)/D,min=null,pairs=0;
  for(let i=0;i<=r0;i++)for(let j=0;j<=r1;j++)if(i*W[0]+j*W[1]>=gap){pairs++;if(min===null||i+j<min)min=i+j}
  const maxHarmsIfFull=avail<gap?null:Math.floor((avail-gap)/Math.min(...W));
  const optimisticSelected=(b+Math.min(a.selected.baseWrong,Math.max(n0,n1))*Math.max(...W))/D;
  result.push({name:a.name,classes:a.classes,denominator:D,baselineNumerator:b,targetNumerator:target,base:a.base,oracleScopeRepairs:[r0,r1],oracleScopeBA:full,minimumPerfectRepairs:min,minimumFractionOfEligible:min===null?null:min/(r0+r1),feasibleRepairCountPairs:pairs,maximumOptimisticHarmsIfFull:maxHarmsIfFull,causalSelected:a.selected.selected,selectedBaseWrong:a.selected.baseWrong,optimisticUpperSelectedBA:optimisticSelected});
 }
 return result
}
if(typeof module!=="undefined"&&require.main===module){let fs=require("fs");console.log(JSON.stringify(run(...process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,"utf8")))),null,2))}
