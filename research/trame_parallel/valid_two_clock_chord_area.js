function cut(w,mode="main"){
 let p=0,t=0,A=0,B=0,seen=false,k=0;
 for(let i=0;i<w.length;i++){
  const d=w[i]<2?-1:1, u=mode==="shift"?(i?w[i-1]%2:0):w[i]%2;
  const h=1+2*u;
  A+=2*p+d;B+=(2*p+d)*h;p+=d;t+=h;
  const a=A-(i+1)*p,b=B-t*p;
  if(!k&&i>=2&&((mode==="sign"?p*b:a*b)<0)&&(mode==="noguard"||seen)){
   k=i+1;
   if(p===0)return [k,1];
   return [k,0];
  }
  seen||=a*b>0;
 }
 return [0,0];
}
function area(s,h){
 return s.reduce((r,d,i)=>r+d*h.reduce((q,w,j)=>q+Math.sign(j-i)*w,0),0);
}
function audit(){
 let n=0,closures=0,guardChanged=0,zeroNet=0,halfGuard=0;
 for(let a=0;a<65536;a++){
  const w=Array.from({length:8},(_,i)=>(a>>(2*i))&3);
  const s=w.map(x=>x<2?-1:1),h=w.map(x=>1+2*(x%2));let agree=false,first=0;
  for(let i=1;i<=w.length;i++){
   const x=s.slice(0,i),dt=h.slice(0,i),a=area(x,Array(i).fill(1)),b=area(x,dt);
   if(area(x.slice().reverse(),dt.slice().reverse())!==-b)throw Error("reverse");
   if(area(x,dt.map(w=>w*2))!==2*b)throw Error("time scale");
   if(!first&&i>=3&&agree&&a*b<0)first=i;
   agree||=a*b>0;n++;
  }
  if(first!==cut(w)[0])throw Error("first boundary");
  if(first!==cut(w,"noguard")[0])guardChanged++;
  if(first){closures++;if(s.slice(0,first).reduce((a,b)=>a+b,0)===0)zeroNet++;}
 }
 return {prefix_checks:n,closures,guard_changes:guardChanged,candidate_with_net0:zeroNet};
}
console.log(JSON.stringify(audit(),null,2));