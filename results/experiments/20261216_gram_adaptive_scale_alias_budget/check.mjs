const N=8, seq=(n)=>n===0?[[]]:seq(n-1).flatMap(a=>[1,2,3].map(x=>[...a,x]));
const target=x=>Number(x>=2), version=x=>Number(x>=2);
const emit=(x,v)=>Number(x>=(v===0?1:3));
const stream=a=>a.map((x,i)=>emit(x,version(a[i-1]??1)));
const arms={relative:new Map(),versioned:new Map(),dual:new Map(),static:new Map()};
let rewritten=0,pathsChanged=0,pastCases=0;
const ps=seq(N);
for(const a of ps){
 const ref=stream(a), ext=stream(a.concat([1,3]));
 if(ref.some((x,i)=>x!==ext[i]))throw Error("prefix");
 const end=version(a.at(-1));let changed=false;
 a.forEach((x,i)=>{
  const v=version(a[i-1]??1), b=ref[i], t=target(x);
  const keys={relative:b,versioned:2*v+b,dual:2*t+b,static:t};
  for(const [arm,key] of Object.entries(keys)){
    const c=arms[arm].get(key)||[0,0];c[t]++;arms[arm].set(key,c);
  }
  if(i>=N-1)return;
  pastCases++;
  if(emit(x,end)!==b){rewritten++;changed=true;}
 });
 pathsChanged+=Number(changed);
}
const pass=m=>[...m.values()].filter(c=>!c[0]||!c[1]).reduce((a,c)=>a+c[0]+c[1],0);
const total=ps.length*N;
console.log(JSON.stringify({paths:ps.length,total,pastCases,rewritten,pathsChanged,
 armStats:Object.fromEntries(Object.entries(arms).map(([k,m])=>[k,{cells:m.size,certs:pass(m),pct:100*pass(m)/total}]))},null,2));
