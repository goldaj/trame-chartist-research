/* Same geometry with different relative units and a causal consensus gate. */
function support(p,wx,wy){
  let a=p[0],b=p[0],d=0;
  for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++){
    const u=p[i],v=p[j],n=wx*(u[0]-v[0])**2+wy*(u[1]-v[1])**2;
    if(n>d){a=u;b=v;d=n;}
  }
  if(!d)return 1;
  return p.every(([x,y])=>wx*(x-a[0])*(x-b[0])+wy*(y-a[1])*(y-b[1])<=0)?2:3;
}
function scan(w){
  const p=[[0,0]], scales=[[1,1],[4,1],[1,4],[4,4]];
  let marks=scales.map(()=>0),prev=scales.map(()=>1),joint=0;
  for(let i=0;i<w.length;i++){
    const [x,y]=p.at(-1),[u,v]=w[i];p.push([x+u,y+v]);
    const now=scales.map(([a,b])=>support(p,a,b));
    const s=now.map((k,j)=>k===2&&prev[j]===3);
    if(now[0]!==now[3]||s[0]!==s[3])throw Error("common scale");
    if(!joint&&s.slice(0,3).every(Boolean))joint=i+1;
    marks=marks.map((k,j)=>k||((i+1)*s[j]));
    prev=now;
  }
  return {marks:marks.slice(0,3),joint};
}
function audit(){
  let s=20261210;
  const rand=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return ((s>>>8)%3)-1;};
  const c={words:4096,normal:0,heavy_x:0,heavy_y:0,some:0,all_sometime:0,all_first_equal:0,simultaneous_any:0};
  const example={};
  for(let i=0;i<c.words;i++){
    const w=Array.from({length:8},()=>[rand(),rand()]);
    const a=scan(w),[x,y,z]=a.marks;
    if(a.joint&&!(x&&y&&z&&a.joint>=Math.max(x,y,z)))throw Error("inclusion");
    c.normal+=!!x;c.heavy_x+=!!y;c.heavy_y+=!!z;c.some+=!!(x||y||z);
    c.all_sometime+=!!(x&&y&&z);c.all_first_equal+=!!(x&&x===y&&x===z);c.simultaneous_any+=!!a.joint;
    if(x&&y&&z&&!a.joint)example.misaligned??={w,...a};
    if(a.joint&&(x!==y||x!==z))example.late??={w,...a};
    if(a.joint&&scan(w.slice(0,a.joint)).joint!==a.joint)throw Error("prefix");
  }
  return {counts:c,example};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
