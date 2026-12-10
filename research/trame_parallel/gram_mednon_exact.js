const md=a=>a.slice().sort((x,y)=>x-y)[a.length>>1];
const filt=(w,k)=>w.slice(k-1).map((_,i)=>md(w.slice(i,i+k)));
const chain=w=>[md(filt(w,3)),md(filt(w,5))];
function audit(){
 const maps=new Map(),bp=[];
 for(let n=0;n<128;n++){
  const w=Array.from({length:7},(_,i)=>(n>>(6-i))&1),a=chain(w);
  maps.set(w.join(''),a);if(a[0]!==a[1])bp.push({w:w.join(''),a});
 }
 const strict=[],stats={negative_neutral:0,negative_positive:0,neutral_positive:0};
 for(let n=0;n<3**7;n++){
  let t=n;const w=Array.from({length:7},()=>{const j=t%3-1;t=Math.floor(t/3);return j;});
  const a=chain(w);
  const x=maps.get(w.map(c=>+(c>=0)).join(''));
  const y=maps.get(w.map(c=>+(c>=1)).join(''));
  if(a.some((c,j)=>c!==x[j]+y[j]-1))throw Error("threshold");
  if(a[0]===a[1])continue;
  const [s,t2]=a.slice().sort((u,v)=>u-v);
  if(s<0&&t2>0){strict.push(w);stats.negative_positive++;}
  else if(s<0)stats.negative_neutral++;
  else stats.neutral_positive++;
 }
 return {binary:bp,strict,stats};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
