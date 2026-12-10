// Two causal integer reservoirs; first strict disagreement after prior agreement.
function cut(w){
 let a=0,b=0,s=0,ready=false,other=false,f=0,g=0;
 for(let j=0;j<w.length;j++){
  const z=w[j];a=Math.trunc(3*a/4)+8*z;b=Math.trunc(b/4)+8*z;s+=z;
  const x=Math.sign(a),y=Math.sign(b),c=Math.sign(s);
  if(x&&y&&x===y)ready=true;
  if(ready&&x*y<0&&!f)f=j+1;
  if(c&&z&&c===z)other=true;
  if(other&&c*z<0&&!g)g=j+1;
 }
 return [f,g];
}
function audit(){
 let n=0,f=0,g=0,alias=0,fixture=null;
 for(let k=4;k<=10;k++){
  const seen=new Map();
  for(let i=0;i<3**k;i++){
   const w=i.toString(3).padStart(k,'0').split('').map(v=>+v-1),a=cut(w);n++;f+=!!a[0];g+=!!a[1];alias+=a[0]!==a[1];
   if(cut(w.map(x=>-x)).some((v,j)=>v!==a[j]))throw Error('sign flip');
   if(k<=6)for(let l=0;l<=k;l++)if(cut(w.slice(0,l)).some((v,j)=>v!==(a[j]<=l?a[j]:0)))throw Error('repaint');
   const key=[w[0],w.at(-1),w.filter(x=>x===1).length,w.filter(x=>x===-1).length,a[1]].join(',');
   const b=seen.get(key);if(b&&b.a[0]!==a[0]&&!fixture)fixture={a:b,b:{w,a}};
   if(!b)seen.set(key,{w,a});
  }
 }
 if(!fixture||!alias)throw Error('alias');return {n,f,g,alias,fixture};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
