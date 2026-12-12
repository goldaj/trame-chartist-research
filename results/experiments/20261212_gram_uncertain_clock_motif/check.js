const intervals=[];
for(let i=0;i<6;i++)for(let j=i;j<6;j++)intervals.push([i,j]);
function extend(p,q){
 const l=Math.max(p[0]+1,q[0]),r=Math.min(p[1]+2,q[1]);
 return l<=r?[l,r]:null;
}
const every=(a,b)=>b[0]-a[1]>=1&&b[1]-a[0]<=2;
const midpoint=a=>(a[0]+a[1])/2;
const test=(a,b,c)=>b-a>=1&&b-a<=2&&c-b>=1&&c-b<=2;
let n=0,V=[0,0,0],midCounts=[[0,0],[0,0],[0,0]],pairFalse=0,groups=new Map();
let examplePair=null,exampleMid=null;
for(let a of intervals)for(let b of intervals)for(let c of intervals){
 let good=0,total=0;
 for(let i=a[0];i<=a[1];i++)for(let j=b[0];j<=b[1];j++)for(let k=c[0];k<=c[1];k++){total++;good+=+test(i,j,k);}
 const q=extend(a,b),pos=!!(q&&extend(q,c)), all=every(a,b)&&every(b,c);
 if(pos!==(good>0)||all!==(good===total))throw Error("oracle mismatch");
 const cls=all?2:pos?1:0;V[cls]++;n++;
 const mid=[a,b,c].map(midpoint),pass=+test(...mid);
 midCounts[cls][pass]++;
 const key=mid.join(",");if(!groups.has(key))groups.set(key,new Set());groups.get(key).add(cls);
 if(!pos&&extend(a,b)&&extend(b,c)){pairFalse++; examplePair??=[a,b,c];}
 if(cls===1&&pass)exampleMid??=[a,b,c];
}
console.log(JSON.stringify({n,V,midCounts,pairFalse,midGroups:groups.size,collisions:[...groups.values()].filter(s=>s.size>1).length,examplePair,exampleMid}));
