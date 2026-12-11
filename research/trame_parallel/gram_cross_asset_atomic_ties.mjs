import assert from "node:assert/strict";
const deltas=Array.from({length:9},(_,i)=>[Math.floor(i/3)-1,i%3-1]);
function scan(word, enumerate=false){
 let x=0,y=0,lo=0,hi=0,ar=[0],fixed=0;
 const closed=[];
 for(let i=0;i<word.length;i++){
  const [u,v]=word[i];
  if(!u&&!v)continue;
  const mid=x*v-y*u;
  if(enumerate){
   const xy=-y*u+(x+u)*v, yx=x*v-(y+v)*u;
   ar=ar.flatMap(a=>[a+xy,a+yx]);
  }else{
   lo+=mid-Math.abs(u*v);hi+=mid+Math.abs(u*v);
  }
  fixed+=-y*u+(x+u)*v;
  x+=u;y+=v;
  if(x===0&&y===0){
   closed.push(enumerate?[i+1,Math.min(...ar),Math.max(...ar),fixed]:[i+1,lo,hi,fixed]);
   lo=hi=fixed=0;ar=[0];
  }
 }
 return closed;
}
const stats={words:59049,closed:0,definite_nonzero:0,exact_zero:0,ambiguous:0,fabricated_fixed_nonzero:0};
for(let m=0;m<stats.words;m++){
 let n=m;const word=Array.from({length:5},()=>{const v=deltas[n%9];n=Math.floor(n/9);return v;});
 const arr=scan(word);
 assert.deepEqual(arr,scan(word,true));
 const flipped=scan(word.map(([u,v])=>[u,-v]));
 assert.deepEqual(flipped,arr.map(([t,l,r,f])=>[t,-r||0,-l||0,-f||0]));
 for(let i=0;i<=5;i++)assert.deepEqual(scan(word.slice(0,i)),arr.filter(([t])=>t<=i));
 for(const [,lo,hi,fixed] of arr){
  stats.closed++;
  if(lo>0||hi<0)stats.definite_nonzero++;
  else if(lo===0&&hi===0)stats.exact_zero++;
  else {stats.ambiguous++;if(fixed!==0)stats.fabricated_fixed_nonzero++;}
 }
}
console.log(JSON.stringify(stats,null,2));
