const step=[[1,0],[0,1],[-1,0],[0,-1]];
const turn=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);
function chain(c){const out=[];for(const p of c){while(out.length>=2&&turn(out.at(-2),out.at(-1),p)<=0)out.pop();out.push(p);}return out;}
function area(v){
 const c=[...new Map(v.map(p=>[p.join(','),p])).values()].sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
 if(c.length<3)return 0;
 const poly=chain(c).slice(0,-1).concat(chain(c.slice().reverse()).slice(0,-1));
 return Math.abs(poly.reduce((s,[x,y],j)=>{const [u,v]=poly[(j+1)%poly.length];return s+x*v-y*u;},0));
}
function cut(w){
 let u=0,v=0,e=0,p=[[0,0]],seen=new Set(['0,0']),box=[0,0,0,0],out=[0,0,0];
 for(let k=1;k<=w.length;k++){
  const [a,b]=step[w[k-1]];u+=a;v+=b;p.push([u,v]);const f=area(p);
  const x=[Math.min(box[0],u),Math.max(box[1],u),Math.min(box[2],v),Math.max(box[3],v)];
  const bigger=x.some((a,i)=>a!==box[i]);
  if(f<e)throw Error('nested');
  for(let i=0;i<3;i++)if(!out[i]&&[f-e>=2&&!bigger,f>e&&!bigger,!bigger&&!seen.has([u,v].join(','))][i])out[i]=k;
  seen.add([u,v].join(','));e=f;box=x;
 }
 return out;
}
function audit(){
 const ans={n:0,hidden:0,positive_mass:0,diff_mass:0,diff_box:0,hist_mixed:0},gs=new Map();
 let fixture;
 for(let n=0;n<16384;n++){
  const w=Array.from({length:7},(_,i)=>(n>>(2*i))&3),z=cut(w);
  if([w.map(j=>(j+1)%4),w.map(j=>(4-j)%4)].some(a=>cut(a).some((o,i)=>o!==z[i])))throw Error('isometry');
  for(let k=1;k<=7;k++)if(cut(w.slice(0,k)).some((o,i)=>o!==(z[i]<=k?z[i]:0)))throw Error('prefix');
  ans.n++;ans.hidden+=z[0]>0;ans.positive_mass+=z[1]>0;ans.diff_mass+=z[0]!==z[1];ans.diff_box+=z[0]!==z[2];
  const key=w.slice().sort().join(''),g=gs.get(key)||new Map();
  if(!g.has(z[0]))g.set(z[0],w);
  if(!fixture&&g.size>1)fixture=[...g.values()].map(word=>({word,cut:cut(word)}));
  gs.set(key,g);
 }
 ans.hist_mixed=[...gs.values()].filter(g=>g.size>1).length;
 return {...ans,fixture};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
