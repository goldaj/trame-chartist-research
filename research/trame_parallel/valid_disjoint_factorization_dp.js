function factor(x,m){
 const types=[2,3,5];const ways=[];
 for(let a=0;a<=x/2;a++)for(let b=0;b<=(x-2*a)/3;b++){
  const r=x-2*a-3*b;if(r%5)continue;
  const s=(a?1:0)|(b?2:0)|(r?4:0);if(!s||(s&m)!==s)continue;
  ways.push(s);
 }
 let disjoint=false;
 for(let a of ways)for(let b of ways)if(!(a&b))disjoint=true;
 return [ways.length,disjoint];
}
function audit(){
 const D=[2,3,5],MAX=21,reach=Array.from({length:8},()=>Array(MAX+1).fill(false));
 for(let m=0;m<8;m++){
  reach[m][0]=true;
  for(let n=1;n<=MAX;n++)reach[m][n]=D.some((d,i)=>(m&(1<<i))&&n>=d&&reach[m][n-d]);
 }
 const q=Array.from({length:MAX+1},(_,x)=>Array.from({length:8},(_,m)=>{
  let w=0;
  if(x)for(let a=1;a<m;a++)if((a&m)===a){const b=m^a;if(a<b&&reach[a][x]&&reach[b][x])w++;}
  if(Boolean(w)!==factor(x,m)[1])throw Error("DP and unordered sums differ");
  return w;
 }));
 let n=0,closures=0,reopen=0,censored=0,ordinaryOnly=0,alternativePartitions=0;
 const threshold={};
 for(let m=1;m<8;m++){
   threshold[m]=q.findIndex(v=>v[m]>0);
 }
 function visit(depth,x,m,k){
  if(depth===7){if(k)closures++;return;}
  for(let a=0;a<6;a++){
   const nm=a<3?m|(1<<a):m, nx=a<3?x:x+a-2;
   const hit=q[nx][nm];
   n++;
   if(!hit&&factor(nx,nm)[0]>1)ordinaryOnly++;
   if(hit>1)alternativePartitions++;
   if(k&&!hit&&q[x][m]){reopen++;if(a<3)throw Error("Adding a denomination cannot reopen");}
   if(hit&&!k&&a<3)censored++;
   visit(depth+1,nx,nm,k||hit);
  }
 }
 visit(0,0,0,0); if(closures!==68650)throw Error("first boundary mismatch");
 return {numeric_cells:(MAX+1)*8,prefix_edges:n,threshold,closures,reopen,first_by_catalog_activation:censored,ordinary_only_edges:ordinaryOnly,alternative_partitions_edges:alternativePartitions};
}
console.log(JSON.stringify(audit(),null,2));