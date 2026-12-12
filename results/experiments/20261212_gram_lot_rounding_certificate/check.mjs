function need(b){if(!b)throw Error('fixture');}
function endpoints(s,n,l){
  return [Math.max(0,Math.ceil((s-n*(l-1))/l)),
    Math.min(Math.floor(s/l),Math.floor((s-n)/(l-1)))];
}
function possibilities(s,n,l){
  if(n===1)return new Set([Math.floor(s/l)]);
  const q=new Set();
  for(let size=1;size<=s-n+1;size++)
    for(const k of possibilities(s-size,n-1,l))q.add(Math.floor(size/l)+k);
  return q;
}
let bounds=0,pairs=0,certified=0,naiveRefuted=0,ambiguous=0,naiveRefutedEvenCertified=0;
for(let l=2;l<=5;l++){
  const rows=[];
  for(let n=1;n<=4;n++)for(let s=n;s<=18;s++){
    const [lo,hi]=endpoints(s,n,l),q=[...possibilities(s,n,l)];
    need(lo===Math.min(...q)&&hi===Math.max(...q)&&q.length===hi-lo+1);
    bounds++;rows.push({s,lo,hi,q});
  }
  for(const a of rows)for(const b of rows){
    const labels=new Set(a.q.flatMap(x=>b.q.map(y=>Math.sign(x-y))));
    const guessed=Math.sign(Math.floor(a.s/l)-Math.floor(b.s/l));
    const cert=a.lo>b.hi?1:a.hi<b.lo?-1:a.lo===a.hi&&b.lo===b.hi&&a.lo===b.lo?0:null;
    need(cert===null?labels.size>1:labels.size===1&&labels.has(cert));
    pairs++;
    if(cert!==null)certified++;else ambiguous++;
    if(labels.size>1||!labels.has(guessed))naiveRefuted++;
    if(cert!==null&&!labels.has(guessed))naiveRefutedEvenCertified++;
  }
}
need(endpoints(180,3,100).join(',')==='0,1');
need(endpoints(150,1,100).join(',')==='1,1');
need([60,60,60].map(x=>Math.floor(x/100)).reduce((x,y)=>x+y)===0);
const result={bounds,pairs,certified,ambiguous,naiveRefuted,naiveRefutedEvenCertified};

console.log(JSON.stringify(result));
