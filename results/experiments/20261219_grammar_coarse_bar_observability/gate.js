const n=6,k=3;
function first(x){ for(const z of x){if(z>=2)return 1;if(z<=-2)return -1;}return 0;}
const paths=[];
function enumPath(x){if(x.length===n+1){paths.push(x);return;}for(const d of [-1,0,1])enumPath([...x,x[x.length-1]+d]);}
enumPath([0]); if(paths.length!==729)throw Error('count');
const coarse=new Map(),fine=new Map();
for(const x of paths){
 const sig=[0,Math.max(...x),Math.min(...x),x.at(-1),n].join(',');
 const p=x.slice(0,k+1), label=first(x);
 if(first(x.map(v=>-v))!==-label||first(p)!==0&&first(p)!==label)throw Error('invariant');
 for(const [m,id] of [[coarse,sig],[fine,sig+';'+p.join(',')]]){
  if(!m.has(id))m.set(id,[0,0,0]);
  m.get(id)[label+1]++;
 }
}
const report=m=>{let amb=0,certain=0,oracle=0;for(const c of m.values()){
 if(c.filter(a=>a>0).length>1)amb++;else certain+=c.reduce((x,y)=>x+y,0);
 oracle+=Math.max(...c);
}return {groups:m.size,amb,certain,oracle}};
const out={total:paths.length,coarse:report(coarse),fine:report(fine)};
if(out.fine.certain<out.coarse.certain||out.fine.oracle<out.coarse.oracle)throw Error('refinement');
console.log(JSON.stringify(out));
