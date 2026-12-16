export function audit(src) {
 const tol=1e-8;
 return Object.fromEntries(Object.entries(src).map(([year,x])=>{
  const n=x.n, pool=[];
  for(let m=1;m<=n/2;m++){
   const major=n-m, options={};
   for(const [arm,q] of Object.entries(x.arms)){
    options[arm]=[];
    for(let i=0;i<=q.repairs;i++)for(let j=0;j<=q.harms;j++){
     if(i+j>m||q.repairs+q.harms-i-j>major)continue;
     const a=i-j,b=q.repairs-q.harms-a;
     if(Math.abs(x.native+50*(a/m+b/major)-q.ba)<tol) options[arm].push({i,j,a,b,cap:x.native+50*(i/m+(q.repairs-i)/major)});
    }
   }
   if(Object.values(options).every(a=>a.length))pool.push({m,major,options});
  }
  if(pool.length!==1)throw Error("class denominator not unique");
  const {m,major,options}=pool[0], z=options.count7, lo=Math.min(...z.map(o=>o.cap)), hi=Math.max(...z.map(o=>o.cap));
  const nmin=(cap,d)=>Math.max(0,Math.ceil((60-cap)*d/50-1e-10));
  return [year,{m,major,options:options.count7.length,minor_net_corrects:[...new Set(z.map(o=>o.a))],
     major_net_corrects:[...new Set(z.map(o=>o.b))], cancel_harm_score:[lo,hi],
     extra_if_minor:[nmin(hi,m),nmin(lo,m)],extra_if_major:[nmin(hi,major),nmin(lo,major)]}];
 }));
}
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
const b=Buffer.from(readFileSync(process.argv[2],"utf8").trimEnd()+"\n");
if(createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex")!=="3216283f119f5b8b42a0e1c8667bd650ded37c35")throw Error("wrong parent metrics");
console.log(JSON.stringify(audit(JSON.parse(b)),null,2));
