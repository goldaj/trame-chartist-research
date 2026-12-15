const run=()=>{
 const H=[2,5,8],S=[1,2,3],cand=H.flatMap(x=>H.map(y=>[x,y]));
 const M={aligned:{},biased:{}};let case0=null;
 function score(q,u,v,r,a,b){
   const trueJ=[(4-q)*(10-u),(4-q)*u,q*(10-v),q*v];
   const F=[(4-r)*(10-a),(4-r)*a,r*(10-b),r*b];
   const cond=(4-q)*(a-u)**2+q*(b-v)**2;
   const marg=(F[1]+F[3]-trueJ[1]-trueJ[3])**2;
   const joint=F.reduce((x,k,i)=>x+(k-trueJ[i])**2,0);
   return [cond,marg,joint];
 }
 const keys=['pairs','cond_marg_strict_reverse','cond_joint_strict_reverse','marg_joint_strict_reverse','cond_marg_ties_one_or_both'];
 for(const b of Object.values(M))for(const k of keys)b[k]=0;
 for(const q of S)for(const u of H)for(const v of H)for(const r of S){
  const b=M[q===r?'aligned':'biased'];
  for(let i=0;i<cand.length;i++)for(let j=i+1;j<cand.length;j++){
    const a=score(q,u,v,r,...cand[i]),z=score(q,u,v,r,...cand[j]);
    const d=a.map((x,t)=>Math.sign(x-z[t]));b.pairs++;
    b.cond_marg_strict_reverse+=Number(d[0]*d[1]===-1);b.cond_joint_strict_reverse+=Number(d[0]*d[2]===-1);b.marg_joint_strict_reverse+=Number(d[1]*d[2]===-1);
    b.cond_marg_ties_one_or_both+=Number(!d[0]||!d[1]);
    if(q===r&&d[0]*d[1]===-1&&!case0)case0={q,u,v,r,head_a:cand[i],head_b:cand[j],error_numerators_a:a,error_numerators_b:z,denominators:[400,1600,1600]};
  }
 }
 if(!case0)throw Error('missing constructed inversion');
 return {metrics:M,case0};
};
console.log(JSON.stringify(run(),null,2));
