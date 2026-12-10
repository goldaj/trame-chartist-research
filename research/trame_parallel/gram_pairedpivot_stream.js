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
function brute(w){
  let s=0,u=0,v=0;
  for(let i=0;i<w.length;i++)for(let j=i+1;j<w.length;j++){
    if(w[i]>=w[j])continue;
    let a=0,b=0;
    for(let k=j+1;k<w.length;k++){
      if(!a&&w[i]<w[k]&&w[k]<w[j])a=k+1;
      if(!b&&w[k]<w[i])b=k+1;
    }
    if(a&&(!u||a<u))u=a;
    if(b&&(!v||b<v))v=b;
    if(a&&b&&(!s||Math.max(a,b)<s))s=Math.max(a,b);
  }
  return [s,u&&v?Math.max(u,v):0];
}
function audit(){
  let output={};
  function accum(k,n,walk){
    let out={n,words:0,strict:0,loose:0,removed:0,delayed:0,histo:Array.from({length:n+1},()=>[0,0]),example:null};
    walk(w=>{
      const a=stream(w),b=brute(w);
      if(a[0]!==b[0]||a[1]!==b[1])throw Error('not equivalent');
      out.words++;
      out.histo[a[0]][0]++;out.histo[a[1]][1]++;
      if(a[0])out.strict++;
      if(a[1])out.loose++;
      if(a[0]>a[1])out.delayed++;
      if(!a[0]&&a[1])out.removed++;
      if((!a[0]||a[0]>a[1])&&a[1]&&(!out.example||a[1]<out.example.loose))
        out.example={prefix:w.slice(0,a[1]),loose:a[1],strict:a[0]};
    });
    output[k]=out;
  }
  accum("permutations",9,f=>{
    const a=Array.from({length:9},(_,i)=>i);
    function go(i){if(i===9)return f(a);for(let j=i;j<9;j++){[a[i],a[j]]=[a[j],a[i]];go(i+1);[a[i],a[j]]=[a[j],a[i]];}}
    go(0);
  });
  accum("with_ties",7,f=>{
    for(let v=0;v<4**7;v++){let u=v;f(Array.from({length:7},()=>{let x=u%4;u=Math.floor(u/4);return x;}));}
  });
  return output;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
