function run(){
 const step=[[1,1],[1,-1],[-1,2],[-1,-2]];
 const cross=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);
 function scan(w,dm){
  const pts=[[0,0]], seen=new Set(["0,0"]);let f=0,v=0,first=0,mult=0,feature=null;
  for(let i=0;i<w.length;i++){
   const a=pts.at(-1),d=dm[w[i]],b=[a[0]+d[0],a[1]+d[1]],key=b.join(",");
   if(!v&&seen.has(key))v=i+1;
   let m=0,old=0,sg=0;
   for(let j=0;j<i-1;j++){
    const c=pts[j],h=pts[j+1];
    if(cross(a,b,c)*cross(a,b,h)<0&&cross(c,h,a)*cross(c,h,b)<0){if(!m){old=j;sg=Math.sign(cross(a,b,h)-cross(a,b,c));}m++;}
   }
   if(m&&!f)f=i+1;
   if(m&&!v&&!first){first=i+1;mult=m;feature={old,sg,b};}
   pts.push(b);seen.add(key);
  }
  return {first,v,f,mult,feature,pts};
 }
 let n=0,any=0,vFirst=0,u=0,complex=0;let witness=null,hist={};
 for(let i=0;i<4**8;i++){
  const w=Array.from({length:8},(_,j)=>(i>>(j*2))&3);
  const a=scan(w,step),b=scan(w,step.map(([x,y])=>[x,Math.sign(y)]));
  u+=b.f>0;vFirst+=a.v>0;any+=a.f>0;
  if(a.first){
   n++;hist[a.first]=(hist[a.first]??0)+1;complex+=a.mult>1;
   if(witness===null)witness={w:w.slice(0,a.first),pts:a.pts.slice(0,a.first+1),feature:a.feature};
  }
 }
 if(u!==0)throw Error("unit parity");
 return {words:4**8,n,any,vertexEver:vFirst,unitStrict:u,complex,hist,witness};
}
console.log(JSON.stringify(run()));
