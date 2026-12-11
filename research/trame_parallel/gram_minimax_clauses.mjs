function partitions(w){
const s=[0];for(let z of w)s.push(s.at(-1)+Number(z)-1);
const loss=(i,j)=>2520*Math.abs(s[j]-s[i])/(j-i);
const out=[];
for(let i=2;i<=w.length-4;i++)for(let j=i+2;j<=w.length-2;j++){
 const a=[loss(0,i),loss(i,j),loss(j,w.length)];
 out.push({cut:[i,j],total:a.reduce((x,y)=>x+y),max:Math.max(...a)});
}
const L=Math.min(...out.map(x=>x.total)),M=Math.min(...out.map(x=>x.max));
const allA=out.filter(x=>x.total===L),allB=out.filter(x=>x.max===M);
return {conflict:!allA.some(x=>x.max===M),L,M,allA,allB};
}
function scan(w){
 for(let n=6;n<=w.length;n++){
  let p=w.slice(0,n),r=partitions(p);
  if(r.conflict)return {n,p,r};
 }
 return null;
}
function audit(){
const counts={closed:0,changed_future:0},lengths={},examples={},seen={};
for(let i=0;i<19683;i++){
 const w=i.toString(3).padStart(9,'0'),f=scan(w);
 if(f){
  counts.closed++;counts.changed_future+=JSON.stringify(f)!==JSON.stringify(scan(f.p));
  lengths[f.n]=(lengths[f.n]||0)+1;examples.close??=f;
 }
 for(let n=6;n<=9;n++){
  const p=w.slice(0,n),r=partitions(p);
  const key=[...p].sort().join('');
  let o=seen[key];
  if(o&&o.r.conflict!==r.conflict)examples.sameBag??=[o,{p,r}];
  seen[key]={p,r};
 }
}
return {counts,lengths,examples};
}

console.log(JSON.stringify(audit(),null,2));
