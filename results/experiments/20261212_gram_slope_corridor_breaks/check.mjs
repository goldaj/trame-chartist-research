function need(b){if(!b)throw Error('fixture');}
function less(a,b){return a[0]*b[1]<b[0]*a[1];}
function parse(path){
  let a=0,lo=null,hi=null,out=[];
  for(let j=1;j<path.length;j++){
    const d=path[j]-path[a],v=[d-1,j-a],w=[d+1,j-a];
    const over=hi!==null&&less(hi,v),under=lo!==null&&less(w,lo);
    need(!(over&&under));
    if(over||under){
      out.push([a,j-1,j,over?1:-1]);
      a=j-1;lo=[path[j]-path[a]-1,1];hi=[path[j]-path[a]+1,1];
    } else{
      if(lo===null||less(lo,v))lo=v;
      if(hi===null||less(w,hi))hi=w;
    }
  }
  return out;
}
const groups=new Map(),fixed=new Map(),n=3**8;
let closed=0,witness=null,checks=0;
function push(m,key,signature,p,o){
  if(!m.has(key))m.set(key,new Map());
  const g=m.get(key);
  if(!g.has(signature))g.set(signature,{p,o});
  return g;
}
for(let k=0;k<n;k++){
  let b=k,p=[0],tv=0;
  for(let i=0;i<8;i++){const d=b%3-1;b=Math.floor(b/3);p.push(p.at(-1)+d);tv+=Math.abs(d);}
  const o=parse(p),q=parse(p.map(x=>-x));
  need(JSON.stringify(q)===JSON.stringify(o.map(([a,e,j,s])=>[a,e,j,-s])));
  const shape=JSON.stringify(o.map(i=>i.slice(0,3))),letters=o.map(i=>i[3]).join(',');
  const meta=[p.length,p.at(-1),tv].join(':');
  push(groups,meta,letters,p,o);
  const fam=push(fixed,meta+'/'+shape,letters,p,o);
  if(!witness&&p.at(-1)!==0&&fam.size>1)witness=[...fam.values()].slice(0,2);
  closed+=Number(o.length>0);
  for(let j=0;j<p.length;j++){
    checks++;
    need(JSON.stringify(parse(p.slice(0,j+1)))===JSON.stringify(o.filter(x=>x[2]<=j)));
  }
}
need(witness!==null);
const r={paths:n,closed,checks,groups:groups.size,ambiguous:[...groups.values()].filter(g=>g.size>1).length,
  fixed_groups:fixed.size,fixed_ambiguous:[...fixed.values()].filter(g=>g.size>1).length,witness};

console.log(JSON.stringify(r));
