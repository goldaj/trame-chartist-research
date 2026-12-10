const med=a=>a.slice().sort((x,y)=>x-y)[a.length>>1];
const filt=(w,k)=>w.slice(k-1).map((_,i)=>med(w.slice(i,i+k)));
function cuts(w){
 let u=0,v=0,z=0;
 for(let k=7;k<=w.length;k++){
  const a=w.slice(k-7,k),x=med(filt(a,3)),y=med(filt(a,5)),m=med(a);
  if(!u&&x*y<0)u=k;
  if(!v&&x!==y)v=k;
  if(!z&&(x!==m||y!==m))z=k;
 }
 return [u,v,z];
}
function audit(){
 const out={words:0,strict:0,any:0,median7_mismatch:0,strict_delay:0,strict_different:0};
 let fixture;
 const w=Array(9);
 for(let n=0;n<3**9;n++){
  let t=n;for(let i=0;i<9;i++){w[i]=t%3-1;t=Math.floor(t/3);}
  const c=cuts(w);
  if(c.some((z,i)=>z!==cuts(w.map(x=>-x))[i]))throw Error("sign");
  for(let k=7;k<=9;k++)if(cuts(w.slice(0,k)).some((z,i)=>z!==(c[i]<=k?c[i]:0)))throw Error("prefix");
  out.words++;out.strict+=c[0]>0;out.any+=c[1]>0;out.median7_mismatch+=c[2]>0;out.strict_delay+=c[0]>c[1];out.strict_different+=c[0]!==c[1];
  if(c[0]&&!fixture)fixture={word:w.slice(),cuts:c};
 }
 return {...out,fixture};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
