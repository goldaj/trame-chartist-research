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
const g=[-3,-2,-1,1,2,3],n=6**6,H=new Map();
let activated=0,closed=0,fail=0,first=0,back=0,different=0,opp=0,prefix=0,levels=[0,0],coll=null;
for(let key=0;key<n;key++){
 let j=key;const w=Array.from({length:6},()=>{const v=g[j%6];j=Math.floor(j/6);return v}),z=parse(w),m=parse(w.map(x=>-x));
 if(z.done!==m.done||z.term!==-m.term||z.sg!==-m.sg)throw Error('mirror');
 activated+=!!z.init;closed+=!!z.done;fail+=!z.done&&!!z.ex;first+=!!z.first;back+=!!z.back;different+=!!z.done&&z.done!==z.first;opp+=z.sg*z.term<0;
 if(z.done)levels[z.nGap-1]++;
 for(let k=1;k<=6;k++){const a=parse(w.slice(0,k));if(a.done!==(z.done<=k?z.done:0)||a.done&&a.term!==z.term)throw Error("prefix");prefix++}
 const code=w.slice().sort((a,b)=>a-b).join(',');
 if(!H.has(code))H.set(code,{w,z});
 else if(!coll&&!!H.get(code).z.done!==!!z.done)coll={left:H.get(code),right:{w,z}};
}
console.log(JSON.stringify({n,activated,closed,fail,first,back,different,opp,prefix,levels,coll}));