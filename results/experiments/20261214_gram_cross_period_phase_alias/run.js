const R=n=>Array.from({length:n},(_,i)=>i),A=[-2,-1,0,1,2],bank=R(5**4).map(n=>R(4).map(()=>{let x=A[n%5];n=Math.floor(n/5);return x;}));
const rot=w=>[w[3],w[0],w[1],w[2]],f=(x,y)=>(x[0]-x[1]+x[2]-x[3])*(-y[0]-y[1]+y[2]+y[3]);
const norm=w=>{let s=w.reduce((x,y)=>x+y);return w.reduce((a,x)=>a+Math.abs(4*x-s),0)};
let counts={pairs:0,nominal_nonzero:0,nominal_zero_not_elsewhere:0,all_zero:0,strict_cert_any:0};
let fixture=null;
for(let a of bank)for(let b of bank){
 let X=a,Y=b,w=[];
 for(let k=0;k<4;k++){
   w.push(f(X,Y));
   if(norm(X)!==norm(a)||norm(Y)!==norm(b))throw Error("common norm invariant");
   X=rot(X);Y=rot(Y);
 }
 if(w[0]!==-w[2]||w[1]!==-w[3]||w.reduce((s,x)=>s+x)!==0)throw Error("four phases");
 let partial=w[0]===0&&w.some(x=>x!==0);
 counts.pairs++;counts.nominal_nonzero+=+(w[0]!==0);counts.nominal_zero_not_elsewhere+=+partial;
 counts.all_zero+=+w.every(x=>x===0);counts.strict_cert_any+=+(w.every(x=>x>0)||w.every(x=>x<0));
 if(partial&&!fixture)fixture={a,b,values:w};
}
console.log(JSON.stringify({counts,fixture},null,2));
