// node check.mjs
const sum=a=>a.reduce((x,y)=>x+y,0);
function paths(w='',level=0,n=12){
  const out=[w];
  if(n){out.push(...paths(w+'+',level+1,n-1));
  if(level>0)out.push(...paths(w+'-',level-1,n-1));}
  return out;
}
function clock(w){
  let level=0,area=0;
  for(const z of w){area+=level;level+=z==='+'?1:-1;}
  return [area,level];
}
function parse(w,mode){
  const q=[],emitted=[];
  for(let i=0;i<w.length;i++){
    if(w[i]==='+')q.push(i);
    else emitted.push([i,i-((mode===1||mode===2&&emitted.length%2===1)?q.pop():q.shift())]);
  }
  return {emitted,closed:sum(emitted.map(z=>z[1])),open:sum(q.map(j=>w.length-1-j))};
}
const summary={paths:0,prefix_checks:0,open_and_closed:0,closed_age_diff:0,open_age_diff:0,same_age_area:0,min_delta:Infinity,max_delta:-Infinity,example:null,area_collision:null};
const map=new Map();
for(const w of paths()){
 const [area,inv]=clock(w), runs=[0,1,2].map(m=>parse(w,m));
 summary.paths++;
 for(const [m,r] of runs.entries()){
  if(r.closed+r.open!==area) throw Error('conservation');
  for(let p=0;p<=w.length;p++){
   if(JSON.stringify(r.emitted.filter(z=>z[0]<p))!==JSON.stringify(parse(w.slice(0,p),m).emitted))throw Error('retroactive');
   summary.prefix_checks++;
  }
 }
 summary.same_age_area++;
 if(inv>0&&runs[0].emitted.length){
  summary.open_and_closed++;
  const delta=runs[0].closed-runs[1].closed;
  if(delta) summary.closed_age_diff++;
  if(runs[0].open!==runs[1].open) summary.open_age_diff++;
  summary.min_delta=Math.min(summary.min_delta,delta);
  summary.max_delta=Math.max(summary.max_delta,delta);
  if(delta&&!summary.example)summary.example={w,area,fifo:runs[0],lifo:runs[1]};
  const key=[w.length,inv,area].join();
  if(map.has(key)&&!summary.area_collision)summary.area_collision=[map.get(key),w];
  else map.set(key,w);
 }
}
console.log(JSON.stringify(summary,null,2));
