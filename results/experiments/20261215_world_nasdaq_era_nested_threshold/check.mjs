import fs from "node:fs";
function run(d){
 function pc(x){let n=0;while(x){x&=x-1;n++}return n}
 function f(n,a,b){return [Math.max(0,a-b),Math.min(a,n-b),Math.max(0,b-a),Math.min(b,n-a)]}
 for(let x=0;x<16;x++)for(let y=0;y<16;y++){
  const [a,b,c,e]=f(4,pc(x),pc(y));
  if(pc(x&~y)<a||pc(x&~y)>b||pc(y&~x)<c||pc(y&~x)>e)throw Error('fixture');
 }
 function sum(xs){return xs[0].map((_,i)=>xs.reduce((z,x)=>z+x[i],0))}
 const rows={},pa=[[],[]];
 for(const year of ['2019','2020','2021']){
  if(d[year].configurations.length!==1)throw Error("ambiguous");
  const [a,b]=d[year].configurations[0],p=[[a[2],a[3]],[b[2],b[3]]];
  pa[0].push(a);pa[1].push(b);
  const x=sum([f(a[0],p[0][0],p[1][0]),f(a[1],a[1]-p[0][1],a[1]-p[1][1])]);
  rows[year]={minority_gain:[x[0],x[1]],majority_gain:[x[2],x[3]],net:x[0]-x[2],total_flips:[x[0]+x[2],x[1]+x[3]]};
 }
 if(JSON.stringify(pa.map(sum))!==JSON.stringify(d.pooled.configurations[0]))throw Error("label reconciliation");
 const v=Object.values(rows);const a=sum(v.map(x=>x.minority_gain)),b=sum(v.map(x=>x.majority_gain));
 return {years:rows,pooled:{minority_gain:a,majority_gain:b,total:[a[0]+b[0],a[1]+b[1]],min_not_single_threshold:Math.min(a[0],b[0])}};
}

console.log(JSON.stringify(run(JSON.parse(fs.readFileSync(process.argv[2],"utf-8"))),null,2));
