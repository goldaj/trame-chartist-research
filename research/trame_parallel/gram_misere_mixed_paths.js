function adj(z,i,k){
 return [i+1,i+2,i+3].filter(j=>j<k&&[1,2].includes(z[i]^z[j]));
}
function vals(z,k){
 let n=[], m=[];
 for(let i=k-1;i>=0;i--){
  const q=adj(z,i,k);
  n[i]=q.some(j=>!n[j]); m[i]=!q.length||q.some(j=>!m[j]);
 }
 return [n[0],m[0]];
}
function rec(z,k,h,i=0){
 const q=adj(z,i,k);
 return q.length?q.some(j=>!rec(z,k,h,j)):h;
}
function cut(z){
 let agreed=false;
 for(let k=2;k<=z.length;k++) {
  if(!adj(z,0,k).length)continue;
  const [a,b]=vals(z,k);
  if(a===b)agreed=true;
  else if(agreed)return [k,a?1:-1];
 }
 return [0,0];
}
function parity(z,k){
 let v=[];
 for(let i=k-1;i>=0;i--){
  const q=adj(z,i,k);
  v[i]=q.length?q.reduce((a,j)=>a|((v[j]&1)<<1)|((v[j]&2)>>1),0):1;
 }
 return v[0];
}
function bruteParity(z,k,i=0){
 const q=adj(z,i,k);
 let l=q.length?q.flatMap(j=>bruteParity(z,k,j).map(x=>x+1)):[0];
 return l;
}
function audit(){
 const bins={}, example={}, n=9;
 let checks=0, regular=0, mix=0, newLen=0;
 for(let p=0;p<4**n;p++){
  const z=Array.from({length:n},(_,i)=>(p>>(2*i))&3);
  const c=cut(z); if(!c[0])continue;
  regular++;
  let found=0;
  let ag=false;
  for(let k=2;k<=n;k++){
   if(!adj(z,0,k).length)continue;
   const [u,v]=vals(z,k),p=parity(z,k);
   const v2=bruteParity(z,k).reduce((a,d)=>a|(1<<(d%2)),0);
   if(p!==v2)throw Error('parity');
   if(p!==3&&u===v)throw Error('unmixed outcome');
   checks++;
   if(ag&&u!==v&&p===3){found=k;break;}
   if(u===v)ag=true;
  }
  mix+=found>0;newLen+=found>0&&found!==c[0];
  const key=c[0]+','+found;
  bins[key]=1+(bins[key]||0);
  example[key]??=z.join('');
 }
 return {n:4**n,regular,mix,newLen,checks,bins,example};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
