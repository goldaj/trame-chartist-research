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
function sweep(){
 const W=8, counts={words:4**W,main:0,endpoint0:0,noguard:0,shift:0,sign:0,shift_diff:0,sign_diff:0},hist={},examples={};
 for(let a=0;a<4**W;a++){
  const w=Array.from({length:W},(_,i)=>(a>>(2*i))&3);
  const [k,z]=cut(w),[f]=cut(w,"noguard"),[s]=cut(w,"shift"),[e]=cut(w,"sign");
  if(k){counts.main++;counts.endpoint0+=z;hist[k]=(hist[k]??0)+1;}
  if(f)counts.noguard++;if(s)counts.shift++;if(e)counts.sign++;
  if(k!==s){counts.shift_diff++;if(k)examples.shift??=w;}
  if(k!==e)counts.sign_diff++;
  if(k&&z)examples.endpoint0??=w;
 }
 return {counts,hist,examples};
}
console.log(JSON.stringify(sweep(),null,2));