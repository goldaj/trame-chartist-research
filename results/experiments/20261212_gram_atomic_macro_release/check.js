const vals=[0,1,2];
function trend(levels){const n=levels.length;return Math.sign(levels[n-1]-levels[n-2])}
function atom(copy,release,t){
  const cur=copy.slice(), seen=new Map();
  for(const x of release){
    if(x.available>=t)continue;
    if(seen.has(x.period)&&seen.get(x.period)!==x.value)throw Error('conflicting same edition');
    seen.set(x.period,x.value);
  }
  for(const [p,v] of seen)cur[p]=v;
  return trend(cur);
}
function rowwise(copy,changes){
  const cur=copy.slice();
  return changes.map(x=>{cur[x.period]=x.value;return trend(cur)});
}
const stats={cases:0,atomicChecks:0,rowsDifferent:0,revFirstFalseFlip:0,firstPrintFirstFalseFlip:0,eitherFalseFlip:0};let witness;
for(const a of vals)for(const b of vals)for(const c of vals)for(const bb of vals){
  const start=[a,b], r={period:1,value:bb,available:50}, n={period:2,value:c,available:50};
  const revFirst=[r,n], newFirst=[n,r],rv=rowwise(start,revFirst),nv=rowwise(start,newFirst);
  const old=trend(start),end=atom(start,newFirst,51);
  if(atom(start,revFirst,51)!==end||rv[1]!==end||nv[1]!==end||atom(start,revFirst,50)!==old)throw Error('atomic');
  stats.cases++;stats.atomicChecks+=4;stats.rowsDifferent+=+(rv[0]!==nv[0]);
  const vi=(x)=>x*old<0&&x*end<0;
  stats.revFirstFalseFlip+=+vi(rv[0]);stats.firstPrintFirstFalseFlip+=+vi(nv[0]);
  stats.eitherFalseFlip+=+(vi(rv[0])||vi(nv[0]));
  if(!witness&&vi(nv[0]))witness={start,newValue:c,revisedPrev:bb,old,end,revFirst:rv,newFirst:nv};
}
let rejected=false;
try{atom([0,1],[{period:1,value:0,available:50},{period:1,value:2,available:50}],51)}catch{rejected=true}
if(!rejected)throw Error('contradiction accepted');
console.log(JSON.stringify({stats,witness},null,2));