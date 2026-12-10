function mode(l,r){
  const n=((l&1)>0)+((l&2)>0)+((r&1)>0)+((r&2)>0);
  return n===0?"sealed":n!==2?"bits"+n:(!l||!r)?"same_side":l===r?"same_wall":"opposite";
}
function corners(a){
  const n=a.length,records=[];
  for(let i=1;i<n-1;i++){
    const [u,m,d]=a[i];if(m||!a[i-1][1])continue;
    let j=i;while(j<n&&!a[j][1])j++;
    if(j===n||!a.slice(i,j).every(c=>c[0]&&c[2]))continue;
    let b=(c)=>(1-c[0])+2*(1-c[2]);
    records.push(mode(b(a[i-1]),b(a[j])));
  }
  return records;
}
function audit(){
  const A=[[0,1,1],[1,0,1],[1,1,0]],B=[[0,1,1],[1,0,1],[0,1,1]];
  if(corners(A).join()!=="opposite"||corners(B).join()!=="same_wall")throw Error("fixture");
  let fringe={},first={},any={},mismatches=0;
  for(let l=0;l<4;l++)for(let r=0;r<4;r++){const s=mode(l,r);fringe[s]=(fringe[s]??0)+1;}
  for(let i=0;i<8**5;i++){
    const a=Array.from({length:5},(_,k)=>[0,1,2].map(r=>(i>>(3*k+r))&1));
    const rec=corners(a), rev=corners(a.map(([u,m,d])=>[d,m,u]));
    if(rec.join()!==rev.join())mismatches++;
    if(rec.length)first[rec[0]]=(first[rec[0]]??0)+1;
    for(const s of new Set(rec))any[s]=(any[s]??0)+1;
  }
  if(mismatches)throw Error("reflection");
  return {fringe,first,any,mismatches,total:8**5};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
