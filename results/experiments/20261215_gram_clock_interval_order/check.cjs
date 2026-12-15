function run(){
const idx=(p,s)=>p.reduce((j,v,i)=>s*v>s*p[j]?i:j,0);
function paths(vals,n){let q=[[]];for(let j=0;j<n;j++)q=q.flatMap(p=>vals.map(v=>[...p,v]));return q;}
const jit=paths([-1,0,1],5);
const result={strict_joint:0,strict_interval:0,strict_missed:0,only_equal:0,minmax_widths:Array(6).fill(0),holes:0};
function set(p,s){
 return p.map((v,i)=>[i,s*v+ +(i!==0)]).filter(([i,u])=>p.every((v,k)=>{
   const w=s*v- +(k!==0);
   return i===k||(k<i?u>w:u>=w);
 })).map(([j])=>j);
}
for(const z of paths([-2,-1,0,1,2],5)){
 const p=[0];for(const d of z)p.push(p.at(-1)+d);
 const pairs=new Set(), up=new Set(), dn=new Set();
 for(const d of jit){let q=p.map((v,i)=>i?v+d[i-1]:v),a=idx(q,1),b=idx(q,-1);
 pairs.add(Math.sign(a-b));up.add(a);dn.add(b);
 }
 const U=set(p,1),D=set(p,-1);
 for(const [x,y] of [[U,up],[D,dn]]){
  if(x.length!==y.size||x.some(k=>!y.has(k)))throw Error("membership");
  let w=x.at(-1)-x[0];result.minmax_widths[w]++;
  if(w+1>x.length)result.holes++;
 }
 const exact=pairs.size===1?[...pairs][0]:null;
 const interval=U.at(-1)<D[0]?-1:D.at(-1)<U[0]?1:null;
 if(interval!==null&&exact!==interval)throw Error("false certificate");
 if(exact===0)result.only_equal++;
 if(exact===-1||exact===1){result.strict_joint++;if(interval===null)result.strict_missed++;}
 if(interval!==null)result.strict_interval++;
}
return {paths:3125, perturbations_per_path:243, results:result};
}
console.log(JSON.stringify(run(),null,2));
