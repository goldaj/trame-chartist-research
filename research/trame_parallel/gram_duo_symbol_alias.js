/* Fixed-point audit of forced signs in period-3 and period-4 shuffles. */
function next(m,s,b){
  const a=[0,1,1];let v=0;
  for(let i=0;i<3;i++)for(let j=0;j<4;j++)if(m&(1<<(4*i+j))){
    if(a[i]===s)v|=1<<(4*((i+1)%3)+j);
    if(b[j]===s)v|=1<<(4*i+((j+1)%4));
  }
  return v;
}
function force(m,b){
  if(!(m&(m-1)))return -1;
  const a=!!next(m,0,b),c=!!next(m,1,b);
  return a===c?-1:(c?1:0);
}
function reachable(b,stop){
  let queue=[[4095,-1,'']],seen=new Map(),types={same:0,opposite:0},ex={};
  while(queue.length){
    const [m,last,w]=queue.shift();let key=[m,last,stop?w.slice(-2):''].join(':');
    if(seen.has(key))continue;seen.set(key,w);
    const f=force(m,b);
    if(f>=0){const k=f===last?"same":"opposite";types[k]++;ex[k]??=w;}
    if(w.length>=2&&stop){const end=w.slice(-2),status=f>=0?'closes':'open';ex[end]??={};ex[end][status]??=w;}
    if(stop&&f>=0)continue;
    for(const s of [0,1]){const n=next(m,s,b);if(n)queue.push([n,s,w+s]);}
  }
  return {states:seen.size,types,examples:ex};
}
function audit(){
  return Object.fromEntries([['alternating',[0,1,0,1]],['grouped',[0,0,1,1]]].map(([k,b])=>[k,{full:reachable(b,false),first:reachable(b,true)}]));
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
