function run(){
const assert=x=>{if(!x)throw Error("fixture");};
function step(v,t,ds,m){
 const times=ds.map(d=>t-d);
 if(m==="future")return {ages:[0,0,0],residual:0};
 if(times.some(j=>j<0))return null;
 const ok=times.every(j=>j===times[0]);
 const ts=m==="common"?times.map(()=>Math.min(...times)):times;
 return {ages:ts.map(j=>t-j),residual:v[0][ts[0]]-v[1][ts[1]]-v[2][ts[2]],same:ts.every(j=>j===ts[0])};
}
const x={paths:1024,delays:27,origins:0,aligned_control_n:0,prefix_checks:0,result:{}};
const ms=["recent","common","future"];
for(const m of ms)x.result[m]={covered:0,missing:0,nonzero:0,zero_without_common:0,too_early:0,age:[0,0,0]};
const accumulate=(bits,j)=>Array.from({length:5},(_,i)=>((bits>>(i+j))&1)?1:-1).reduce((u,a)=>[...u,u.at(-1)+a],[0]);
for(let n=0;n<1024;n++){
 const a=accumulate(n,0),b=accumulate(n,5),c=a.map((z,i)=>z-b[i]),v=[a,b,c];
 for(let i=0;i<27;i++){
  const ds=[i%3,Math.floor(i/3)%3,Math.floor(i/9)];
  for(let t=1;t<=5;t++){
   x.origins++;
   if(ds.every(d=>d===ds[0]))x.aligned_control_n++;
   for(const m of ms){
    const y=step(v,t,ds,m),q=x.result[m];
    if(!y){q.missing++;continue;}
    q.covered++;q.nonzero+=Number(y.residual!==0);
    if(m!=="future"&&!y.same&&y.residual===0)q.zero_without_common++;
    if(m==="future"&&ds.some(d=>d>0))q.too_early++;
    y.ages.forEach((g,j)=>q.age[j]+=g);
    if(m!=="future"){
     const alt=v.map(col=>col.map((z,j)=>j>t?z+999:z));
     assert(JSON.stringify(y)===JSON.stringify(step(alt,t,ds,m)));x.prefix_checks++;
     if(ds.every(d=>d===ds[0])||m==="common")assert(y.residual===0);
    }
   }
  }
 }
}
for(const v of Object.values(x.result))v.mean_age=v.age.map(a=>a/v.covered);
return x;
}
console.log(JSON.stringify(run(),null,2));
