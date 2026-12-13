function occ(d){
  const half=Math.floor(d.reduce((a,b)=>a+b)/2);
  let t=0,pos=0;
  d.forEach((v,i)=>{if(i%2===0)pos+=Math.max(0,Math.min(v,half-t));t+=v;});
  return pos;
}
const fiber=d=>[d.filter((v,i)=>i%2===0).sort().join(""),d.filter((v,i)=>i%2).sort().join(""),occ(d)].join(":");
const G=new Map(), first=new Map(), pair=new Map();
for(let m=0;m<729;m++){
  const d=Array.from({length:6},(_,i)=>1+Math.floor(m/3**i)%3);
  const x=d.join(""),k=fiber(d);
  if(!G.has(k))G.set(k,[]);
  G.get(k).push(x);
  first.set(x,x);
  loop: for(let i=0;i<6;i++)for(let j=i+2;j<6;j+=2){
    if(d[i]===d[j])continue;
    const c=d.slice();[c[i],c[j]]=[c[j],c[i]];
    if(fiber(c)===k){first.set(x,c.join(""));break loop;}
  }
}
for(const xs of G.values()){
  xs.sort();
  for(let i=0;i<xs.length;i++)pair.set(xs[i],xs[i^1]??xs[i]);
}
function stat(m){
  const freq=new Map();let fixed=0;
  for(const [x,y] of m){freq.set(y,1+(freq.get(y)||0));fixed+=x===y;}
  return [freq.size,fixed,[...freq.values()].filter(v=>v>1).length];
}
for(const [x,y] of pair){
  if(pair.get(y)!==x||fiber([...x].map(Number))!==fiber([...y].map(Number)))throw Error("involution");
}
console.log(JSON.stringify({fibers:G.size,first:stat(first),pair:stat(pair)}));
