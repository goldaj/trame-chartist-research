export function audit(a,b,d){
 return Object.fromEntries(Object.entries(a.years).map(([year,x])=>{
  const y=b.years[year], p=x.scores.cut.ba, n=x.n, m=d[year].m[0], k=n-m, tol=1e-8;
  if(x.active!==y.active||n!==y.n||Math.abs(y.scores.cut.ba-p)>tol||d[year].m.length!==1)throw Error("different cohorts");
  const w=50/m,g=50/k;
  const poss=(v)=>{
    const z=Math.round((v.ba-p-(v.repair-v.harm)*g)/(w-g));
    if(Math.abs(p+z*w+(v.repair-v.harm-z)*g-v.ba)>tol)throw Error("class mismatch");
    return Array.from({length:v.harm+1},(_,h)=>h+z).filter(r=>r>=0&&r<=v.repair).map(r=>[r,v.repair-r]);
  };
  const aa=poss(x.scores.concentration),bb=poss(y.scores.analog),ref=[];
  for(let i=0;i<=m;i++){
    const j=Math.round((p-w*i)/g);if(j>=0&&j<=k&&Math.abs(w*i+g*j-p)<tol)ref.push([m-i,k-j]);
  }
  if(!ref.length)throw Error("no CUT split");
  let lo=Infinity,hi=-Infinity,minI=Infinity,maxI=-Infinity,deltaLo=Infinity,deltaHi=-Infinity;
  for(const [em,eg] of ref)for(const [am,ag] of aa)for(const [bm,bg] of bb){
    if(Math.max(am,bm)>em||Math.max(ag,bg)>eg)continue;
    const minM=Math.max(am,bm),maxM=Math.min(em,am+bm),minG=Math.max(ag,bg),maxG=Math.min(eg,ag+bg);
    const inc1=w*(minM-am)+g*(minG-ag),inc2=w*(maxM-am)+g*(maxG-ag);
    lo=Math.min(lo,p+w*minM+g*minG);hi=Math.max(hi,p+w*maxM+g*maxG);
    minI=Math.min(minI,am+bm+ag+bg-maxM-maxG);maxI=Math.max(maxI,am+bm+ag+bg-minM-minG);
    deltaLo=Math.min(deltaLo,inc1);deltaHi=Math.max(deltaHi,inc2);
  }
  return [year,{minor:m,major:k,n,cut:p,volume_repairs:x.scores.concentration.repair,analog_repairs:y.scores.analog.repair,oracle_BA_outer:[lo,hi],intersection_count_outer:[minI,maxI],increment_analog_vs_volume_points_outer:[deltaLo,deltaHi]}];
 }));
}
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
const shas=["4c279fba807438aa9a64deaef5d5c6396a6f63dc","3b0aef72e746eb972521044d0837ff2073fa1a81","5805d8f89207ab8da72be9ffb646957ec5965277"];
const files=shas.map((sha,i)=>{const b=Buffer.from(readFileSync(process.argv[i+2],"utf8").trimEnd()+"\n");if(createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex")!==sha)throw Error("wrong inputs");return JSON.parse(b);});
console.log(JSON.stringify(audit(...files),null,2));
