function main(){
 let n=0,naive=0,exact=0,excludedVectors=0;const bad={},fixture={};
 for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)for(let c=-3;c<=3;c++)for(let d=-3;d<=3;d++)for(let e=-3;e<=3;e++){
  n++;const C1=5*c-4*a-e,C2=13*c-10*b-3*d;
  let badThis=false;
  for(const s of [-1,1])for(const v of [-1,1]){
    const independent=s*C1+10>0&&v*C2+26>0;
    const t1=-(C1+5*s)*13,t2=-(C2+13*v)*5;
    const low=Math.max(-65,s>0?t1:-Infinity,v>0?t2:-Infinity);
    const high=Math.min(65,s<0?t1:Infinity,v<0?t2:Infinity);
    const common=low<high;
    const br=[...new Set([-65,65,...[t1,t2].filter(t=>-65<t&&t<65)])].sort((a,b)=>a-b);
    const points=br.map(k=>2*k).concat(br.slice(1).map((w,j)=>w+br[j]));
    const witnessed=points.some(u=>s*(130*C1+5*u)+650>0&&v*(130*C2+13*u)+1690>0);
    if(witnessed!==common||common&&!independent)throw Error("interval mismatch");
    naive+=+independent;exact+=+common;
    if(independent&&!common){
      const k=[s,v].map(p=>p===1?"+":"-").join("");
      bad[k]=(bad[k]||0)+1;badThis=true;
      fixture[k]??={observations:[a,b,c,d,e],C1,C2,necessaryLowerTimes65:low,necessaryUpperTimes65:high};
    }
  }
  excludedVectors+=+badThis;
 }
 return {vectors:n,candidates:4*n,independent:naive,exact,excludedVectors,bySignature:bad,fixture};
}
console.log(JSON.stringify(main(),null,2));
