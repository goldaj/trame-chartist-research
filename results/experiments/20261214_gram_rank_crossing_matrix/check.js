const letters=[0,1,2,3], unit=[1,0,0,1], A=[[1,1,0,1],[1,-1,0,1],[1,0,-1,1],[1,0,1,1]];
const mul=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const P=w=>w.reduce((m,x)=>mul(m,A[x]),unit);
const tilt=m=>Math.sign(m[0]-m[3]);
const eq=(a,b)=>a.every((v,i)=>v===b[i]);
for(const i of letters)if(!eq(mul(A[i],A[i^1]),unit))throw Error('inverse');
const counts={n:0,emit:0,signatureNonIdentity:0,inventoryDiff:0,opposite:0,live:0,countGroups:0,opposedGroups:0,opposedWords:0};
const fs={}, G=new Map();
function read(w){
 const r=[0,1,2];let pos=-1;
 for(let j=0;j<w.length;j++){
  const i=w[j]>>1;[r[i],r[i+1]]=[r[i+1],r[i]];
  if(j>=3&&eq(r,[0,1,2])){pos=j+1;break;}
 }
 return pos;
}
function test(w){
 if(w.length<8){for(const x of letters)test([...w,x]);return;}
 counts.n++;const r=read(w);
 if(r<0)return;
 counts.emit++;counts.live+=+(r<8);
 const v=w.slice(0,r);if(read(v)!==r)throw Error('not causal prefix');
 const m=P(v);if(m[0]*m[3]-m[1]*m[2]!==1||!eq(mul(m,P([...v].reverse().map(x=>x^1))),unit))throw Error('reversal');
 const s=[...v].sort((a,b)=>a-b),d=P(s),a=tilt(m),b=tilt(d);
 counts.signatureNonIdentity+=+!eq(unit,m);
 counts.inventoryDiff+=+(a!==b);
 counts.opposite+=+(a*b<0);
 const key=r+':'+s.join('');
 const cell=G.get(key)??{n:0};
 cell.n++;cell[a]??={v,m};
 G.set(key,cell);
}
test([]);
for(const c of G.values()){
 counts.countGroups++;
 if(c[-1]&&c[1]){
  counts.opposedGroups++;counts.opposedWords+=c.n;
  fs.sameFrontInventoryOpposite??={negative:c[-1],positive:c[1],front:c[-1].v.length};
 }
}
console.log(JSON.stringify({counts,fixtures:fs},null,2));