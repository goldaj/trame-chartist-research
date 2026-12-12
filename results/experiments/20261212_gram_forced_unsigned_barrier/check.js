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
function possible(s,a){
  const n=a.length, end=(1<<n)-1;
  const sum=new Int32Array(end+1), safe=new Uint8Array(end+1);
  safe[0]=1;
  for(let m=1;m<=end;m++){
    const bit=m&-m;
    sum[m]=sum[m^bit]+a[31-Math.clz32(bit)];
  }
  let mask=0;
  for(let m=0;m<end;m++)if(safe[m]){
    for(let i=0;i<n;i++)if(!(m&(1<<i))){
      const k=m|(1<<i), z=s+sum[k];
      if(z>=3)mask|=2;
      else if(z<=-3)mask|=4;
      else safe[k]=1;
    }
  }
  return (safe[end]?1:0)|mask;
}
function audit(){
  const profile=Array(8).fill(0);
  let interiorForced=0,interiorEither=0,witness;
  for(let s=-2;s<=2;s++)for(const a of tuples(4,[-3,-2,-1,0,1,2,3])){
    let actual=0;
    for(const o of perm(a)){
      const v=first(s,o);actual|=v===0?1:v===1?2:4;
    }
    const p=possible(s,a);
    if(p!==actual)throw Error("profile");
    profile[p]++;
    if(Math.abs(s+a.reduce((n,x)=>n+x,0))<3 && !(p&1)){
      interiorForced++;
      if(p===6){interiorEither++;if(!witness)witness=[s,a];}
    }
  }
  return {profile,interiorForced,interiorEither,witness};
}
console.log(JSON.stringify(audit()));
