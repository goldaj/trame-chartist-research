function signature(w){
 const idx=[...w].map((x,i)=>x==='1'?i:-1).filter(i=>i>=0), a=Array(w.length-1).fill(0);
 for(let i=0;i<idx.length;i++)for(let j=i+1;j<idx.length;j++)a[idx[j]-idx[i]-1]++;
 return a;
}
function audit(){
 let masks=new Map(),fixture={},examples={};
 for(let n=8;n<=10;n++){
  let a=[];
  for(let i=0;i<2**(n-2);i++){let w='1'+i.toString(2).padStart(n-2,'0')+'1';if(w>[...w].reverse().join('')||[...w].filter(x=>x==='1').length<4)continue; a.push([w,signature(w)]);}
  const supports=new Map();let pairs=0;
  for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++){
    const [x,p]=a[i],[y,q]=a[j],d=p.map((v,k)=>v-q[k]),z=d.map((v,k)=>v?k:-1).filter(k=>k>=0);
    if(z.length!==2||z[1]!==z[0]+1||Math.abs(d[z[0]])!==1||d[z[1]]!==-d[z[0]])continue;
    pairs++;examples[n]??={x,y,p,q,edge:z[0]+1};
    for(let w of [x,y]){let m=supports.get(w)||new Set();m.add(z[0]+1);supports.set(w,m);}
  }
  for(let [w,m] of supports)for(let f of [w,[...w].reverse().join('')])masks.set(f,m);
  let edge={};for(let m of supports.values())edge[m.size]=(edge[m.size]||0)+1;
  fixture[n]={pairs,canonical_words:supports.size,boundary_count:edge};
 }
 let first={};for(let i=0;i<512;i++){let w='1'+i.toString(2).padStart(9,'0'),t=0;for(let n=8;n<=10;n++)if(masks.has(w.slice(0,n))){t=n;break;}first[t]=(first[t]||0)+1;}
 return {fixture,examples,first};
}

console.log(JSON.stringify(audit(),null,2));
