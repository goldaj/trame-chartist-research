'use strict';
const dom=(a,b)=>a.every((x,j)=>x>=b[j]);
const eq=(a,b)=>a.every((x,j)=>x===b[j]);
function check(dim,levels) {
  const B=levels**dim;
  const symbols=Array.from({length:B},(_,i)=>Array.from({length:dim},(_,j)=>Math.floor(i/levels**j)%levels));
  const stats={words:0,prefixes:0,join:0,equalMaxOnly:0,afterAnyRecord:0,mismatch:0,falseEqualExample:null};
  const go=(word,front,max,seen,hadRecord,close=0,equal=0,after=0)=>{
    if(word.length){
      stats.words++; stats.join+=!!close;stats.equalMaxOnly+=!!equal;stats.afterAnyRecord+=!!after;
      if(equal&&!close&&!stats.falseEqualExample) stats.falseEqualExample={word:word.map(i=>symbols[i]),equal,after,close};
    }
    if(word.length===6) return;
    symbols.forEach((v,i)=>{
      const t=word.length+1, previous=front;
      const next=previous.some(p=>dom(p,v))?previous:previous.filter(p=>!dom(v,p)).concat([v]);
      const old=dom(max,v), atMax=eq(max,v), record=!old;
      const slow=old&&previous.length>=2&&next.length===1;
      const fast=!seen&&atMax;
      const nextMax=max.map((x,j)=>Math.max(x,v[j]));
      const nextSeen=record?eq(v,nextMax):seen||atMax;
      stats.prefixes++;
      if(slow!==fast||nextSeen!==(next.length===1)){stats.mismatch++;throw Error(JSON.stringify({word,v,next}));}
      go([...word,i],next,nextMax,nextSeen,hadRecord||t>1&&record,
        close||(fast?t:0),equal||(atMax?t:0),after||(atMax&&hadRecord?t:0));
    });
  };
  go([],[],Array(dim).fill(-1),false,false); return stats;
}
console.log(JSON.stringify({grid3x3:check(2,3),grid2x2x2:check(3,2)},null,2));
