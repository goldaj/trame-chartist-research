function cutFor(w,A,B){
 const a=A.split('').map(Number),b=B.split('').map(Number),S=Array.from({length:12},(_,k)=>[k>>2,k&3]);
 const trans=S.map(([i,j])=>[0,1].map(x=>(x===a[i]?1<<(((i+1)%3)*4+j):0)|(x===b[j]?1<<(i*4+(j+1)%4):0)));
 function calc(w,validate=false){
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

 return calc(w);
}
function audit(){
 const p=['0011','0110','1100','1001','0101','1010'],counts=Array(6).fill(0);
 let different=0,complement=0,active_alt_only=0,active_base_only=0;
 for(let j=0;j<1024;j++){
  const w=Array.from({length:10},(_,i)=>(j>>i)&1);
  const c=p.map(s=>cutFor(w,'011',s));
  if(c.slice(1,4).some(v=>v.some((a,i)=>a!==c[0][i]))||c[4].some((a,i)=>a!==c[5][i]))throw Error("phase alias");
  c.forEach((v,i)=>counts[i]+=v[0]>0);
  different+=c[0][0]!==c[4][0];active_alt_only+=!c[0][0]&&!!c[4][0];active_base_only+=!!c[0][0]&&!c[4][0];
  const q=cutFor(w,'100','1100');
  if(q.some((a,i)=>a!==cutFor(w.map(j=>1-j),'011','0011')[i]))throw Error('complement');
  complement+=q[0]!==c[0][0];
 }
 return {n:1024,rotations:p,counts,different,active_alt_only,active_base_only,complement};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
