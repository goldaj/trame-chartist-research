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
const g=[-3,-2,-1,1,2,3],n=46656,T={};
let nonAlias=0,c=0;
for(let key=0;key<n;key++){
 let j=key;const w=Array.from({length:6},()=>{const v=g[j%6];j=Math.floor(j/6);return v}),z=parse(w);
 if(!z.done)continue;
 c++;
 const width=z.nGap+1,m=Math.abs(w[z.done-1]),r=z.term*Math.sign(m-width);
 if(r!==-z.term)nonAlias++;
 const k=[width,m].join(',');T[k]=(T[k]??0)+1;
}
console.log(JSON.stringify({n,c,nonAlias,T}));