function run(){
function p([a,b,c,d]){return [a-b-c+d,a-b+c-d,a+b-c-d]}
const C={blocks:5**4,perm_middle_exact:0,target_swap_exact:0,signed_difference_exact:0,ratio_denominator_exact:0};
for(let n=0;n<C.blocks;n++){
 let k=n;const q=Array.from({length:4},()=>{const v=k%5;k=Math.floor(k/5);return v-2;});
 const [a,b,c,d]=q,[A,B,C0]=p(q),[At,Bt,Ct]=p([a,c,b,d]),[Ax,Bx,Cx]=p([a,b,d,c]);
 C.perm_middle_exact+=+(A===At&&B===Ct&&C0===Bt);
 C.target_swap_exact+=+(A===Bx&&B===Ax&&C0===Cx);
 const U=a-b,V=d-c;
 C.signed_difference_exact+=+(Math.abs(A)-Math.abs(B)===2*Math.sign(U)*Math.sign(V)*Math.min(Math.abs(U),Math.abs(V)));
 C.ratio_denominator_exact+=+(Math.abs(A)+Math.abs(B)===2*Math.max(Math.abs(U),Math.abs(V)));
}
if(Object.values(C).some(x=>x!==C.blocks))throw Error("phase identity");
return C;
}
console.log(JSON.stringify(run(), null, 2));
