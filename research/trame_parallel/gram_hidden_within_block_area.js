function cuts(w,mode="main"){
 let p=0,t=0,A=0,B=0,a0=0,b0=0,p0=0,t0=0,local=0,first=0;
 for(let i=0;i<w.length;i++){
  const d=w[i]<2?-1:1, h=(mode==="uniform"?1:(1+2*(w[i]%2)));
  A+=(2*p+d)*h;a0+=(2*(p-p0)+d)*h;p+=d;t+=h;
  if((i+1)%3)continue;
  B+=(p0+p)*(t-t0);b0=a0-(p-p0)*(t-t0);local+=b0;
  a0=0;p0=p;t0=t;
  const fine=A-p*t,coarse=B-p*t;
  if(fine!==coarse+local)throw Error("fine-coarse decomposition");
  if(i>=5 && ((mode==="local"?local:coarse)*fine<0))return [i+1,Math.sign(fine),Math.abs(local)];
 }
 return [0,0,0];
}
function sweep(){
 const counts={words:4**9,main:0,uniform:0,local:0,uniform_changed:0,local_changed:0,reverse_block_changed:0};const diag={};const examples={};
 for(let a=0;a<4**9;a++){
  const w=Array.from({length:9},(_,i)=>(a>>(2*i))&3);
  const [k,s]=cuts(w),[u]=cuts(w,"uniform"),[l]=cuts(w,"local");
  const swapped=[w[2],w[1],w[0],w[5],w[4],w[3],w[8],w[7],w[6]];
  const [r,rs]=cuts(swapped);
  if(k){counts.main++;diag[k]=(diag[k]??0)+1;}
  if(u)counts.uniform++;if(l)counts.local++;
  if(k!==u)counts.uniform_changed++;
  if(k!==l)counts.local_changed++;
  if(k!==r||s!==rs){counts.reverse_block_changed++;if(k)examples.withinBlock??=w;}
 }
 return {counts,diag,examples};
}
console.log(JSON.stringify(sweep(),null,2));