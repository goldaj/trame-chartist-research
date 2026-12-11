const W=10;
function sign(lo,hi){return lo>0?1:hi<0?-1:0;}
function cut(w){
 let u=0,v=0,S=0,seen=0,joint=0;
 for(let i=0;i<w.length;i++){
   const x=w[i];if(x){S+=v;u++;}else{S-=u;v++;}
   const n=i+1,r=W-n,d=u-v;
   const G=sign(d-r,d+r);
   let lo=Infinity,hi=-Infinity;
   for(let k=0;k<=r;k++){const a=S+v*k-u*(r-k),s=k*(r-k);lo=Math.min(lo,a-s);hi=Math.max(hi,a+s);}
   const P=sign(lo,hi);
   if(G&&P&&!joint)joint=n;
   if(seen&&G*P<0)return {n,age:n-seen,G,P,d,lo,hi};
   if((!!G!==!!P)&&!seen)seen=n;
 }
 return null;
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0;
 for(let id=0;id<2**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>i)&1),q=cut(w),b=q?.n??0;
   counts[b]++;rev+=+(b!==(cut(w.slice().reverse())?.n??0));
   const key=w.reduce((x,y)=>x+y,0);const g=patterns.get(key)??[null,null];patterns.set(key,g);
   g[+(b!==0)]??={w:w.join(''),q};
   if(!witness&&g[0]&&g[1])witness={key,control:g[0],cut:g[1]};
 }
 return {counts,witness,rev};}
const r=audit(); if(r.counts.join()!=='662,0,0,0,0,0,0,32,40,112,178'||r.rev!==724)throw Error('fixture');console.log(JSON.stringify(r));
