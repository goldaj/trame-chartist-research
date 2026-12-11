const W=8,A=[-2,-1,1,2];
function route(w,mode='main'){
 let prefix=[0],s=0,seen=0;
 for(let i=0;i<w.length;i++){
  const t=i+1;s+=A[w[i]];
  if(t>=4&&s===0){
   const min=Math.min(...prefix),idx=prefix.indexOf(min),n=prefix.filter(x=>x===min).length;
   const hit=mode==='balance'?true:mode==='unique'?n===1:mode==='move'?idx>0:n===1&&idx>0;
   if(hit&&(mode==='no_prior'||seen))return [t,idx,-min,n];
  }
  if(t>=2&&s>0)seen=t;
  prefix.push(s);
 }
 return [0,0,0,0];
}
function independent(w){
 let pos=false,k=0,r=0,bs=0,changed=false;
 for(let t=2;t<=W;t++){
  const p=w.slice(0,t).map(x=>A[x]),total=p.reduce((a,b)=>a+b,0);
  if(t>=4&&total===0){
   const f=[];
   for(let j=0;j<t;j++){
    let s=0,ok=true;
    for(let i=0;i<t;i++){s+=p[(j+i)%t];if(s<0)ok=false;}
    if(ok)f.push(j);
   }
   let pfx=[0];for(let i=0;i<t-1;i++)pfx.push(pfx.at(-1)+p[i]);
   const v=Math.min(...pfx);if(f.join(',')!==pfx.flatMap((x,i)=>x===v?[i]:[]).join(','))throw Error('rotations');
   bs++;
   if(!k&&pos&&f.length===1&&f[0]>0){k=t;r=f[0];}
  }
  pos||=total>0;
 }
 return [k,r,bs];
}
function test(){
 let checked=0,n=0,gate=0,added=0,changedWhenBoth=0;
 const shifts=Array(8).fill(0);
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),a=route(w),b=independent(w),c=route(w,'no_prior');
   if(a[0]!==b[0]||a[1]!==b[1])throw Error('stop');
   checked+=b[2];n+=a[0]>0;gate+=a[0]!==c[0];added+=!a[0]&&c[0]>0;changedWhenBoth+=a[0]>0&&c[0]>0&&a[0]!==c[0];if(a[0])shifts[a[1]]++;
 }
 return {words:4**W,balancedPrefixes:checked,closures:n,gate,added,changedWhenBoth,shifts};
}
console.log(JSON.stringify(test(),null,2));
