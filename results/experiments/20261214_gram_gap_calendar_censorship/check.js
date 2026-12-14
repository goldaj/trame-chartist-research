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
const g=[-3,-2,-1,1,2,3],N=6**6;let out={};
for(const l of [1,3]){
 const K=new Map();
 for(let n=0;n<N;n++){
  let j=n;const w=Array.from({length:6},()=>{const v=g[j%6];j=Math.floor(j/6);return v}),z=parse(w),a=w[l]+w[l+1],v=[...w.slice(0,l),a,...w.slice(l+2)];
  const end=z.done===0?0:z.done<=l+1?z.done:z.done-1;
  const id=v.join(',');if(!K.has(id))K.set(id,{v,keys:new Set(),n:0});
  const q=K.get(id);q.keys.add(end*2+z.term);q.n++;
 }
 let r={words:K.size,amb_words:0,amb_paths:0,certain_positive:0,certain_empty:0,possible_mixed:0,unsupported:0,naive_spurious:0,naive_lost:0,naive_not_in_set:0,naive_correct_certain:0,naive_eligible:0};
 for(const {v,keys,n} of K.values()){
  if(keys.size>1){r.amb_words++;r.amb_paths+=n;if(keys.has(0))r.possible_mixed++}
  else if(keys.has(0))r.certain_empty++;
  else r.certain_positive++;
  if(!g.includes(v[l])){r.unsupported++;continue}
  r.naive_eligible++;
  const p=parse(v);const c=p.done*2+p.term;
  if(!keys.has(c))r.naive_not_in_set++;
  else if(keys.size===1)r.naive_correct_certain++;
  if(c!==0&&keys.size===1&&keys.has(0))r.naive_spurious++;
  if(c===0&&!keys.has(0))r.naive_lost++;
 }
 out[l]={...r,sum_paths:[...K.values()].reduce((a,v)=>a+v.n,0)}
 if(out[l].sum_paths!==N)throw Error('partition');
}
console.log(JSON.stringify({N,out}));