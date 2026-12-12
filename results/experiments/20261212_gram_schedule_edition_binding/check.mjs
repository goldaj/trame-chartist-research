function need(x){if(!x)throw new Error('invariant');}
const newCounters=()=>({scenarios:0,prefixesReused:0,oldBoundariesErased:0,wrongEditionEarly:0,obsoleteSameStep:0,ignoredOldLate:0});
function run(e0,r0,a,e1,r1){
  let pending=0,e=e0,closed=false;
  const h=[],out=[];
  for(let t=0;t<5;t++){
    const obs=[],evt=[];
    if(t===0)obs.push(['notice',0,e0]);
    if(t===a){
      obs.push(['notice',1,e1]);
      if(closed)evt.push(['superseded',0]);
      pending=1; e=e1; closed=false;
    }
    for(const [rev,r] of [[0,r0],[1,r1]])if(t===r) {
      obs.push(['result',rev]);
      if(rev===pending&&!closed){closed=true;evt.push(['close',rev]);}
      else evt.push(['ignored',rev]);
    }
    h.push(obs);out.push({phase:closed?3:t<e?1:2,active:pending,evt});
  }
  return {h,out};
}
const c=newCounters(),seen=new Map();
for(let e0=1;e0<=2;e0++)for(let r0=e0;r0<=4;r0++)
for(let a=1;a<=3;a++)for(let e1=a;e1<=4;e1++)if(e0!==e1)for(let r1=e1;r1<=4;r1++){
  const {h,out}=run(e0,r0,a,e1,r1);
  c.scenarios++;
  need(out[r1].evt.some(([name,r])=>name==='close'&&r===1));
  if(r0<a){
    c.oldBoundariesErased++;
    need(out[r0].evt.some(([name,r])=>name==='close'&&r===0));
    need(out[a].evt.some(([name,r])=>name==='superseded'&&r===0));
  } else{
    c.ignoredOldLate++;
    need(out[r0].evt.some(([name,r])=>name==='ignored'&&r===0));
  }
  if(a<=r0&&r0<r1)c.wrongEditionEarly++;
  if(a===r0)c.obsoleteSameStep++;
  for(let t=0;t<5;t++){
    const key=JSON.stringify(h.slice(0,t+1)),v=JSON.stringify(out.slice(0,t+1));
    if(seen.has(key)){c.prefixesReused++;need(seen.get(key)===v);}
    else seen.set(key,v);
  }
}
need(c.ignoredOldLate+c.oldBoundariesErased===c.scenarios);

console.log(JSON.stringify(c));
