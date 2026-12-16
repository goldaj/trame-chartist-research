export function audit(src,den){
 return Object.fromEntries(Object.entries(src.years).map(([year,x])=>{
  const {m,major}=den[year];
  if(m+major!==x.n)throw Error("wrong cohort");
  const z={};
  for(const [k,q] of Object.entries(x.scores)){
    const net=q.repair-q.harm, sol=[];
    for(let i=-q.harm;i<=q.repair;i++){
      const j=net-i;
      if(j>=-q.harm&&j<=q.repair&&Math.abs(q.ba-x.scores.twin.ba-50*(i/m+j/major))<1e-8)sol.push([i,j]);
    }
    if(sol.length!==1)throw Error("ambiguous class");
    z[k]=sol[0];
  }
  const [a,b]=z.count.map((v,i)=>v-z.displacement[i]);
  return [year,{minor:m,major,net_vs_twin:z,count_incremental:[a,b],count_inc_ba:50*(a/m+b/major),count_inc_acc:100*(a+b)/x.n,count_inc_recall:[100*a/m,100*b/major]}];
 }));
}
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
const read=(path,sha)=>{const b=Buffer.from(readFileSync(path,"utf8").trimEnd()+"\n");if(createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex")!==sha)throw Error("wrong inputs");return JSON.parse(b);};
console.log(JSON.stringify(audit(read(process.argv[2],"ddf226fd4b5d5f2e6752c5c730785c8e04212607"),read(process.argv[3],"a80781ca8f2145fc31d1b0571e9b2a0d93970491")),null,2));
