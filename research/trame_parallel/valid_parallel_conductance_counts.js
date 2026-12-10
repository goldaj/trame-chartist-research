function cut(x,y){
 let a=4,b=4,u=0,v=0,ag=false;
 for(let i=0;i<x.length;i++){
  a=Math.min(a,x[i]);b=Math.min(b,y[i]);u+=6/x[i];v+=6/y[i];
  const q=Math.sign(b-a),p=Math.sign(u-v);
  if(q*p<0&&ag)return [i+1,p];
  if(q*p>0)ag=true;
 }
 return [0,0];
}
function audit(){
 const n=6,N=3**n, w=i=>Array.from({length:n},(_,k)=>1+(Math.floor(i/3**k)%3));
 const out={pairs:N*N,prefixes:N*N*n,conductance:0,arithmeticMatchedGate:0,arithEarliest:0,arithOnly:0,witness:null};
 for(let i=0;i<N;i++)for(let j=0;j<N;j++){
  const x=w(i),y=w(j),a=[0,0,0,0],b=[0,0,0,0];let ag=false,one=0,two=0;
  let minX=4,minY=4;
  for(let k=0;k<n;k++){
   a[x[k]]++;b[y[k]]++;minX=Math.min(minX,x[k]);minY=Math.min(minY,y[k]);
   const q=Math.sign(minY-minX), v=Math.sign(4*(a[1]-b[1])+a[2]-b[2]), s=Math.sign(2*(a[1]-b[1])+a[2]-b[2]);
   const counter=(a[1]>0&&b[1]===0&&b[2]>4*a[1]+a[2])||(b[1]>0&&a[1]===0&&a[2]>4*b[1]+b[2]);
   if((q*v<0)!==counter || (counter&&q*s>=0))throw Error('identity');
   if(ag&&counter&&!one)one=k+1;
   if(ag&&q*s<0&&!two)two=k+1;
   if(q*v>0)ag=true;
  }
  if(one!==cut(x,y)[0])throw Error('boundary');
  out.conductance+=one>0;
  out.arithmeticMatchedGate+=two>0;
  if(one){if(!two||two>one)throw Error('subset');out.arithEarliest+=two<one;}
  if(two&&!one){out.arithOnly++;out.witness??={x,y,one,two};}
 }
 return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
