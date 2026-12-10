function audit() {
  const N=8, total=3**N;
  function verify(w) {
    let h=[0];for(let x of w)h.push(h.at(-1)+x);
    for(let n=2;n<h.length;n++){
      const chord=(a,b,j)=>(h[b]-h[a])*(j-a)-(h[j]-h[a])*(b-a);
      const r=h.slice(1,n).map((_,j)=>chord(0,n,j+1));
      let lo=Math.min(...r),hi=Math.max(...r);
      let expected=[lo<=0&&hi>=0&&(lo!==0||hi!==0),lo<=0&&hi>=0,lo<0&&hi>0];
      const masks=[];
      for(let arm=0;arm<4;arm++){
        let s=arm%2===0?1:-1,strict=arm<2,m=0,best=Infinity;
        for(let v=0;v<(1<<(n-1));v++){
          let ok=true,a=0,len=0;
          for(let b=1;b<=n&&ok;b++)if(b===n||v&(1<<(b-1))){
            for(let j=a+1;j<b;j++){const d=s*chord(a,b,j);if(d<0||(strict&&d===0)){ok=false;break;}}
            a=b;len++;
          }
          if(!ok||len>best)continue;
          if(len<best){best=len;m=v;}else m&=v;
        }
        masks.push(m);
      }
      let [u,v,x,y]=masks;
      let actual=[!!(u&&v&&!(u&v)),!!(u&&v),!!(x&&y&&!(x&y))];
      if(actual.toString()!==expected.toString())throw Error(JSON.stringify({w,n,actual,expected}));
    }
  }
  for(let i=0;i<total;i++)verify(Array.from({length:N},(_,k)=>Math.floor(i/3**(N-k-1))%3-1));
  let seed=20261210;
  for(let i=0;i<512;i++)verify(Array.from({length:N},()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%17)-8));
  return {ternary_words:total,additional_words:512,prefixes:(total+512)*(N-1),comparisons:3*(total+512)*(N-1),mismatches:0};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
