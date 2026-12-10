// For an overlapping return, k or more consecutive windows must be empty.
function holes(w,k) {
 let last=null,end=-1,out=[];
 for(let i=k-1;i<w.length;i++){
  const a=w.slice(i-k+1,i+1),lo=Math.max(...a.map(q=>q[0])),hi=Math.min(...a.map(q=>q[1]));
  if(lo>hi)continue;
  if(last&&i>end+1)out.push({gap:i-end-1,overlap:Math.max(last[0],lo)<=Math.min(last[1],hi)});
  last=[lo,hi];end=i;
 }
 return out;
}
function audit(){
 const intervals=[[0,0],[0,1],[0,2],[1,1],[1,2],[2,2]],out={};
 for(let k=2;k<=4;k++){
  const groups={};let n=0;
  for(let m=k+2;m<=7;m++)for(let j=0;j<6**m;j++){
   let x=j,w=[];
   for(let i=0;i<m;i++){w.push(intervals[x%6]);x=Math.floor(x/6);}
   n++;
   for(const r of holes(w,k)){
    if(r.overlap&&r.gap<k)throw Error('short overlapping recurrence');
    const g=groups[r.gap]??(groups[r.gap]=[0,0]);g[r.overlap?1:0]++;
   }
  }
  const fixture=[...Array(k).fill([0,0]),[1,1],...Array(k).fill([0,0])], z=holes(fixture,k);
  if(JSON.stringify(z)!==JSON.stringify([{gap:k,overlap:true}]))throw Error('sharpness');
  out[k]={n,groups,sharpLength:fixture.length};
 }
 return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
