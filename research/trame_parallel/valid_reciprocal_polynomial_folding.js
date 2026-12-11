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
function inspect(){
 let comparisons=0,all=0,free=0,earlier=0;const parity=Array(2).fill(0),win={};
 for(let id=0;id<2**W;id++){
   let word=Array.from({length:W},(_,i)=>(id>>i)&1),q=cut(word),first=0,p=0;
   for(let i=0;i<W;i++){
     p=(p<<1)|word[i];const r=new Array(7).fill(0);
     for(let j=0;j<=i;j++)r[j%7]^=(p>>j)&1;
     const test=r.every(x=>x===r[0]);
     if(test!==(rem(p,F)===0&&rem(p,G)===0))throw Error('fold');comparisons++;
     if(!first&&p&&test)first=i+1;
     if(q&&q.n===i+1)parity[r[0]]++;
   }
   free+=+!!first;earlier+=+(first>0&&(!q||first<q.n));
   if(q){all++;win[q.weight]=(win[q.weight]??0)+1;}
 }
 return {comparisons,all,free,earlier,parity,win};
}
const r=inspect();if(r.comparisons!==49152||r.all!==50||r.free!==192||r.earlier!==142||r.parity.join()!=='9,41')throw Error('partition');if(typeof console!=='undefined')console.log(JSON.stringify(r));