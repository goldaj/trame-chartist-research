const assert=require('node:assert/strict');
const N=Number(process.argv[2]||8), split=N/2;
const walks=Array.from({length:3**N},(_,n)=>Array.from({length:N},(_,i)=>Math.floor(n/3**i)%3-1));
function tokens(ds) {
  let x=0, hi=0, lo=0, f=null;
  const closed=[], pts=[];
  for(const d of ds){
    x+=d; hi=Math.max(hi,x); lo=Math.min(lo,x); pts.push(x);
    if(f===null){if(x)f=[Math.sign(x),1,Math.abs(x),1];}
    else{
      f[1]++;f[2]=Math.max(f[2],Math.abs(x));
      if(!x){f[3]=0;closed.push(f);f=null;}
    }
  }
  return {x,hi,lo,pts,closed,active:f,all:f?[...closed,f]:closed};
}
const key=JSON.stringify;
const data=walks.map(ds=>{
  const z=tokens(ds);
  const six=[z.hi,z.lo,z.x,...[-1,0,1].map(k=>ds.filter(d=>d===k).length)];
  return {z, sig:[key(six),key([six,z.all.map(v=>key(v)).sort()]),
    key([six,z.all.map(([s,t,,open])=>[s,t,open])]),
    key([six,z.closed,z.active?[z.active[0],z.active[1],Math.abs(z.x),1]:null]),
    key([six,z.all])]};
});
let causalChecks=0;
for(const ds of walks) {
  const change=ds.map((x,i)=>i<split?x:-x);
  const head=tokens(ds.slice(0,split)), alt=tokens(change.slice(0,split));
  assert.deepEqual(head,alt);
  for(const tail of [ds,change])assert.deepEqual(tokens(tail).closed.slice(0,head.closed.length),head.closed);
  causalChecks++;
}
const out={n:walks.length,causalChecks,thresholds:{}};
for(const dep of [2,3]) {
  const mappings=Array.from({length:5},()=>new Map());
  const targets=data.map(({z,sig})=>{
    const v=Math.sign(z.pts.find(x=>Math.abs(x)>=dep)||0);
    const actual=(z.all.find(t=>t[2]>=dep)||[0])[0];
    assert.equal(v,actual);
    sig.forEach((k,i)=>{
      const m=mappings[i];
      if(!m.has(k))m.set(k,new Set());
      m.get(k).add(v);
    });
    return v;
  });
  out.thresholds[dep]={touched:targets.filter(Boolean).length, arms:mappings.map((m,i)=>{
    const a={classes:m.size,certain:0,touchedCertain:0,opposite:0};
    data.forEach(({sig},j)=>{
      const q=m.get(sig[i]);
      if(q.size===1){a.certain++;if(targets[j])a.touchedCertain++;}
      if(q.has(-1)&&q.has(1))a.opposite++;
    });
    if(i===4)assert.equal(a.certain,walks.length);
    return a;
  })};
}
console.log(JSON.stringify(out,null,2));
