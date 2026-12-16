function first(w){
 let hi=0,lo=0,down=false;
 for(let j=1;j<w.length;j++){
  const x=w[j];
  if(!down){hi=Math.max(hi,x);if(hi-x>=2){lo=x;down=true;}}
  else {lo=Math.min(lo,x);if(x-lo>=2)return j;}
 }
 return -1;
}
const J=[1,2,3,4,5];
function corpus(radius){
 const n=2*radius+1,out=[];
 for(let i=0;i<n**6;i++){
  const w=[0];for(let j=0;j<6;j++)w.push(w.at(-1)+(Math.floor(i/n**j)%n)-radius);
  out.push({w,f:first(w),o:[Math.max(...w),Math.min(...w),w.at(-1)].join(":")});
 }
 return out;
}
function group(g,key){
 const m=new Map();for(const x of g){const k=key(x);if(!m.has(k))m.set(k,[]);m.get(k).push(x);}return m;
}
function single(g){if(!g)return null;return g.every(x=>x.f===g[0].f)?g[0].f:null;}
function group(g,key){
 const m=new Map();for(const x of g){const k=key(x);if(!m.has(k))m.set(k,[]);m.get(k).push(x);}return m;
}
function single(g){if(!g)return null;return g.every(x=>x.f===g[0].f)?g[0].f:null;}
const train=corpus(1),ext=corpus(2);
const data=corpus(2),groups=group(data,x=>x.o),N=data.length;
const zero={date:0,any:0};
function add(a,b){return {date:a.date+b.date,any:a.any+b.any};}
function score(leaves){
 return leaves.reduce((a,g)=>{const f=single(g);if(f!==null){a.any+=g.length;if(f>=0)a.date+=g.length;}return a;},{...zero});
}
function pair(g,i,j){return [...group(g,a=>a.w[i]).values()].flatMap(u=>[...group(u,a=>a.w[j]).values()]);}
function choose(c,goal){const other=goal==="date"?"any":"date";return c.reduce((a,b)=>a[goal]>b[goal]||(a[goal]===b[goal]&&a[other]>=b[other])?a:b);}
const fixed=[];
for(const i of J)for(const j of J)if(i<j){
 const z=[...groups.values()].map(g=>score(pair(g,i,j))).reduce(add,zero);
 fixed.push({i,j,...z});
}
function adaptive(g,goal){
 const options=J.map(i=>[...group(g,a=>a.w[i]).values()].map(u=>
   choose(J.filter(j=>i!==j).map(j=>score([...group(u,a=>a.w[j]).values()])),goal)
 ).reduce(add,zero));
 return choose(options,goal);
}
const adaptiveDates=[...groups.values()].map(g=>adaptive(g,"date")).reduce(add,zero);
const adaptiveAll=[...groups.values()].map(g=>adaptive(g,"any")).reduce(add,zero);
if(adaptiveAll.any<Math.max(...fixed.map(x=>x.any))||adaptiveDates.date<Math.max(...fixed.map(x=>x.date)))throw Error("optimum violated");
console.log(JSON.stringify({N,dates:data.filter(x=>x.f>=0).length,reads:2*N,fixed,bestFixedDates:choose(fixed,"date"),bestFixedAll:choose(fixed,"any"),adaptiveDates,adaptiveAll},null,2));
