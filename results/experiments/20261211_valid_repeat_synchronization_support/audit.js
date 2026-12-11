// Run with Node.js. State = last closed label, dictionary, pending symbol.
const start=[-1,0,0],D=[["0","10","11"],["1","00","01"]];
function next([k,p,o],b) {
  if(!o&&b!==p)return [k,p,1];
  const w=o?1+b:0;
  return [w,+(w===k),0];
}
function literal(word) {
  let prev=-1,p=0,z="";
  for(const b of word){
    z+=b;
    const k=D[p].indexOf(z);
    if(k>=0){p=+(prev===k);prev=k;z="";}
  }
  return [prev,p,+!!z];
}
const states=[start];
for(const state of states)for(const b of [0,1]){
  const n=next(state,b);
  if(!states.some(s=>String(s)===String(n)))states.push(n);
}
const table=states.map(s=>[0,1].map(b=>states.findIndex(q=>String(q)===String(next(s,b)))));
const one=s=>(s&(s-1))===0, init=(1<<states.length)-1;
const step=(s,b)=>table.reduce((n,t,i)=>n|((s&(1<<i))?(1<<t[b]):0),0);
const mask = pred=>states.reduce((m,s,i)=>m|(pred(s)?1<<i:0),0);
const anchors={all:init,boundary:mask(s=>s[2]===0),dict0:mask(s=>s[2]===0&&s[1]===0),dict1:mask(s=>s[2]===0&&s[1]===1)};
const arr=()=>Array(13).fill(0);
const totals=arr();
const by=Object.fromEntries(Object.keys(anchors).map(k=>[k,arr()]));
for(let m=0;m<4096;m++){
  const w=m.toString(2).padStart(12,"0"),n=w.split("1").length-1;
  totals[n]++;
  const results={};
  for(const [k,s] of Object.entries(anchors)){
    let a=s;
    for(const c of w)a=step(a,+c);
    results[k]=one(a);
    by[k][n]+=+results[k];
  }
  if(results.all&&!results.boundary || results.boundary&&!(results.dict0&&results.dict1))throw Error("support nesting");
}
const scores={};
for(const [k,a] of Object.entries(by)){
  scores[k]={n:a.reduce((x,y)=>x+y),byOnes:a,probability:[.25,.5,.75].map(p=>a.reduce((s,n,j)=>s+n*p**j*(1-p)**(12-j),0))};
}
if(scores.all.n!==61||totals.reduce((x,y)=>x+y)!==4096)throw Error("published fixture");
console.log(JSON.stringify({anchors,totals,scores},null,2));
