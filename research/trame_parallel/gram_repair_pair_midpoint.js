// Preserve the pair midpoint after finding the unique displacement explanation.
function unique(w){
 const p=[],m=[];let s=0,b=0;
 for(let i=0;i<w.length;i++){
  const z=w[i];s+=z;b+=(i+1)*z;
  if(z>0)p.push(i+1);if(z<0)m.push(i+1);
  if(s||!b||p.length<2)continue;
  const a=p.filter(x=>m.includes(x-b));
  if(a.length===1)return {time:i+1,moment:b,mid2:2*a[0]-b,up:p.length,down:m.length};
 }
 return null;
}
function audit(){
 let n=0,s=0,fixture=null;
 for(let k=4;k<=10;k++){
  const seen=new Map();
  for(let j=0;j<3**k;j++){
   const w=j.toString(3).padStart(k,'0').split('').map(v=>+v-1),a=unique(w);n++;
   if(!a)continue;s++;
   const b=unique(w.map(x=>-x));if(!b||a.time!==b.time||a.mid2!==b.mid2||a.moment!==-b.moment)throw Error('sign inversion');
   const key=[w[0],w.at(-1),w.filter(v=>v>0).length,w.filter(v=>v<0).length,a.time,a.moment,a.up,a.down].join();
   const old=seen.get(key);if(old&&old.a.mid2!==a.mid2&&!fixture)fixture={a:old,b:{w,a}};
   if(!old)seen.set(key,{w,a});
  }
 }
 if(!fixture)throw Error('alias');return {n,s,fixture};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
