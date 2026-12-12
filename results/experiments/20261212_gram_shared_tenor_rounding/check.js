const w1=[-6,10,-4,0,0],w2=[0,0,-5,10,-5];
const delta=w1.map((x,i)=>x-w2[i]);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const p=[0,2,3,3,5],r=dot(delta,p)/10;
let lo=Infinity,hi=-Infinity,l1=Infinity,h1=-Infinity,l2=Infinity,h2=-Infinity;
for(let i=0;i<32;i++){
  const t=Array.from({length:5},(_,k)=>(i>>k&1)?1:-1);
  const x=dot(w1,t),y=dot(w2,t),z=x-y;
  lo=Math.min(lo,z);hi=Math.max(hi,z);l1=Math.min(l1,x);h1=Math.max(h1,x);l2=Math.min(l2,y);h2=Math.max(h2,y);
}
if(dot(w1,[1,1,1,1,1])!==0||dot(w2,[1,1,1,1,1])!==0)throw Error('common mode');
if(lo!==-32||hi!==32||r!==1.8)throw Error('wrong envelope');
const matched=[r+lo/20,r+hi/20],naive=[r+(l1-h2)/20,r+(h1-l2)/20];
if(!(matched[0]>0&&naive[0]<0))throw Error('no discriminating witness');
console.log(JSON.stringify({coins:32,center:r,matched,naive,matchedHalfWidth:hi/20,naiveHalfWidth:(h1-l2)/20},null,2));