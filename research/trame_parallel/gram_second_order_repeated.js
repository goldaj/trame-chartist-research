function audit() {
  const N=4096, bins=Array(13).fill(0);
  function scan(w){
    let out=Array.from({length:4},()=>[0,0]), one=[[0,0],[0,0]],first=0;
    for(let i=1;i<w.length;i++){
      one[w[i-1]][w[i]]++;
      if(!first&&one[w[i-1]].every(Boolean))first=i+1;
      if(i<2)continue;
      let c=w[i-1],s=2*w[i-2]+c;
      out[s][w[i]]++;
      if(out[s].every(Boolean))return [0,first,s];
      for(let j=0;j<2;j++)for(let q=0;q<2;q++)
        if(out[j][q]>=2&&out[j+2][1-q]>=2)return [i+1,first,2*j+q];
    }
    return [0,first,0];
  }
  let firstCounts=Array(13).fill(0), modes=Array(4).fill(0), witness=null;
  for(let n=0;n<N;n++){
    let w=Array.from({length:12},(_,i)=>(n>>i)&1);let a=scan(w);
    bins[a[0]]++;firstCounts[a[1]]++;
    if(a[0]){modes[a[2]]++;if(scan(w.map((x,j)=>j<a[0]?x:x^1)).join()!==a.join())throw Error("suffix");witness??=w.slice(0,a[0]);}
  }
  if(scan([0,0,1,0,0,1,0,0])[0]!==8||!witness)throw Error("fixture");
  return {words:N,bins,firstCounts,modes,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
