function run(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 function C(n,k){if(n<0||k<0||k>n)return 0;let z=1;for(let i=1;i<=k;i++)z=z*(n-i+1)/i;return Math.round(z)}
 function comp(n,k){return k===0?+(n===0):C(n-1,k-1)}
 function counts(word){let s=word[0],B=word.reduce((a,b)=>a+b,0),r=1,K=0;while(r<word.length&&word[r]===s)r++;for(let j=1;j<word.length;j++)K+=word[j]!==word[j-1];return [s,B,K,r]}
 function formula(n,s,B,K,r){
  if(r===n)return +(K===0&&B===s*n);
  if(r<1||r>=n||K<1||K>n-r)return 0;
  // after first run, there are K positive-length runs alternating from 1-s.
  let ones=s===0?Math.ceil(K/2):Math.floor(K/2),zeros=K-ones,U=B-s*r,V=n-r-U;
  return comp(U,ones)*comp(V,zeros)
 }
 let summaries=[],allchecks=0,allwords=0;
 for(let n=2;n<=12;n++){
  let map=new Map(),marg=new Map();
  for(let i=0;i<2**n;i++){let w=Array.from({length:n},(_,j)=>(i>>j)&1),[s,B,K,r]=counts(w),key=[s,B,K,r].join(","),k=[s,K,r].join(",");map.set(key,(map.get(key)||0)+1);marg.set(k,(marg.get(k)||0)+1);allwords++}
  let formulaMass=0,nonzero=0,maxMultiplicity=0;
  for(let s=0;s<2;s++)for(let B=0;B<=n;B++)for(let K=0;K<n;K++)for(let r=1;r<=n;r++){
   let f=formula(n,s,B,K,r);assert(f===(map.get([s,B,K,r].join(","))||0),"joint composition");formulaMass+=f;nonzero+=f>0;maxMultiplicity=Math.max(maxMultiplicity,f);allchecks++;
   if(B===0){let expected=r===n?+(K===0):C(n-r-1,K-1);if(K===0&&r<n)expected=0;assert(expected===(marg.get([s,K,r].join(","))||0),"marg composition");allchecks++}
  }
  assert(formulaMass===2**n&&nonzero===map.size&&marg.size===2+n*(n-1),"totals");
  summaries.push({n,words:2**n,nominal_turn_run:2*n*n,legal_turn_run:marg.size,nominal_joint_rank:2*(n+1)*n*n,legal_joint_rank:map.size,maxMultiplicity,uniform_state_impossible:1-marg.size/(2*n*n),uniform_word_prior_state_multiplicities:[...marg.values()].sort((a,b)=>a-b).filter((_,i,a)=>i===0||a[i]!==a[i-1])});
 }
 return {allchecks,allwords,summaries};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));