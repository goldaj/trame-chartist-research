const q=[0,1,2], tags=[0,1,0,2,1];
function encode(vals,retro=false){
  const subs=new Map(),out=[];
  for(let n=0;n<vals.length;n++){
    const p=tags[n],v=retro&&p<2?vals[p===0?2:4]:vals[n];
    const had=subs.has(p),old=subs.get(p),prior=out.at(-1);
    subs.set(p,v);
    const order=[...subs.keys()].sort((a,b)=>a-b), last=order.at(-1), pre=order.at(-2);
    const value=subs.get(last), contrast=pre===undefined?null:Math.sign(value-subs.get(pre));
    out.push({value,period:last,contrast,kind:had?'revision':'new',changed:had?Math.sign(v-old):0,
              breakAtSameLatest:had&&prior.period===last&&prior.value===value&&prior.contrast!==contrast});
  }
  return out;
}
const stats={paths:0,prefixes:0,revisionEvents:0,revisionChangedValue:0,flippedStrict:0,flippedZero:0,retrospectiveChanges:0};
let witness;
for(const a of q)for(const b of q)for(const aa of q)for(const c of q)for(const bb of q){
  const seq=[a,b,aa,c,bb],x=encode(seq),later=encode(seq,true);
  stats.paths++;
  for(let i=1;i<=5;i++){
    if(JSON.stringify(encode(seq.slice(0,i)))!==JSON.stringify(x.slice(0,i)))throw Error('future revision');
    stats.prefixes++;
  }
  for(let i=0;i<5;i++){
    if(x[i].value!==later[i].value||x[i].contrast!==later[i].contrast)stats.retrospectiveChanges++;
    if(x[i].kind!=='revision')continue;
    stats.revisionEvents++;stats.revisionChangedValue+=+(x[i].changed!==0);
    if(!x[i].breakAtSameLatest)continue;
    if(x[i-1].contrast*x[i].contrast<0){stats.flippedStrict++;if(!witness)witness={seq,old:x[i-1],new:x[i]}}
    else stats.flippedZero++;
  }
}
console.log(JSON.stringify({stats,witness},null,2));