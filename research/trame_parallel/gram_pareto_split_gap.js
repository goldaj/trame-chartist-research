const A=[-2,-1,1,2];
function front(w,n){
 const x=w.slice(0,n),T=x.reduce((s,v)=>s+v,0),V=x.reduce((s,v)=>s+Math.abs(v),0);let a=0,b=0;
 const pts=x.slice(0,-1).map(z=>{a+=z;b+=Math.abs(z);return [Math.abs(T-2*a),Math.abs(V-2*b)];});
 const ok=pts.map(([a,b])=>!pts.some(([c,d])=>c<=a&&d<=b&&(c<a||d<b)));
 const set=ok.flatMap((v,i)=>v?[i+1]:[]);
 const gap=set.length>0&&set.at(-1)-set[0]+1>set.length;
 const p0=Math.min(...pts.map(row=>row[0])),v0=Math.min(...pts.map(row=>row[1]));
 const disagreement=!pts.some(([s,t])=>s===p0&&t===v0);
 const uniqueEqualWeight=pts.filter(([s,t])=>s+t===Math.min(...pts.map(([q,r])=>q+r))).length===1;
 return {set,gap,disagreement,uniqueEqualWeight};
}
function cuts(w){
 let a=0,b=0,c=0,d=0,old=front(w,4),kind=0;
 for(let n=5;n<=w.length;n++){
  const t=front(w,n);
  if(!a&&t.gap&&!old.gap){a=n;kind=+t.uniqueEqualWeight;}
  if(!b&&t.gap)b=n;
  if(!c&&t.disagreement)c=n;
  if(!d&&t.set.length>=2)d=n;
  old=t;
 }
 return [a,b,c,d,kind];
}
function sweep(){
 const counts={words:4**8,main:0,plain:0,disagree:0,multiple:0,also_unique_weighted:0,agreement_diff:0,plain_diff:0};let examples={};
 for(let a=0;a<4**8;a++){
  const w=Array.from({length:8},(_,i)=>A[(a>>(2*i))&3]);const [n,b,c,d,k]=cuts(w);
  if(n){counts.main++;counts.also_unique_weighted+=k;if(k)examples.scalar_unique??=w;}
  if(b)counts.plain++;if(c)counts.disagree++;if(d)counts.multiple++;
  if(n!==c)counts.agreement_diff++;if(n!==b)counts.plain_diff++;
 }
 return {counts,examples};
}
console.log(JSON.stringify(sweep(),null,2));