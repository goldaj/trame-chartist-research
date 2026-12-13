function exact(p,n,prev,memo=new Map()) {
  if (!p && !n) return [0,0];
  const key=[p,n,prev].join(',');
  if(memo.has(key)) return memo.get(key);
  const x = [];
  if(p) x.push(exact(p-1,n,1,memo).map(z=>z+(prev!==1)));
  if(n) x.push(exact(p,n-1,-1,memo).map(z=>z+(prev!==-1)));
  const out=[Math.min(...x.map(u=>u[0])),Math.max(...x.map(u=>u[1]))];
  memo.set(key,out);return out;
}
function transitions(a,prev) {return a.reduce((r,x,i)=>r+Number(x!==(i?a[i-1]:prev)),0);}
const kmax=6;
const counts=Object.fromEntries(['sure','impossible','ambiguous','unknownPrevAmbiguous','tieBreakMissesSome'].map(x=>[x,Array(kmax).fill(0)]));
let words=0,masks=0;const mm=new Map();
for(let len=1;len<=10;len++) for(let p=0;p<=len;p++) for(const prev of [-1,1]){
 const n=len-p;const vals=[];
 for(let mask=0;mask<2**len;mask++) {
  const a=Array.from({length:len},(_,i)=>(mask>>i)&1 ? 1 : -1);
  if(a.filter(x=>x===1).length!==p) continue;
  vals.push(transitions(a,prev));words++;
 }
 masks++;
 const [lo,hi]=exact(p,n,prev,mm);
 if(lo!==Math.min(...vals)||hi!==Math.max(...vals))throw Error('brute');
 const [L,H]=exact(p,n,-prev,mm);
 const tie=transitions([...Array(p).fill(1),...Array(n).fill(-1)],prev);
 for(let i=0;i<kmax;i++){
   const k=i+1;
   counts[k<=lo?'sure':k>hi?'impossible':'ambiguous'][i]++;
   if(Math.min(lo,L)<k && k<=Math.max(hi,H)) counts.unknownPrevAmbiguous[i]++;
   if(vals.some(v=>(v>=k)!==(tie>=k))) counts.tieBreakMissesSome[i]++;
 }
}
const a=[1,-1,1,-1],b=[1,1,-1,-1];
if(transitions(a,1)!==3||transitions(b,1)!==1)throw Error('contrast');
const closed=(packets)=>exact(packets[0].p,packets[0].n,packets[0].prev);
const packet={p:2,n:2,prev:1};
if(JSON.stringify(closed([packet,{p:0,n:3,prev:1}]))!==JSON.stringify(closed([packet,{p:4,n:0,prev:-1}]))) throw Error('prefix');
console.log(JSON.stringify({words,masks,counts,example:exact(2,2,1)}));
