function run(){
function key(p,clock){
 let mass=clock?p.map(()=>1):p.map(Math.abs), total=mass.reduce((a,b)=>a+b,0), x=0;
 if(!total)return "0.5,0.5,0.5,0.5";
 let w=[0,0,0,0],up=[0,0,0,0];
 for(let i=0;i<p.length;i++){
  const t=mass[i];if(!t)continue;
  for(let j=0;j<4;j++){
   let l=Math.max(0,Math.min(x+t,total*(j+1)/4)-Math.max(x,total*j/4));
   if(clock)l*=Math.abs(p[i]);
   w[j]+=l;
   if(p[i]>0)up[j]+=l;
  }
  x+=t;
 }
 return up.map((v,j)=>w[j]?+(v/w[j]).toFixed(12):.5).join(",");
}
let P=[[]];for(let i=0;i<6;i++)P=P.flatMap(p=>[-2,-1,0,1,2].map(x=>[...p,x]));
const out={};
for(const c of [false,true]){
 let stable=0, changedExc=0, nontrivial=0,fixedNt=0;let a=new Set,b=new Set;
 for(const p of P){
  const q=p.flatMap(x=>Math.abs(x)==2?[Math.sign(x),Math.sign(x)]:[x]);
  const k=p.findIndex(x=>x!==0);
  const x=p[k],y=k<0?p:[...p.slice(0,k),x+3*Math.sign(x),-3*Math.sign(x),...p.slice(k+1)];
  const A=key(p,c),B=key(q,c),C=key(y,c);
  a.add(A);b.add(B);stable+=+(A===B);changedExc+=+(A!==C);
  if(q.length>p.length){nontrivial++;fixedNt+=+(A===B);}
 }
 out[c?"clock":"activity"]={stable,nontrivial,fixedNt,changedExc,words:a.size,afterSplit:b.size};
}
if(out.activity.stable!==P.length)throw Error("broken conservation");
return {n:P.length,out};
}
console.log(JSON.stringify(run(),null,2));
