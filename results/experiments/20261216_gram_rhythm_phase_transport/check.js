const steps=[1,2,4,8],gcd=(a,b)=>b?gcd(b,a%b):a;
const encode=(v)=>{
 const g=v.reduce(gcd),a=v.map(x=>x/g),s=a.reduce((s,x)=>s+x,0);
 const rot=a.map((_,j)=>[...a.slice(j),...a.slice(0,j)].join(':')).sort()[0];
 return {bag:[...a].sort((a,b)=>a-b).join(':'),word:a.join(':'),rot,anchored:rot+'|'+Math.sign(a[0]*6-s)+':'+Math.sign(a[5]*6-s)};
};
const keys=Object.keys(encode(steps.concat([1,4]))),bins=Object.fromEntries(keys.map(k=>[k,new Map()]));
let n=0;const Y={};
const run=(v)=>{
 n++;
 const t0=v.slice(0,3).reduce((a,b)=>a+b),t1=v.slice(3).reduce((a,b)=>a+b),first=v.slice(0,3).sort((a,b)=>a-b);
 const y=Math.sign(t1-t0)+':'+Math.sign(v[5]-first[1]);Y[y]=(Y[y]??0)+1;
 const e=encode(v),f=encode(v.map(a=>3*a));
 for(const k of keys){
  if(e[k]!==f[k])throw Error('tempo');
  const r=bins[k].get(e[k])??{n:0,types:{},ex:{}};
  r.n++;r.types[y]=(r.types[y]??0)+1;r.ex[y]??=v;bins[k].set(e[k],r);
 }
};
const walk=(v=[])=>v.length===6?run(v):steps.forEach(x=>walk([...v,x]));walk();
const out={n,labels:Y,arms:{}};
for(const [k,g] of Object.entries(bins)){
 const v=[...g.values()],bad=v.filter(x=>Object.keys(x.types).length>1);
 out.arms[k]={tokens:v.length,singletons:v.filter(x=>x.n===1).length,
  conflicting:bad.length,content_with_collision:bad.reduce((s,x)=>s+x.n,0),
  correct_retro:v.reduce((s,x)=>s+Math.max(...Object.values(x.types)),0),
  example:bad[0]?.ex??null};
}
console.log(JSON.stringify(out,null,2));
