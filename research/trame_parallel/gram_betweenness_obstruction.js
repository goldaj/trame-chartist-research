function audit() {
  const ranks=[0,1,2,3],perm=a=>a.length===0?[[]]:a.flatMap((v,i)=>perm(a.filter((_,j)=>j!==i)).map(p=>[v,...p]));
  const orders=perm(ranks).filter(p=>p[0]<p[3]);
  const clauses=ranks.flatMap(omit=>ranks.filter(x=>x!==omit).map(mid=>({omit,mid})));
  const L=clauses.map(({omit,mid})=>orders.reduce((m,p,i)=>{
    const q=p.filter(x=>x!==omit);
    return m|((q[1]===mid)?1<<i:0);
  },0));
  const FULL=(1<<orders.length)-1;
  const sat=Array(4096).fill(FULL),direct=Array(4096).fill(false),kind=Array(4096).fill(0);
  for(let m=1;m<4096;m++){
    const bit=m&-m, j=31-Math.clz32(bit);sat[m]=sat[m^bit]&L[j];
    direct[m]=ranks.some(k=>{const g=(m>>(3*k))&7;return !!(g&(g-1));});
    if(!sat[m]&&!direct[m]){
      let cs=clauses.flatMap((_,i)=>m&(1<<i)?[i]:[]);
      if(cs.every(i=>sat[m^(1<<i)]))kind[m]=cs.length;
    }
  }
  function cut(w){let m=0;
    for(let i=0;i<w.length;i++){m|=1<<w[i];if(direct[m])return [0,0];if(!sat[m])return kind[m]?[i+1,kind[m]]:[0,0];}
    return [0,0];
  }
  const lens=Array(6).fill(0), count={}, seen=new Map();let witness=null;
  for(let n=0;n<12**5;n++){
    let w=Array.from({length:5},(_,i)=>Math.floor(n/12**i)%12),[k,d]=cut(w);lens[k]++;
    if(k){
      count[d]=(count[d]||0)+1;
      if(cut(w.map((x,j)=>j<k?x:(x+7)%12)).join()!==[k,d].join())throw Error("suffix");
      if(!witness){let pre=w.slice(0,k),m=pre.reduce((a,j)=>a|(1<<j),0);witness={prefix:pre,clauses:pre.map(i=>clauses[i]),afterDeletion:pre.map(i=>orders.filter((_,j)=>sat[m^(1<<i)]&(1<<j)))};}
    }
  }
  if(!witness)throw Error("no consistent-local obstruction");
  return {words:12**5,lens,count,witness,unique_front_masks_by_clause_count:[0,1,2,3,4].map(k=>k?kind.filter(x=>x===k).length:0)};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
