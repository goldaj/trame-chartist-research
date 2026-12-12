function* comps(n,k,p=[]){
  if(k===1){yield [...p,n];return;}
  for(let i=0;i<=n;i++)yield* comps(n-i,k-1,[...p,i]);
}
function sum(x){return x.reduce((p,v)=>p+v,0);}
function go(){
  const output=[];
  for(const k of [2,3])for(const [wp,wn] of [[1,1],[9,11]]){
    const t={bins:k,weights:[wp,wn],count:0,joint_ties:0,marginal_ties:0,strict:0,mismatch:0};
    for(const a of comps(12,2*k)){
      const p=a.slice(0,k),n=a.slice(k);
      const h=Math.sign(wp*Math.max(...p)-wn*Math.max(...n));
      const m=Math.sign(wp*sum(p)-wn*sum(n));
      t.count++;t.joint_ties+=h===0;t.marginal_ties+=m===0;
      if(h && m){
        t.strict++;
        t.mismatch+=h!==m;
        if(!t.witness && h===-1 && m===1)t.witness={p,n};
      }
    }
    output.push(t);
  }
  return output;
}
console.log(JSON.stringify(go()));
