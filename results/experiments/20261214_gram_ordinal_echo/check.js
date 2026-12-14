const letters=[-3,-2,-1,1,2,3], abs=Math.abs, sg=Math.sign;
function parse(w, strict) {
 const triples=[];
 for(let i=2;i<w.length;i++){
  const v=w.slice(i-2,i+1), a=v.map(abs);
  if(new Set(a).size!==3)continue;
  const rank=a.map(x=>a.filter(y=>y<x).length).join("");
  const q=v.reduce((x,y)=>x+y,0);
  const old=triples.find(t=>t.i<=i-3&&(!strict||t.rank===rank));
  if(old)return [i+1,old.i+1,sg(q-old.q),sg(q),sg(q+old.q)];
  triples.push({i,rank,q});
 }
 return null;
}
const stats={n:0,strict:0,witness:0,same:0,pairChanged:0,oppJoint:0,oppLocal:0,early:0,degenerate:0},fixtures={};
function run(w){
 if(w.length<7){for(const x of letters)run([...w,x]);return;}
 stats.n++; const t=parse(w,true),u=parse(w,false);
 if(u)stats.witness++;
 if(!t)return;
 stats.strict++;
 if(t[0]===u[0])stats.same++; if(t[0]!==u[0]||t[1]!==u[1])stats.pairChanged++;
 if(t[0]<w.length){stats.early++;if(JSON.stringify(t)!==JSON.stringify(parse(w.slice(0,t[0]),true)))throw Error("prefix");}
 const inv=parse(w.map(x=>-x),true);
 if(inv.some((x,i)=>x!==(i<2?t[i]:-t[i])))throw Error("sign inversion");
 if(t[2]===0)stats.degenerate++;
 if(t[2]*t[4]<0){stats.oppJoint++;fixtures.oppJoint??={w,t,u};}
 if(t[2]*t[3]<0){stats.oppLocal++;fixtures.oppLocal??={w,t,u};}
 if(t[0]!==u[0])fixtures.differentFront??={w,t,u};
}
run([]);console.log(JSON.stringify({stats,fixtures},null,2));