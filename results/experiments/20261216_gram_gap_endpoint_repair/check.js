const range=[-2,-1,0,1,2], maps=[new Map(),new Map()];
const error=Object.fromEntries(["zero","half","last"].map(k=>[k,Array(5).fill(0)]));
const keys=["sign_A","sign_B","opposition_at_return","flip_A","flip_B"];
const point=(a,b,c,d)=>[Math.sign(b),Math.sign(d),+(b*d<0),+(a*b<0),+(c*d<0)];
let cases=0;
function add(m,key,x){
 if(!m.has(key))m.set(key,{n:0,poss:Array.from({length:5},()=>new Set())});
 const g=m.get(key);g.n++;x.forEach((v,i)=>g.poss[i].add(v));
}
for(const a of range)for(const b of range)for(const c of range)for(const d of range){
 cases++;
 const U=a+b,V=c+d,v=point(a,b,c,d), rev=point(c,d,a,b);
 if(v[0]!==rev[1]||v[1]!==rev[0]||v[2]!==rev[2]||v[3]!==rev[4]||v[4]!==rev[3])throw Error("swap mismatch");
 add(maps[0],[U,V].join(","),v);add(maps[1],[U,V,a].join(","),v);
 const z={zero:point(0,0,0,0),half:point(U/2,U/2,V/2,V/2),last:point(0,U,0,V)};
 for(const k of Object.keys(z))v.forEach((x,i)=>error[k][i]+=+(x!==z[k][i]));
}
const known=maps.map(m=>keys.map((_,i)=>[...m.values()].reduce((s,c)=>s+(c.poss[i].size===1?c.n:0),0)));
for(const [k,g] of maps[0]){
 const end=k.split(",").map(Number);
 for(let i=0;i<2;i++){
  const a=end[i],L=Math.max(-2,a-2),U=Math.min(2,a+2);
  const x=new Set([Math.sign(L),Math.sign(U),...(L<=0&&U>=0?[0]:[])]);
  if([...g.poss[i]].some(z=>!x.has(z))||x.size!==g.poss[i].size)throw Error("analytic bounds");
 }
 if(Math.abs(end[0])>2&&g.poss[0].size!==1)throw Error("sign must be certified");
}
console.log(JSON.stringify({cases,keys,known,error,groups:maps.map(x=>x.size)},null,2));
