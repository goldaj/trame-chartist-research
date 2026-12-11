// Exhaustive 5-packet median identifications under independent rank axes.
function perms(x){return x.length?x.flatMap((v,i)=>perms(x.filter((_,k)=>k!==i)).map(u=>[v,...u])):[[]];}
function median(x,n){
  const j=x.slice(0,n).map((_,i)=>i).sort((a,b)=>x[a]-x[b])[n>>1];
  return x.slice(0,n).filter(v=>v===x[j]).length===1?j:-1;
}
const xs=perms([0,1,2,3,4]);const pairs=xs.map(x=>[median(x,3),median(x,5)]);
const tab=Array.from({length:3},()=>Array(5).fill(0));
let equal5=0, dis3=0, next=0, copies=0;
function close(a,b){return a[0]>=0&&b[0]>=0&&a[1]>=0&&a[0]!==b[0]&&a[1]===b[1];}
for(const a of pairs){
  ++tab[a[0]][a[1]];copies+=+close(a,a);
  for(const b of pairs){equal5+=+(a[1]===b[1]);dis3+=+(a[0]!==b[0]);next+=+close(a,b);}
}
const all=xs.length**2;
const squares=x=>x.reduce((s,n)=>s+n*n,0);
const coAgree=tab.reduce((s,row)=>s+squares(row),0);
const fixedAxis=Array.from({length:5},(_,k)=>pairs.filter(a=>close([1,k],a)).length);
if(copies||close([0,0],[-1,-1])||next!==equal5-coAgree||equal5*5!==all||dis3*3!==2*all)throw Error("checks");
console.log(JSON.stringify({all,tab,equal5,dis3,coAgree,next,closure:next/all,naive:equal5/all*dis3/all,copies,fixedAxis},null,2));
