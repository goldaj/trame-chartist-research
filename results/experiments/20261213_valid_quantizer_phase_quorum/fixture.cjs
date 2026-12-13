// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");
const direct=(l,h,w,k,phases=Array.from({length:w},(_,p)=>p))=>phases.filter(p=>Math.floor((h-p)/w)-Math.floor((l-p)/w)>=k).length;
const formula=(d,w,k)=>Math.max(0,Math.min(w,d-(k-1)*w));
let counts=0,threshold=0,paths=0,chronology=0;
for(let w=2;w<=12;w++)for(let k=1;k<=5;k++)for(let l=-24;l<=24;l++)for(let d=0;d<=64;d++){
 const v=direct(l,l+d,w,k);
 assert.equal(v,formula(d,w,k));counts++;
 for(let r=1;r<=w;r++){
  assert.equal(v>=r,d>=(k-1)*w+r);threshold++;
 }
}
const conf=[[3,2,2],[5,1,1],[4,2,3]];
const b=conf.map(([w,k,r])=>(k-1)*w+r);
for(let i=0;i<6561;i++){
 let n=i,v=0,l=0,h=0,seen={};
 for(let j=1;j<=8;j++){
  v+=(n%3-1)*2;n=Math.floor(n/3);l=Math.min(l,v);h=Math.max(h,v);
  const a=conf.map(([w,k,r])=>direct(l,h,w,k)>=r);
  assert.equal(a.every(Boolean),h-l>=Math.max(...b));assert.equal(a.some(Boolean),h-l>=Math.min(...b));
  for(let m=0;m<3;m++)if(a[m])seen[m]=true;else assert(!seen[m]);
  chronology+=2;
 }
 paths++;
}
const example={w:4,k:2,phases:[0,2],d:5,first:null,second:null};
for(let l=0;l<4;l++){
 const c=direct(l,l+example.d,example.w,example.k,example.phases);
 if(!example.first)example.first={l,c};
 else if(c!==example.first.c){example.second={l,c};break;}
}
assert(example.second);
console.log(JSON.stringify({counts,threshold,paths,chronology,example},null,2));