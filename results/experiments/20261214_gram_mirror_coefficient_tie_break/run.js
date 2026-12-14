const A=[-1,0,1],C=[-2,-1,0,1,2],R=n=>Array.from({length:n},(_,i)=>i);
const vals=R(3**4).map(n=>R(4).map(()=>{let x=A[n%3];n=Math.floor(n/3);return x;}));
const ys=R(16).map(n=>R(4).map(i=>!!(n&(1<<i)))).filter(w=>w.some(Boolean)&&w.some(x=>!x));
function fit(m,x,y,orient){
 const np=y.filter(Boolean).length,nn=y.length-np;
 let direction=orient?(x.find(z=>z!==0)||1):1;
 const scores=C.map(c=>y.reduce((s,v,i)=>s+(((m[i]+c*x[i]>0)===v)?v?nn:np:0),0));
 return C.slice().sort((a,b)=>scores[b+2]-scores[a+2]||Math.abs(a)-Math.abs(b)||direction*(a-b))[0];
}
function pred(m,x,a){return m.map((v,i)=>+(v+a*x[i]>0)).join();}
let cases=0,coeffDifferent=0,marginDifferent=0,trainClassesDifferent=0,example=null;
for(let m of vals)for(let x of vals)for(let y of ys){
 let z=x.map(v=>-v),a=fit(m,x,y,false),b=fit(m,z,y,false),c=fit(m,x,y,true),d=fit(m,z,y,true);
 if(c!==-d)throw Error("mirror-invariant coefficient");
 cases++;coeffDifferent+=+(a!==-b);marginDifferent+=+(a!==-b&&x.some(Boolean));
 let pa=pred(m,x,a),pb=pred(m,z,b);
 trainClassesDifferent+=+(pa!==pb);
 if(!example&&pa!==pb)example={m,x,y,a,b,c,d,pa,pb};
}
console.log(JSON.stringify({cases,coeffDifferent,marginDifferent,trainClassesDifferent,example},null,2));
