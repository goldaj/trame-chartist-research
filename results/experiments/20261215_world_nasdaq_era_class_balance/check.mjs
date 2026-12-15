import fs from "node:fs";
function run(d){
const eq=(a,b)=>Math.abs(a-b)<1e-10;
const ba=(a,b,n,m)=>(a/n+b/m)/2;
function fit(f){
 const out=[];
 for(let n=1;n<=f.n/2;n++){
  let m=f.n-n;
  for(let a=0;a<=n;a++){
   const b=Math.round((2*f.scores.base.ba-a/n)*m);
   if(b<0||b>m||!eq(ba(a,b,n,m),f.scores.base.ba))continue;
   let all=true;
   for(const [name,s] of Object.entries(f.scores)){
    if(name==="base") continue;
    let valid=false;
    for(let r=0;r<=s.repair&&!valid;r++)for(let h=0;h<=s.harm&&!valid;h++){
     let rr=s.repair-r, hh=s.harm-h;
     if(r<=n-a&&h<=a&&rr<=m-b&&hh<=b&&eq(ba(a+r-h,b+rr-hh,n,m),s.ba))valid=true;
    }
    if(!valid){all=false;break}
   }
   if(all)out.push([n,m,a,b]);
  }
 }
 if(!out.length)throw Error("No integer reconstruction");
 return out;
}
const demo=fit({n:7,scores:{base:{ba:ba(2,1,3,4)},test:{ba:ba(2,2,3,4),repair:1,harm:0}}});
if(!demo.some(x=>x.join()==[3,4,2,1].join()))throw Error("fixture");
if(fit({n:4,scores:{base:{ba:.5}}}).filter(x=>x[0]===2).length!==3)throw Error("equal fixture");
function together(span){
 const a=fit(d.results["2010-train/"+span]),b=fit(d.results["2019-train/"+span]);
 return a.flatMap(x=>b.filter(z=>x[0]===z[0]&&x[1]===z[1]).map(z=>[x,z]));
}
const years=[2019,2020,2021].map(y=>together(y+"–"+y));
const pooled=together("2019–2021");let feasible=[];
function orient(q,k){return k?q.map(([n,m,a,b])=>[m,n,b,a]):q}
for(const p of pooled)for(const y0 of years[0])for(const y1 of years[1])for(const y2 of years[2])
 for(let v=0;v<8;v++){
   let f=[y0,y1,y2].map((q,i)=>orient(q,v&(1<<i)));
   if(p.every((a,k)=>a.every((x,j)=>x===f.reduce((s,t)=>s+t[k][j],0))))feasible.push([y0,y1,y2,p]);
 }
if(!feasible.length)throw Error("Pooling failed");
return Object.fromEntries([2019,2020,2021,"pooled"].map((k,i)=>{
 const cand=[...new Map(feasible.map(f=>[JSON.stringify(f[i]),f[i]])).values()];
 const extent=a=>[Math.min(...a),Math.max(...a)];
 return [k,{configurations:cand,minority_delta:extent(cand.map(([x,z])=>(x[2]-z[2])/x[0])),majority_delta:extent(cand.map(([x,z])=>(x[3]-z[3])/x[1]))}];
}));
}

console.log(JSON.stringify(run(JSON.parse(fs.readFileSync(process.argv[2],"utf-8"))),null,2));
