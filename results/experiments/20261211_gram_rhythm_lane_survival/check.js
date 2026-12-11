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
function audit(){
 const hist={},seen=new Map();let witness=null,reverseDiff=0,reflectFail=0,allDiff=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),a=time(w),b=time(w,'freeRest'),c=time(w,'alwaysTurn');
  for(const [name,q] of [['rhythm',a],['freeRest',b],['alwaysTurn',c]]){hist[name]??=Array(9).fill(0);hist[name][q[0]]++;}
  reverseDiff+=+(a[0]!==time(w.slice().reverse())[0]);
  allDiff+=+(a[0]!==b[0]&&a[0]!==c[0]);
  const d=time(w.map(x=>(3-x)&3));reflectFail+=+(a[0]!==d[0]||a[1]!==-d[1]);
  const k=w.slice().sort().join(''),p=seen.get(k)??[];
  p[+(a[0]>0)]??={word:w.join(''),token:a};
  if(!witness&&p.every(Boolean)&&p[0]&&p[1])witness=p;
  seen.set(k,p);
 }
 if(reflectFail||!witness||!allDiff||!reverseDiff)throw Error('control failure');
 return {words:4**W,hist,witness,reverseDiff,reflectFail,allDiff};
}

console.log(JSON.stringify(audit(),null,2));
