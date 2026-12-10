/* Exact O(n^2) stream for shared-anchor ordinal double crossings. */
function stream(w){
  const n=w.length,top=Array(n).fill(-Infinity),lowerTop=top.slice(),inner=Array(n).fill(false);
  let loose=0,strict=0,seenIn=false,seenLo=false;
  for(let k=1;k<n;k++){
    const x=w[k];
    for(let i=0;i<k;i++){
      const anchor=w[i];
      if(anchor<x&&x<top[i]){
        if(!strict&&x<lowerTop[i])strict=k+1;
        inner[i]=true;seenIn=true;
      }
      if(x<anchor&&anchor<top[i]){
        if(!strict&&inner[i])strict=k+1;
        lowerTop[i]=Math.max(lowerTop[i],top[i]);seenLo=true;
      }
      top[i]=Math.max(top[i],x);
    }
    if(!loose&&seenIn&&seenLo)loose=k+1;
  }
  return [strict,loose];
}
function stamp(w){
  const [a]=stream(w),[b]=stream(w.map(x=>-x));
  return a===b?a:0;
}
function audit(){
  const L=7, K=4**L,mask=new Uint16Array(K),counts=new Uint16Array(K);
  const a=Array.from({length:L},(_,i)=>i);
  function visit(){
    const t=stamp(a);
    for(let b=0;b<=L;b++)for(let c=b;c<=L;c++)for(let d=c;d<=L;d++){
      let i=0;
      for(const x of a)i=i*4+(x>=b)+(x>=c)+(x>=d);
      mask[i]|=1<<t;counts[i]++;
    }
  }
  function go(i){if(i===L)return visit();for(let j=i;j<L;j++){[a[i],a[j]]=[a[j],a[i]];go(i+1);[a[i],a[j]]=[a[j],a[i]];}}
  go(0);
  let n=0,tested=0,no=0,ambiguous=0,yes=0,sameDate=0,scheduled=0,fixture=null;
  for(let i=0;i<K;i++){
    const m=mask[i],cnt=counts[i];
    let u=i,w=Array(L);
    for(let h=L-1;h>=0;h--){w[h]=u%4;u=Math.floor(u/4);}
    let f=[0,0,0,0];
    for(const v of w)f[v]++;
    const fact=n=>n<2?1:n*fact(n-1);
    if(cnt!==f.reduce((a,b)=>a*fact(b),1))throw Error('missing refinement');
    if(stamp(w)!==0)throw Error('coarse false close');
    n++;tested+=cnt;
    if(m===1)no++;
    else if(m&1){ambiguous++;fixture??={w,mask:m,refinements:cnt};}
    else {yes++;if((m&(m-1))===0)sameDate++;}
    const ranks=Array(L).fill(0);
    const order=Array.from({length:L},(_,i)=>i).sort((a,b)=>w[a]-w[b]||a-b);
    order.forEach((v,i)=>ranks[v]=i);
    if(stamp(ranks))scheduled++;
  }
  return {n,tested,no,ambiguous,yes,sameDate,scheduled,fixture};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
