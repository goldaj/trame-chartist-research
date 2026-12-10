/* A signed moment robust to every assignment of neutral letters. */
function state(w){
  let m=0,r=0,total=0,k0=0;
  for(let i=0;i<w.length;i++){
    const a=2*i-w.length+1;
    m+=a*w[i];total+=w[i];
    if(!w[i]){r+=Math.abs(a);k0++;}
  }
  return {m,r,total,k0};
}
function scan(w){
  const first=[0,0,0];
  for(let k=4;k<=w.length;k++){
    const {m,r,total,k0}=state(w.slice(0,k));
    const conflict=m*total<0;
    [conflict&&Math.abs(m)>r,conflict,Math.abs(total)>k0].forEach((a,i)=>{if(a&&!first[i])first[i]=k;});
  }
  return first;
}
function audit(){
  const c={words:3**8,robust:0,plain:0,robust_sum:0,shifted_first:0,exact_extrema:0};let witness=null;
  for(let k=0;k<c.words;k++){
    const w=Array.from(k.toString(3).padStart(8,"0"),x=>Number(x)-1);
    const [a,b,d]=scan(w);
    if(a&&(!b||a<b||scan(w.slice(0,a))[0]!==a))throw Error("prefix");
    c.robust+=!!a;c.plain+=!!b;c.robust_sum+=!!d;c.shifted_first+=a!==b;
    if(a!==b&&!witness)witness={w,cuts:[a,b,d]};
    if(k<3**6){
      const q=w.slice(2),{m,r,k0}=state(q);let low=Infinity,high=-Infinity;
      for(let j=0;j<2**k0;j++){
        let at=0;
        const z=state(q.map(v=>v||((j>>at++&1)?1:-1))).m;
        low=Math.min(low,z);high=Math.max(high,z);
      }
      if(low!==m-r||high!==m+r)throw Error("tight");
      c.exact_extrema++;
    }
  }
  if(!witness||!c.robust)throw Error("no closure");
  return {counts:c,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
