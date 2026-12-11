// node unit_transcript.cjs
const assert=require("node:assert/strict");const threshold=1.02;
function parse(seq,arm){
 const words=[];let anchor=100*(arm==="truth"?1:4);
 for(let i=0;i<seq.length;i++){
  const p=100*(1.01**seq[i])*(arm!=="truth"&&i<4?4:1);
  if(i===4){
   if(arm==="rebase")anchor/=4;
   if(arm==="reset")anchor=p;
   if(arm==="unknown"){words.push([i,"unknown"]);anchor=null;continue}
  }
  if(anchor===null)continue;
  const r=p/anchor,s=r>=threshold?1:r<=1/threshold?-1:0;
  if(s){words.push([i,s]);anchor=p;}
 }
 return words;
}
const stats={paths:0,prefix_checks:0,carry_mismatches:0,naive_diff:0,reset_diff:0,unknown_signals_after_gap:0};
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
for(let id=0;id<3**8;id++){
 let n=id,x=0;const a=[];for(let i=0;i<8;i++){x+=n%3-1;n=Math.floor(n/3);a.push(x)}
 const w=parse(a,"truth"),v=parse(a,"rebase");
 if(!eq(v,w))stats.carry_mismatches++;
 if(!eq(parse(a,"naive"),w))stats.naive_diff++;
 if(!eq(parse(a,"reset"),w))stats.reset_diff++;
 if(parse(a,"unknown").some(([i,k])=>i>=4&&typeof k==="number"))stats.unknown_signals_after_gap++;
 assert.deepEqual(parse(a.map(x=>-x),"rebase"),v.map(([t,s])=>[t,-s]));
 for(let i=0;i<=a.length;i++){
  assert.deepEqual(parse(a.slice(0,i),"rebase"),v.filter(([j])=>j<i));stats.prefix_checks++;
 }
 stats.paths++;
}
assert.equal(stats.carry_mismatches,0);assert.equal(stats.unknown_signals_after_gap,0);
console.log(JSON.stringify(stats,null,2));
