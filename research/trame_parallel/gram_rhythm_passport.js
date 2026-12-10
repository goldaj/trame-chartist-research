/* Persistence of a rate inside two causal open intervals. */
const K=[[1,2],[1,3],[2,3],[1,4],[3,4],[1,5],[2,5],[3,5],[4,5]];
function mask(a,b,n){
  let m=0,lo=Math.min(a,b),hi=Math.max(a,b);
  for(let i=0;i<K.length;i++){
    const [p,d]=K[i];
    if(lo*d<p*n&&hi*d>p*n)m|=(1<<i);
  }
  return m;
}
function scan(x,y){
  let a=0,b=0,last=0;
  const cut=[0,0,0,0];
  for(let n=1;n<=x.length;n++){
    a+=x[n-1];b+=y[n-1];
    const m=mask(a,b,n),same=((m&-m)===(last&-last));
    if(n>=4){
      const guards=[last&&m,last&m,last&&m&&same,(last&m)&&!same];
      for(let j=0;j<4;j++)if(guards[j]&&!cut[j])cut[j]=n;
    }
    last=m;
  }
  return cut;
}
function audit(){
  const words=Array.from({length:256},(_,i)=>Array.from(i.toString(2).padStart(8,"0"),Number));
  const c={words:65536,any:0,common:0,same_simplest:0,common_different_simplest:0,diff_any_common:0,diff_common_same:0};
  const witness={};
  for(const x of words)for(const y of words){
    const t=scan(x,y),[a,b,d,f]=t;
    if(d&&(!b||d<b)||b&&(!a||b<a)||f&&(!b||f<b))throw Error("nesting");
    c.any+=!!a;c.common+=!!b;c.same_simplest+=!!d;c.common_different_simplest+=!!f;c.diff_any_common+=a!==b;c.diff_common_same+=b!==d;
    if(a&&!b)witness.disjoint??={x,y,t};
    if(f)witness.different??={x,y,t};
    for(let i=0;i<4;i++)if(t[i]&&scan(x.slice(0,t[i]),y.slice(0,t[i]))[i]!==t[i])throw Error("prefix");
  }
  if(!witness.disjoint||!witness.different)throw Error("degenerate");
  return {counts:c,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
