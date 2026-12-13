// node fixture.cjs (no dependencies)
const assert=require("node:assert/strict");
const R=x=>x.filter((s,i)=>i===0||x[i-1]!==s),N=x=>x.filter(s=>s!==0);
const on=(a,s)=>a.length>=3&&a.slice(-3).join(",")===[s,-s,s].join(",");
const counts={prefixes:0,active:0,flag_last_only_false_negatives:0,flag_previous_only_false_negatives:0,first_close_mismatches:0};let examples={};
for(let i=0;i<6561;i++){
 let n=i;const w=Array.from({length:8},()=>{const s=n%3-1;n=Math.floor(n/3);return s;}).reverse();
 for(const s of [-1,1]){
  let tail=[],flags=[],silent=false,first=0,local=0;
  for(let k=0;k<8;k++){
   const x=w[k];
   if(x===0)silent=true;
   else{
     if(tail.at(-1)!==x){tail.push(x);flags.push(false);if(tail.length>3){tail.shift();flags.shift();}}
     else if(silent)flags[flags.length-1]=true;
     silent=false;
   }
   const p=w.slice(0,k+1),a=on(R(N(p)),s)!==on(N(R(p)),s);
   const b=on(tail,s)&&(flags.at(-1)||flags.at(-2));
   counts.prefixes++;counts.active+=+a;assert.equal(a,b);
   if(a&&!first)first=k+1;if(b&&!local)local=k+1;
   if(a&&!flags.at(-1)){counts.flag_last_only_false_negatives++;examples.last_only??={s,p};}
   if(a&&!flags.at(-2)){counts.flag_previous_only_false_negatives++;examples.previous_only??={s,p};}
  }
  counts.first_close_mismatches+=+(first!==local);
 }
}
assert.equal(counts.first_close_mismatches,0);
console.log(JSON.stringify({counts,examples},null,2));