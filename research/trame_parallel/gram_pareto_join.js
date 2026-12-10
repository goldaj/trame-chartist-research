// Close when two or more opposed maxima merge without a strict new scalar record.
function cut(w){
 let xmax=-1,ymax=-1,f=0,g=0,r=0,front=[];
 for(let i=0;i<w.length;i++){
  const z=w[i],x=Math.floor(z/3),y=z%3,was=front.length;
  const old=x<=xmax&&y<=ymax;
  if(!front.some(p=>p[0]>=x&&p[1]>=y)){
   front=front.filter(p=>!(p[0]<=x&&p[1]<=y));front.push([x,y]);
  }
  if(was>=2&&front.length===1){if(!g)g=i+1;if(old&&!f)f=i+1;}
  if(i && !old&&!r)r=i+1;
  xmax=Math.max(xmax,x);ymax=Math.max(ymax,y);
 }
 return [f,g,r];
}
function audit(){
 let n=0,f=0,g=0,fixture=null;
 for(let k=3;k<=6;k++){
  const seen=new Map();
  for(let j=0;j<9**k;j++){
   const w=j.toString(9).padStart(k,'0').split('').map(Number),a=cut(w);n++;f+=!!a[0];g+=!!a[1];
   if(k<=4)for(let l=0;l<=k;l++)if(cut(w.slice(0,l)).some((v,j)=>v!==(a[j]<=l?a[j]:0)))throw Error('repaint');
   const key=[w[0],w.at(-1),w.slice().sort((x,y)=>x-y).join(''),a[2]].join(',');
   const b=seen.get(key);if(a[0]&&b&&b.a[0]!==a[0]&&!fixture)fixture={a:b,b:{w,a}};
   if(!b)seen.set(key,{w,a});
  }
 }
 if(!fixture||f>=g)throw Error('alias');return {n,f,g,fixture};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
