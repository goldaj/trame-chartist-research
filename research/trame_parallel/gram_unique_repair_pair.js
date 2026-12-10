// At a balanced prefix, ask whether one uniquely placed opposing pair explains the residual moment.
function cut(w){
 let mass=0,moment=0;let hit=0,all=0,start=0;const pos=[],neg=[];
 for(let i=0;i<w.length;i++){
  const z=w[i];mass+=z;moment+=(i+1)*z;
  if(z>0)pos.push(i);if(z<0)neg.push(i);
  if(mass||!moment||pos.length<2)continue;
  const n=pos.reduce((n,j)=>n+Number(neg.includes(j-moment)),0);
  if(n&&!all)all=i+1;if(n===1&&!hit)hit=i+1;if(n>1&&!start)start=i+1;
 }
 return [hit,all,start];
}
function audit(){
 let n=0,unique=0,any=0,different=0,fixture=null;
 for(let k=4;k<=10;k++)for(let j=0;j<3**k;j++){
  const w=j.toString(3).padStart(k,'0').split('').map(v=>+v-1),a=cut(w);n++;unique+=!!a[0];any+=!!a[1];different+=a[0]!==a[1];
  if(a[0]&&a[0]<a[1])throw Error('subset');
  if(cut(w.map(x=>-x)).some((v,j)=>v!==a[j]))throw Error('sign flip');
  if(k<=6)for(let l=0;l<=k;l++)if(cut(w.slice(0,l)).some((v,j)=>v!==(a[j]<=l?a[j]:0)))throw Error('repaint');
  if(!fixture&&a[0]>a[1]&&a[1])fixture={w,a};
 }
 if(!fixture||!different)throw Error('alias');return {n,unique,any,different,fixture};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
