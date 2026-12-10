const a=[0,1,1],b=[0,0,1,1],S=Array.from({length:12},(_,k)=>[k>>2,k&3]);
const trans=S.map(([i,j])=>[0,1].map(x=>(x===a[i]?1<<(((i+1)%3)*4+j):0)|(x===b[j]?1<<(i*4+(j+1)%4):0)));
function cut(w,validate=false){
 let m=4095,z=[0,0,0],live=new Set(S.map((_,j)=>j));
 for(let k=0;k<w.length;k++){
  const x=w[k];let next=0;
  for(let j=0;j<12;j++)if(m&(1<<j))next|=trans[j][x];
  m=next;
  if(validate){
   const q=new Set();
   for(const j of live){
    const [u,v]=S[j];if(a[u]===x)q.add((u+1)%3*4+v);if(b[v]===x)q.add(u*4+(v+1)%4);
   }
   if([...q].reduce((a,j)=>a|(1<<j),0)!==m)throw Error("path");
   live=q;
  }
  if(!m){if(!z[2])z[2]=k+1;break;}
  let mask=0;for(let j=0;j<12;j++)if(m&(1<<j)){if(trans[j][0])mask|=1;if(trans[j][1])mask|=2;}
  if(!(m&(m-1))){if(!z[1])z[1]=k+1;}
  else if(mask!==3&&!z[0])z[0]=k+1;
 }
 return z;
}
function audit(){
 const ans={n:0,unanimity:0,unique_phase:0,no_path:0,mixed:0},gs=new Map();let witness;
 for(let j=0;j<1024;j++){
  const w=Array.from({length:10},(_,i)=>(j>>i)&1),c=cut(w,true);
  for(let k=1;k<=10;k++)if(cut(w.slice(0,k)).some((x,i)=>x!==(c[i]<=k?c[i]:0)))throw Error("prefix");
  ans.n++;ans.unanimity+=c[0]>0;ans.unique_phase+=c[1]>0;ans.no_path+=c[2]>0;
  const h=w.reduce((x,y)=>x+y,0),g=gs.get(h)||new Map();
  if(!g.has(c[0]))g.set(c[0],w);
  if(!witness&&g.size>1)witness=[...g.values()].map(w=>({w,c:cut(w)}));
  gs.set(h,g);
 }
 ans.mixed=[...gs.values()].filter(g=>g.size>1).length;
 return {...ans,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
