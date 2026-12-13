function main(){
 let n=0,exact=0,naive=0;const side={};let sample=null;
 for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)for(let c=-3;c<=3;c++)for(let d=-3;d<=3;d++)for(let e=-3;e<=3;e++){
  n++;const K=13*(5*c-4*a-e)-5*(13*c-10*b-3*d);
  const W=50*b+15*d-52*a-13*e;
  if(K!==W)throw Error("common term did not cancel");
  let lo=Infinity,hi=-Infinity;
  for(let i=0;i<32;i++){
   const j=[a,b,c,d,e].map((x,k)=>x+((i>>k&1)?1:-1));
   const [f,g,h,p,q]=j;
   const locus=13*(5*h-4*f-q)-5*(13*h-10*g-3*p);
   lo=Math.min(lo,locus);hi=Math.max(hi,locus);
  }
  if(lo!==K-130||hi!==K+130)throw Error("radius mismatch");
  exact+=+(lo>0||hi<0);naive+=+(Math.abs(K)>260);
  if(Math.abs(K)>130&&Math.abs(K)<=260){
   const k=K>0?"positive":"negative";side[k]=(side[k]||0)+1;
   sample??={bpmoves:[a,b,c,d,e],numerator:K,exact:[lo,hi],naive:[K-260,K+260]};
  }
 }
 for(let z=-10;z<=10;z++)for(let w=-10;w<=10;w++){
  const [a,b,c,d,e]=[5,7,10,20,30].map(m=>z+w*m);
  if(13*(5*c-4*a-e)!==0||5*(13*c-10*b-3*d)!==0)throw Error("affine curvature not zero");
 }
 return {n,exact,naive,recovered:exact-naive,side,sample};
}
console.log(JSON.stringify(main(),null,2));
