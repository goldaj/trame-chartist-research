import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const eps=1e-12;
const ba=(a,b,u,d)=>.5*(a/u+b/d);
function options(n,p,ba0,ba1) {
 const z=[];
 for(let a=0;a<=p;a++)for(let b=0;b<=n-p;b++) if(Math.abs(ba(a,b,p,n-p)-ba0)<eps)z.push([a,b]);
 const t=[];
 for(let a=0;a<=p;a++)for(let b=0;b<=n-p;b++) if(Math.abs(ba(a,b,p,n-p)-ba1)<eps)for(const [c,d] of z)t.push([p,n-p,c,d,a,b]);
 return t;
}
export function run(report){
 const names=[["refill","control"],["refill_5s","control_5s"],["refill","lag"]];
 return Object.fromEntries(names.map(([x,y])=>{
  const [a,b]=[report.scores[x],report.scores[y]], ds=Object.keys(a.days).sort();
  const opts=ds.map(k=>[...Array(a.days[k].n-1)].flatMap((_,i)=>options(a.days[k].n,i+1,a.days[k].ba,b.days[k].ba)));
  const bounds=ds.map(()=>[Infinity,-Infinity]);
  let compatible=0;
  function comb(i,picked,cur){
   if(i!==opts.length){for(const z of opts[i])comb(i+1,picked.concat([z]),z.map((v,k)=>v+cur[k]));return;}
   const [u,d,c,e,f,g]=cur;
   if(Math.abs(ba(c,e,u,d)-a.ba_matched)>=eps||Math.abs(ba(f,g,u,d)-b.ba_matched)>=eps)return;
   compatible++;
   for(let j=0;j<picked.length;j++){
    const [p,q,A,B,C,D]=picked[j];
    const delta=ba(c-A,e-B,u-p,d-q)-ba(f-C,g-D,u-p,d-q);
    bounds[j]=[Math.min(bounds[j][0],delta),Math.max(bounds[j][1],delta)];
   }
  }
  comb(0,[],[0,0,0,0,0,0]);assert.ok(compatible>0);
  return [x+"_vs_"+y,{compatible,global_delta:a.ba_matched-b.ba_matched,omit:Object.fromEntries(ds.map((v,i)=>[v,bounds[i]]))}];
 }));
}
if(process.argv[2])console.log(JSON.stringify(run(JSON.parse(readFileSync(process.argv[2],"utf8"))),null,2));
