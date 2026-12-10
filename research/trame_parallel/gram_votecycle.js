const p=['012','021','102','120','201','210'];
const rank=w=>[+(w.indexOf('0')<w.indexOf('1')),+(w.indexOf('1')<w.indexOf('2')),+(w.indexOf('2')<w.indexOf('0'))];
const r=p.map(rank),parity=[0,1,1,0,0,1];
function cut(w){
 let z=[0,0,0,0];
 for(let k=3;k<=w.length;k++){
  const t=w.slice(k-3,k),a=r[t[0]].map((x,i)=>x+r[t[1]][i]+r[t[2]][i]>=2);
  const c=a.every(x=>x===a[0]), l=new Set(t.map(j=>p[j][0])).size===3, e=t.every(j=>parity[j]===parity[t[0]]);
  if(c!==(l&&e))throw Error("alias");
  for(let i=0;i<4;i++)if(!z[i]&&[c,l,e,l&&e][i])z[i]=k;
 }
 return z;
}
function audit(){
 const m=new Map(),res={n:0,cycle:0,leaders:0,parity:0,diff_leaders:0,mixed:0},fixtures=[];
 for(let n=0;n<6**5;n++){
  let t=n;const w=Array.from({length:5},()=>{const j=t%6;t=Math.floor(t/6);return j;});
  const z=cut(w),cyc=w.map(j=>p.indexOf(p[j].replaceAll('0','x').replaceAll('1','0').replaceAll('x','1')));
  if(cut(cyc).some((o,i)=>o!==z[i]))throw Error("label");
  for(let k=3;k<=5;k++)if(cut(w.slice(0,k)).some((o,i)=>o!==(z[i]<=k?z[i]:0)))throw Error("prefix");
  res.n++;res.cycle+=z[0]>0;res.leaders+=z[1]>0;res.parity+=z[2]>0;res.diff_leaders+=z[0]!==z[1];
  const key=w.slice().sort().join(''),g=m.get(key)||new Map();
  if(!g.has(z[0]))g.set(z[0],w);
  if(!fixtures.length&&g.size>1)fixtures.push(...[...g.values()].map(a=>({w:a.map(j=>p[j]),c:cut(a)})));
  m.set(key,g);
 }
 res.mixed=[...m.values()].filter(g=>g.size>1).length;
 return {...res,fixtures};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
