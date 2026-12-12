const C=[[1,.9],[.9,1]],R=[[.6,-.8],[.8,.6]];
const mm=(a,b)=>a.map(row=>b[0].map((_,j)=>row.reduce((w,x,i)=>w+x*b[i][j],0)));
const T=a=>a[0].map((_,j)=>a.map(x=>x[j]));
const c2=mm(mm(R,C),T(R));
function q(x,y,m){
  const [[a,b],[c,d]]=m;
  return (d*x*x-(c+b)*x*y+a*y*y)/(a*d-b*c);
}
let n=0,joint=0,rotMarg=0,jointInsideMargRot=0,examples=[];
for(let i=-4;i<=4;i++)for(let j=-4;j<=4;j++){
  const x=i/2,y=j/2,u=(3*x-4*y)/5,v=(4*x+3*y)/5;
  const p=q(x,y,C),r=q(u,v,c2);if(Math.abs(p-r)>1e-10)throw Error('not invariant');
  n++;joint+=p>4+1e-10;rotMarg+=Math.max(Math.abs(u),Math.abs(v))>2+1e-10;
  jointInsideMargRot+=p>4+1e-10&&Math.max(Math.abs(u),Math.abs(v))<=2+1e-10;
  if((x==1&&Math.abs(y)==1))examples.push([x,y,p]);
}
console.log({n,joint,rotMarg,jointInsideMargRot,examples});