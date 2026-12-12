function need(b){if(!b)throw Error('fixture');}
const any=[-Infinity,Infinity];
function intersect(a,b){
  const lo=Math.max(a[0],b[0]),hi=Math.min(a[1],b[1]);
  return lo<=hi?[lo,hi]:null;
}
function merge(intervals){
  const out=[];
  for(const a of intervals.filter(Boolean).sort((a,b)=>a[0]-b[0])){
    const last=out.at(-1);
    if(last&&a[0]<=last[1])last[1]=Math.max(last[1],a[1]);
    else out.push(a.slice());
  }
  return out;
}
function constraints(p){return p.slice(1).map((x,i)=>[(x-p[0]-1)/(i+1),(x-p[0]+1)/(i+1)]);}
function brute(q){
  const out=[];
  for(let omit=-1;omit<q.length;omit++){
    let a=any;
    for(let i=0;i<q.length&&a;i++)if(i!==omit)a=intersect(a,q[i]);
    if(a)out.push(a);
  }
  return merge(out);
}
function first(p){
  let a=any,b=[any],strict=null,robust=null,checks=0;
  const qs=constraints(p);
  for(let i=0;i<qs.length;i++){
    const q=qs[i],next=merge([...b.map(v=>intersect(v,q)),a]);
    a=a&&intersect(a,q); b=next;
    const slow=brute(qs.slice(0,i+1));
    need(JSON.stringify(slow)===JSON.stringify(b));
    checks++;
    if(strict===null&&!a)strict=i+1;
    if(robust===null&&!b.length)robust=i+1;
    need(strict===null||robust===null||strict<=robust);
  }
  return {strict,robust,checks};
}
const spike=first([0,1,2,9,4,5,6,7,8]);
const shift=first([0,1,2,3,7,11,15,19,23]);
need(spike.strict!==null&&spike.robust===null&&shift.robust>shift.strict);
let out={paths:3**8,strictStops:0,robustStops:0,checks:0,deferredToCensor:0,
finiteDelay:{},spike,shift};
for(let k=0;k<out.paths;k++){
  let b=k,p=[0];
  for(let i=0;i<8;i++){const d=b%3-1;b=Math.floor(b/3);p.push(p.at(-1)+d);}
  const x=first(p);out.checks+=x.checks;
  out.strictStops+=Number(x.strict!==null);
  out.robustStops+=Number(x.robust!==null);
  if(x.strict!==null&&x.robust===null)out.deferredToCensor++;
  if(x.robust!==null){const d=x.robust-x.strict;out.finiteDelay[d]=(out.finiteDelay[d]||0)+1;}
}

console.log(JSON.stringify(out));
