function run(){
const assert=x=>{if(!x)throw Error("fixture");};
const modes=["fixed","adaptive","clock","audit_leak"];
const out={sequences:4**7,points:0,prefix_checks:0,result:Object.fromEntries(modes.map(m=>[m,{merge:0,exact_surface:0,exact_common:0,direction:0}]))};
const V=[-2,-1,1,2],sg=Math.sign;
function choose(x,i,m){
 const a=sg(x[i-1]),b=sg(x[i-2]);
 if(m==="fixed")return false;
 if(m==="adaptive")return a===b;
 if(m==="clock")return (i+(x[0]>0?1:0))%2===0;
 return a===sg(x[i]);
}
for(let n=0;n<out.sequences;n++){
 const x=Array.from({length:7},(_,i)=>V[Math.floor(n/4**i)%4]);
 for(let i=2;i<7;i++){
  const p=x[i-1],y=x[i],common=p===y,dir=sg(p)===sg(y);
  const a=x.map((v,j)=>j<i?v:-v);out.points++;
  for(const m of modes){
   const coarse=choose(x,i,m),z=out.result[m];
   if(m!=="audit_leak"){assert(coarse===choose(a,i,m));out.prefix_checks++;}
   z.merge+=Number(coarse);z.exact_surface+=Number(coarse?dir:common);
   z.exact_common+=Number(common);z.direction+=Number(dir);
  }
 }
}
for(const v of Object.values(out.result))for(const k of Object.keys(v))v[k]/=out.points;
return out;
}
console.log(JSON.stringify(run(),null,2));
