function solve(w){
 const q=[]; const seen=new Set();
 const walk=(l,r,L,R)=>{
  if(l===r)return {text:l,L,R};
  if(!l.startsWith(r)&&!r.startsWith(l))return null;
  if(l.length<r.length){[l,r]=[r,l];[L,R]=[R,L];}
  const rest=l.slice(r.length);
  if(!seen.has(rest)){seen.add(rest);q.push([l,r,L,R]);}
  return null;
 };
 for(let i=0;i<w.length;i++)for(let j=i+1;j<w.length;j++){
  const z=walk(w[i],w[j],[i],[j]);if(z)return z;
 }
 for(let i=0;i<q.length;i++){
  const [l,r,L,R]=q[i];
  for(let j=0;j<w.length;j++){const v=walk(l,r+w[j],L,[...R,j]);if(v)return v;}
 }
 return null;
}
function fast(w){
 let u=new Set();
 for(const x of w)for(const y of w)if(x!==y&&x.startsWith(y))u.add(x.slice(y.length));
 const s=new Set();
 while(u.size){
  let v=new Set();
  for(const a of u)for(const x of w){
   if(a===x)return true;
   if(a.startsWith(x))v.add(a.slice(x.length));
   if(x.startsWith(a))v.add(x.slice(a.length));
  }
  for(const a of u)s.add(a);
  u=new Set([...v].filter(a=>!s.has(a)));
 }
 return false;
}
function cut(w){
 const a=w.slice(0,2),b=w.slice(2,5);
 if(fast([a,b]))return [0,null];
 for(let k=8;k<=w.length;k++){
  const c=w.slice(5,k), h=[a,b,c];
  if(new Set(h).size!==3)continue;
  const z=solve(h);
  if(Boolean(z)!==fast(h))throw Error('method');
  if(z){
   if(z.L.join(',')===z.R.join(',')||z.L.map(i=>h[i]).join('')!==z.text||z.R.map(i=>h[i]).join('')!==z.text)throw Error('certificate');
   return [k,{h,...z}];
  }
 }
 return [0,null];
}
function audit(){
 const bins={}, ex={};let good=0,amb=0,irr=0,prefFalse=0,prefEarly=0,atom=0;
 const N=2048;
 for(let i=0;i<N;i++){
  const w=i.toString(2).padStart(11,'0'),a=w.slice(0,2),b=w.slice(2,5);
  if(fast([a,b]))continue;
  good++;
  let first=0;
  for(let k=8;k<=11;k++){
   const c=w.slice(5,k);
   if(new Set([a,b,c]).size<3)continue;
   if([a,b].some(v=>c.startsWith(v)||v.startsWith(c))){first=k;break;}
  }
  const [k,v]=cut(w);
  if(!k){prefFalse+=first>0;continue;}
  amb++;if(first&&first<k)prefEarly++;
  const [u,z,t]=v.h;
  const irreducible=!fast([u,t])&&!fast([z,t]);
  if(irreducible){irr++;ex.three??={w,k,...v};const indices=new Set([...v.L,...v.R]);if(indices.size!==3)throw Error('shorter pair');}
  else {atom++;ex.pair??={w,k,...v};}
  bins[k+','+(irreducible?3:2)]=1+(bins[k+','+(irreducible?3:2)]||0);
 }
 return {N,good,amb,irr,atom,prefFalse,prefEarly,ex,bins};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
