function enumerate(q,k){
  const n=q**4, columns=Array.from({length:n},(_,i)=>Array.from({length:4},(_,j)=>Math.floor(i/q**j)%q)), pairs=[[0,1,2,3],[0,2,1,3],[0,3,1,2]];
  const options=columns.map(x=>({
    sums:pairs.map(([a,b,c,d])=>Math.abs(x[a]-x[b])+Math.abs(x[c]-x[d])),
    splits:pairs.map(([a,b,c,d])=>{
      let m=0; for(let r=1;r<q;r++){
        const s=x.map(v=>v>=r);
        if(s[a]===s[b]&&s[c]===s[d]&&s[a]!==s[c])m++;
      } return m;
    })
  }));
  let nonTree=0,different=0,allThree=0;
  let total=n**k;
  for(let i=0;i<total;i++){
    let j=i,A=[0,0,0],B=[0,0,0];
    for(let b=0;b<k;b++){
      const v=options[j%n];j=Math.floor(j/n);
      for(let l=0;l<3;l++){A[l]+=v.sums[l];B[l]+=v.splits[l];}
    }
    const max=Math.max(...A),min=Math.min(...B);
    const bad=A.filter(v=>v===max).length===1, cheap=B.filter(v=>v===min).length===1;
    nonTree+=Number(bad);different+=Number(bad!==cheap);allThree+=Number(B.every(x=>x>0));
  }
  if(different) throw Error('equivalence failed');
  return {q,k,total,nonTree,different,allThree};
}
function audit(){
  function front(rows){
    let out=0;
    for(let k=1;k<=rows[0].length;k++){
      const d=(a,b)=>Array.from({length:k},(_,j)=>Math.abs(+rows[a][j]-+rows[b][j])).reduce((s,x)=>s+x,0);
      const s=[d(0,1)+d(2,3),d(0,2)+d(1,3),d(0,3)+d(1,2)];
      if(!out&&s.filter(x=>x===Math.max(...s)).length===1)out=k;
    } return out;
  }
  const A=["00","01","10","11"],B=["00","01","01","11"];
  if(front(A)!==2||front(B)!==0||front(A.map(x=>x+"222"))!==2)throw Error('fixture');
  return [enumerate(2,2),enumerate(2,4),enumerate(3,3)];
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
