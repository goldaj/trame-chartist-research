// Run with Node.js. Exhaustive certificate check, no real data.
const N=8;
const total=x=>x.reduce((a,b)=>a+b,0);
function split(x){
  const m=total(x); if(m===0)return 0;
  let s=0; for(let k=1;k<=N;k++){s+=x[N-k];if(4*s>=m)return k;}
  throw Error('unreachable');
}
function solve(){
  const stats={words:3**N, nonzero:0, variants:0, fragileVariants:0,
    safeEither:0, conservativeEither:0, safeBySign:{up:0,down:0}, strictExtra:null, nullWordPerturbations:0};
  for(let id=0;id<3**N;id++){
    let j=id;
    const x=Array.from({length:N},()=>{const v=j%3;j=Math.floor(j/3);return v;});
    const m=total(x),k=split(x);
    if(k===0){stats.nullWordPerturbations+=N; continue;}
    stats.nonzero++;
    const score=r=>4*total(x.slice(N-r))-m;
    const f=score(k),g=score(k-1);
    let ok=true;
    for(const d of [1,-1]){
      const elig=x.map((v,i)=>[v,i]).filter(([v])=>v+d>=0&&v+d<=2);
      const zone=Array.from({length:3},()=>false);
      let brute=true;
      for(const [,i] of elig){
        zone[i>=N-(k-1)?2:i>=N-k?1:0]=true;
        const y=x.slice();y[i]+=d;
        stats.variants++;
        if(split(y)!==k){brute=false;stats.fragileVariants++;}
      }
      const exact=zone.every((have,z)=>!have||
        (m+d>0&&f+d*(z===0?-1:3)>=0&&g+d*(z===2?3:-1)<0));
      if(exact!==brute)throw Error('certificate mismatch');
      if(exact&&elig.length)stats.safeBySign[d===1?'up':'down']++;
      ok=ok&&exact;
    }
    const conservative=m>1&&f>=3&&g<=-4;
    if(conservative&&!ok)throw Error('band not conservative');
    if(conservative)stats.conservativeEither++;
    if(ok){
      stats.safeEither++;
      if(!conservative&&!stats.strictExtra)stats.strictExtra={x,k,f,g};
    }
  }
  return stats;
}
console.log(JSON.stringify(solve(),null,2));
