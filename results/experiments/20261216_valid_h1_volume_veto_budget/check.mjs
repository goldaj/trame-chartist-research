export function audit(src) {
 return Object.fromEntries(Object.entries(src.years).map(([year,x])=>{
  const n=x.n, p=x.scores.cut.ba, q=x.scores.concentration, found=[];
  for(let m=1;m<=n/2;m++){
   const k=n-m; const w=50/m,g=50/k;
   const opts=Object.entries(x.scores).filter(([a])=>a!=="cut").map(([a,y])=>{
    const d=y.repair-y.harm, z=y.ba-p-d*g;
    if(w===g)return Math.abs(z)<1e-8?Array.from({length:y.repair+y.harm+1},(_,i)=>i-y.harm):[];
    const j=Math.round(z/(w-g));
    return j>=-y.harm&&j<=y.repair&&Math.abs(z-j*(w-g))<1e-8?[j]:[];
   });
   if(opts.some(a=>!a.length))continue;
   const index=Object.keys(x.scores).filter(a=>a!=="cut").indexOf("concentration");
   for(const z of opts[index]) for(let h=0;h<=q.harm;h++){
    const r=h+z;
    if(r<0||r>q.repair||r+h>m||q.repair+q.harm-r-h>k)continue;
    const cap=p+r*w+(q.repair-r)*g;
    const optimisticExtra=Math.max(0,Math.ceil((60-cap)/w-1e-10));
    let needed=0;
    if(cap<60) needed=null;
    else {
      const firstPart=Math.min(h,Math.max(0,Math.ceil((60-q.ba)/w-1e-10)));
      needed=firstPart+Math.max(0,Math.ceil((60-q.ba-firstPart*w)/g-1e-10));
    }
    found.push({m,k,cap,needed,optimisticExtra,z});
   }
  }
  if(!found.length)throw Error("no denominator");
  const range=a=>a.length?[Math.min(...a),Math.max(...a)]:null;
  return [year,{m:[...new Set(found.map(o=>o.m))],n,possibilities:found.length,cut:p,volume:q.ba,repair:q.repair,harm:q.harm,
  cap:range(found.map(o=>o.cap)),needed:range(found.map(o=>o.needed).filter(z=>z!==null)),additional:range(found.map(o=>o.optimisticExtra)),unreachable:found.filter(o=>o.needed===null).length}];
 }));
}
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
const b=Buffer.from(readFileSync(process.argv[2],"utf8").trimEnd()+"\n");
if(createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex")!=="4c279fba807438aa9a64deaef5d5c6396a6f63dc")throw Error("wrong parent metrics");
console.log(JSON.stringify(audit(JSON.parse(b)),null,2));
