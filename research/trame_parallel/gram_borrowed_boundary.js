// A token borrows an interior boundary from an earlier, closed token.
function first(w){
 let a=0,b=0,c=0;let u=0,v=0;
 for(let i=0;i<w.length;i++){
  const m=w[i];
  if(m===3){u=v=0;continue;}
  if(m===0||m===2)u++;
  if(m===1||m===2)v++;
  if(u===2&&v===3&&!a)a=i+1;
  if(u===3&&v===2&&!b)b=i+1;
  if(u>=2&&v>=2&&!(u===2&&v===2)&&!c)c=i+1;
 }
 return [a,b,c];
}
function audit(){
 let n=0,split=0,suppressed=0,strictOnly=0,fixture=null;
 const keyOf=w=>[w[0],w.at(-1),...[0,1,2,3].map(x=>w.filter(y=>y===x).length)].join(',');
 const out={};
 for(let k=3;k<=8;k++){
  const groups=new Map();
  for(let i=0;i<4**k;i++){
   const w=Array.from({length:k},(_,j)=>(i>>(2*(k-j-1)))&3),z=first(w);n++;
   const test=z[0]!==z[1];
   split+=test;strictOnly+=!!z[0]!==!!z[1];suppressed+=!z[0]&&!!z[2];
   if(k<=5)for(let j=1;j<=k;j++)for(let q=0;q<3;q++)
    if(first(w.slice(0,j))[q]!==(z[q]<=j?z[q]:0))throw Error('noncausal');
   if(w.includes(3)) continue;
   const key=keyOf(w);const prev=groups.get(key);
   if(!prev)groups.set(key,{w,z});
   else if(!fixture&&prev.z[0]===z[1]&&prev.z[1]===z[0]&&prev.z[0]!==z[0]&&(z[0]||z[1]))fixture={a:prev,b:{w,z}};
  }
  out[k]=n;
 }
 if(!split||!strictOnly||!fixture)throw Error('missing fixture');
 return {n,split,strictOnly,suppressed,counts:out,fixture};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
