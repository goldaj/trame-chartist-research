const W=12,F=11,G=13;
function rem(x,m){for(let i=11;i>=3;i--)if(x&(1<<i))x^=m<<(i-3);return x;}
function cut(w){
 let p=0,seen=0,which=0,weight=0;
 for(let i=0;i<w.length;i++){
    p=(p<<1)|w[i];weight+=w[i];const a=rem(p,F),b=rem(p,G);
    if(seen&&p&&a===0&&b===0)return {n:i+1,seen,which,weight};
    if(!seen&&((a===0)!==(b===0))){seen=i+1;which=a===0?1:2;}
 }
 return null;
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0;
 for(let id=0;id<2**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>i)&1),q=cut(w),b=q?.n??0;
   counts[b]++;rev+=+(b!==(cut(w.slice().reverse())?.n??0));
   let key=w.reduce((x,y)=>x+y,0);const h=patterns.get(key)??[null,null];patterns.set(key,h);
   h[+(b!==0)]??={w:w.join(''),q};
   if(!witness&&h[0]&&h[1])witness={key,control:h[0],cut:h[1]};
 }
 return {counts,witness,rev};}
const r=audit(); if(r.counts.join()!=='4046,0,0,0,0,0,0,0,0,8,12,14,16'||r.rev!==62)throw Error('fixture');console.log(JSON.stringify(r));
