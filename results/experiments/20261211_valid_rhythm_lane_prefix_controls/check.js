const W=8,allowed=[3,6,12,9],pop=[0,1,1,2,1,2,2,3,1,2,2,3,2,3,3,4];
function rot(mask,d){return d===1?((mask<<1)|(mask>>3))&15:((mask>>1)|(mask<<3))&15;}
function time(w,mode){
 let s=[0,0],m=[15,15],c=[15,15],common=0,prev=w[0];
 for(let i=0;i<w.length;i++){
  const a=allowed[w[i]];
  for(let k=0;k<2;k++){
   const d=k===0?1:-1,r=rot(m[k]|s[k],d);
   if(mode==='alwaysTurn'){m[k]=r&a;s[k]=0;}
   else{s[k]=(mode==='freeRest'?m[k]|s[k]:m[k])&a;m[k]=r&a;}
   c[k]=s[k]|m[k];
  }
  const both=c[0]&&c[1];
  if(i>=2&&common&&Boolean(c[0])!==Boolean(c[1]))return [i+1,c[0]?1:-1,pop[c[0]|c[1]],i+1-common];
  if(both)common=i+1;
 }
 return [0,0,0,0];
}
function explicit(w,trim=3){
 let p=[0,1,2,3].map(x=>[x,false]),q=p.slice(),common=0;
 function step(a,d,letter){const k=new Set(),out=[];for(const [x,rest] of a)for(const r of [0,1]){
  const y=(x+(r?0:d)+4)%4,h=2*y+r;if((r&&rest)||k.has(h)||!(allowed[letter]&(1<<y)))continue;
  k.add(h);out.push([y,Boolean(r)]);
 }return out;}
 for(let i=0;i<w.length;i++){p=step(p,1,w[i]);q=step(q,-1,w[i]);
  if(i+1>=trim&&common&&Boolean(p.length)!==Boolean(q.length)){
   const n=new Set((p.length?p:q).map(x=>x[0])).size;
   return [i+1,p.length?1:-1,n,i+1-common];
  }
  if(p.length&&q.length)common=i+1;
 }
 return [0,0,0,0];
}
function run(){
 let ages=[0,0,0,0],masked=0,moreThan2=0,rotation=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),a=time(w),b=explicit(w),bare=explicit(w,2),z=time(w.map(x=>(x+1)%4));
  if(a.some((x,i)=>x!==b[i]))throw Error("transition mismatch "+id);
  if(a[0])ages[a[3]]=(ages[a[3]]??0)+1;
  masked+=+(a[0]!==bare[0]||a[1]!==bare[1]);
  moreThan2+=+(a[3]>2);
  rotation+=+(a.some((x,i)=>x!==z[i]));
 }
 if(rotation||moreThan2)throw Error('invariance');
 return {words:4**W,ages,masked,moreThan2,rotation};
}

console.log(JSON.stringify(run(),null,2));
