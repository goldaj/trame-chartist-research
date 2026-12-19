const pattern="0010111",n=pattern.length;
const rot=(w,k)=>w.slice(k)+w.slice(0,k);
const fix=k=>((k%n)+n)%n;
const phase=(a,b)=>{const k=Array.from({length:n},(_,i)=>i).filter(i=>rot(a,i)===b);if(k.length!==1)throw Error('not primitive');return k[0];};
if(new Set(Array.from({length:n},(_,i)=>rot(pattern,i))).size!==n)throw Error('fixture');
function score(noise){
 const tabs=Array.from({length:5},()=>new Map());let cases=0;
 for(let f=0;f<n;f++)for(const d of [-1,1])for(const e of noise){
   const a=rot(pattern,f),b=rot(pattern,fix(f+d+e)),k=phase(a,b);
   for(let j=0;j<n;j++)if(phase(rot(a,j),rot(b,j))!==k)throw Error('shared phase');
   const keys=[a,b,[...a].filter(v=>v==='1').length+':'+[...b].filter(v=>v==='1').length,a+'|'+b,k];
   keys.forEach((v,i)=>{const m=tabs[i];if(!m.has(v))m.set(v,[0,0]);m.get(v)[d===1?1:0]++;});
   cases++;
 }
 return {cases,measures:tabs.map(m=>({alphabet:m.size,mixed:[...m.values()].filter(x=>x[0]&&x[1]).length,
       correct:[...m.values()].reduce((s,x)=>s+Math.max(...x),0)}))};
}
const out=[[0],[2],[-1,0,1],[0,1,2,3,4,5,6]].map(score);
console.log(JSON.stringify(out,null,2));
