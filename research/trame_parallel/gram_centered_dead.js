/* First causal infeasibility for the centered return, finite 12-symbol fixture. */
function audit(){
  const W=12;let count=0,closures=0;
  let histogram={center:Array(W+1).fill(0),ordinary:Array(W+1).fill(0),naive:Array(W+1).fill(0)};
  const bins={}, memo=new Map();
  function viable(k,s,m,n,center){
    if(k===W)return false;
    const key=[k,s,center?m:0,Math.min(n,4),center].join(',');
    if(memo.has(key))return memo.get(key);
    for(const x of [-1,0,1]){
      const next=[k+1,s+x,m+(k+1)*x,n+(x!==0)];
      if((x!==0&&next[1]===0&&(!center||next[2]===0)&&next[3]>=4)||viable(...next,center)){
        memo.set(key,true);return true;
      }
    }
    memo.set(key,false);return false;
  }
  function visit(k,s,m,n,done,doneOrd,dead,deadOrd,deadNaive){
    if(k===W){
      count++;
      if(done){if(dead||deadOrd||deadNaive)throw Error('false exclusion');closures++;}
      else {if(!dead)throw Error('retained impossible word');histogram.center[dead]++;histogram.ordinary[deadOrd]++;histogram.naive[deadNaive]++;}
      return;
    }
    for(const x of [-1,0,1]){
      const j=k+1,u=s+x,h=m+j*x,b=n+(x!==0),remain=W-j;
      const o=doneOrd||(x!==0&&u===0&&b>=4),c=done||(x!==0&&u===0&&b>=4&&h===0);
      const e=dead||(!c&&!viable(j,u,h,b,true)?j:0);
      const f=deadOrd||(!o&&!viable(j,u,h,b,false)?j:0);
      const g=deadNaive||(!o&&(Math.abs(u)>remain||b+remain<4)?j:0);
      if(f&&(!e||f<e)||g&&(!f||g<f))throw Error('not ordered');
      visit(j,u,h,b,c,o,e,f,g);
    }
  }
  visit(0,0,0,0,false,false,0,0,0);
  if(closures!==42568||count!==531441)throw Error('mismatch with enumeration');
  for(const [k,v] of Object.entries(histogram)){
    bins[k]={never:v[0],by8:v.slice(1,9).reduce((a,b)=>a+b,0),
      beforeEnd:v.slice(1,W).reduce((a,b)=>a+b,0),first:v.findIndex((a,i)=>i>0&&a>0)};
  }
  return {count,closures,unclosed:count-closures,states:memo.size,bins,histogram};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
