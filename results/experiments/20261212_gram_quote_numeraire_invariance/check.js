const q=[];for(let b=1;b<=5;b++)for(let a=b;a<=5;a++)q.push([b,a]);
function letters(p,q){
  const [b,a]=p,[c,d]=q;
  return [c-b,d-a,(c+d)-(b+a),(d-c)-(a-b),(d-c)*(a+b)-(a-b)*(c+d)].map(Math.sign);
}
const names=['bid','ask','middle','absolute_width','relative_width'],counts={total:0,dynamic:0,static:0};
for(const name of names)counts[name]={changed:0,strictFlip:0,staticChange:0};let witness;
for(const a of q)for(const b of q)for(const sx of [1,2,3])for(const sy of [1,2,3]){
  const x=letters(a,b), y=letters(a.map(v=>v*sx),b.map(v=>v*sy));
  counts.total++;if(sx===sy)counts.static++;else counts.dynamic++;
  names.forEach((name,i)=>{
    const u=counts[name];
    u.changed+=+(x[i]!==y[i]);
    u.strictFlip+=+(x[i]*y[i]<0);
    u.staticChange+=+(sx===sy&&x[i]!==y[i]);
  });
  if(x[4]!==y[4]||sx===sy&&x.join()!==y.join())throw Error('invariance');
  if(!witness&&x[0]>0&&x[1]>0&&y[0]<0&&y[1]<0&&x[4]!==0)witness={a,b,sx,sy,old:x,new:y};
}
console.log(JSON.stringify({counts,witness},null,2));