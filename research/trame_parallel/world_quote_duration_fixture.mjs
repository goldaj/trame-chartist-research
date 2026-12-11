function compute(q,start,end,maxAge){
 if(!(end>start&&maxAge>0))throw Error("window");
 if(!q.every((r,i)=>!i||q[i-1][0]<=r[0]))throw Error("reception reversal");
 let sum=0,covered=0,events=0,messages=0;
 for(let i=0;i<q.length;i++){
  const [t,x]=q[i];if(t>=end)break;
  if(t>=start&&x!==null){events++;messages+=x;}
  const lo=Math.max(t,start),hi=Math.min(end,t+maxAge,q[i+1]?.[0]??end);
  if(x!==null&&hi>lo){sum+=x*(hi-lo);covered+=hi-lo;}
 }
 return {covered,weighted:covered?sum/covered:null,message_mean:events?messages/events:null};
}
const base=[[0,.8],[600,-.8],[700,-.8],[800,-.8],[900,-.8]];
const a=compute(base,0,1000,1200), future=compute([...base,[1000,1],[1100,-1]],0,1000,1200);
if(!(a.weighted>0&&a.message_mean<0)||JSON.stringify(a)!==JSON.stringify(future))throw Error("inversion/prefix");
const b=compute([[0,.5],[200,null],[900,-.5]],0,1000,500);
if(b.covered!==300)throw Error("invalid state");
const c=compute([[0,.5],[0,-.5],[800,0],[900,0]],0,1000,300);
if(c.covered!==500||c.weighted!==-.3)throw Error("equal stamps/expiry");
console.log(JSON.stringify({inversion:a,invalid_gap:b,tie_and_expiry:c},null,2));