function cells(n,M,P){
 const [a,b,c]=M,[ab,ac,bc]=P;
 const lo=Math.max(0,ab+ac-a,ab+bc-b,ac+bc-c);
 const hi=Math.min(ab,ac,bc,n-a-b-c+ab+ac+bc);
 if(lo>hi)return null;
 const sum=a+b+c-ab-ac-bc;
 for(const z of [lo,hi]){
  const v=[z,ab-z,ac-z,bc-z,a-ab-ac+z,b-ab-bc+z,c-ac-bc+z,n-sum-z];
  if(v.some(i=>i<0)||v.reduce((x,y)=>x+y,0)!==n)throw Error('invalid cells');
 }
 return [sum+lo,sum+hi];
}
if(cells(8,[4,4,4],[2,2,2]).join(",")!=="6,8"||cells(3,[3,3,3],[1,1,1])!==null)throw Error('fixture');
function scores(p,n,ba){
 const found=[];
 for(let a=0;a<=p;a++){
  const b=Math.round(n*(ba/50-a/p));
  if(b>=0&&b<=n&&Math.abs(50*(a/p+b/n)-ba)<=1e-8)found.push([a,b]);
 }
 if(found.length!==1)throw Error('marginal ambiguity '+found.length);return found[0];
}
function infer(o){
 const H=[o.up,o.n-o.up],K=["TWIN","recent","combine"];
 const M=K.map(k=>scores(...H,o.ba_pct[k])); const total=M.map(a=>a.reduce((x,y)=>x+y,0));
 const P=[o.against_TWIN.recent,o.against_TWIN.combine,o.combine_vs_separate.recent].map((a,i)=>{
   const j=i===2?1:0;const k=i===0?1:2;
   if(total[k]-total[j]!==a.repairs-a.harms)throw Error('pair mismatch');
   return total[j]-a.harms;
 });
 const nums=[[0,1],[0,2],[1,2]];
 const limits=P.map((p,j)=>{
   const [a,b]=nums[j]; let lo=0,hi=0;
   const lower=k=>Math.max(0,M[a][k]+M[b][k]-H[k]),upper=k=>Math.min(M[a][k],M[b][k]);
   lo=Math.max(lower(0),p-upper(1));hi=Math.min(upper(0),p-lower(1));
   return [lo,hi];
 });
 let minBA=Infinity,maxBA=-Infinity,minMiss=Infinity,maxMiss=-Infinity,count=0;
 for(let a=limits[0][0];a<=limits[0][1];a++)for(let b=limits[1][0];b<=limits[1][1];b++)for(let c=limits[2][0];c<=limits[2][1];c++){
   const L=[a,b,c],Q=P.map((v,i)=>v-L[i]);
   const u=cells(H[0],M.map(x=>x[0]),L),d=cells(H[1],M.map(x=>x[1]),Q);
   if(!u||!d)continue;count++;
   minBA=Math.min(minBA,50*(u[0]/H[0]+d[0]/H[1]));
   maxBA=Math.max(maxBA,50*(u[1]/H[0]+d[1]/H[1]));
   minMiss=Math.min(minMiss,o.n-u[1]-d[1]);maxMiss=Math.max(maxMiss,o.n-u[0]-d[0]);
 }
 if(!count)throw Error('no allocation');
 return {n:o.n,BA:[minBA,maxBA],misses:[minMiss,maxMiss],allocation_count:count,classes:H};
}
const run=r=>Object.fromEntries(["2020","2021","all"].map(y=>[y,infer(r[y])]));
console.log(JSON.stringify(run(JSON.parse(require('fs').readFileSync(process.argv[2],'utf8'))),null,2));
