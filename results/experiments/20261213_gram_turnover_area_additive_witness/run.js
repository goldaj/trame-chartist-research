console.log(JSON.stringify((() => {
  function* perm(z){if(!z.length){yield [];return;}for(let i=0;i<z.length;i++)if(i===0||z[i]!==z[i-1])for(const p of perm(z.filter((_,k)=>k!==i)))yield [z[i],...p];}
  function area(r,v){
    let a=0, x=0, y=0;
    for(let i=0;i<r.length;i++){a+=x*v[i]-y*r[i];x+=r[i];y+=v[i];}
    return a;
  }
  const vol=[...perm([0,0,1,1,2,2])], c={words:729,allocations:vol.length,cases:0,volumeChanges:0,strictSignOpposites:0,timeZeroVolumeNonzero:0,volumeZeroTimeNonzero:0};
  let example;
  if(vol.length!==90)throw Error('count');
  for(let k=0;k<729;k++){
    const r=Array.from({length:6},(_,i)=>Math.floor(k/3**i)%3-1);
    const t=area(r,[1,1,1,1,1,1]);
    if(t!==r.reduce((a,x,i)=>a+(5-2*i)*x,0))throw Error('time weight');
    for(const v of vol){
      const f=area(r,v), u=area(r,v.map(x=>x-1));
      if(f!==t+u)throw Error('linearity');
      c.cases++;c.volumeChanges+=u!==0;c.strictSignOpposites+=f*t<0;
      c.timeZeroVolumeNonzero+=t===0&&f!==0;c.volumeZeroTimeNonzero+=t!==0&&f===0;
      if(!example && f*t<0)example={r,v,time:t,residual:u,area:f};
    }
  }
  return {...c,example};
})(), null, 2));
