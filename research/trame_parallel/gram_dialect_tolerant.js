/* Earliest cut where contextual thresholds improve over pooled and majority rules. */
function scan(w){
  const t=[new Array(5).fill(0),new Array(5).fill(0)],seen=[[0,0],[0,0]];
  const cut=[0,0,0];
  let witness=null;
  for(let i=0;i<w.length;i++){
    const [a,y,k]=w[i];seen[k][y]++;
    for(let b=0;b<=4;b++)t[k][b]+=(a>=b)!==Boolean(y);
    if(!seen.every(a=>a.every(Boolean)))continue;
    const local=Math.min(...t[0])+Math.min(...t[1]),pool=Math.min(...t[0].map((e,j)=>e+t[1][j]));
    const maj=seen.reduce((s,x)=>s+Math.min(...x),0);
    if(local>pool||local>maj)throw Error("nesting");
    if(pool-local>=2&&maj-local>=1&&!cut[0]){cut[0]=i+1;witness={local,pool,maj};}
    if(pool-local>=2&&!cut[1])cut[1]=i+1;
    if(local===0&&pool>0&&!cut[2])cut[2]=i+1;
  }
  return {cut,witness};
}
function brute(w){
  const counts=(f)=>w.reduce((s,[x,y,k])=>s+(f(x,k)!==Boolean(y)),0);
  let two=w.length,one=w.length;
  for(let q=0;q<5;q++)for(let r=0;r<5;r++){
    two=Math.min(two,counts((x,k)=>x>=(k?r:q)));
    if(q===r)one=Math.min(one,counts(x=>x>=q));
  }
  return {local:two,pool:one};
}
function audit(){
  let s=20261210;
  const rand=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return ((s>>>8)%16);};
  const c={words:8192,robust:0,gain_only:0,perfection:0,robust_with_errors:0,different_gain:0};let witness=null;
  for(let i=0;i<c.words;i++){
    const w=Array.from({length:12},()=>{const v=rand();return [v%4,(v>>2)&1,v>>3];});
    const p=scan(w),[a,b,d]=p.cut;
    if(a&&(!b||a<b))throw Error("nesting");
    c.robust+=!!a;c.gain_only+=!!b;c.perfection+=!!d;
    c.robust_with_errors+=!!a&&p.witness.local>0;c.different_gain+=a!==b;
    if(a){
      const zz=w.slice(0,a);
      if(scan(zz).cut[0]!==a)throw Error("prefix");
      const v=brute(zz);
      if(v.local!==p.witness.local||v.pool!==p.witness.pool)throw Error("brute");
      if(p.witness.local>0&&!witness)witness={w:zz,...p.witness};
    }
  }
  if(!witness)throw Error("no witness");
  return {counts:c,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
