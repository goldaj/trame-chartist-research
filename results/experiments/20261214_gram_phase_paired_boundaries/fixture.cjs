'use strict';
const assert=require('node:assert/strict');
function parse(x,phase,type){
 const out=[];let s=0,n=0,clock=0;
 for(let i=phase+1;i<x.length;i+=2){
    const d=x[i]-x[i-1];s+=d;n++;
    clock+=type==='detail'?d:type==='pace'?Math.abs(d):0;
    if(Math.abs(clock)>=4||n===3){out.push([i+1,Math.sign(s)]);s=n=clock=0;}
 }
 return out;
}
function online(a,b,n){
 const qa=[],qb=[],out=[];
 for(let t=1;t<=n;t++){
   while(qa.length&&qa[0][0]<t-1)qa.shift();
   while(qb.length&&qb[0][0]<t-1)qb.shift();
   for(const v of a)if(v[0]===t)qa.push(v);
   for(const v of b)if(v[0]===t)qb.push(v);
   if(qa.length&&qb.length){
      const x=qa.shift(),y=qb.shift();
      assert.equal(t,Math.max(x[0],y[0]));
      out.push([t,x[0],y[0],x[1]===y[1]?x[1]:0]);
   }
 }
 return out;
}
function optimum(a,b){
 const D=Array.from({length:a.length+1},()=>Array(b.length+1).fill(0));
 for(let i=1;i<=a.length;i++)for(let j=1;j<=b.length;j++)
   D[i][j]=Math.max(D[i-1][j],D[i][j-1],D[i-1][j-1]+Number(Math.abs(a[i-1][0]-b[j-1][0])<=1));
 return D[a.length][b.length];
}
const res={};
for(const type of ['detail','pace','fixed']){
 const m=res[type]={words:4096,with_boundary:0,with_direction:0,boundaries:0,neutral:0,prefix_checks:0};
 for(let w=0;w<4096;w++){
   const x=Array.from({length:12},(_,i)=>(w>>i)&1?1:-1);
   const a=parse(x,0,type),b=parse(x,1,type),out=online(a,b,x.length);
   assert.equal(out.length,optimum(a,b));
   assert.ok(out.every(([t,v1,v2])=>Math.abs(v1-v2)===1));
   for(let j=0;j<=x.length;j++){
      const v=x.slice(0,j);
      assert.deepEqual(online(parse(v,0,type),parse(v,1,type),j),out.filter(z=>z[0]<=j));
      m.prefix_checks++;
   }
   m.boundaries+=out.length;
   m.neutral+=out.filter(z=>z[3]===0).length;
   m.with_boundary+=Number(out.length>0);m.with_direction+=Number(out.some(z=>z[3]!==0));
 }
}
console.log(JSON.stringify(res,null,2));
