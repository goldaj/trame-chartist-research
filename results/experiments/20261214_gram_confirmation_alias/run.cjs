'use strict';
const assert=require('node:assert/strict');
const S=[-2,-1,1,2], C=['all','strong','weak'];
function first(w, local,mode){
  let x=0;
  for(let i=0;i<w.length;i++){
    const [a,b]=w[i];
    if(local){
       for(const [j,z] of [[1,a],[2,b]]) if(z===2)x|=j;else if(z===-2)x&=~j;
    }else{
       if(a===2||b===2)x=1;
       if(a===-2||b===-2)x=0;
    }
    const strong=a===2||b===2;
    if(x&&a>0&&b>0&&(mode==='all'||mode==='strong'&&strong||mode==='weak'&&!strong))return i+1;
  }
  return 0;
}
const results=Object.fromEntries(C.map(mode=>[mode,{local:0,flat:0,rank_different:0,both_earlier:0,local_only:0,example:null}]));
for(let j=0;j<16**4;j++){
 let q=j,w=[];
 for(let i=0;i<4;i++){const k=q%16;w.push([S[k>>2],S[k&3]]);q=Math.floor(q/16);}
 for(const mode of C){
   const f=first(w,false,mode),l=first(w,true,mode),R=results[mode];
   R.flat+=!!f;R.local+=!!l;R.rank_different+=f!==l;R.local_only+=!!l&&!f;R.both_earlier+=!!l&&!!f&&l<f;
   assert(!f||l&&l<=f);
   if(mode==='strong')assert.equal(l,f);
   if(f!==l&&R.example===null)R.example={w,flat:f,local:l};
 }
}
console.log(JSON.stringify({n:16**4,results}));
