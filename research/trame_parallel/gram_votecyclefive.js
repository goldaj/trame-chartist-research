const p=['012','021','102','120','201','210'];
const r=p.map(w=>[[0,1],[1,2],[2,0]].map(([a,b])=>+(w.indexOf(a)<w.indexOf(b))));
const parity=[0,1,1,0,0,1];
function cycle(w){const m=[0,0,0];for(const k of w)r[k].forEach((a,i)=>m[i]+=a);return m.every(x=>x>w.length/2)||m.every(x=>x<w.length/2);}
function triple(w){for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)for(let k=j+1;k<5;k++)if(cycle([w[i],w[j],w[k]]))return true;return false;}
function audit(){
 const groups=new Map(),res={n:0,cycles:0,cyclic_triple:0,cycle_with_no_triple:0,triple_without_cycle:0,mixed:0},fixtures={};
 for(let k=0;k<6**5;k++){
  let t=k;const w=Array.from({length:5},()=>{const j=t%6;t=Math.floor(t/6);return j;});
  const c=cycle(w),q=triple(w),h=[0,0,0,0,0];
  const a=w.map(j=>p[j]);w.forEach(j=>{h[Number(p[j][0])]++;h[3+parity[j]]++;});
  const renamed=a.map(s=>p.indexOf(s.replaceAll('0','x').replaceAll('1','0').replaceAll('x','1')));
  if(c!==cycle(renamed))throw Error("label");
  res.n++;res.cycles+=c;res.cyclic_triple+=q;res.cycle_with_no_triple+=c&&!q;res.triple_without_cycle+=q&&!c;
  const g=groups.get(h.join(','))||new Map();g.set(c,a);groups.set(h.join(','),g);
  if(g.size===2&&!fixtures.collision)fixtures.collision={h,without:g.get(false),with:g.get(true)};
  if(c&&!q&&!fixtures.noTriple)fixtures.noTriple=a;
 }
 res.mixed=[...groups.values()].filter(g=>g.size===2).length;
 return {...res,fixtures};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
