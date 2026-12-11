function run(){
 function word(a,b){
  const suffix=b.toString(2).padStart(2,"0");return a&1?String(a>>1)+suffix:suffix;
 }
 const cache=new Map();
 function decode(v){
  const key=v.join(',');if(cache.has(key))return cache.get(key);
  const seen=new Set(), q=[];
  for(const a of v)for(const b of v)if(a!==b&&b.startsWith(a)){
    const s=b.slice(a.length);if(!seen.has(s)){seen.add(s);q.push([s,1]);}
  }
  let effort=0;
  for(let i=0;i<q.length;i++){
   const [s,d]=q[i];
   for(const a of v){
    if(s===a){effort=d+1;break;}
    const r=s.startsWith(a)?s.slice(a.length):a.startsWith(s)?a.slice(s.length):null;
    if(r&&!seen.has(r)){seen.add(r);q.push([r,d+1]);}
   }
   if(effort)break;
  }
  const x={prefix:seen.size>0,effort};cache.set(key,x);return x;
 }
 let tested=0,allAmbiguous=0,firstPrefix=0,closed=0,witness=null,hist={},efforts={};
 for(let j=0;j<4**8;j++){
  const w=Array.from({length:8},(_,i)=>(j>>(2*i))&3),v=new Set();
  let havePrefix=false,any=false,local=false,prefixHit=false;
  for(let k=0;k<8;k+=2){
    v.add(word(w[k],w[k+1]));
    const d=decode([...v].sort());tested++;
    if(d.prefix&&!prefixHit){firstPrefix++;prefixHit=true;}
    if(d.effort&&!any){
     allAmbiguous++;any=true;
     if(havePrefix){
      closed++;hist[k+2]=(hist[k+2]??0)+1;efforts[d.effort]=(efforts[d.effort]??0)+1;
      if(witness===null)witness={w:w.slice(0,k+2),dictionary:[...v].sort(),effort:d.effort};
     }
    }
    if(d.prefix&&!d.effort)havePrefix=true;
  }
 }
 return {tested,words:4**8,sets:cache.size,allAmbiguous,firstPrefix,closed,hist,efforts,witness};
}
console.log(JSON.stringify(run()));
