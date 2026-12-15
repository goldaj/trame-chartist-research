'use strict';
function ok(c){if(!c)throw Error('assertion')}
function parse(events,fixed=false){
 let seen=0,n=0,close=[];
 for(const category of events){
   if(category===null)continue;
   ok(Number.isInteger(category)&&category>=0&&category<3);
   seen|=1<<category;n++;
   const breadth=seen===7, expiry=n===4;
   if(expiry||(!fixed&&breadth)){
     close.push({n,seen,kind:breadth?(expiry?'both':'breadth'):'expiry'});
     n=0;seen=0;
   }
 }
 return {close,open:{seen,n}};
}
function* perm(freq,acc=[]){
 if(freq.every(x=>x===0)){yield acc;return}
 for(let i=0;i<freq.length;i++)if(freq[i]){
  const r=freq.slice();r[i]--;yield* perm(r,[...acc,i]);
 }
}
function main(){
 const A=[0,1,0,2,1,2], B=[0,0,1,1,2,2];
 ok(parse(A).close[0].n===parse(B).close[0].n);
 ok(parse(A).close[0].kind==='both'&&parse(B).close[0].kind==='expiry');
 const fixture=[A,B].map(e=>({dynamic:parse(e).close[0],fixed:parse(e,true).close[0]}));
 const words=[...perm([2,2,2])];ok(words.length===90);
 const counts={}, byFixedBit={}, byScalar={}, holes=Array.from({length:7},(_,i)=>i);
 let testedPrefixes=0, early=0, hitAtFour=0, expiryAtFour=0;
 for(const w of words){
  const final=parse(w);
  const a=final.close[0],f=parse(w,true).close[0];
  const k=a.n+':'+a.kind;
  counts[k]=(counts[k]??0)+1;
  (byFixedBit[f.seen]??=new Set()).add(k);
  (byScalar[f.n]??=new Set()).add(k);
  if(a.n<4) early++;
  if(a.kind==='both')hitAtFour++;
  if(a.kind==='expiry')expiryAtFour++;
  for(const i of holes){
    const pre=parse(w.slice(0,i));
    ok(JSON.stringify(pre.close)===JSON.stringify(final.close.slice(0,pre.close.length)));
    ok(JSON.stringify(final)===JSON.stringify(parse([...w.slice(0,i),null,...w.slice(i)])));
    testedPrefixes++;
  }
 }
 ok(early+hitAtFour+expiryAtFour===90);
 return {paths:words.length,first_close:counts,early_vs_fixed:early,prefix_checks:testedPrefixes,fixed_scalar_alias_classes:Object.fromEntries(Object.entries(byScalar).map(([k,v])=>[k,[...v].sort()])),fixed_bitset_alias_classes:Object.fromEntries(Object.entries(byFixedBit).map(([k,v])=>[k,[...v].sort()])),fixture};
}

console.log(JSON.stringify(main(),null,2));
