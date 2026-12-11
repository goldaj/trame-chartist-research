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

 function both(dict){
  const ds=new Set(dict),pre=new Set(['']);
  for(const s of dict)for(let k=1;k<s.length;k++)pre.add(s.slice(0,k));
  const q=[['','',false,'']],seen=new Set(["//false"]);
  const trans=(s,b)=>{
    const y=s+b,ends=[];
    if(ds.has(y))ends.push('');
    if(pre.has(y))ends.push(y);
    return ends;
  };
  for(let i=0;i<q.length;i++){
   const [a,b,d,w]=q[i];
   for(const z of ['0','1'])for(const x of trans(a,z))for(const y of trans(b,z)){
    const dif=d||x!==y,key=[x,y,dif].join('/');
    if(x===''&&y===''&&dif)return w+z;
    if(!seen.has(key)){seen.add(key);q.push([x,y,dif,w+z]);}
   }
  }
  return null;
 }
 const keys=new Set();let tested=0,ambiguous=0,longest=0,example=null;
 for(let i=0;i<4**8;i++){
  const w=Array.from({length:8},(_,j)=>(i>>(j*2))&3),d=new Set();
  for(let j=0;j<8;j+=2){
    d.add(word(w[j],w[j+1]));
    const v=[...d].sort(),key=v.join(',');
    if(keys.has(key))continue;
    keys.add(key);tested++;
    const candidate=both(v), base=decode(v);
    if(Boolean(candidate)!==Boolean(base.effort))throw Error(key);
    if(candidate){ambiguous++;if(candidate.length>longest){longest=candidate.length;example={key,candidate};}}
  }
 }
 return {tested,ambiguous,longest,example};
}
console.log(JSON.stringify(run()));
