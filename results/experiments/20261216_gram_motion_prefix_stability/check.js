const step=[-3,-1,1,3],prefixCounts={},finalPatterns={};
const run=(xs,k,scale=1)=>{
 let tokens=[],st=0,net=0,v=0,B=k==="third"?xs.reduce((s,x)=>s+Math.abs(x),0)/3:4*scale;
 for(let j=0;j<xs.length;j++){
  const z=xs[j];net+=z;v+=Math.abs(z);
  if(k==="fixed" ? j-st===1 : v>=B){
   tokens.push([j+1,Math.sign(net),j+1-st,k==="budget"?(v-B)/scale:null]);
   if(k==="third")break;
   if(k==="budget")B=(2*Math.abs(net)<=v?3:5)*scale;
   st=j+1;net=0;v=0;
  }
 }
 return tokens;
};
const types=["fixed","budget","third"],keys=(x)=>JSON.stringify(x);
for(const k of types){prefixCounts[k]={n:0,unclosed:0,firstChanged:0,anyChanged:0,earlyTokens:0,earlyTokensChanged:0};finalPatterns[k]=new Map();}
const test=a=>{
 const endpoint=a.reduce((s,x)=>s+x,0);
 for(const k of types){
  const before=run(a.slice(0,5),k),end=run(a,k),after=end.slice(0,before.length),r=prefixCounts[k];
  if(keys(end)!==keys(run(a.map(x=>7*x),k,7)))throw Error('unit-dependent');
  r.n++;r.unclosed+=+(before.length===0);r.earlyTokens+=before.length;
  if(before.length){
   r.firstChanged+=+(keys(before[0])!==keys(after[0]));
   r.anyChanged+=+(keys(before)!==keys(after));
   r.earlyTokensChanged+=before.filter((v,j)=>keys(v)!==keys(after[j])).length;
  }
  const b=finalPatterns[k].get(endpoint)??new Set();
  b.add(keys(end.map(x=>x[0])));finalPatterns[k].set(endpoint,b);
 }
};
const walk=(v=[])=>v.length===8?test(v):step.forEach(z=>walk([...v,z]));walk();
const out={counts:prefixCounts,patterns:Object.fromEntries(types.map(k=>[k,{sum:[...finalPatterns[k].values()].reduce((s,z)=>s+z.size,0),endpoints:finalPatterns[k].size,max:Math.max(...Array.from(finalPatterns[k].values(),x=>x.size))}]))};
if(types.slice(0,2).some(k=>out.counts[k].anyChanged))throw Error('causal revision');
console.log(JSON.stringify(out,null,2));
