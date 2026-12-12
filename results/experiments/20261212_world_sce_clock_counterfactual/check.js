const r=require("fs").readFileSync(process.argv[2],"utf8").trim().split("\n").slice(1).map(l=>{
 const [m,d,u,v,w]=l.split(","), [y,M]=m.split("-").map(Number);
 return [Date.parse(u),Date.UTC(y,M,1),Date.parse(d+"T00:00:00Z"),Math.round(10*v),Math.round(10*w)];
});
const day=86400000,H=3600000;
if(r.length!==59||!r.every((x,i)=>((!i||x[0]>r[i-1][0])&&x[1]<=x[2]&&x[2]<x[0])))throw Error("bad register");
const start=Math.ceil(r[0][0]/day)*day, end=r.at(-1)[0];
let idx=[0,0,0], totals=[0,0], out=[[[0,0,0,0],[0,0,0,0]],[[0,0,0,0],[0,0,0,0]]];
for(let t=start;t<end;t+=H){
 for(let k=0;k<3;k++)while(idx[k]+1<r.length&&r[idx[k]+1][k]<=t)idx[k]++;
 const A=r[idx[0]];
 for(let k of t%day===0?[0,1]:[0]){
   totals[k]++;
   for(let j=1;j<=2;j++){
    const B=r[idx[j]],d=[idx[j]!==idx[0],A[3]!==B[3],A[4]!==B[4],A[3]-A[4]!==B[3]-B[4]];
    for(let i=0;i<4;i++)out[k][j-1][i]+=+d[i];
   }
 }
}
const lag=r.map(x=>(x[0]-x[1])/H);
console.log(JSON.stringify({totals,out,lag_hours:[Math.min(...lag),Math.max(...lag)]}));
