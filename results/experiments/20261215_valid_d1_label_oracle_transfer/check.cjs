const assert = require("node:assert/strict");
const d=JSON.parse(require("node:fs").readFileSync(process.argv[2],"utf-8"));
function solve(v){
 const n=v.n,a=v.midnight_up,b=v.offset_up;
 const n11=(a+b-v.disagree)/2,n10=a-n11,n01=b-n11,n00=n-a-b+n11;
 assert.ok([n00,n01,n10,n11].every(x=>Number.isInteger(x)&&x>=0));
 function scores(x,y){
  return [50*((n11+x)/a+(n00+n01-y)/(n-a)),50*((n11+y)/b+(n00+n10-x)/(n-b))];
 }
 let opt=-1,optPair=null,arg=null;
 for(let x=0;x<=n10;x++)for(let y=0;y<=n01;y++){
  const p=scores(x,y),q=Math.min(...p);
  if(q>opt){opt=q;optPair=p;arg=[x,y];}
 }
 const M=scores(n10,0),B=scores(0,n01);
 assert.ok(Math.abs(M[0]-100)<1e-10 && Math.abs(B[1]-100)<1e-10);
 return {n,n00,n01,n10,n11,perfect00_scored08:M[1],perfect08_scored00:B[0],maximin:opt,both_at_opt:optPair,disagree_cell_up_at_opt:arg,raw_accuracy_maximin_disagreement_limit:100*(1-Math.ceil(v.disagree/2)/n)};
}
const m=Object.fromEntries([['all',d.on_grid],...Object.entries(d.by_year)].map(([k,v])=>[k,solve(v)]));
console.log(JSON.stringify(m,null,2));
