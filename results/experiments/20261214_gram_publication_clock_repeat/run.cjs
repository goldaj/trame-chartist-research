'use strict';
const assert=require('node:assert/strict');
function first(seq){let prev=-1,len=0;for(let i=0;i<seq.length;i++){
  len=seq[i]===prev?len+1:1;prev=seq[i];if(len===3)return i+1;
}return 0;}
const D=[];
for(let a=1;a<8;a++)for(let b=1;a+b<8;b++)for(let c=1;a+b+c<8;c++)D.push([a,b,c,8-a-b-c]);
assert.equal(D.length,35);
let fake=0,rawN=0,pubN=0,distinctN=0,early=0,same=0,late=0,validPrefixes=0;
const examples={false_raw:null,deleted_real:null};
for(let i=0;i<16;i++){
 const w=Array.from({length:4},(_,j)=>(i>>j)&1);const p=first(w);
 for(const d of D){
  const grid=w.flatMap((v,i)=>Array(d[i]).fill(v)), starts=d.map((_,j)=>1+d.slice(0,j).reduce((a,b)=>a+b,0));
  const distinct=w.filter((v,j)=>j===0||v!==w[j-1]);const vr=first(grid),vp=p?starts[p-1]:0,vd=first(distinct);
  rawN+=!!vr;pubN+=!!vp;distinctN+=!!vd;
  if(vp)assert(vr&&vr<=vp);
  if(!vp&&vr){fake++;if(!examples.false_raw)examples.false_raw={w,d,vr};}
  if(vp&&!vd&&!examples.deleted_real)examples.deleted_real={w,d,vp};
  if(vp&&vr<vp)early++;if(vp&&vr===vp)same++;if(vp&&vr>vp)late++;
  for(let t=0;t<=8;t++){
   const k=starts.filter(s=>s<=t).length;const prefix=first(w.slice(0,k));
   assert.equal(prefix,p&&p<=k?p:0);
   assert.equal(first(grid.slice(0,t)),vr&&vr<=t?vr:0);
   validPrefixes++;
  }
 }
}
console.log(JSON.stringify({n:16*D.length,rawN,pubN,distinctN,fakes:fake,early,same,late,validPrefixes,examples}));
