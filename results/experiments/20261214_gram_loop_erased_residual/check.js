function proper(w){
 const h=[0],s=[0],last=new Map([[0,0]]);let any=0,raw=0,strict=null;
 for(let i=1;i<=w.length;i++){
  const x=h.at(-1)+w[i-1];h.push(x);
  const a=last.get(x);
  if(a!==undefined){if(!any)any=i;const body=h.slice(a+1,i);if(!raw&&new Set(body).size>=2)raw=i;}
  const j=s.indexOf(x);
  if(j<0)s.push(x);
  else{
   const suffix=s.splice(j+1);
   if(!strict&&suffix.length>=2){
    const sum=(v)=>v.reduce((a,b)=>a+b-x,0);
    strict={i,sign:sum(suffix),raw:sum(h.slice(a+1,i)),last:Math.sign(w[i-1]),length:i-a,keep:suffix.length,anchor:x,delta:w[i-1]};
   }
  }
  last.set(x,i);
 }
 return {strict,any,raw};
}
const g=[-2,-1,1,2],n=4**8,B=new Map();let total=0,nz=0,dur=0,oppPile=0,oppLast=0,collision=null,exactZeros=0,twoAxes=0;
for(let key=0;key<n;key++){
 let j=key;const w=Array.from({length:8},()=>{const v=g[j%4];j>>=2;return v});
 const q=proper(w).strict;if(!q)continue;total++;
 const x=q.raw-q.sign, d=q.length-1-q.keep;
 if(d<0)throw Error('stack length exceeds raw');
 dur+=d>0;nz+=x!==0;exactZeros+=d>0&&x===0;twoAxes+=d===0&&x!==0;oppPile+=x*q.sign<0;oppLast+=x*q.last<0;
 const k=[q.i,q.anchor,q.length,q.keep,q.delta,q.sign].join(',');
 if(!x)continue;
 const old=B.get(k);if(!old)B.set(k,{w:w.slice(0,q.i),q,x});
 else if(!collision&&old.x*x<0)collision={old,next:{w:w.slice(0,q.i),q,x}};
}
console.log(JSON.stringify({n,total,nz,dur,oppPile,oppLast,exactZeros,twoAxes,collision}));