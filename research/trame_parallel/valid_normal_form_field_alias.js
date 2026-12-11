const cache=new Map();
function norm(w){
 const key=w.join(','), prior=cache.get(key); if(prior)return prior;
 let out=new Set();
 for(let i=0;i+1<w.length;i++){const sum=w[i]+w[i+1];if(Math.abs(sum)>2)continue;
 const v=w.slice(0,i).concat(sum?[sum]:[],w.slice(i+2));
 for(let k of norm(v))out.add(k);}
 if(!out.size)out.add(key);cache.set(key,out);return out;
}
function audit(){
const counts=Array(9).fill(0);let witnesses=[];let distinct=0,max=0;
for(let j=0;j<4**8;j++){const w=Array.from({length:8},(_,i)=>[-2,-1,1,2][Math.floor(j/4**i)%4]);let b=0,seen=false;
for(let i=2;i<=8;i++){const p=w.slice(0,i), q=norm(p);if(q.size>1&&seen){b=i;if(!witnesses.length)witnesses=[p,[...q]];max=Math.max(max,q.size);break;}if(q.size===1&&[...q][0]!==p.join(','))seen=true;}
counts[b]++;}
return {counts,witnesses,max,cache:cache.size};
}

function inspect(){
 const field={},examples={};let rev=0,all=0,different=0;
 function look(w){
  let seen=false;
  for(let n=2;n<=w.length;n++){
   const p=w.slice(0,n),v=[...norm(p)].map(s=>s?s.split(',').map(Number):[]).sort((a,b)=>{for(let k=0;k<Math.min(a.length,b.length);k++)if(a[k]!==b[k])return a[k]-b[k];return a.length-b.length;});
   if(seen&&v.length>1){let l=v.map(x=>x.length),min=Math.min(...l),max=Math.max(...l),q=0;
     while(v[0][q]===v.at(-1)[q])q++;
     return [n,min,q+1,max-min,p,v];
   }
   if(v.length===1&&v[0].length<n)seen=true;
  }
  return [0];
 }
 for(let id=0;id<4**8;id++){
   const w=Array.from({length:8},(_,i)=>[-2,-1,1,2][Math.floor(id/4**i)%4]);
   const q=look(w),r=look(w.slice().reverse());
   if(q[0]!==r[0])rev++;
   if(!q[0])continue;
   all++; const k=q.slice(1,4).join(',');
   field[k]=(field[k]??0)+1;examples[k]??=q.slice(4);
   if(q[3]!==0)different++;
 }
 return {all,field,rev,different,examples};
}
const r=inspect();if(r.all!==33680||r.different!==2658||Object.keys(r.field).some(x=>{const [m,b,q]=x.split(',').map(Number);return b!==m-1||q>1;}))throw Error('fixture');if(typeof console!=='undefined')console.log(JSON.stringify(r));