function tokens(path){
  const marks=[];
  for(let i=1;i<path.length;i++){
    const [t,v]=path[i], prev=path[i-1][1];
    if(v!==prev)marks.push([t,v>prev?1:-1]);
  }
  return marks.map(x=>x.join(":")).join(",");
}
const stats={comparisons:0,underGuard:{},lastTouched:{}};let witness=null;
for(let bits=0;bits<16;bits++)for(let r=0;r<81;r++){
  const path=Array.from({length:4},(_,i)=>[i,(bits>>i)&1,i+Math.floor(r/(3**i))%3]);
  for(let t=1;t<=5;t++)for(let L=0;L<=2;L++){
    const plan=path.filter(row=>row[0]+L<t);
    const live=plan.filter(row=>row[2]<t);
    const missing=(live.length!==plan.length);
    const changed=tokens(plan)!==tokens(live);
    const a=stats.underGuard[L]??={anyUnavailable:0,differentSigns:0,totalObservations:0};
    a.anyUnavailable+=+missing;a.differentSigns+=+changed;a.totalObservations+=plan.length;
    if(L===2){
       if(missing||changed)throw Error('upper bound violated');
       if(plan.some(row=>row[0]+2===t))throw Error('strict checkpoint semantics');
       stats.comparisons++;
    }
    if(!witness&&L===1&&changed)witness={path,t,plan,live};
  }
}
console.log(JSON.stringify({stats,witness},null,2));