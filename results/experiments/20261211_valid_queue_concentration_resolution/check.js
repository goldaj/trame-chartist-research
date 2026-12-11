const H=[];for(let a=0;a<=4;a++)for(let b=0;b<=4-a;b++)for(let c=0;c<=4-a-b;c++)H.push([a,b,c,4-a-b-c]);
const Q=h=>h.reduce((a,b)=>a+b*b,0)/h.reduce((a,b)=>a+b,0)**2,U=h=>(h[2]+h[3])/h.reduce((a,b)=>a+b,0);
function classify(a,b,c,slack=0){
 return Math.abs(Q(b)-Q(a))>=.125 && Math.abs(Q(c)-Q(a))<=slack && U(c)!==U(a);
}
function audit(){
 let n=0,base=0,doubled=0,singleMove=0,changedExact=0,changedSlack=0,soleMiddle=0,strictToSlack=0,addSlack=0;
 for(const a of H)for(const b of H)for(const c of H){
  n++;const x=classify(a,b,c),y=classify(a,b,c,.125);
  base+=x;addSlack+=y&&!x;strictToSlack+=x&&!y;
  const z=classify(a.map(j=>2*j),b.map(j=>2*j),c.map(j=>2*j));
  doubled+=x!==z;
  for(let i=0;i<4;i++)if(c[i])for(const j of [i-1,i+1])if(j>=0&&j<4){
   const q=c.slice();q[i]--;q[j]++;
   singleMove++;
   changedExact+=x!==classify(a,b,q);
   changedSlack+=y!==classify(a,b,q,.125);
   if(x&&i===1&&j===2||x&&i===2&&j===1)soleMiddle++;
  }
 }
 if(doubled||strictToSlack||base!==5370)throw Error('control');
 return {n,base,doubled,singleMove,changedExact,changedSlack,soleMiddle,strictToSlack,addSlack};
}
console.log(JSON.stringify(audit(),null,2));
