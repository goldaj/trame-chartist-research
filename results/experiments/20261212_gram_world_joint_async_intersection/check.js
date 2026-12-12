const q=[];for(let lo=0;lo<=2;lo++)for(let hi=lo;hi<=2;hi++)q.push([lo,hi]);
const states=q.flatMap(a=>q.map(b=>[a,b]));
const compare=(q,a)=>q[0]>a[1]?1:q[1]<a[0]?-1:0;
const contract=(q,a)=>[Math.max(q[0],a[0]),Math.min(q[1],a[1])];
function split(seq,sync){
  let a=seq[0],out=[];
  for(let i=1;i<seq.length;i++){
    const current=seq[i], s=current.map((v,j)=>compare(v,a[j]));
    const hit=s.some(Boolean);
    if(hit)out.push([i,...s]);
    a=(sync&&hit)?current:current.map((v,j)=>s[j]?v:contract(v,a[j]));
  }
  return out;
}
const stats={cases:0,same:0,syncDouble:0,asyncDouble:0,syncBoundaries:0,asyncBoundaries:0,asyncMore:0,asyncLess:0};
let witness;
for(const a of states)for(const b of states)for(const c of states){
  const p=[a,b,c],x=split(p,true),y=split(p,false);
  stats.cases++;stats.same+=Number(JSON.stringify(x)===JSON.stringify(y));
  stats.syncBoundaries+=x.length;stats.asyncBoundaries+=y.length;
  stats.syncDouble+=x.filter(z=>Boolean(z[1]&&z[2])).length;
  stats.asyncDouble+=y.filter(z=>Boolean(z[1]&&z[2])).length;
  stats.asyncMore+=+(y.length>x.length);stats.asyncLess+=+(y.length<x.length);
  for(let i=1;i<=3;i++)for(const [v,s] of [[x,true],[y,false]])if(JSON.stringify(split(p.slice(0,i),s))!==JSON.stringify(v.filter(z=>z[0]<i)))throw Error('suffix leak');
  if(!witness&&y.length>x.length)witness={p,x,y};
}
console.log(JSON.stringify({stats,witness},null,2));