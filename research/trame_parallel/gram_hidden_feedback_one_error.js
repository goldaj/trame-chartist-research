function solve(x,y,r){
 const v=[0,1].map(f=>[0,1,2,3].map(z=>[z>>1,z&1,0]));
 for(let i=0;i<x.length;i++){
  for(let f=0;f<2;f++) v[f]=v[f].map(([a,b,c])=>[b^x[i],a^(f*b),c+(a!==y[i])]);
  const m=v.map(g=>Math.min(...g.map(s=>s[2])));
  if((m[0]<=r)!==(m[1]<=r))return [i+1,m[0]<=r?1:-1,m[0],m[1]];
  if(m.every(a=>a>r))return [0,0,0,0];
 }
 return [0,0,0,0];
}
function masks(x,f){
 let r=[];for(let z=0;z<4;z++){
  let a=z>>1,b=z&1,w=0;
  for(let i=0;i<x.length;i++){w|=a<<i;[a,b]=[b^x[i],a^(f*b)];}
  r.push(w);
 }
 return r;
}
function audit(){
 const n=8, M=1<<n, bits=i=>Array.from({length:n},(_,k)=>(i>>k)&1);
 const pop=new Uint8Array(M);for(let i=1;i<M;i++)pop[i]=pop[i>>1]+(i&1);
 const o={n:M*M,exact:0,robust:0,new:0,delay:0,earlier:0,reversed:0,sameTime:0,onlyExact:0,bins:{},examples:{}};
 for(let i=0;i<M;i++){
  const x=bits(i), ab=[masks(x,0),masks(x,1)];
  for(let j=0;j<M;j++){
   const y=bits(j),e=solve(x,y,0),r=solve(x,y,1);
   let ref=[0,0];for(let k=1;k<=n;k++){
    const mask=(1<<k)-1;
    const ok=ab.map(g=>g.some(b=>pop[(b^j)&mask]<=1));
    if(ok[0]!==ok[1]){ref=[k,ok[0]?1:-1];break;}
   }
   if(ref[0]!==r[0]||ref[1]!==r[1])throw Error('mismatch');
   o.exact+=e[0]>0;o.robust+=r[0]>0;
   if(e[0]&&!r[0])o.onlyExact++;
   if(!r[0])continue;
   o.bins[r[0]]=(o.bins[r[0]]||0)+1;
   let key=!e[0]?'new':e[1]!==r[1]?'reversed':r[0]>e[0]?'delay':r[0]<e[0]?'earlier':'sameTime';
   o[key]++;
   o.examples[key]??={x:x.join(''),y:y.join(''),exact:e,robust:r};
  }
 }
 return o;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
