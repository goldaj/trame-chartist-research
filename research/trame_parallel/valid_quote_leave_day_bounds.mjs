import fs from 'node:fs';
const eps=1e-12,eq=(x,y)=>Math.abs(x-y)<eps;
const ba=(n,p,tp,tn)=>.5*(tp/p+tn/(n-p));
function count(n,p,w){
 let z=[];
 for(let tp=0;tp<=p;tp++)for(let tn=0;tn<=n-p;tn++)if(eq(ba(n,p,tp,tn),w))z.push([tp,tn]);
 return z;
}
function variants(a,b){
 if(a.n!==b.n)throw Error("different dates");
 let out=[];
 for(let p=1;p<a.n;p++)for(const [tp,tn] of count(a.n,p,a.ba))for(const [xp,xn] of count(a.n,p,b.ba)){
  const mx=(n,x,y)=>Math.min(x+y,2*n-x-y);
  out.push({n:a.n,p,tp,tn,xp,xn,min:Math.abs(tp-xp)+Math.abs(tn-xn),max:mx(p,tp,xp)+mx(a.n-p,tn,xn)});
 }
 return out;
}
function audit(j){
 const a=j.scores.cut,b=j.scores.cross,days=Object.keys(a.days).sort();
 const v=days.map(k=>variants(a.days[k],b.days[k])),keys=["n","p","tp","tn","xp","xn","min","max"];
 const combine=r=>Object.fromEntries(keys.map(k=>[k,r.reduce((s,z)=>s+z[k],0)]));
 const score=z=>ba(z.n,z.p,z.xp,z.xn)-ba(z.n,z.p,z.tp,z.tn);
 const bounds=Object.fromEntries(days.map(k=>[k,[Infinity,-Infinity]]));
 let matches=0;
 function walk(i,r){
  if(i<days.length){for(const z of v[i])walk(i+1,[...r,z]);return;}
  const z=combine(r);
  if(!eq(ba(z.n,z.p,z.tp,z.tn),a.ba_matched)||!eq(ba(z.n,z.p,z.xp,z.xn),b.ba_matched))return;
  if(z.xp+z.xn-z.tp-z.tn!==b.corrected-b.new_errors)return;
  if(b.changes<z.min||b.changes>z.max||(b.changes-z.min)%2!==0)return;
  matches++;
  for(let n=0;n<days.length;n++){
   const k=days[n],f=score(combine(r.filter((_,t)=>t!==n)));
   bounds[k]=[Math.min(bounds[k][0],f),Math.max(bounds[k][1],f)];
  }
 }
 walk(0,[]);if(!matches)throw Error("no feasible aggregate");
 return {tables:matches,leave_out_delta_points:Object.fromEntries(days.map(k=>[k,bounds[k].map(a=>100*a)]))};
}
console.log(JSON.stringify(audit(JSON.parse(fs.readFileSync(process.argv[2],"utf8"))),null,2));