function run(){
const lim=[-2,-1,0,1,2], n=6;
let paths=[[]];for(let i=0;i<n;i++)paths=paths.flatMap(p=>lim.map(x=>[...p,x]));
function state(p){let x=0,h=0,l=0,i=0,j=0,u=0,d=0;
 for(let k=0;k<p.length;k++){let a=p[k];x+=a;u+=Math.max(0,a);d+=Math.max(0,-a);
 if(x>h){h=x;i=k+1;}if(x<l){l=x;j=k+1;}}
 return {x,h,l,ord:Math.sign(i-j),u,d};
}
const preds=[a=>true,a=>a.u+a.d<=6,a=>a.u<=3&&a.d<=3];
const bank=preds.map(f=>paths.filter(p=>f(state(p))));
const cnt=[];
for(let mode=0;mode<3;mode++){
 const ref=new Map();
 for(const p of bank[mode]){
  const y=state(p).ord;
  for(let k=0;k<=n;k++){let key=p.slice(0,k).join(",");
    const v=ref.get(key)??new Set();v.add(y);ref.set(key,v);}
 }
 function f(z){
  const k=z.length,a=state(z),m=n-k;
  if(!a.ord)return null;
  let u=2*m,d=2*m;
  if(mode===1){const r=6-a.u-a.d;u=Math.min(u,r);d=Math.min(d,r);}
  if(mode===2){u=Math.min(u,3-a.u);d=Math.min(d,3-a.d);}
  if(a.ord<0&&a.x+u<=a.h)return -1;
  if(a.ord>0&&a.x-d>=a.l)return 1;
  return null;
 }
 let tested=0,bad=0;
 for(const [key,y] of ref){const z=key?key.split(",").map(Number):[], a=f(z);tested++;
    const t=y.size===1&&!y.has(0)?[...y][0]:null;if(a!==t)bad++;}
 const early=bank[2].filter(p=>Array.from({length:6},(_,k)=>f(p.slice(0,k))).some(y=>y!==null)).length;
 cnt.push({domain:bank[mode].length,tested,bad,earlyOnCommon:early});
}
return {common:bank[2].length,cases:cnt};
}
console.log(JSON.stringify(run(),null,2));
