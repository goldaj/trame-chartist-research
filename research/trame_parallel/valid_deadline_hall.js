/* A second solver and Hall certificates for deadline matching. */
function graph(w,typed){
  const pos=[],neg=[];
  for(let i=0;i<w.length;i++)(w[i]<3?pos:neg).push(i);
  const links=pos.map(i=>neg.map((j,k)=>Math.abs(i-j)<=3&&(!typed||Math.abs(w[i]%3-w[j]%3)<=1)?k:-1).filter(k=>k>=0));
  return {links,n:neg.length};
}
function solve({links,n}){
  if(links.length!==n)return 0;
  const assigned=Array(n).fill(-1);
  function add(i,seen){
    for(const j of links[i]){
      if(seen[j])continue;
      seen[j]=true;
      if(assigned[j]<0||add(assigned[j],seen)){assigned[j]=i;return true;}
    }
    return false;
  }
  for(let i=0;i<links.length;i++)if(!add(i,Array(n).fill(false)))return 0;
  return 1;
}
function cutoff(w,typed){
  for(let i=4;i<=w.length;i+=2)if(solve(graph(w.slice(0,i),typed)))return i;
  return 0;
}
function certificate({links}){
  for(let m=1;m<(1<<links.length);m++){
    const src=links.map((_,i)=>i).filter(i=>m>>i&1);
    const dst=[...new Set(src.flatMap(i=>links[i]))];
    if(dst.length<src.length)return {src,dst};
  }
  return null;
}
function audit(){
  const c={words:0,per_case_differences:0,exact_close:0,untyped_close:0,whole_word_matched:0,imbalance:0,isolate:0,hall_collective:0};
  let witness=null;
  for(let k=0;k<6**6;k++){
    const w=Array.from({length:6},(_,i)=>Math.floor(k/6**(5-i))%6);
    c.words++;
    const a=cutoff(w,true),b=cutoff(w,false);c.exact_close+=!!a;c.untyped_close+=!!b;
    c.per_case_differences+=(a!==fixture.first(w,fixture.exact))+(b!==fixture.first(w,x=>fixture.exact(x,false)));
    const g=graph(w,true);
    if(g.n!==g.links.length)c.imbalance++;
    else if(solve(g))c.whole_word_matched++;
    else if(g.links.some(x=>!x.length)||Array.from({length:g.n},(_,j)=>j).some(j=>!g.links.some(x=>x.includes(j))))c.isolate++;
    else{
      const cert=certificate(g);
      if(!cert)throw Error("missing certificate");
      c.hall_collective++;
      witness??={w,g,cert};
    }
  }
  if(c.per_case_differences||!witness||c.exact_close!==17384||c.untyped_close!==23328)throw Error("cross-check");
  return {counts:c,witness};
}
if(typeof process!=="undefined"){
  const fs=require("fs"), path=require("path");
  const source=fs.readFileSync(path.join(__dirname,"gram_deadline_match.js"),"utf8");
  const fixture=new Function("process",source+"\nreturn {first,exact};")(undefined);
  globalThis.fixture=fixture;
  console.log(JSON.stringify(audit(),null,2));
}
