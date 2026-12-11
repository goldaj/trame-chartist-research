function audit() {
  const N=6561;
  function roots(w){
    let out=new Set(),h=w.length/2;
    for(let m=1;m<(1<<w.length);m+=2){
      let a=[],b=[];
      for(let j=0;j<w.length;j++)((m>>j)&1?a:b).push(w[j]);
      if(a.length===h&&a.join("")===b.join(""))out.add(a.join(""));
    }
    return out;
  }
  function test(w){
    let hist=Array(3).fill(0);
    for(let x of w)hist[x]++;
    if(hist.some(n=>n%2))return [0,false,false];
    const h=w.length/2,contig=w.slice(0,h).join("")===w.slice(h).join(""), parity=w.every((x,j)=>j%2===0||x===w[j-1]);
    return [roots(w).size,contig,parity];
  }
  function cut(w){for(let k=4;k<=w.length;k+=2){let [r,c,p]=test(w.slice(0,k));if(r&&!c&&!p)return [k,r];}return [0,0];}
  let cuts=0,distribution={},balances={},sameRoot=null,seen=new Map();
  for(let n=0;n<N;n++){
    let w=Array.from({length:8},(_,i)=>Math.floor(n/3**i)%3),[k,r]=cut(w);if(!k)continue;cuts++;
    let ways=0,best=9;const p=w.slice(0,k),h=k/2;
    for(let m=1;m<(1<<k);m+=2){
      let a=[],b=[],net=0,max=0;
      for(let j=0;j<k;j++){if((m>>j)&1){a.push(w[j]);net++;}else{b.push(w[j]);net--;}max=Math.max(max,Math.abs(net));}
      if(a.length===h&&a.join("")===b.join("")){ways++;best=Math.min(best,max);}
    }
    if(!ways||best<2)throw Error("impossible witness");
    distribution[ways]=(distribution[ways]||0)+1;balances[best]=(balances[best]||0)+1;
    let key=[k,...roots(p)].join("|"),old=seen.get(key);
    if(!sameRoot&&old&&old.ways!==ways)sameRoot=[old,{p,r,ways,best}];
    if(!old)seen.set(key,{p,r,ways,best});
  }
  if(cuts!==720||!sameRoot)throw Error("alias");
  return {cuts,distribution,balances,sameRoot};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
