/* node research/trame_parallel/valid_stationary_closed_balance.js */
function leader(a){const m=Math.max(...a);return a.filter(x=>x===m).length===1?a.indexOf(m):-1}
function audit(){
 const W=9, counts=[];
 for(let n=2;n<=W;n++){
 const c={n,words:3**n,closed:0,endpoint_factor_changes:0,strict_disagree:0,balanced_after_extra_edge:0,agree_gated:0,same_reference_shape_check:0};
 for(let i=0;i<3**n;i++){
  const w=Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3);
  const A=Array.from({length:3},()=>[1,1,1]);let was=false,already=false;
  for(let j=1;j<n;j++){
   A[w[j-1]][w[j]]++;
   const ins=A[0].map((_,k)=>A.reduce((s,row)=>s+row[k],0)), outs=A.map(row=>row.reduce((x,y)=>x+y));
   for(let k=0;k<3;k++)if(outs[k]-ins[k]!==Number(w[0]===k)-Number(w[j]===k))throw Error("endpoint conservation");
   const T=[[0,1,2],[1,0,2],[2,0,1]].map(([i,j,k])=>A[j][i]*A[k][i]+A[j][i]*A[k][j]+A[j][k]*A[k][i]);
   const p=T.map((q,k)=>q*outs[k]),u=leader(ins),v=leader(p);
   if(w[0]===w[j]&&!p.every((q,k)=>q*ins[0]===p[0]*ins[k]))throw Error("closed proportional");
   const dis=u>=0&&v>=0&&u!==v;
   if(j===n-1){
    c.closed+=+(w[0]===w[j]);
    c.endpoint_factor_changes+=+(w[0]!==w[j]);
    c.strict_disagree+=+dis;
    c.agree_gated+=+(j>=3&&was&&dis&&!already);
    const B=A.map(row=>row.slice());B[w[j]][w[0]]++;
    const inB=B[0].map((_,k)=>B.reduce((s,row)=>s+row[k],0));
    if(!B.every((row,k)=>row.reduce((x,y)=>x+y)===inB[k]))throw Error("closed by augmentation");
    const s=[[0,1,2],[1,0,2],[2,0,1]].map(([i,j,k])=>B[j][i]*B[k][i]+B[j][i]*B[k][j]+B[j][k]*B[k][i]);
    if(!s.every(x=>x===s[0]))throw Error("root cofactor balance");
    c.balanced_after_extra_edge++;
   }
   already||=j>=3&&was&&dis;
   was=u>=0&&u===v;
  }
 }
 counts.push(c);
 }
 return counts;
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
