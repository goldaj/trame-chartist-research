const A=x=>{if(!x)throw Error("fixture");};
function parse(x,y) {
 let l=[0,0],h=[4,4];
 for(let i=0;i<x.length;i++){
  for(const [j,z] of [[0,x[i]],[1,y[i]]]){
   const r=z>>1,k=z&1;
   if(k)h[j]=Math.min(h[j],r);else l[j]=Math.max(l[j],r+1);
  }
  if(l.some((v,j)=>v>h[j]))return -(i+1);
  if(Math.max(...l)>Math.min(...h))return i+1;
 }
 return 0;
}
function oracle(x,y) {
 for(let i=1;i<=x.length;i++){
  const S=[x,y].map(v=>Array.from({length:5},(_,k)=>k)
    .filter(k=>v.slice(0,i).every(z=>Number((z>>1)>=k)===(z&1))));
  if(S.some(v=>!v.length))return -i;
  if(!S[0].some(k=>S[1].includes(k)))return i;
 }
 return 0;
}
A(parse([3,7,7],[0,0,2])===3);
A(parse([3,7,7],[2,0,0])===1);
const result={pairs:64**3,fracture:0,contradiction:0,open:0,mirror_different:0,both_fracture_date_changes:0,steps:{}};
for(let w=0;w<result.pairs;w++){
 const x=[w&7,(w>>6)&7,(w>>12)&7],y=[(w>>3)&7,(w>>9)&7,(w>>15)&7];
 const m=parse(x,y),q=oracle(x,y),r=parse(x,y.slice().reverse());
 A(m===q&&parse(x,x)<=0);
 for(let i=1;i<=x.length;i++){
  A(parse(x.slice(0,i),y.slice(0,i))===(m&&Math.abs(m)<=i?m:0));
 }
 if(m>0){result.fracture++;result.steps[m]=(result.steps[m]||0)+1;}
 else if(m<0)result.contradiction++;else result.open++;
 if(r!==m){result.mirror_different++;if(m>0&&r>0)result.both_fracture_date_changes++;}
}
console.log(JSON.stringify(result,null,2));