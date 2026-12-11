// exact integer comparisons for an ordered paired price and volume stream
const vals=[-2,-1,1,2], counts={n:0,record:0,adjacent:0,full:0,homogeneous:0};
let witness=null;
for(let m=0;m<8**5;m++){
 const d=m.toString(8).padStart(5,"0").split("").map(Number);
 const r=d.map(i=>vals[i>>1]),v=d.map(i=>1+3*(i&1));const P=[0],V=[0];
 for(let i=0;i<5;i++){P.push(P[i]+r[i]);V.push(V[i]+v[i]);}
 for(let k=4;k<=5;k++){
  counts.n++;
  const p=k-1,z=r[p],dz=v[p];
  let signsT=[],signsV=[];
  for(let j=0;j<p;j++){
   signsT.push(Math.sign((P[j]-P[p])+(p-j)*z));
   signsV.push(Math.sign((P[j]-P[p])*dz+(V[p]-V[j])*z));
  }
  const u=signsT[0],w=signsV[0];
  const full=u*w<0&&signsT.every(x=>x===u)&&signsV.every(x=>x===w);
  const rec=P.slice(0,p).every(x=>Math.sign(P[p]-x)===Math.sign(z));
  const local=signsT.at(-1)*signsV.at(-1)<0;
  let slope=[];
  for (const X of [Array.from({length:6},(_,i)=>i),V]){
    const f=z/(X[k]-X[p]), rr=P.slice(0,p).map((x,j)=>(P[p]-x)/(X[p]-X[j]));
    const direction=rr.every(q=>f>q)?1:rr.every(q=>f<q)?-1:0;
    slope.push(direction);
  }
  if(full!==(slope[0]*slope[1]<0)||full&&!(rec&&local))throw Error("certificate");
  counts.record+=+rec;counts.adjacent+=+local;counts.full+=+full;
  if(r.slice(0,k).every(x=>Math.abs(x)==Math.abs(z)))counts.homogeneous+=+full;
  if(full)witness??={r:r.slice(0,k),v:v.slice(0,k)};
 }
}
if(!witness||counts.homogeneous||counts.record<=counts.full)throw Error("fixture");
console.log(JSON.stringify({counts,witness}));
