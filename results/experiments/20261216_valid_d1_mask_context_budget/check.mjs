const [x,y]=JSON.parse(process.argv[2]);const n=[178,187];
if(x.n!==365||y.n!==365||Math.abs(x.cut-y.cut)>1e-8)throw Error("different cohorts");
const keep=x.optimal_mask, blocked=Object.entries(y.patterns).filter(([k])=>!keep.includes(Number(k)));
const gap=60-x.oracle_mask,must=n.map(c=>Math.ceil(gap*c/50));
const veto=keep.reduce((a,k)=>a+y.patterns[k].harm,0),single=Math.max(...blocked.map(([k,v])=>v.repair));
console.log(JSON.stringify({gap,must,veto,max_repairs_in_one_ignored_pattern:single,total_ignored_repairs:blocked.reduce((a,[k,v])=>a+v.repair,0)},null,2));
