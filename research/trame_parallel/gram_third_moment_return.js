// A causal ternary word can match successive temporal moments at distinct endpoints.
function cut(w){
 let a=0,b=0,c=0;let moves=0,f=0,g=0;
 for(let j=0;j<w.length;j++){
  const z=w[j];a+=z;b+=(j+1)*z;c+=(j+1)**2*z;moves+=Math.abs(z);
  if(moves&&!a&&!b){if(!f)f=j+1;if(!c&&!g)g=j+1;}
 }
 return [f,g];
}
function audit(){
 let n=0,double=0,triple=0,late=0,fixture=null,earliest=null;
 for(let k=4;k<=11;k++){
  const seen=new Map();
  for(let i=0;i<3**k;i++){
   const w=i.toString(3).padStart(k,'0').split('').map(a=>+a-1),a=cut(w);
   n++;double+=!!a[0];triple+=!!a[1];late+=a[1]>a[0];
   if(k<=6)for(let l=0;l<=k;l++)if(cut(w.slice(0,l)).some((x,j)=>x!==(a[j]<=l?a[j]:0)))throw Error('repaint');
   if(a[1]&&!earliest)earliest={w,a};
   const key=[w[0],w.at(-1),w.filter(x=>x===1).length,w.filter(x=>x===-1).length,a[0]].join();
   const b=seen.get(key);if(a[0]&&b&&b.a[1]!==a[1]&&!fixture)fixture={a:b,b:{w,a}};
   if(!b)seen.set(key,{w,a});
  }
 }
 if(!fixture||!earliest||!late)throw Error('alias');
 return {n,double,triple,late,fixture,earliest};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
