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
function audit(){
 const bins={}, witness=new Map();let pair;
 for(let p=0;p<4**7;p++){
  const z=Array.from({length:7},(_,i)=>(p>>(2*i))&3);
  for(let k=2;k<=7;k++){
   let c=vals(z,k);
   if(c[0]!==rec(z,k,false)||c[1]!==rec(z,k,true))throw Error('mismatch');
  }
  const q=cut(z);bins[q]=1+(bins[q]||0);
  const key=z.slice().sort().join('')+'|'+z.reduce((s,v,i)=>s+(i>0&&z[i-1]!==v),0);
  if(!pair&&witness.has(key)&&witness.get(key).cut[0]!==q[0])pair=[witness.get(key),{z,cut:q}];
  witness.set(key,{z,cut:q});
 }
 return {words:4**7,checks:6*4**7,bins,pair};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
