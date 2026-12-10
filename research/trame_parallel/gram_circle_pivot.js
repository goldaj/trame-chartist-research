/* Small exact enclosing circle for a causal two-dimensional word. */
function circle(p){
  let best=null;
  function add(x,y,d,r,k){
    if(d<0){d=-d;x=-x;y=-y;}
    const v=d*d;
    if(best&&(r*best.v>best.r*v||(r*best.v===best.r*v&&k>=best.k)))return;
    if(p.every(([a,b])=>(d*a-x)**2+(d*b-y)**2<=r))best={r,v,k};
  }
  for(const [a,b] of p)add(a,b,1,0,1);
  for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++){
    const [a,b]=p[i],[c,e]=p[j]; if(a===c&&b===e)continue;
    add(a+c,b+e,2,(a-c)**2+(b-e)**2,2);
    for(let k=j+1;k<p.length;k++){
      const ux=c-a,uy=e-b,vx=p[k][0]-a,vy=p[k][1]-b;
      const d=2*(ux*vy-uy*vx);if(!d)continue;
      const u2=ux*ux+uy*uy,v2=vx*vx+vy*vy,x=u2*vy-v2*uy,y=ux*v2-vx*u2;
      add(d*a+x,d*b+y,d,x*x+y*y,3);
    }
  }
  if(!best)throw Error("no circle");
  return best;
}
function scan(w){
  const p=[[0,0]];
  let last=circle(p),end=0,exact=0,wide=0;
  for(const [u,v] of w){
    const [x,y]=p.at(-1);p.push([x+u,y+v]);end++;
    const z=circle(p);if(z.r*last.v<last.r*z.v)throw Error("decreasing radius");
    if(last.k===3&&z.k===2&&!exact)exact=end;
    if(last.k===3&&z.r*last.v>last.r*z.v&&!wide)wide=end;
    last=z;
  }
  return {exact,wide,end:p.at(-1),support:last.k,r2:last.r/last.v};
}
function audit(){
  if(circle([[0,0],[4,0],[2,3]]).k!==3||circle([[0,0],[4,0],[2,3],[7,0]]).k!==2)throw Error("fixture");
  let s=20261210;
  const rand=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return ((s>>>8)%3)-1;};
  const c={n:4096,pivot:0,radius_after_triangle:0,relative_boundary_diff:0};
  const cache=new Map();let witness=null;
  for(let i=0;i<c.n;i++){
    const w=Array.from({length:8},()=>[rand(),rand()]);
    const a=scan(w);
    c.pivot+=!!a.exact;c.radius_after_triangle+=!!a.wide;c.relative_boundary_diff+=a.exact!==a.wide;
    if(a.exact&&scan(w.slice(0,a.exact)).exact!==a.exact)throw Error("prefix");
    const sign=scan(w.map(([x,y])=>[-x,y]));
    if(JSON.stringify([sign.exact,sign.wide,sign.r2,sign.support])!==JSON.stringify([a.exact,a.wide,a.r2,a.support]))throw Error("reflection");
    const key=JSON.stringify([a.end,a.support,a.r2,w.map(JSON.stringify).sort()]);
    const v=cache.get(key);
    if(v&&v.a.exact!==a.exact)witness??=[v,{w,a}];
    cache.set(key,{w,a});
  }
  if(!witness||!c.pivot||!c.relative_boundary_diff)throw Error("test uninformative");
  return {counts:c,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
