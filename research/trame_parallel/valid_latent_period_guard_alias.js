const W=10;
function signature(w,n){
 let r3=[0,0,0],r4=[0,0,0,0],p=0,q=0,plus=0,minus=0,firstOpp=0,last=0;
 for(let j=0;j<n;j++){
  const a=w[j];if(!a)continue;
  if(r3[j%3]===-a||r4[j%4]===-a)return null;
  if(r3[j%3]===a)p++;
  if(r4[j%4]===a)q++;
  r3[j%3]=r4[j%4]=a;plus+=a>0;minus+=a<0;
  if(plus&&minus&&!firstOpp)firstOpp=j+1;
  last=j+1;
 }
 return {p,q,plus,minus,firstOpp,last};
}
function front(w){
 let prior=false;
 for(let n=5;n<=w.length;n++){
  let a=signature(w,n);if(!a)return null;
  if(a.p>0&&a.q>0){
   if(prior&&n>=6&&a.plus&&a.minus)return {n,...a};
   if(!a.plus||!a.minus)prior=true;
  }
 }
 return null;
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0;
 for(let id=0;id<3**W;id++){
  const w=Array.from({length:W},(_,i)=>Math.floor(id/3**i)%3-1),q=front(w);counts[q?.n??0]++;
  const key=w.slice().sort((x,y)=>x-y).join(',');rev+=+(q?.n!==front(w.slice().reverse())?.n);
  if(!patterns.has(key))patterns.set(key,[null,null]);
  const g=patterns.get(key);g[+(q!==null)]??={w,q};
  if(!witness&&g[0]&&g[1])witness={key,control:g[0],cut:g[1]};
 }
 return {counts,witness,rev};
}
function compare(){
 const witness={};let main=0,free=0,different=0,firstOpp=0,early=0;const stat={};
 for(let id=0;id<3**W;id++){
   const w=Array.from({length:W},(_,i)=>Math.floor(id/3**i)%3-1),q=front(w);let b=0;
   for(let n=6;n<=W;n++){let a=signature(w,n);if(!a)break;if(a.p>0&&a.q>0&&a.plus&&a.minus){b=n;break;}}
   main+=+(q!==null);free+=+!!b;different+=+((q?.n??0)!==b);
   if(b&&!q&&!witness.free)witness.free={w,b};
   if(q){ const k=[q.n,q.p,q.q,q.plus+q.minus].join(',');stat[k]=(stat[k]??0)+1;firstOpp+=+(q.firstOpp===q.n); }
 }
 return {main,free,different,firstOpp,stat,witness};
}
const r=compare();if(r.main!==294||r.free!==3284||r.firstOpp!==294||Object.keys(r.stat).some(x=>{const [n,p,q,z]=x.split(',').map(Number);return q!==1||z!==p+3;}))throw Error('fixture');if(typeof console!=='undefined')console.log(JSON.stringify(r));