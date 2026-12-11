// node split_indicator_replay.cjs
const assert=require("node:assert/strict");
const split=4;
const state=()=>({e2:null,e5:null,close:null,range:[],diff:[]});
function rebase(s,f){
 for(const k of ["e2","e5","close"])if(s[k]!==null)s[k]/=f;
 for(const k of ["range","diff"])s[k]=s[k].map(x=>x/f);
}
function tick(s,row){
 const [lo,hi,c]=row;
 if(s.close!==null){
  s.range.push(Math.max(hi-lo,Math.abs(hi-s.close),Math.abs(lo-s.close)));
  s.diff.push(c-s.close);s.range=s.range.slice(-5);s.diff=s.diff.slice(-5);
 }
 const add=(a,b)=>a+b;
 s.e2=s.e2===null?c:s.e2+2/3*(c-s.e2);
 s.e5=s.e5===null?c:s.e5+1/3*(c-s.e5);s.close=c;
 const u=s.diff.map(x=>Math.max(0,x)).reduce(add,0),d=s.diff.map(Math.abs).reduce(add,0);
 return [s.e2/s.e5,s.range.reduce(add,0)/Math.max(1,s.range.length)/c,d?u/d:.5];
}
const out={cases:0,correctMismatches:0,rawEmaDirectionFlips:0,rawAtrFalseLarge:0,rawRsiDifferent:0};
for(let i=0;i<3**8;i++){
 const a=state(),b=state(),wrong=state();let p=100,n=i;
 for(let j=0;j<8;j++){
  p+=n%3-1;n=Math.floor(n/3);const raw=[p-1,p+1,p].map(v=>j<4?v*split:v);
  if(j===4)rebase(b,split);
  const x=tick(a,[p-1,p+1,p]),y=tick(b,raw),z=tick(wrong,raw);
  if(x.some((v,k)=>Math.abs(v-y[k])>1e-12))out.correctMismatches++;
  if(j===4){
   out.cases++;
   if((x[0]>1+1e-12)!==(z[0]>1+1e-12))out.rawEmaDirectionFlips++;
   if(z[1]>.10&&x[1]<=.10)out.rawAtrFalseLarge++;
   if(Math.abs(x[2]-z[2])>1e-12)out.rawRsiDifferent++;
  }
 }
}
assert.equal(out.correctMismatches,0);
console.log(JSON.stringify(out,null,2));
