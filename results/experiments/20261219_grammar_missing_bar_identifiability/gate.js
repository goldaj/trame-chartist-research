function lab(x){for(const z of x){if(z>=2)return 1;if(z<=-2)return -1;}return 0;}
const paths=[];function add(x){if(x.length===9){paths.push(x);return;}for(const d of [-1,0,1])add([...x,x.at(-1)+d]);}add([0]);
if(paths.length!==6561)throw Error("coverage");
function run(mask){
 const A=new Map(), B=new Map();let wrong=0;
 for(const x of paths){
  const y=lab(x),o=x.map((v,i)=>mask.includes(i)?null:v);
  const a=o.join(","),b=a+";"+Math.min(...x)+","+Math.max(...x);
  let u=0;const fill=o.map(v=>v===null?u:u=v);
  wrong+=Number(lab(fill)!==y);
  for(const [m,k] of [[A,a],[B,b]]){if(!m.has(k))m.set(k,[0,0,0]);m.get(k)[y+1]++;}
 }
 const size=(m)=>[...m.values()].filter(r=>r.filter(b=>b>0).length>1).reduce((s,r)=>s+r.reduce((x,y)=>x+y,0),0);
 const ambiguous=size(A),withExtrema=size(B); if(withExtrema>ambiguous)throw Error("refinement");
 return {mask,total:paths.length,wrongFill:wrong,ambiguous,withExtrema};
}
const out=[[2],[2,3],[2,3,4]].map(run);
console.log(JSON.stringify(out,null,2));
