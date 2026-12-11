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
  const pop=m=>{let n=0;while(m){m&=m-1;n++;}return n;};
  let sums={},patterns={},witness=null,seen=new Map(),sequencePairs=0;
  for(let m=1;m<4096;m++)if(kind[m]===3){
    let js=clauses.flatMap((_,i)=>m&(1<<i)?[i]:[]);
    let masks=js.map(j=>sat[m^(1<<j)]);
    if(masks.some((x,i)=>masks.some((y,j)=>i<j&&(x&y))))throw Error("overlap");
    let v=masks.map(pop),sum=v.reduce((x,y)=>x+y,0);
    sums[sum]=(sums[sum]||0)+1;
    let key=v.slice().sort().join("/");patterns[key]=(patterns[key]||0)+1;
    for(let i=0;i<js.length;i++){
      const missing=ranks.find(o=>!js.some(j=>clauses[j].omit===o));
      let q=[missing,v[i]].join("/");
      let item={clauses:js.map(j=>clauses[j]),last:clauses[js[i]],sum,counts:v};
      let old=seen.get(q);
      if(!witness&&old&&old.sum!==sum)witness=[old,item];
      if(!old)seen.set(q,item);
      sequencePairs++;
    }
  }
  return {sums,patterns,witness,sequencePairs};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
