const assert = require("node:assert/strict");
const T=["UUDDUUDD","UDUUDDUD"], alpha="UDF", N=8;
function ed(a,b){
  let x=Array.from({length:b.length+1},(_,i)=>i);
  for(let i=0;i<a.length;i++){
    const y=[i+1];
    for(let j=0;j<b.length;j++) y.push(Math.min(y[j]+1,x[j+1]+1,x[j]+(a[i]!==b[j])));
    x=y;
  }
  return x[b.length];
}
const rev=x=>[...x].reverse().join("");
const margin=x=>ed(x,T[1])-ed(x,T[0]);
const single=x=>x===1||x===2||x===4;
const flag=x=>x>0?1:x<0?2:4;
const trie=new Map(), gap=new Map();
function visit(p){
  const g=margin(p);gap.set(p,g);
  if(p.length)assert.ok(Math.abs(g-gap.get(p.slice(0,-1)))<=2);
  let flags=0;
  if(p.length===N){
    flags=flag(g);
    assert.ok(T.every(t=>ed(p,t)===ed(rev(p),rev(t))));
  } else for(const z of alpha)flags|=visit(p+z);
  if(Math.abs(g)>2*(N-p.length))assert.equal(flags,flag(g));
  trie.set(p,flags);
  return flags;
}
visit("");
const counts=new Map();
let r={total:0,nominal:{A:0,B:0,tie:0},two_early:0,two_wrong:0,two_reversed:0,two_tie:0,
       exact_early:0,exact_early_tie:0,bound_early:0,strict_histograms:{},early_examples:{},fixtures:trie.size};
for(const [w,fl] of trie){
 if(w.length!==N)continue;
 const c=[...alpha].map(x=>[...w].filter(v=>v===x).length).join(",");
 counts.set(c,(counts.get(c)||0)|fl);
 r.total++;r.nominal[fl===1?'A':fl===2?'B':'tie']++;
 let exact=0,bound=0,heur=0,hflag=0;
 for(let k=1;k<=N;k++){
  const p=w.slice(0,k),f=flag(gap.get(p)),q=flag(gap.get(p.slice(0,-1)));
  if(!exact&&single(trie.get(p)))exact=k;
  if(!bound&&Math.abs(gap.get(p))>2*(N-k))bound=k;
  if(!heur&&k>1&&f!==4&&f===q){heur=k;hflag=f;}
 }
 assert.ok(exact>0 && (!bound||bound>=exact));
 if(exact<N){r.exact_early++;r.exact_early_tie+=Number(fl===4);r.strict_histograms[exact]=(r.strict_histograms[exact]||0)+1;}
 if(bound&&bound<N)r.bound_early++;
 if(heur&&heur<N){
  r.two_early++;
  if(hflag!==fl){r.two_wrong++;r.two_tie+=Number(fl===4);r.two_reversed+=Number(fl!==4);
   if(!r.early_examples.heuristic)r.early_examples.heuristic={w,heur,hflag,fl};}
 }
 if(!r.early_examples.exact_not_margin&&exact<N&&(!bound||bound>=N))r.early_examples.exact_not_margin={w,exact,bound,fl};
}
r.count_cells=counts.size;r.count_mixed=[...counts.values()].filter(x=>!single(x)).length;r.count_mixed_A_B=[...counts.values()].filter(x=>(x&3)===3).length;
console.log(JSON.stringify(r,null,2));
