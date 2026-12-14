function parse(w){
 let lo=0,hi=0,h=0,init=0,L=0,H=0,sg=0,old=0,ex=0,first=0,back=0,done=0,term=0,gap=new Set(),nGap=0;
 for(let i=0;i<w.length;i++){
  h+=w[i];const t=i+1;
  if(!init){
   if(h>=hi+2||h<=lo-2){
    init=t;sg=h>hi?1:-1;old=sg>0?hi:lo;L=Math.min(h,old);H=Math.max(h,old);
    for(let j=L+1;j<H;j++)gap.add(j);nGap=gap.size;
   }
   lo=Math.min(lo,h);hi=Math.max(hi,h);
   continue;
  }
  if(h<L||h>H){ex=t;break}
  if(h===old&&!back)back=t;
  if(gap.delete(h)){
   if(!first)first=t;
   if(!gap.size&&!done){done=t;term=Math.sign(w[i]);}
  }
 }
 return {init,sg,first,back,ex,done,term,nGap};
}
const G=[-3,-2,-1,1,2,3],N=6**6,H=Array.from({length:12},(_,i)=>1+i%3);
function tokenize(w,warmer,fs,k){
 const q=warmer.slice();
 return w.map((x,i)=>{
  let A=1.5,B=2.5;
  if(k==='rolling'){let v=q.slice(-12).sort((a,b)=>a-b);A=(v[3]+v[4])/2;B=(v[7]+v[8])/2}
  const a=Math.abs(x)*(k==='oracle'?1:fs[i]);q.push(a);
  return Math.sign(x)*(1+Number(a>A)+Number(a>B));
 });
}
const R={};
for(const [reg,warmer,scale] of [['steady',H.map(x=>3*x),[3,3,3,3,3,3]],['after_start',H,[3,3,3,3,3,3]],['mid',H,[1,1,1,3,3,3]]]){
 R[reg]={};
 for(const k of ['fixed','rolling','oracle']){
  let close=0,activate=0,front=0,token=0,base=0,lost=0,added=0;
  for(let key=0;key<N;key++){
   let x=key;const w=Array.from({length:6},()=>{const v=G[x%6];x=Math.floor(x/6);return v}),z=parse(w),a=parse(tokenize(w,warmer,scale,k));
   activate+=!!a.init;close+=!!a.done;base+=!!z.done;
   front+=z.done===a.done;token+=z.done===a.done&&z.term===a.term;
   lost+=!!z.done&&!a.done;added+=!z.done&&!!a.done;
  }
  if(k==='oracle'&&token!==N)throw Error('oracle invariance');
  R[reg][k]={close,activate,front,token,base,lost,added};
 }
}
console.log(JSON.stringify({N,R}));