const fac=n=>n<=1?1:n*fac(n-1);
function words(n){
 const r=[];function go(w){if(w.length===n){let c=[1,2,3,4].map(v=>w.filter(x=>x===v).length);r.push({w,weight:fac(n)/c.reduce((x,k)=>x*fac(k),1)});return;}for(let v=w.at(-1)||1;v<=4;v++)go([...w,v]);}go([]);return r;
}
function signCross(a,b){
 let A=a.reduce((s,x)=>s+x,0),B=b.reduce((s,x)=>s+x,0),p=0,q=0,d=[];
 for(let i=0;i<a.length-1;i++){p+=a[i];q+=b[i];d.push(p*B-q*A);}
 const z=d.filter(Boolean).map(Math.sign);
 return {d,close:z.includes(1)&&z.includes(-1),first:z[0]||0};
}
function audit(){
 return [2,3,4].map(n=>{
 const g=words(n);let cross=0,weighted=0,dist={},pair={},example=null;
 for(let a of g)for(let b of g){
   const z=signCross(a.w,b.w);if(!z.close)continue;
   cross++;weighted+=a.weight*b.weight;dist[z.first]=(dist[z.first]||0)+1;
   const dt=a.w.reduce((s,x)=>s+x,0)-b.w.reduce((s,x)=>s+x,0);pair[Math.sign(dt)]=(pair[Math.sign(dt)]||0)+1;
   example??={a:a.w,b:b.w,d:z.d};
 }
 return {n,canonical:g.length**2,totalConditional:4**(2*n),cross,weighted,dist,pair,example};
 });
}

console.log(JSON.stringify(audit(),null,2));
