function audit() {
  const B=[[0,1],[1,2],[2,3],[3,4],[0,2],[2,4]];
  const mask=([a,b])=>((1<<(b-a+1))-1)<<a;
  const scan=w=>{
    let masks=[], occ=[0,0,0,0,0], n=0,h=0, colors=[], zs=[];
    for(let i=0;i<w.length;i++){
      const [a,b]=B[w[i]], z=mask(B[w[i]]);
      let c=0;while(c<n&&(masks[c]&z))c++;
      if(c===n){n++;masks[c]=0;}masks[c]|=z;colors.push(c);zs.push(z);
      for(let j=a;j<=b;j++){occ[j]++;h=Math.max(h,occ[j]);}
      if(n>h){
        let t=Array(h).fill(0),best=i+2;
        function rec(j,cost){
          if(cost>=best)return;
          if(j===zs.length){best=cost;return;}
          for(let c=0;c<h;c++)if(!(t[c]&zs[j])){
            const old=t[c];t[c]|=zs[j];rec(j+1,cost+Number(c!==colors[j]));t[c]=old;
          }
        }
        rec(0,0);
        if(best<2||best>i+1)throw Error("optimal recolor");
        return [i+1,n,h,best];
      }
    }
    return [0,n,h,0];
  };
  let bins=Array(8).fill(0), seen=new Map(), witness=null, cost=Array(8).fill(0);
  for(let n=0;n<279936;n++){
    let w=Array.from({length:7},(_,j)=>Math.floor(n/6**j)%6), a=scan(w),k=a[0];bins[k]++; if(k)cost[a[3]]++;
    if(k&&scan(w.map((x,j)=>j<k?x:(x+3)%6)).join()!==a.join())throw Error("suffix");
    let id=[k,a[2],w.slice(0,k).sort().join("")].join(":"), old=seen.get(id);
    if(!witness&&old&&k&&a[3]!==old.a[3])witness=[old,{w,a}];
    if(!old)seen.set(id,{w,a});
  }
  let path=[0,3,1,2], sorted=[0,1,2,3];if(scan(path).join()!=="4,3,2,2"||scan(sorted)[0])throw Error("path witness");
  return {words:279936,bins,cost,witness,short_witness:[path,sorted],alphabet:B};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
