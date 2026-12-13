function* composition(q,n){
  if(n===1){yield [q];return;}
  for(let a=1;a<=q-n+1;a++)for(const tail of composition(q-a,n-1))yield [a,...tail];
}
const key=(i,e)=>i+":"+e;
let compositions=0,thresholds=0,observations=0,forced=0,tuples=0;
for(let q=1;q<=14;q++)for(let n=1;n<=q;n++){
 const c=[...composition(q,n)];
 compositions+=c.length;
 for(let k=1;k<=q;k++){
   const exact=new Set(), expected=new Set();
   for(const a of c){
     let sum=0;
     for(let i=0;i<n;i++){
       sum+=a[i];
       if(sum>=k){exact.add(key(i+1,sum-k));break;}
     }
   }
   for(let i=Math.max(1,k-q+n);i<=Math.min(n,k);i++){
     if(i===n){expected.add(key(i,q-k));continue;}
     for(let e=0;e<=q-(n-i)-k;e++)expected.add(key(i,e));
   }
   if(exact.size!==expected.size||[...exact].some(x=>!expected.has(x)))throw Error("bounds");
   tuples+=exact.size;
   forced+=new Set([...exact].map(x=>x.split(":")[0])).size===1;
   thresholds++;
   observations+=c.length;
 }
}
console.log(JSON.stringify({compositions,thresholds,observations,forced,tuples}));
