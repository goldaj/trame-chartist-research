function scan(w){
 const h=[0],last=new Map([[0,0]]);let any=0,over=0, strict={i:0};
 for(let i=1;i<=w.length;i++){
  const x=h[i-1]+w[i-1];h.push(x);
  if(!over&&h.some(v=>v>0)&&h.some(v=>v<0))over=i
  if(last.has(x)){
   const a=last.get(x); if(!any)any=i;
   const u=h.slice(a+1,i).map(z=>z-x);
   if(!strict.i&&u.some(v=>v>0)&&u.some(v=>v<0)){
    const sw=u.findIndex((v,j)=>j>0&&Math.sign(v)!==Math.sign(u[j-1]));
    strict={i,a,area:Math.sign(u.reduce((a,b)=>a+b,0)),close:Math.sign(w[i-1]),jump:Math.sign(u[sw]),turns:u.slice(1).filter((v,j)=>Math.sign(v)!==Math.sign(u[j])).length};
   }
  }
  last.set(x,i);
 }
 return {...strict,any,over};
}
const g=[-2,-1,1,2], n=4**8;
let count=0,any=0,over=0,different=0,opp=0,zero=0,jumpOpp=0,prefix=0,turn={};
let witness=null;
for(let code=0;code<n;code++){
 let j=code;const w=Array.from({length:8},()=>{const v=g[j%4];j>>=2;return v});
 const q=scan(w),r=scan(w.map(v=>-v)),z=scan(w.map(Math.sign));
 if(z.i)throw Error('unit step');
 if(q.i!==r.i||q.i&&(q.area!==-r.area||q.close!==-r.close||q.jump!==-r.jump))throw Error('mirror');
 any+=q.any>0;over+=q.over>0;
 if(q.i){
  count++;different+=q.i!==q.any;opp+=q.area*q.close<0;zero+=!q.area;jumpOpp+=q.area*q.jump<0;turn[q.turns]=(turn[q.turns]??0)+1;
  if(!witness&&q.area*q.close<0)witness={w,q};
 }
 for(let k=1;k<=8;k++){const a=scan(w.slice(0,k));if(a.i!==(q.i<=k?q.i:0)||a.i&&(a.area!==q.area||a.a!==q.a))throw Error('prefix');prefix++}
}
console.log(JSON.stringify({n,count,any,over,different,opp,zero,jumpOpp,prefix,turn,witness}));