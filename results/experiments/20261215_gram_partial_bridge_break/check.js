// Run with Node.js. Known latent support is a fixture assumption.
const vals=[-1,0,1],shift=[-3,-2,2,3],sign=Math.sign;
const out={n:0,naiveErrors:0,zeroErrors:0,erasureZeroErrors:0,
 partialCertified:0,partialErrors:0,erasureCertified:0,erasureErrors:0,resetCovered:0};
for(const a of vals)for(const b of vals)for(const c of vals)for(const d of vals){
 const path=[a,b,c,d],total=a+b+c+d,truth=sign(total);
 for(let i=0;i<4;i++)for(const g of shift){
  const O=path.slice();O[i]+=g;
  const mixed=O.reduce((x,v)=>x+v,0);
  const known=O.filter((_,k)=>k!==i).reduce((x,v)=>x+v,0);
  const erased=path.filter((_,k)=>k!==i).reduce((x,v)=>x+v,0);
  const cert=(p)=>sign(p-1)===sign(p+1);
  out.n++;out.naiveErrors+=Number(sign(mixed)!==truth);
  out.zeroErrors+=Number(sign(known)!==truth);out.erasureZeroErrors+=Number(sign(erased)!==truth);
  out.partialCertified+=Number(cert(known));out.partialErrors+=Number(cert(known)&&sign(known)!==truth);
  out.erasureCertified+=Number(cert(erased));out.erasureErrors+=Number(cert(erased)&&sign(erased)!==truth);
 }
}
if(out.n!==1296||out.partialErrors||out.erasureErrors||out.partialCertified!==out.erasureCertified)throw Error('fixture');
console.log(JSON.stringify(out,null,2));
