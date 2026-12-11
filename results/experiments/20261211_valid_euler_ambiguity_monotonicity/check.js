const W=8;
function outcome(w,n){
 const a=new Uint8Array(n*n);
 for(let i=1;i<w.length;i++)a[w[i-1]*n+w[i]]++;
 let branching=false;
 for(let i=0;i<n;i++)branching||=a.slice(i*n,(i+1)*n).filter(x=>x>0).length>1;
 if(!branching)return [1,0];
 function count(x,r){
  if(!r)return 1;
  let m=0;
  for(let y=0;y<n;y++)if(a[x*n+y]){a[x*n+y]--;m+=count(y,r-1);a[x*n+y]++;if(m>=2)return 2;}
  return m;
 }
 return [count(w[0],w.length-1),1];
}
function route(w,mode='main'){
 let seen=0;
 for(let t=3;t<=w.length;t++){
  const p=w.slice(0,t),[x,b]=outcome(p,4);
  const closed=mode==='branch'?b===1:x===2&&(mode==='fine'||outcome(p.map(q=>q>>1),2)[0]===1);
  if(seen&&closed)return [t,t-seen,p.at(-1),x];
  if(x===1)seen=t;
 }
 return [0,0,0,0];
}
function run(){
 let checked=0,monotone=0,fineClosures=0,coarseFiltered=0,match=0,aliasDuration=0,ageOther=0,notBranch=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),a=route(w),f=route(w,'fine'),b=route(w,'branch');
  fineClosures+=f[0]>0;
  let v=1,z=1;
  for(let t=2;t<=W;t++){
   const p=w.slice(0,t),x=outcome(p,4)[0],y=outcome(p.map(q=>q>>1),2)[0];checked+=2;
   if(x<v||y<z)throw Error('nonmonotone');
   monotone+=2;v=x;z=y;
  }
  const eligible=f[0]>0&&outcome(w.slice(0,f[0]).map(q=>q>>1),2)[0]===1;
  const target=eligible?f[0]:0;if(a[0]!==target)throw Error('first then gate');
  if(f[0]&&!eligible)coarseFiltered++;
  if(a[0]){match++;aliasDuration+=+(a[0]===f[0]);ageOther+=+(a[1]!==1);notBranch+=+(a[0]!==b[0]);}
 }
 return {words:4**W,checked,monotone,fineClosures,coarseFiltered,match,aliasDuration,ageOther,notBranch};
}
console.log(JSON.stringify(run(),null,2));
