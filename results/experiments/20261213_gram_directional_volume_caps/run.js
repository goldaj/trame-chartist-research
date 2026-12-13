console.log(JSON.stringify((() => {
  function signInterval(lo,hi) { return lo>0 ? 1 : hi<0 ? -1 : 0; }
  function update(v,b,s,t,x,y) {
    if (x<0 || y<0 || x>b || y>s || x+y>t) return null;
    return [v+x-y,b-x,s-y,t-x-y];
  }
  function prove(v,b,s,t) {
    return signInterval(v-Math.min(s,t), v+Math.min(b,t));
  }
  function check(x) { if (!x) throw new Error('invariant'); }
  check(update(1,1,1,1,1,1)===null);
  const c={cases:0,bulk:0,typed:0,extra:0,posExtra:0,negExtra:0,transitions:0,certifiedTransitions:0};
  for(let v=-4;v<=4;v++)
    for(let b=0;b<=4;b++) for(let s=0;s<=4;s++) for(let t=0;t<=4;t++) {
      const cert=prove(v,b,s,t),base=signInterval(v-t,v+t);
      const reach=[];
      for(let x=0;x<=b;x++) for(let y=0;y<=s;y++) if(x+y<=t) reach.push([x,y,v+x-y]);
      const outcomes=reach.map(r=>r[2]);
      check(Math.min(...outcomes)===v-Math.min(s,t));
      check(Math.max(...outcomes)===v+Math.min(b,t));
      if (base) check(base===cert);
      c.cases++;c.bulk+=!!base;c.typed+=!!cert;
      if(cert && !base){c.extra++;c.posExtra+=cert===1;c.negExtra+=cert===-1;}
      for(const [x,y] of reach){
        const args=update(v,b,s,t,x,y);
        check(args!==null);
        if(cert) {check(prove(...args)===cert);c.certifiedTransitions++;}
        c.transitions++;
      }
    }
  return c;
})(), null, 2));
