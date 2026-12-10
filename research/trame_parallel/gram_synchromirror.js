const maps=[[1,2,0],[2,0,1],[0,0,2],[0,2,2]], orig=[[1,2,0],[2,0,1],[0,0,2],[0,1,1]];
const P=[2,1,0];
function cut(w,map){
 let f=[0,1,2],r=f.slice(),a=[0,0,0];
 for(let i=0;i<w.length;i++){
  const m=map[w[i]];f=f.map(k=>m[k]);r=m.map(k=>r[k]);
  const p=new Set(f).size===1,q=new Set(r).size===1;
  for(let j=0;j<3;j++)if(!a[j]&&[p&&!q,q&&!p,p&&q][j])a[j]=i+1;
 }
 return a;
}
function audit(){
 for(let j=0;j<4;j++)for(let k=0;k<3;k++)if(maps[j^1][k]!==P[maps[j][P[k]]])throw Error("conjugation");
 let n=0,f=0,r=0,b=0,d=0,baseMirrorDiff=0,min=8;
 let fixture;
 const groups=new Map();
 for(let z=0;z<16384;z++){
  const w=Array.from({length:7},(_,i)=>(z>>(2*i))&3),m=w.map(j=>j^1);
  const x=cut(w,maps),y=cut(m,maps),a=cut(w,orig),h=cut(m,orig);
  if(x.some((s,j)=>s!==y[j]||(s!==0&&s<3)))throw Error("mirror or length");
  n++;f+=x[0]>0;r+=x[1]>0;b+=x[2]>0;d+=x[0]!==a[0];baseMirrorDiff+=a[0]!==h[0];
  if(x[0])min=Math.min(min,x[0]);
  const key=w.slice().sort().join('');
  const g=groups.get(key)||new Map();
  if(!g.has(x[0]))g.set(x[0],w);
  if(!fixture&&g.size>1)fixture=[...g.values()].map(word=>({word,cut:cut(word,maps)}));
  groups.set(key,g);
 }
 return {n,f,r,b,d,baseMirrorDiff,min,mixed:[...groups.values()].filter(g=>g.size>1).length,fixture};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
