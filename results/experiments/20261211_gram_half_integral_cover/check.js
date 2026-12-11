const W=8, E=[], bit=Array.from({length:5},()=>Array(5).fill(0));
for(let u=0;u<5;u++)for(let v=u+1;v<5;v++){bit[u][v]=bit[v][u]=1<<E.length;E.push([u,v]);}
const table=Array.from({length:1024},(_,m)=>{
 const a=E.filter((e,i)=>m>>i&1);let integral=10,half=10;let bip=false;
 for(let x=0;x<32;x++){const k=(x.toString(2).match(/1/g)||[]).length;
   if(a.every(([u,v])=>(x>>u&1)||(x>>v&1)))integral=Math.min(integral,k);
   bip ||=a.every(([u,v])=>((x>>u)^(x>>v))&1);
 }
 for(let x=0;x<243;x++){let q=x, k=0, b=[];for(let i=0;i<5;i++){b[i]=q%3;k+=b[i];q=Math.floor(q/3)}
   if(k<half&&a.every(([u,v])=>b[u]+b[v]>=2))half=k;
 }
 return [2*integral-half,!bip];
});
function cut(w){let p=0,m=0,n=0,b=0,edges=0;for(let i=0;i<w.length;i++){let q=(p+5+[-2,-1,1,2][w[i]])%5;
  m|=bit[p][q];p=q;const [gap,odd]=table[m];if(!b&&odd)b=i+1;if(!n&&gap){n=i+1;edges=m;} }
 return {n,b,edges};
}
function audit(){
 let counts=Array(W+1).fill(0),d=0,rev=0,oddNoGap=0,seen=new Map(),fixture=null,oddFixture=null;
 for(let id=0;id<4**W;id++){const w=Array.from({length:W},(_,i)=>(id>>2*i)&3), q=cut(w),other=cut(w.slice().reverse());
 counts[q.n]++;d+=+(q.n!==q.b);rev+=+(q.n!==other.n);
 if(!q.n&&q.b){oddNoGap++;oddFixture??={w:w.join(''),...q};}
 const k=w.slice().sort((x,y)=>x-y).join(''),pair=seen.get(k)??[];
 pair[+(q.n>0)]??={w:w.join(''),...q}; seen.set(k,pair);
 if(!fixture&&pair[0]&&pair[1])fixture=pair;
 }
 return {counts,frontiers_vs_odd_cycle:d,frontiers_vs_reverse:rev,odd_but_no_gap:oddNoGap,fixture,oddFixture};
}
console.log(JSON.stringify(audit(),null,2));
