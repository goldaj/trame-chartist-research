const W=10;
const g=[0,0];
for(let n=2;n<=W;n++){
 const s=new Set();for(let i=0;i<n-1;i++)s.add(g[i]^g[n-i-2]);
 let q=0;while(s.has(q))q++;g.push(q);
}
function cut(w){
 let full=0,cap=0,nrun=0,len=0,prior=0;
 for(let i=0;i<w.length;i++){
   if(w[i])len++;
   else if(len){full^=g[len];cap+=len>>1;nrun++;len=0;}
   let x=full^g[len],n=cap+(len>>1);
   if(prior&&x!==0&&!(n&1)&&n>0)return {n:i+1,age:i+1-prior,cap:n,runs:nrun+ +(len>0),len};
   if(n>=1&&nrun+(len>0)>=2&&(x!==0)===((n&1)!==0)&&!prior)prior=i+1;
 }
 return null;
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0;
 for(let id=0;id<2**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>i)&1),q=cut(w),b=q?.n??0;
   counts[b]++;rev+=+(b!==(cut(w.slice().reverse())?.n??0));
   const key=w.reduce((x,y)=>x+y,0);const h=patterns.get(key)??[null,null];patterns.set(key,h);
   h[+(b!==0)]??={w:w.join(''),q};
   if(!witness&&h[0]&&h[1])witness={key,control:h[0],cut:h[1]};
 }
 return {counts,witness,rev,g};}
function inspect(){
 let all=0,noFour=0,simple=0,different=0,capdiff={},tail={},shortest=null;
 for(let id=0;id<2**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>i)&1),q=cut(w);
   let first=0,hit=0;
   for(let j=1;j<=W;j++){
      const runs=w.slice(0,j).join('').split('0').filter(Boolean).map(x=>x.length);
      const n=runs.reduce((a,b)=>a+(b>>1),0);
      const nim=runs.reduce((a,b)=>a^g[b],0);
      if(first&&!hit&&n>0&&!(n&1)&&runs.some(x=>x>=4))hit=j;
      if(runs.length>=2&&n>=1&&(nim!==0)===((n&1)!==0)&&!first)first=j;
   }
   simple+=+!!hit;different+=+(hit!==(q?.n??0));
   if(!q)continue;
   all++;const k=w.slice(0,q.n).join('').split('0').filter(Boolean).map(x=>x.length).sort((a,b)=>a-b).join(',');
   if(!k.split(',').map(Number).some(x=>x>=4))noFour++;
   capdiff[q.cap]=(capdiff[q.cap]??0)+1;tail[k]=(tail[k]??0)+1;
 }
 return {all,noFour,simple,different,capdiff,tail};
}
const r=inspect();if(r.all!==88||r.noFour!==0||r.simple!==103||r.different!==16)throw Error('fixture');if(typeof console!=='undefined')console.log(JSON.stringify(r));