function pop(x){let n=0;for(;x;x&=x-1)n++;return n;}
function bool(S){
 if(!S)return 0;
 let b=3;
 for(let a=1;a<8;a++){
  if((S&~(1<<(a-1)))===0)return 1;
  for(let c=a+1;c<8;c++)if((S&~((1<<(a-1))|(1<<(c-1))|(1<<((a|c)-1))))===0)b=2;
 }
 return b;
}
function xor(S){
 const span=[0];let rank=0;
 for(let a=1;a<8;a++)if((S&(1<<(a-1)))&&!span.includes(a)){
  span.push(...span.map(v=>v^a));rank++;
 }
 return rank;
}
function brute(S){
 let best=3;
 for(let g=0;g<128;g++){
  if(pop(g)>=best)continue;
  const a=[0];
  for(let j=1;j<8;j++)if(g&(1<<(j-1)))a.push(...a.map(v=>v|j));
  if(Array.from({length:7},(_,i)=>i+1).every(j=>!(S&(1<<(j-1)))||a.includes(j)))best=pop(g);
 }
 return best;
}
function audit(){
 for(let S=0;S<128;S++)if(bool(S)!==brute(S))throw Error(S);
 const n=8**5,bins={},ex={};
 for(let i=0;i<n;i++){
  const w=Array.from({length:5},(_,k)=>(i>>(3*k))&7);let S=0,key="0,0";
  for(let t=0;t<w.length;t++){
   const j=w[t];if(j>0)S|=1<<(j-1);
   const b=bool(S),x=xor(S);
   if(b!==x){key=(t+1)+','+Math.sign(b-x);ex[key]??={w,k:t+1,b,x};break;}
  }
  bins[key]=1+(bins[key]||0);
 }
 return {checkedSets:128,n,bins,ex};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
