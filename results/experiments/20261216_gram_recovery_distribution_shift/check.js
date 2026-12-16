function first(w){
 let hi=w[0],lo=w[0],down=false;
 for(let j=1;j<w.length;j++){
  const x=w[j];
  if(!down){hi=Math.max(hi,x);if(hi-x>=2){lo=x;down=true;}}
  else {lo=Math.min(lo,x);if(x-lo>=2)return j;}
 }
 return -1;
}
function ohlc(w){return [w[0],Math.max(...w),Math.min(...w),w.at(-1)];}
const N=3**8;
const groups=new Map();
for(let n=0;n<N;n++){
 const w=[0];
 for(let j=0;j<8;j++)w.push(w.at(-1)+Math.floor(n/3**j)%3-1);
 const k=ohlc(w).join(":");
 if(!groups.has(k))groups.set(k,[]);
 groups.get(k).push({w,f:first(w)});
}
const options=g=>new Set(g.map(x=>x.f));
function split(g,j){
 const m=new Map();
 for(const x of g){const k=x.w[j];if(!m.has(k))m.set(k,[]);m.get(k).push(x);}
 return [...m.values()];
}
const J=[1,2,3,4,5,6,7];
for(const g of groups.values())for(const x of g){
 const delta=x.w.slice(1).map((w,i)=>w-x.w[i]);
 x.stay=delta.slice(1).filter((d,i)=>d===delta[i]).length;
}
const weight=(x,mode)=>mode==="uniform"?1:2**(mode==="persist"?x.stay:7-x.stay);
const objective=(g,m)=>options(g).size===1?g.reduce((s,x)=>s+weight(x,m),0):0;
function pair(g,i,j){return split(g,i).flatMap(u=>split(u,j));}
const merit=(gs,m)=>gs.reduce((s,u)=>s+objective(u,m),0);
function fix(m){
 const cand=[];
 for(const i of J)for(const j of J)if(i<j)cand.push({i,j,sc:[...groups.values()].reduce((s,g)=>s+merit(pair(g,i,j),m),0)});
 cand.sort((a,b)=>b.sc-a.sc);
 return {pair:[cand[0].i,cand[0].j], leaves:[...groups.values()].flatMap(g=>pair(g,cand[0].i,cand[0].j))};
}
function opt(g,m){
 const cand=J.map(i=>{const pieces=split(g,i).map(u=>J.filter(j=>i!==j).map(j=>split(u,j)).reduce((a,b)=>merit(b,m)>merit(a,m)?b:a));
 return pieces.flat();});
 return cand.reduce((a,b)=>merit(b,m)>merit(a,m)?b:a);
}
function adaptable(m){return {leaves:[...groups.values()].flatMap(g=>opt(g,m))};}
function evalp(z,m){
 let tot=0, any=0, cut=0, actual=0, n=0;
 for(const g of z.leaves){const k=options(g);for(const x of g){
 n++;const w=weight(x,m);tot+=w;if(x.f>=0)actual+=w;
 if(k.size===1){any+=w;if(x.f>=0)cut+=w;}
 }}
 if(n!==N)throw Error("path count mismatch");
 return {total:tot,any,cut,actual,rate:100*any/tot,cutRecall:100*cut/actual};
}
const policies={fixedPersist:fix("persist"),adaptivePersist:adaptable("persist"),adaptiveUniform:adaptable("uniform"),oracleSwitch:adaptable("switch")};
const out={};
for(const [k,v] of Object.entries(policies)){out[k]={pair:v.pair};for(const m of ["persist","uniform","switch"])out[k][m]=evalp(v,m);}
if(out.adaptiveUniform.uniform.any!==5520||out.oracleSwitch.switch.any<out.adaptivePersist.switch.any)throw Error("wrong witness");
console.log(JSON.stringify(out,null,2));
