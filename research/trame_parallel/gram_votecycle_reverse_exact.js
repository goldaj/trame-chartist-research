const w=['012','210','120','021','201','102'];
const votes=w.map(v=>[[0,1],[1,2],[2,0]].map(([a,b])=>v.indexOf(a)<v.indexOf(b)?1:-1));
function audit(){
 const counts=Array.from({length:8},()=>({words:0,cycles:0,tied_pairs:0,final_reverse_invariance_exercised:0}));
 function walk(k,d,m){
  const c=counts[k],D=d[0]+d[1]+d[2];c.words++;
  const edge=m.every(x=>x>0)||m.every(x=>x<0);
  const net=D>2*Math.max(...d)||D<2*Math.min(...d);
  if(edge!==net||m.some((x,i)=>x!==D-2*d[(i+1)%3]))throw Error('margin');
  if(edge&&m.some(x=>x===0))throw Error('strict');
  if(k<=5)for(let j=0;j<6;j+=2){
    const t=m.map((x,i)=>x+votes[j][i]+votes[j+1][i]);
    if(t.some((x,i)=>x!==m[i]))throw Error('reverse cancellation');
    c.final_reverse_invariance_exercised++;
  }
  c.cycles+=net;c.tied_pairs+=m.some(x=>x===0);
  if(k===7)return;
  for(let j=0;j<6;j++){
    const a=d.slice();a[j>>1]+=j%2?-1:1;
    walk(k+1,a,m.map((x,i)=>x+votes[j][i]));
  }
 }
 walk(0,[0,0,0],[0,0,0]);
 if(counts.some((c,j)=>c.words!==6**j)||counts[5].cycles!==540)throw Error('coverage');
 return counts;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
