// Run with Node.js. Fixtures, exact enumeration of a stratified null.
function values(a,n,i=0,sum=0,out=[]){
  if(n===0){out.push(sum);return out;}
  if(a.length-i<n)return out;
  values(a,n-1,i+1,sum+a[i],out);
  return values(a,n,i+1,sum,out);
}
const F={
 locked:[[[1,-1,0,1],4],[[1,-1,0,0],0]],
 constant:[[[1,1,1,1],2],[[0,0,0],1]],
 heterogeneous:[[[1,1,-1,0],2],[[1,-1,0],1],[[0,1,-1,1],1]]
};
function audit(groups){
  let sums=[0], formula=0;
  for(const [a,n] of groups){
    const vals=values(a,n);
    sums=sums.flatMap(x=>vals.map(z=>x+z));
    const mu=a.reduce((s,v)=>s+v,0)/a.length;
    const pv=a.reduce((s,v)=>s+(v-mu)**2,0)/a.length;
    formula+=n*(a.length-n)/(a.length-1)*pv;
  }
  const distribution={};
  for(const x of sums)distribution[x]=(distribution[x]||0)+1;
  const mean=sums.reduce((a,b)=>a+b)/sums.length;
  const variance=sums.reduce((z,x)=>z+(x-mean)**2,0)/sums.length;
  if(Math.abs(variance-formula)>1e-12)throw Error('finite population variance');
  return {assignments:sums.length,support:Object.keys(distribution).length,distribution,mean,variance,
    count_at_least_two:sums.filter(x=>x>=2).length, frac_at_least_two:sums.filter(x=>x>=2).length/sums.length};
}
console.log(JSON.stringify(Object.fromEntries(Object.entries(F).map(([k,a])=>[k,audit(a)])),null,2));
