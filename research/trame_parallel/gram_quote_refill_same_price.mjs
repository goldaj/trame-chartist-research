function tokenize(a,holdPrice){
 let pending=null,events=[];
 for(let i=1;i<a.length;i++){
  const [p,z]=a[i], [q,w]=a[i-1];
  if(pending!==null){
   if(holdPrice&&p!==pending.p){events.push([i,"censored"]);pending=null;}
   else if(z>=pending.w){events.push([i,"refill"]);pending=null;}
  }
  if(pending===null&&(!holdPrice||p===q)&&z*2<=w)pending={p,w};
 }
 return events;
}
function decode(x){
 const rows=[];
 for(let i=0;i<6;i++){const j=x%6;rows.push([Math.floor(j/3),2**(j%3)]);x=Math.floor(x/6);}
 return rows;
}
function run(rev){
 const m=new Map();let differ=0,emit=0,censor=0;let example=null;
 for(let i=0;i<6**6;i++){
  const a=decode(rev?6**6-1-i:i),e=tokenize(a,true),f=tokenize(a,false);
  const c=x=>x.filter(z=>z[1]==="refill").length;
  differ+=c(e)!==c(f);emit+=c(e)>0;censor+=e.some(v=>v[1]==="censored");
  const check=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error("fixture");};
  check(e,tokenize(a.map(([p,z])=>[p,z*10]),true));
  for(let j=1;j<=6;j++)check(tokenize(a.slice(0,j),true),e.filter(z=>z[0]<j));
  const jumps=a.filter(([p],k)=>k&&a[k-1][0]!==p).length;
  const k=[a.map(v=>v.join(":")).sort().join("|"),jumps].join("#");
  if(!m.has(k))m.set(k,new Map());
  if(!m.get(k).has(c(e)))m.get(k).set(c(e),a);
  if(!example&&m.get(k).size>1)example=[...m.get(k).values()].map(x=>({x,events:tokenize(x,true)}));
 }
 return {words:6**6,different_naive:differ,with_refill:emit,with_censor:censor,groups:m.size,ambiguous:[...m.values()].filter(z=>z.size>1).length,example};
}
const a=run(false),b=run(true);for(const k of Object.keys(a).filter(k=>k!=="example"))if(a[k]!==b[k])throw Error("replay");
console.log(JSON.stringify(a,null,2));