const run=()=>{
 const g=[-2,-1,0,1,2],m={full_cases:0,sign_differences:0,strict_inverse:0,total_zero_period_not:0,period_zero_total_not:0,masked_inputs:0,masked_certified:0,naive_nonzero_when_uncertain:0,interval_errors:0};
 for(const a of g)for(const c of g){
   const signs=new Set(g.map(b=>Math.sign(c-b)));
   const lo=Math.sign(c-g.at(-1)),hi=Math.sign(c-g[0]), unit=lo===hi?lo:null;
   m.masked_inputs++;m.masked_certified+=Number(unit!==null);
   m.naive_nonzero_when_uncertain+=Number(signs.size>1&&Math.sign(c-a)!==0);
   m.interval_errors+=Number((signs.size===1)!==(unit!==null)||(unit!==null&&!signs.has(unit)));
   for(const b of g){
     const x=c-a,y=c-b,z=b-a;
     if(x!==y+z)throw Error('identity');
     m.full_cases++;m.sign_differences+=Number(Math.sign(x)!==Math.sign(y));m.strict_inverse+=Number(x*y<0);
     m.total_zero_period_not+=Number(x===0&&y!==0);m.period_zero_total_not+=Number(y===0&&x!==0);
   }
 }if(m.interval_errors)throw Error('bad certificate');return m;
};
console.log(JSON.stringify(run(),null,2));
