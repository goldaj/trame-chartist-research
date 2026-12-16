const med=a=>{const b=[...a].sort((a,b)=>a-b),mid=b.length>>1;return b.length%2?b[mid]:(b[mid-1]+b[mid])/2};
const sg=Math.sign,desc=(v)=>{
 const start=v.slice(0,3),end=v.slice(3),m=sg(med(end)-med(start)),s=sg(v[5]-v[0]);
 const h=+(v.indexOf(Math.max(...v))>=3);
 const c=sg(v.reduce((a,x,j)=>a+(2*j-5)*x,0));
 return {A:[h,s,m].join(':'),B:[c,s,m].join(':'),C:[c,m,sg(v[5]-med(v))].join(':')};
};
function* go(A,v=[]){if(v.length===6){yield v;return;}for(const x of A)yield*go(A,[...v,x]);}
const label=v=>{const a=v.slice(0,3),b=v.slice(3);return sg(b.reduce((s,x)=>s+x)-a.reduce((s,x)=>s+x))+':'+sg(v[5]-med(a));};
const best=o=>Object.keys(o??{}).sort((a,b)=>o[b]-o[a]||a.localeCompare(b))[0];
const X=[1,2,4,8],T=[1,2,3,5],names=['A','B','C','Ar','Br','Cr'];
const F=Object.fromEntries(names.map(k=>[k,new Map()]));const ycounts={};
function code(v){
 const d=desc(v),r=desc([...v.slice(1),v[0]]);
 return {...d,Ar:r.A,Br:r.B,Cr:r.C};
}
for(const v of go(X)){
 const y=label(v);ycounts[y]=(ycounts[y]??0)+1;
 const c=code(v),s=code(v.map(x=>3*x));
 for(const k of names){
  if(c[k]!==s[k])throw Error('tempo');
  const g=F[k].get(c[k])??{};g[y]=(g[y]??0)+1;F[k].set(c[k],g);
 }
}
const q={};for(const k of names)q[k]={tokens:F[k].size,unseen:0,right:0,correct_seen:0};
let n=0,constant=0;
for(const v of go(T)){
 n++;const y=label(v);constant+= +(y===best(ycounts));
 const c=code(v),s=code(v.map(x=>3*x));
 for(const k of names){
  if(c[k]!==s[k])throw Error('tempo');
  const stats=F[k].get(c[k]),p=best(stats);
  q[k].unseen+=+(!stats);q[k].correct_seen+=+(p===y);q[k].right+=+((p??best(ycounts))===y);
 }
}
console.log(JSON.stringify({n,constant,arms:q},null,2));
