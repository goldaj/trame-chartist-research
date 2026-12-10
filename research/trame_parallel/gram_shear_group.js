function groupAudit() {
  const result={};for(const p of [3,5]){
    const mod=x=>(x%p+p)%p,U=[1,1,0,1],L=[1,0,1,1],I=[1,0,0,1];
    const mul=(a,b)=>[mod(a[0]*b[0]+a[1]*b[2]),mod(a[0]*b[1]+a[1]*b[3]),mod(a[2]*b[0]+a[3]*b[2]),mod(a[2]*b[1]+a[3]*b[3])];
    const rank=(a,b)=>{let c=mul(a,b),d=mul(b,a);let [u,v,w,x]=c.map((q,j)=>mod(q-d[j]));return mod(u*x-v*w)?2:u||v||w||x?1:0;};
    let G=[];for(let a=0;a<p;a++)for(let b=0;b<p;b++)for(let c=0;c<p;c++)for(let d=0;d<p;d++)if(mod(a*d-b*c)===1)G.push([a,b,c,d]);
    if(G.length!==p*(p*p-1))throw Error("coverage");
    let g=[0,0,0];for(let a of G)for(let b of G)g[rank(a,b)]++;
    let out={order:G.length,groupPairs:g,wordCuts:[0,0,0],wordDelays:0,example:null};
    const W=10;
    for(let i=0;i<3**W;i++){
      const w=Array.from({length:W},(_,k)=>Math.floor(i/3**(W-k-1))%3-1);
      let m=[I,I],z=[0,0,0];for(let k=0;k<W;k++){
        if(w[k]===0)continue;
        m[k%2]=mul(w[k]>0?U:L,m[k%2]);let r=rank(...m);
        [r===1,r>0,r===2].forEach((q,j)=>{if(q&&!z[j])z[j]=k+1;});
      }
      z.forEach((v,j)=>{if(v)out.wordCuts[j]++;});
      if(z[0]>z[1]){out.wordDelays++;if(!out.example)out.example={w,z};}
    }
    result[p]=out;
  }
  return result;
}
if(typeof process!=="undefined")console.log(JSON.stringify(groupAudit(),null,2));
