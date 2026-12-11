import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const interval=(n,a,b)=>[Math.max(0,a+b-n),Math.min(a,b)];
function verify(){
 const count=(b)=>b.toString(2).split("1").length-1;
 const o=new Map();
 for(let a=0;a<64;a++)for(let b=0;b<64;b++){
  const k=[count(a),count(b)].join(","), x=count(a&b),v=o.get(k)??[];
  v.push(x);o.set(k,v);
 }
 for(const [k,v] of o){const [a,b]=k.split(",").map(Number);assert.deepEqual([Math.min(...v),Math.max(...v)],interval(6,a,b));}
}
function witness(matrix,n,a,b,c,d,delta){
 assert.equal(matrix.flat().reduce((x,y)=>x+y),n);
 assert.equal(matrix[2].reduce((x,y)=>x+y),a);
 assert.equal(matrix.reduce((x,r)=>x+r[2],0),b);
 assert.equal(matrix.slice(1).flat().reduce((x,y)=>x+y),c);
 assert.equal(matrix.reduce((x,r)=>x+r[1]+r[2],0),d);
 assert.equal(matrix[1][1]+matrix[1][2]+matrix[2][1],delta);
}
export function run(q){
 verify();
 const f=q.coverage[300],l=q.coverage[10800],n=f.windows;
 assert.equal(n,l.windows);
 const [a,b,c,d]=[f.strict_90,l.strict_90,f.with_zero_90,l.with_zero_90];
 const s=interval(n,a,b),z=interval(n,c,d);
 const added=[Math.max(0,z[0]-s[1]),Math.min(z[1]-s[0],c-a+d-b)];
 witness([[0,165,36],[195,308,0],[0,0,7082]],n,a,b,c,d,added[0]);
 witness([[0,0,201],[0,0,503],[195,473,6414]],n,a,b,c,d,added[1]);
 return {n,without_zeros:s,with_zeros:z,zero_sensitive:added,vintage_confirmed:false};
}
if(process.argv[2])console.log(JSON.stringify(run(JSON.parse(readFileSync(process.argv[2],"utf8"))),null,2));
