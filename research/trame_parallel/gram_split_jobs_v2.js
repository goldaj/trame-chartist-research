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
  let bins=Array(6).fill(0), pairOnly=0,occ=Array(6).fill(0), witness=null;
  for(let n=0;n<59049;n++){
    let w=Array.from({length:5},(_,i)=>Math.floor(n/9**i)%9),k=cut(w);bins[k]++;
    if(k){
      if(cut(w.map((x,j)=>j<k?x:(x+3)%9))!==k)throw Error("suffix");
      let p=w.slice(0,k),pairs=p.some((a,i)=>p.some((b,j)=>i<j&&cut([a,b])));
      if(pairs)pairOnly++;else if(!witness&&k>=3)witness=p;
      occ[p.reduce((u,j)=>u+B[j][2],0)]++;
    }
  }
  if(cut([1,6])!==2||cut([1,7])!==0||cut([8,6,7])!==3||!witness)throw Error("pair fixtures");
  return {words:59049,bins,pairOnly,occ,witness,alphabet:B,pairExamples:[cut([1,6]),cut([1,7])]};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
