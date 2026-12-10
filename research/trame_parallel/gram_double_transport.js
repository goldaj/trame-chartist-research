// Prefix must balance both signed mass and temporal moment.
function cut(w){
 let m=0,a=0,t=0,first=0,shape=0,absolute=0;
 for(let i=0;i<w.length;i++){
  m+=w[i];t+=(i+1)*w[i];a+=m;absolute+=Math.abs(m);
  if(a!==(i+2)*m-t)throw Error('moment identity');
  if(absolute&&m===0&&!first)first=i+1;
  if(absolute&&m===0&&a===0&&!shape)shape=i+1;
 }
 return [first,shape];
}
function audit(){
 let n=0,co=0,after=0,only=0,fixture=null;const by={};
 for(let k=3;k<=10;k++){
  let ct=0;const seen=new Map();
  for(let i=0;i<3**k;i++){
   const w=i.toString(3).padStart(k,'0').split('').map(a=>+a-1),r=cut(w);
   n++;co+=!!r[0];ct+=!!r[1];after+=r[1]>r[0];only+=!!r[0]&&!r[1];
   if(cut(w.map(x=>-x)).some((x,j)=>x!==r[j]))throw Error('sign flip');
   if(k<=6)for(let p=0;p<=k;p++)if(cut(w.slice(0,p)).some((x,j)=>x!==(r[j]<=p?r[j]:0)))throw Error('repaint');
   const key=[w[0],w.at(-1),...[-1,0,1].map(x=>w.filter(z=>z===x).length),r[0]].join(',');
   const z=seen.get(key);if(z&&z.r[1]!==r[1]&&!fixture)fixture={a:z,b:{w,r}};
   if(!z)seen.set(key,{w,r});
  }
  by[k]=ct;
 }
 if(!fixture||!after||!only)throw Error('alias');
 return {n,co,after,only,by,fixture};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
