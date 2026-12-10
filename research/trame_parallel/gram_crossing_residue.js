/* Reachable crossing imbalances under two intrabar paths. */
function mark(path,barrier){
  let n=0;
  for(let i=1;i<path.length;i++)n+=(path[i]>barrier)!==(path[i-1]>barrier);
  return n;
}
function opts([o,h,l,c]){
  const a=[o,h,l,c], b=[o,l,h,c];
  return [a,b].map(x=>mark(x,.5)-mark(x,-.5));
}
function solve(w){
  let s=new Set([0]),j=0;let witness=null;
  for(let i=0;i<w.length;i++){
    const [a,b]=opts(w[i]);s=new Set([...s].flatMap(x=>[x+a,x+b]));j+=a;
    const min=Math.min(...s),max=Math.max(...s);
    if(w[i][3]===0&&min<0&&max>0&&!s.has(0)&&!witness)witness={first:i+1,s:[...s].sort((a,b)=>a-b),hi_first:j};
  }
  return {s,witness};
}
function brute(w){
  const out=new Set();
  for(let k=0;k<2**w.length;k++)out.add(w.reduce((s,x,i)=>s+opts(x)[(k>>i)&1],0));
  return JSON.stringify([...out].sort((a,b)=>a-b));
}
function audit(){
  let localCases=0;
  for(let o=-2;o<=2;o++)for(let cl=-2;cl<=2;cl++)for(let hi=Math.max(o,cl);hi<=4;hi++)for(let lo=Math.min(o,cl);lo>=-4;lo--){
    const [a,b]=opts([o,hi,lo,cl]);if(Math.abs(a-b)!==0&&Math.abs(a-b)!==2)throw Error('larger local hole');localCases++;
  }
  let s=20261210;
  const rand=(n)=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return (s>>>8)%n;};
  let witness=null;
  const c={words:4096,closures:0,checked:0,parity_only:0,local_cases:localCases,lattice_checks:0};
  for(let i=0;i<c.words;i++){
    let o=0;const w=[];
    for(let n=0;n<8;n++){
      const cl=rand(5)-2;w.push([o,Math.max(o,cl)+rand(3),Math.min(o,cl)-rand(3),cl]);o=cl;
    }
    const a=solve(w);
    for(let k=1;k<=w.length;k++){
      const p=solve(w.slice(0,k)).s,q=[...p].sort((a,b)=>a-b);
      if(q.some((x,j)=>j>0&&x-q[j-1]!==2))throw Error("hole");
      c.lattice_checks++;
    }
    if(i<64){if(JSON.stringify([...a.s].sort((a,b)=>a-b))!==brute(w))throw Error("exact set");c.checked++;}
    if(a.witness){
      c.closures++;c.parity_only+=a.witness.s.some(x=>x%2!==0);
      if(!witness)witness={w:w.slice(0,a.witness.first),...a.witness};
    }
  }
  return {counts:c,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
