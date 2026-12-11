function audit() {
  const B=[[0,1],[1,2],[2,3],[3,4],[0,2],[2,4]];
  const scan=w=>{
    let masks=[], occ=[0,0,0,0,0], n=0,h=0;
    for(let i=0;i<w.length;i++){
      const [a,b]=B[w[i]], z=((1<<(b-a+1))-1)<<a;
      let c=0;while(c<n&&(masks[c]&z))c++;
      if(c===n){n++;masks[c]=0;}masks[c]|=z;
      for(let j=a;j<=b;j++){occ[j]++;h=Math.max(h,occ[j]);}
      if(n>h)return [i+1,n,h];
    }
    return [0,n,h];
  };
  let bins=Array(8).fill(0), seen=new Map(), witness=null;
  for(let n=0;n<279936;n++){
    let w=Array.from({length:7},(_,j)=>Math.floor(n/6**j)%6), a=scan(w),k=a[0];bins[k]++;
    if(k&&scan(w.map((x,j)=>j<k?x:(x+3)%6)).join()!==a.join())throw Error("suffix");
    let id=w.slice().sort().join(""), old=seen.get(id);
    if(!witness&&old&&Boolean(k)!==Boolean(old.a[0]))witness=[old,{w,a}];
    if(!old)seen.set(id,{w,a});
  }
  let path=[0,3,1,2], sorted=[0,1,2,3];if(scan(path).join()!=="4,3,2"||scan(sorted)[0])throw Error("path witness");
  if(!witness)throw Error("collision absent");
  return {words:279936,bins,witness,short_witness:[path,sorted],alphabet:B};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
