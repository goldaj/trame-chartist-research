const assert = require('node:assert/strict');
function frontier(small, large) {
  const close=(x,y)=>Math.abs(x-y)<1e-8;
  const output={};
  for (const year of ['2020','2021']) {
    const s=small[year], p=large[year], N=s.n;
    assert.equal(N,p.n);
    const ca=[[s.core_repairs,s.oracle_before-s.base],
      [p.with_modal,p.oracle_modal-s.base],
      [p.with_modal+p.union.new_repairs,p.expanded_oracle-s.base],
      [p.ordered.new_repairs,p.ordered.points],
      [p.rotated.new_repairs,p.rotated.points],
      [p.union.new_repairs,p.union.points],
      ...Object.values(s.rows).map(row=>[row.new_repairs,row.gain])];
    const solved=[];
    for (let n=1;n<=Math.floor(N/2);n++) {
      const w=50/n,W=50/(N-n);
      const pairs=ca.map(([m,q])=>Array.from({length:m+1},(_,x)=>x)
        .filter(x=>x<=n&&m-x<=N-n&&close(q,x*w+(m-x)*W)));
      const basePossible=Array.from({length:n+1},(_,x)=>x).some(x=>{
        const y=Math.round((s.base-x*w)/W);
        return y>=0&&y<=N-n&&close(x*w+y*W,s.base);
      });
      if (basePossible&&pairs.every(r=>r.length===1)) solved.push({n, w,W,pairs});
    }
    assert.equal(solved.length,1);
    const {n,w,W,pairs}=solved[0];
    const metrics=(idx)=> {
      const maxHeavy=pairs[idx][0],maxLight=ca[idx][0]-maxHeavy;
      assert(close(maxHeavy*w+maxLight*W,ca[idx][1]));
      return {maxHeavy,maxLight,budgets:[20,30,50,70].map(k=>{
        let best=null, guarantee=null;
        for (let R=0;R<=k;R++) {
          const gains=[];
          for (let j=0;j<=R;j++) if(j<=maxHeavy&&R-j<=maxLight) gains.push(j*w+(R-j)*W);
          if(gains.length===0)continue;
          if(best===null&&s.base+Math.max(...gains)-(k-R)*W>=60-1e-10)best=R;
          if(guarantee===null&&s.base+Math.min(...gains)-(k-R)*w>=60-1e-10)guarantee=R;
        }
        if(guarantee!==null)assert(best!==null&&guarantee>=best);
        return {k,best,guarantee};
      })};
    };
    output[year]={N,smallerTruthClass:n, largerTruthClass:N-n,base:s.base,menuModal:metrics(1),menuExpanded:metrics(2)};
  }
  return output;
}
if (require.main===module) {
  const fs=require('node:fs'), crypto=require('node:crypto');
  function load(path,sha) {
    const buf=fs.readFileSync(path);
    assert.equal(crypto.createHash('sha1').update('blob '+buf.length+'\0').update(buf).digest('hex'),sha);
    return JSON.parse(buf);
  }
  console.log(JSON.stringify(frontier(load(process.argv[2],'2d04b79f75952db554009ff9410bca50234b5244'),
    load(process.argv[3],'dd2e714b232ddf99cb4487e2dd30e36ca583af45')),null,2));
}
module.exports=frontier;
