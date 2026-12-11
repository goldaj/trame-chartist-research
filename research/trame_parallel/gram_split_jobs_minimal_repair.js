function audit() {
  const B=[[0,2,1],[0,2,2],[1,3,1],[1,3,2],[2,4,1],[2,4,2],[1,1,1],[3,3,1],[0,4,3]];
  const pop=m=>{let n=0;while(m){m&=m-1;n++;}return n;};
  const A=B.map(([l,r,d])=>Array.from({length:32},(_,m)=>m)
    .filter(m=>pop(m)===d&&!(m&~(((1<<(r-l+1))-1)<<l))));
  const C=A.map((opts,i)=>opts.filter(m=>((m/(m&-m)) & (1+m/(m&-m)))===0));
  function step(states,opts){let r=0;for(let m=0;m<32;m++)if((states>>>m)&1)for(let y of opts)if(!(m&y))r|=1<<(m|y);return r;}
  function cut(w){let split=1,solid=1;
    for(let i=0;i<w.length;i++){
      split=step(split,A[w[i]]);solid=step(solid,C[w[i]]);
      if(!split)return 0;
      if(!solid)return i+1;
    }return 0;
  }
  let counts={},gaps={},witness=null,tokens=0;
  for(let n=0;n<59049;n++){
    let w=Array.from({length:5},(_,i)=>Math.floor(n/9**i)%9),k=cut(w);if(!k)continue;
    let p=w.slice(0,k),pairs=p.some((a,i)=>p.some((b,j)=>i<j&&cut([a,b])));
    if(pairs)continue;tokens++;
    let ways=0,best=99, donors=new Set();
    function all(i,used,S,G,Who) {
      if(i===p.length){
        if(S<best){best=S;ways=0;donors.clear();}
        if(S===best){ways++;donors.add(Who);}
        gaps[G]=(gaps[G]||0)+1;
        return;
      }
      for(let m of A[p[i]])if(!(m&used)){
        const spl=!C[p[i]].includes(m), span=32-Math.clz32(m)-(31-Math.clz32(m&-m)); 
        all(i+1,used|m,S+Number(spl),G+span-B[p[i]][2],Who|(spl?(1<<i):0));
      }
    }
    all(0,0,0,0,0);
    if(best===0||best===99)throw Error("group impossible");
    const id=[best,ways,donors.size].join("|");counts[id]=(counts[id]||0)+1;
    if(!witness&&ways>=2)witness={prefix:p,min_tasks_split:best,ways,donor_sets:[...donors]};
  }
  if(tokens!==2673)throw Error("group count");
  return {counts,gaps,tokens,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
