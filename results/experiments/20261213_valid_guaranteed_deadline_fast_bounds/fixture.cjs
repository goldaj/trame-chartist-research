const A = (ok) => {if(!ok) throw Error("check");};
function quick(s,g,b) {
  const end=g.reduce((a,x)=>a+x,s);
  if (Math.abs(end)>=b || g.some(x=>Math.abs(x)>2*(b-1))) return 1;
  if (g.some(x=>Math.abs(x)>=b)) return -1;
  const pos=g.filter(x=>x>0), neg=g.filter(x=>x<0);
  let u=s;
  while(pos.length && neg.length) {
    u+=u>0?neg.pop():pos.pop();
    A(Math.abs(u)<b);
  }
  for(const x of pos.concat(neg)) {u+=x; A(Math.abs(u)<b);}
  A(u===end);
  return 0;
}
function forced(s,g,b) {
  function safe(u,rest) {
    if(Math.abs(u)>=b) return false;
    return rest.length===0 || rest.some((x,i)=>safe(u+x,rest.filter((_,j)=>i!==j)));
  }
  return safe(s,g)?0:1;
}
const row={};
for(const b of [2,3,4]) {
  const t={possible_no_pass:0,forced:0,unresolved:0,false_resolved:0,unresolved_forced:0};
  for(let m=0;m<9**4;m++) {
    const g=[0,1,2,3].map(j=>Math.floor(m/9**j)%9-4);
    for(let s=1-b;s<b;s++){
      const q=quick(s,g,b), f=forced(s,g,b);
      if(q===-1) {t.unresolved++;t.unresolved_forced+=f;}
      else {t[q?"forced":"possible_no_pass"]++; t.false_resolved+=Number(q!==f);}
    }
  }
  A(t.false_resolved===0);row[b]=t;
}
const g=Array.from({length:372},(_,i)=>i%2?1:-1);
A(quick(0,g,3)===0);
g[0]=-5;g[1]=5;A(quick(0,g,3)===1);
console.log(JSON.stringify({thresholds:row,large_fixtures:2},null,2));