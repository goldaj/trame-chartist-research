function run(){
const A=(q,m)=>{if(!q)throw Error(m)};
let cases=0,checks=0,positive=0,negative=0,zero=0,maxerr=0,degenerate=0;
for(let i=1;i<=16;i++)for(let j=1;j<=16;j++)for(let a=0;a<=16;a++)for(let b=0;b<=16;b++){
 const x=BigInt(i),y=BigInt(j),p=[BigInt(a),BigInt(b)],d=x+y,L=16n-x-y,T=[[16n-x,x],[y,16n-y]],mu=y*p[0]+x*p[1],muDen=d*16n;
 let cov1=null,M=[[1n,0n],[0n,1n]],power=1n;
 for(let k=1;k<=8;k++){
 M=M.map(row=>[row[0]*T[0][0]+row[1]*T[1][0],row[0]*T[0][1]+row[1]*T[1][1]]);power*=16n;
 let J=0n;for(let s=0;s<2;s++)for(let t=0;t<2;t++)J+=(s===0?y:x)*M[s][t]*p[s]*p[t];
 // J/(d*16^2*16^k); covariance common denominator d^2*16^2*16^k.
 let cov=J*d-mu*mu*power,exact=x*y*(p[1]-p[0])**2n*L**BigInt(k);A(cov===exact,"covariance");
 if(k===1)cov1=exact;
 if(k%2===0)A(cov>=0n,"even lag");
 if(mu>0n&&mu<muDen){
   let jointDen=d*256n*power;
   // Direct conditional contrast J/jointDen / (mu/muDen) - ((mu/muDen)-(J/jointDen))/(1-mu/muDen).
   let n1=J*muDen, d1=jointDen*mu;
   let n2=mu*jointDen-J*muDen,d2=jointDen*(muDen-mu);
   let numerator=n1*d2-n2*d1,denominator=d1*d2;
   let exactDen=mu*(muDen-mu)*power;
   A(numerator*exactDen===exact*denominator,"conditional contrast");checks++;
 }else degenerate++;
 checks+=2;
 }
 if(cov1>0n)positive++;else if(cov1<0n)negative++;else zero++;cases++;
}
return {cases,checks,positive,negative,zero,degenerate_conditional_cells:degenerate,arithmetic:"exact integer cross-products",examples:[{p01:.1,p10:.1,emission:[.1,.9],lambda:.8},{p01:.9,p10:.9,emission:[.1,.9],lambda:-.8}]}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
