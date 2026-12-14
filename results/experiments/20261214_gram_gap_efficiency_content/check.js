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
const g=[-3,-2,-1,1,2,3],n=46656,T={},map=new Map();let total=0,amb=0,collision=null;
for(let key=0;key<n;key++){
 let j=key;const w=Array.from({length:6},()=>{const v=g[j%6];j=Math.floor(j/6);return v}),z=parse(w);
 if(!z.done)continue;total++;
 const x=w.slice(z.init,z.done),D=Math.abs(x.reduce((a,b)=>a+b,0)),A=x.reduce((a,b)=>a+Math.abs(b),0),c=x.slice(1).filter((v,j)=>v*x[j]<0).length;
 if(D<=0||D>A)throw Error('distance');
 const zz=parse(w.map(x=>-x)),xx=w.map(x=>-x).slice(zz.init,zz.done);
 if(zz.done!==z.done||Math.abs(xx.reduce((a,b)=>a+b,0))!==D)throw Error('reflect');
 const bin=[c,D,A].join(",");T[bin]=(T[bin]??0)+1;
 const k=[z.init,z.done,z.sg,z.term,z.nGap,D,c].join(',');
 if(!map.has(k))map.set(k,{w,A,z,values:new Set([A]),n:1});
 else {const f=map.get(k);f.values.add(A);f.n++;if(f.A!==A){amb++;if(!collision)collision={first:{w:f.w,A:f.A,z:f.z},second:{w,A,z},D,c}}}
}
const variable=[...map.values()].filter(x=>x.values.size>1);
console.log(JSON.stringify({n,total,amb,groups:map.size,variable_groups:variable.length,variable_paths:variable.reduce((a,x)=>a+x.n,0),collision,T}));