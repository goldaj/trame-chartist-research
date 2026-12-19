function derive(u,d,r,h,delta){
 const pairs=[];
 for(let a=-Math.min(h,u);a<=Math.min(r,u);a++){
   const b=r-h-a;
   if(b < -d || b > d || Math.max(a,0)+Math.max(b,0)>r || -Math.min(a,0)-Math.min(b,0)>h)continue;
   const by=[50*a/u,50*b/d];
   if(Math.abs(by[0]+by[1]-delta)<=1e-8)pairs.push({nets:[a,b],contribution_pp:by,delta});
 }return pairs;
}
if(derive(10,10,2,2,0).length!==5||derive(20,30,3,2,50*(2/20-1/30))[0]?.nets.join(",")!=="2,-1")throw Error("fixture");
function test(A){
 const res={};
 for(const model of ["ancien","recent","combine"]){
   res[model]={}; for(const y of ["2020","2021","all"]){
      const o=A[y],a=o.against_TWIN[model],r=derive(o.up,o.n-o.up,a.repairs,a.harms,o.ba_pct[model]-o.ba_pct.TWIN);
      if(r.length!==1)throw Error("not identifiable");
      res[model][y]=r[0];
   }
   for(let j=0;j<2;j++)if(res[model].all.nets[j]!==res[model]["2020"].nets[j]+res[model]["2021"].nets[j])throw Error("inconsistent");
 } return res;
}
console.log(JSON.stringify(test(JSON.parse(require('fs').readFileSync(process.argv[2],'utf8'))),null,2));
