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
function factor(c,p,q){
 const dp=new Array(c.length+1).fill(false);dp[0]=true;
 for(let i=0;i<c.length;i++)if(dp[i])for(const x of [p,q])if(c.startsWith(x,i))dp[i+x.length]=true;
 return dp[c.length];
}
function fine(w){
 const a=w.slice(0,2),b=w.slice(2,5);
 if(fast([a,b]))return [0,null];
 for(let k=8;k<=w.length;k++){
  const c=w.slice(5,k),h=[a,b,c];
  if(new Set(h).size!==3||!fast(h))continue;
  if(fast([a,c])||fast([b,c])||factor(c,a,b)||factor(b,a,c))continue;
  const z=solve(h);
  if(!z||z.L.length<2||z.R.length<2)throw Error('factor witness');
  return [k,{h,...z}];
 }
 return [0,null];
}
function audit(){
 let n=2048, keep=0, later=0, original=0,res={};
 let witness;
 for(let i=0;i<n;i++){
  const z=i.toString(2).padStart(11,'0');
  const [a]=cut(z); const [b,c]=fine(z);
  if(b>0&&(!a||b<a))throw Error('prefix');
  original+=a>0;
  if(b>0){keep++;later+=b>a;witness??={z,a,b,...c};}
  const key=a+','+b;res[key]=1+(res[key]||0);
 }
 return {n,original,keep,later,res,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
