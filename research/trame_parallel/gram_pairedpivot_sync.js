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
function audit(){
  const out={};
  function sum(name,L,walk){
    let n=0,either=0,both=0,tie=0,exactFirst=null,close=0,mono=0,gap=Array(L).fill(0);
    walk(w=>{
      const [a,c]=stream(w),[b,d]=stream(w.map(x=>-x));
      n++;if(a||b)either++;if(a&&b){both++;gap[Math.abs(a-b)]++;}
      if(a&&a===b){tie++;if(!exactFirst||a<exactFirst.length)exactFirst=w.slice(0,a);}
      if(a&&b&&Math.abs(a-b)<=1)close++;
      if(c&&c===d)mono++;
      if(n%121===0)for(let k=1;k<=L;k++){
        if(stream(w.slice(0,k))[0]!==((a<=k)?a:0))throw Error('causality');
      }
    });
    out[name]={n,either,both,tie,loose_tie:mono,one_letter_apart_or_less:close,gap,exactFirst};
  }
  sum("permutation",9,f=>{
    const a=Array.from({length:9},(_,i)=>i);
    function go(i){if(i===9)return f(a);for(let j=i;j<9;j++){[a[i],a[j]]=[a[j],a[i]];go(i+1);[a[i],a[j]]=[a[j],a[i]];}}
    go(0);
  });
  sum("four_ranks",8,f=>{
    for(let v=0;v<4**8;v++){let u=v;f(Array.from({length:8},()=>{let x=u%4;u=Math.floor(u/4);return x;}));}
  });
  return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
