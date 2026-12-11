// exact integer check for the first-anchor deletion hull boundary.
function hull(x,a,k,s){
  const stack=[];
  for(let i=a;i<=k;i++){
    while(stack.length>=2){
      const [j,u]=stack.slice(-2);
      const c=(u-j)*(x[i]-x[j])-(i-j)*(x[u]-x[j]);
      if(s*c>0)break;
      stack.pop();
    }
    stack.push(i);
  }
  return stack.includes(k-1);
}
function certificate(x,k,s){
  const err=j=>x[j]-(x[k-1]+(j-k+1)*(x[k]-x[k-1]));
  for(let j=1;j<=k-2;j++) if(s*err(j)<=0)return false;
  return s*err(0)<=0;
}
const checks={prefix:0,upper:0,lower:0,collinearAnchor:0,double:0};
let witness=null;
for(let m=0;m<3**8;m++){
  const z=m.toString(3).padStart(8,"0");
  const x=[0];for(const d of z)x.push(x.at(-1)+Number(d)-1);
  for(let k=4;k<=8;k++){
    checks.prefix++;
    const out=[-1,1].map(s=>{
      const a=certificate(x,k,s),b=hull(x,1,k,s)&&!hull(x,0,k,s);
      if(a!==b)throw Error("unequal");
      if(a!==certificate(x.map(v=>-v),k,-s))throw Error("inversion");
      return a;
    });
    checks.upper+=+out[0];checks.lower+=+out[1];checks.double+=+(out[0]&&out[1]);
    if(out.some(Boolean)&&x[0]===x[k-1]-(k-1)*(x[k]-x[k-1])){
      checks.collinearAnchor++;
      witness??=x.slice(0,k+1);
    }
  }
}
if(!checks.upper||checks.double||!witness)throw Error("coverage");
console.log(JSON.stringify({checks,witness},null,2));
