function verifyAndRun(h,d){
 const T=60,eps=1e-10;
 function solve(base,n,c,grid){
   const order=n[0]<=n[1]?[0,1]:[1,0];
   const k=c[0]+c[1], w=n.map(num=>50/num), gain=c[0]*w[0]+c[1]*w[1];
   const maxloss=w.map(a=>gain+base<T-eps?null:Math.floor((gain+base-T+eps)/a));
   const rows=grid.map(harm=>({harm,cases:order.slice().reverse().map(j=>{
     let unmet=T-base+harm*w[j];let used=0;
     for(const i of order){
       const x=Math.min(c[i],Math.max(0,Math.ceil((unmet-eps)/w[i])));
       used+=x;unmet-=x*w[i];
     }
     return {harm_class:j,min_repairs:unmet>eps?null:used,percent_of_available:unmet>eps?null:100*used/k,deficit_pp:Math.max(0,unmet)};
   })}));
   return {n,repairs:c,base,ceiling:base+gain,maxloss,rows};
 }
 for(let a=1;a<6;a++)for(let b=1;b<6;b++){
   const n=[11,17], c=[a,b], base=35;
   for(const z of solve(base,n,c,[2]).rows[0].cases){
     let best=Infinity;
     for(let i=0;i<=a;i++)for(let j=0;j<=b;j++)
        if(base+50*(i/11+j/17-2/n[z.harm_class])>=60-eps)best=Math.min(best,i+j);
     if((best===Infinity?null:best)!==z.min_repairs)throw Error('fixture mismatch');
   }
 }
 const h1=Object.fromEntries(['with_cross_13','all_15'].map(k=>[k,solve(h.baseline,h.classes,h.unions[k].unique_repairs,[0,10,25,50])]));
 const d1=Object.fromEntries(['primary_3','solo_10','all_15'].map(k=>[k,solve(d.baseline,d.class_counts,[d.unions[k].counts[0],d.unions[k].counts[2]],[0,2,5,10])]));
 return {h1,d1};
}
const fs=require("node:fs");
const [h,d]=process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,"utf8")));
console.log(JSON.stringify(verifyAndRun(h,d),null,2));
