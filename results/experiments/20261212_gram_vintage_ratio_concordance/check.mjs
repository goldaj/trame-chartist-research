const q=(a,b,x,y)=>Math.sign(a*y-b*x);
let count={total:0,paired:0,cart:0,safeDespiteFlip:0,ratioFlipSameComponents:0},ex={};
for(let x=8;x<=12;x++)for(let y=8;y<=12;y++)for(let a=8;a<=12;a++)for(let b=8;b<=12;b++){
 const f=q(a,b,10,10),r=q(a,b,x,y),pair=f!==0&&r===f;
 const cart=pair&&q(a,b,10,y)===f&&q(a,b,x,10)===f;
 const flip=(a-10)*(a-x)<0||(b-10)*(b-y)<0;
 const stable=Math.sign(a-10)===Math.sign(a-x)&&Math.sign(b-10)===Math.sign(b-y);
 count.total++;count.paired+=pair;count.cart+=cart;count.safeDespiteFlip+=flip&&pair;count.ratioFlipSameComponents+=stable&&f*r<0;
 if(!ex.mixed&&pair&&!cart)ex.mixed=[a,b,x,y,f,r,q(a,b,10,y),q(a,b,x,10)];
 if(!ex.numerator&&flip&&pair)ex.numerator=[a,b,x,y,f,r];
 if(!ex.invert&&stable&&f*r<0)ex.invert=[a,b,x,y,f,r];
}
console.log({count,ex});