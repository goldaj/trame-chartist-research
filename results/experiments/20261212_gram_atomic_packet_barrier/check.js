function* tuples(n, domain, prefix=[]) {
  if(!n){yield prefix; return;}
  for(const x of domain) yield* tuples(n-1,domain,[...prefix,x]);
}
function* perm(a){
  if(!a.length){yield [];return;}
  for(let i=0;i<a.length;i++)for(const p of perm(a.filter((_,j)=>j!==i))) yield [a[i],...p];
}
function first(s,p){
  for(const x of p){s+=x;if(Math.abs(s)>=3)return Math.sign(s);}
  return 0;
}
function study(){
  let count={cases:0,permutations:0,atomic:0,certified:0,ambiguousAtomic:0,hidden:0,bothSigns:0};
  for(let s=-2;s<=2;s++) for(const a of tuples(4,[-3,-2,-1,0,1,2,3])){
    const z=s+a.reduce((n,x)=>n+x,0);
    const hi=s+a.reduce((n,x)=>n+Math.max(0,x),0);
    const lo=s+a.reduce((n,x)=>n+Math.min(0,x),0);
    const atomic=Math.abs(z)>=3 ? Math.sign(z):0;
    const cert=(z>=3 && lo>-3)?1:(z<=-3 && hi<3)?-1:0;
    const actual=new Set();
    count.cases++;
    for(const order of perm(a)){actual.add(first(s,order));count.permutations++;}
    if(cert!==(actual.size===1?[...actual][0]:0))throw Error("cert");
    if((hi>=3)!==actual.has(1) || (lo<=-3)!==actual.has(-1))throw Error("range");
    count.atomic+=atomic!==0;
    count.certified+=cert!==0;
    count.ambiguousAtomic+=atomic!==0 && cert===0;
    count.hidden+=atomic===0&&(actual.has(1)||actual.has(-1));
    count.bothSigns+=actual.has(1)&&actual.has(-1);
  }
  return count;
}
console.log(JSON.stringify(study()));
