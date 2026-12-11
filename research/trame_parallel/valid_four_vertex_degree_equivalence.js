const W=10,A=4,FULL=15;
function conn(adj,mask,reverse=false){
 if(!mask)return false;
 let reach=mask&-mask;
 for(let k=0;k<A;k++){
  const last=reach;
  for(let v=0;v<A;v++)if(mask&(1<<v)){
   if(!reverse&&last&(1<<v))reach|=adj[v]&mask;
   if(reverse&&adj[v]&last)reach|=1<<v;
  }
  if(reach===last)break;
 }
 return reach===mask;
}
function strong(g,mask){return conn(g,mask)&&conn(g,mask,true);}

function inspect(){
 const arcs=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i!==j)arcs.push([i,j]);
 const by={}, counts={all:0,robust:0,min2:0,eight:0,eight_but_fragile:0};
 for(let m=0;m<2**arcs.length;m++){
  const out=[0,0,0,0],inc=[0,0,0,0];
  let edges=0;
  arcs.forEach(([i,j],k)=>{if(m&(1<<k)){out[i]|=1<<j;inc[j]|=1<<i;edges++;}});
  const r=[0,1,2,3].every(i=>strong(out,15^(1<<i)));
  const d=[...out,...inc].every(x=>(x&(x-1))!==0);
  counts.all++;counts.robust+=+r;counts.min2+=+d;
  if(r!==d||r&&!strong(out,15))throw Error('equivalence');
  if(edges===8){counts.eight++; counts.eight_but_fragile+=+!r;}
  if(r)by[edges]=(by[edges]??0)+1;
 }
 return {counts,by};
}
const r=inspect();if(r.counts.all!==4096||r.counts.robust!==108||r.counts.eight_but_fragile!==486)throw Error('fixture');if(typeof console!=='undefined')console.log(JSON.stringify(r));