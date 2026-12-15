function run(){
 const bars=Array.from({length:3},(_,l)=>Array.from({length:3-l},(_,k)=>[l,l+k])).flat();
 function extreme(v,max,excluded=-1){
    const l=v.filter((_,k)=>k!==excluded),a=max?Math.max(...l):Math.min(...l);
    const mask=v.reduce((s,z,i)=>s|((z===a&&i!==excluded)?(1<<i):0),0);
    return mask;
 }
 function sec(v,max){
    const p=max?Math.max(...v):Math.min(...v);
    const z=v.filter(w=>w!==p);if(!z.length)return 0;
    const q=max?Math.max(...z):Math.min(...z);
    return v.reduce((s,x,i)=>s|(x===q?1<<i:0),0);
 }
 function order(lo,hi){
    if(!lo||!hi)throw Error('missing');
    const min=v=>Math.log2(v&-v),max=v=>31-Math.clz32(v);
    return max(lo)<min(hi)?1:max(hi)<min(lo)?-1:0;
 }
 const M=new Map(),D=new Set(),C=new Set();let mismatch=0,cases=0;let example=null;
 for(let k=0;k<6**6;k++){
  const w=Array.from({length:6},(_,j)=>bars[Math.floor(k/6**j)%6]);
  const l=w.map(v=>v[0]),h=w.map(v=>v[1]);
  const L=extreme(l,false),H=extreme(h,true),S=sec(l,false),T=sec(h,true);
  const a=L+','+H,b=a+','+S+','+T,arr=[order(L,H)];
  for(let i=0;i<6;i++){
      const mask=~(1<<i),right=order(extreme(l,false,i),extreme(h,true,i));
      const fromToken=order((L&mask)||(S&mask),(H&mask)||(T&mask));
      mismatch+=right!==fromToken;arr.push(right);cases++;
  }
  const key=arr.join(',');if(!M.has(a))M.set(a,{n:0,answers:new Map()});
  const m=M.get(a);m.n++;
  if(!m.answers.has(key))m.answers.set(key,w);
  if(!example&&m.answers.size>1)example=[...m.answers.entries()].map(([key,v])=>({answers:key.split(',').map(Number),bars:v}));
  D.add(b);C.add(key);
 }
 if(mismatch||!example||cases!==6**7||order(63,63)!==0)throw Error('fixture');
 return {words:6**6,checks_removed:cases,test_mismatch:mismatch,primary_codes:M.size,two_level_codes:D.size,
      distinct_answer_vectors:C.size,ambiguous_primary_codes:[...M.values()].filter(m=>m.answers.size>1).length,
      words_in_ambiguous_primary:[...M.values()].filter(m=>m.answers.size>1).reduce((s,m)=>s+m.n,0),example};
}

console.log(JSON.stringify(run(),null,2));
