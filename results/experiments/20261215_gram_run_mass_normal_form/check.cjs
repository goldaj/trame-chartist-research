function run(){
let P=[[]];for(let i=0;i<6;i++)P=P.flatMap(p=>[-2,-1,0,1,2].map(x=>[...p,x]));
function norm(p){const a=[];for(const x of p)if(x){
 if(a.at(-1)*x>0)a[a.length-1]+=x;else a.push(x);
}return a;}
function stats(p){let x=0,first=0,back=0,backDiscrete=0;
 for(const d of p){const y=x+d;
  if(!first){if(y>=2)first=1;if(y<=-2)first=-1;}
  if(x&&x*y<=0)back=1;
  if(x&&y===0)backDiscrete=1;
  x=y;
 }
 return [Math.sign(x),first,back,backDiscrete];
}
const H={norm:new Map(),age:new Map()}, mismatches=[0,0,0,0];
for(const p of P){
 const q=norm(p),n=q.join(",");
 const z=p.flatMap(x=>[x,0]),s=p.flatMap(x=>Math.abs(x)==2?[Math.sign(x),Math.sign(x)]:[x]);
 if(norm(z).join(",")!==n||norm(s).join(",")!==n||norm(q).join(",")!==n)throw Error("broken form");
 const y=stats(p),w=stats(q);for(let i=0;i<4;i++)mismatches[i]+=+(y[i]!==w[i]);
 const a=q.length>1?(Math.abs(q.at(-1))/q.reduce((s,x)=>s+Math.abs(x),0)).toString():"1";
 for(const [k,key] of [["norm",n],["age",a]]){
   const b=H[k].get(key)??{n:0,sets:Array.from({length:4},()=>new Set())};b.n++;
   for(let i=0;i<4;i++)b.sets[i].add(y[i]);H[k].set(key,b);
 }
}
const results=Object.fromEntries(Object.entries(H).map(([k,V])=>[k,{words:V.size,ambiguous:[0,1,2,3].map(i=>[...V.values()].reduce((s,z)=>s+(z.sets[i].size>1?z.n:0),0))}]));
if(mismatches.slice(0,3).some(Boolean))throw Error("key invalid");
return {total:P.length,mismatches,results};
}
console.log(JSON.stringify(run(),null,2));
