/* node research/trame_parallel/valid_crossing_stack.js : fixtures only */
const W=8;
function planar(w){
 const n=w.length, A=Array.from({length:n+1},()=>Array(n+1).fill(false));
 for(let i=0;i<=n;i++)A[i][i]=true;
 for(let l=2;l<=n;l+=2)for(let i=0;i+l<=n;i++)for(let k=i+1;k<i+l;k+=2){
  if((w[i]^1)===w[k]&&A[i+1][k]&&A[k+1][i+l]){A[i][i+l]=true;break}
 }
 return A[0][n];
}
function audit(){
 const counts=Array(W+1).fill(0),reduced=Array(W+1).fill(0),reducedByLength={6:{},8:{}};
 let checks=0;
 for(let k=0;k<4**W;k++){
  const w=Array.from({length:W},(_,i)=>(k>>2*i)&3),stack=[];
  let a=0,b=0,was=false,first=0;
  for(let i=0;i<W;i++){
   const x=w[i];if(stack.length&&(stack.at(-1)^1)===x)stack.pop();else stack.push(x);
   a+=x===0?1:x===1?-1:0;b+=x===2?1:x===3?-1:0;
   if(i%2!==1)continue;
   const good=planar(w.slice(0,i+1));checks++;
   if(good!==(stack.length===0))throw Error("stack and interval semantics differ");
   if(!first&&was&&!good&&a===0&&b===0){
    first=i+1;reduced[stack.length]++;const d=reducedByLength[first];d[stack.length]=(d[stack.length]||0)+1;
   }
   was||=good;
  }
  counts[first]++;
 }
 if(String(counts)!=="64384,0,0,0,0,0,512,0,640")throw Error("unexpected first-cut counts");
 return {W,words:4**W,checks,counts,reduced,reducedByLength};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
