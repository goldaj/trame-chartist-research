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
  let bins=Array(9).fill(0), modes={}, even=0, disjoint=0, witness=null,noro=null, seen=new Map();
  for(let n=0;n<N;n++){
    let w=Array.from({length:8},(_,i)=>Math.floor(n/3**i)%3);let [k,r]=cut(w);bins[k]++;
    if(k){
      modes[r]=(modes[r]||0)+1;
      if(cut(w.map((x,j)=>j<k?x:(x+1)%3)).join()!==[k,r].join())throw Error("suffix");
      witness??=w.slice(0,k);
    }
    let h=w.slice().sort().join(""),a=h.split("").reduce((m,x)=>(m[x]++,m),[0,0,0]);if(a.some(n=>n%2))continue;even++;
    const old=seen.get(h); if(k&&old&&!old.k&&!noro)noro=[old.w,w];
    if(!k)seen.set(h,{w,k});
    if(!test(w)[0])disjoint++;
  }
  if(!witness||!noro)throw Error("shuffle has no contrast");
  return {words:N,bins,modes,even_histograms:even,unshuffleable_even:disjoint,witness,collision:noro};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
