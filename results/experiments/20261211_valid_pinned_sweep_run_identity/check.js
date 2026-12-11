const W=8;
function sweep(w,mode, unpin=false){
 const x=w.map(v=>v>=2?1:-1),y=x.slice(),n=x.length;
 for(let j=1;j<n-1;j++){
  const i=mode<0?n-1-j:j;
  if(!unpin&&(w[i]===0||w[i]===3))continue;
  const z=mode===0?x:y;y[i]=Math.sign(z[i-1]+z[i]+z[i+1]);
 }
 return y.reduce((a,b)=>a+b,0);
}
function route(w,unpin=false){
 let n=0,app=0,ung=0,sync=0,last=null;
 for(let k=3;k<=w.length;k++){
   const p=w.slice(0,k), f=sweep(p,1,unpin),r=sweep(p,-1,unpin),q=sweep(p,0,unpin),raw=p.reduce((a,b)=>a+(b>=2?1:-1),0);
   if(q*raw<0&&!sync)sync=k;
   if(f*r<0){if(!ung)ung=k;if(app&&!n){n=k;last={f,r,q,app};}}
   if(!app&&f*r>0)app=k;
 }
 return {n,app,ung,sync,last};
}
function sparse(w){
 const x=w.map(z=>z>=2?1:-1);
 let B=x.reduce((a,b)=>a+b,0),D=0,even=0;
 const e=x.map((v,i)=>i>0&&i<x.length-1&&(w[i]===1||w[i]===2)&&x[i-1]===-v&&x[i+1]===-v);
 for(let i=1;i<x.length-1;i++){if(!e[i])continue;
   let j=i;while(e[j])j++;const k=j-i;
   if(k%2===0){D-=k*x[i];even++;}else B-=(k+1)*x[i];
   i=j-1;
 }
 return {B,D,even};
}
function audit(){
 let dif=0,npre=0,rule=0,reversal=0,evenOnly=0,firsts=0,nonguard=0,witness=null;
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3);let u=0,v=0;
   for(let k=3;k<=w.length;k++){
     const p=w.slice(0,k), f=sweep(p,1),r=sweep(p,-1),q=sparse(p);
     dif+=+(f!==q.B+q.D||r!==q.B-q.D);npre++;
     const inv=sparse(p.slice().reverse());
     reversal+=+(inv.B!==q.B||inv.D!==-q.D);
     if(!u&&Math.abs(q.D)>Math.abs(q.B)){u=k;witness??={w:p.join(''),...q,f,r};}
     if(!v&&q.even)v=k;
   }
   firsts+=+(u>0);evenOnly+=+(v!==u);nonguard+=+(route(w).n!==u);
 }return {dif,npre,firsts,reversal,evenOnly,nonguard,witness};
}
console.log(JSON.stringify(audit(),null,2));
