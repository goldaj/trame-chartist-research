const C={
  "hypothesis": "Unlabeled scale adaptation can reduce token damage when scale is nuisance, but cannot distinguish nuisance from actual absolute-amplitude signal",
  "seeds": [
    169,
    170,
    171,
    172,
    173
  ],
  "train": 4096,
  "monitor": 8192,
  "window": 64,
  "regimeLengths": [
    32,
    256
  ],
  "scales": [
    0.6,
    1.9
  ],
  "scenarios": [
    "latent amplitude",
    "absolute amplitude",
    "null"
  ],
  "classCorruption": 0.2,
  "controls": [
    "order-only",
    "joint frozen median",
    "joint causal median",
    "joint one-regime delayed witness"
  ],
  "backup": "no market claims; no price data"
};
const models=C.controls;
function make(seed,period){let state=seed;const u=()=>{state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296};
 return Array.from({length:C.train+C.monitor},(_,i)=>{let ord=+(u()<.5),size=.25+.75*u(),r=i<C.train?-1:Math.floor((i-C.train)/period),x=size*(r<0?1:C.scales[r%2]);return {ord,size,x,err:+(u()<.2),coin:+(u()<.5)};});}
function med(xs){let ys=xs.slice().sort((a,b)=>a-b),k=ys.length>>1;return ys.length%2?ys[k]:(ys[k-1]+ys[k])/2;}
const out={};for(const period of C.regimeLengths){
 const run={};for(const seed of C.seeds){
  const a=make(seed,period),fixed=med(a.slice(0,C.train).map(f=>f.x));
  const keys=a.map((f,i)=>{
   const m=end=>end<2?fixed:med(a.slice(Math.max(0,end-C.window),end).map(f=>f.x));
   return [f.ord,2*f.ord+ +(f.x>=fixed),2*f.ord+ +(f.x>=m(i)),2*f.ord+ +(f.x>=m(i-period))];
  });
  // Exclude the training warm-up from all models. Every forecast continues to use only earlier features.
  for(const kind of C.scenarios){
   const label=f=>kind==="null"?f.coin:f.ord^(+( (kind==="latent amplitude"?f.size:f.x)>=.625))^f.err;
   const modelsS=Array.from({length:4},()=>Array.from({length:4},()=>[0,0]));
   for(let i=period+C.window;i<C.train;i++)for(let m=0;m<4;m++)modelsS[m][keys[i][m]][label(a[i])]++;
   const tally=Array.from({length:4},()=>Array.from({length:3},()=>[[0,0],[0,0]]));
   for(let i=C.train;i<a.length;i++){const y=label(a[i]),j=(i-C.train)%period<16?1:2;
    for(let m=0;m<4;m++){const t=modelsS[m][keys[i][m]],p=+(t[1]>t[0]);for(const k of [0,j]){tally[m][k][y][0]+=+(p===y);tally[m][k][y][1]++;}}}
   (run[kind]??=[]).push(tally.map(m=>m.map(x=>50*(x[0][0]/x[0][1]+x[1][0]/x[1][1]))));
  }
 }
 out[period]=Object.fromEntries(Object.entries(run).map(([name,reps])=>[name,models.map((m,i)=>[m,[0,1,2].map(j=>+(reps.reduce((s,r)=>s+r[i][j],0)/reps.length).toFixed(3))])]));
} console.log(JSON.stringify(out,null,2));