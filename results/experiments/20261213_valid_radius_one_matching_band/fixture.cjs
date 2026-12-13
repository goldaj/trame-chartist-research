const A=x=>{if(!x)throw Error("fixture");};
function ref(x,y,n,m,r=1){
 const E=(i,j)=>Math.abs(i-j)<=r&&x[i]!==0&&x[i]===y[j];
 const match=Array(m).fill(-1);
 function aug(i,s){
  for(let j=0;j<m;j++)if(!s[j]&&E(i,j)){
   s[j]=1;if(match[j]===-1||aug(match[j],s)){match[j]=i;return true;}
  }return false;
 }
 let f=0;for(let i=0;i<n;i++)f+=Number(aug(i,Array(m).fill(0)));
 const d=Array.from({length:n+1},()=>Array(m+1).fill(0));
 for(let i=1;i<=n;i++)for(let j=1;j<=m;j++)d[i][j]=Math.max(d[i-1][j],d[i][j-1],d[i-1][j-1]+Number(E(i-1,j-1)));
 return [f,d[n][m]];
}
function band(x,y,swap){
 let d=0,g=0,h=0,prev=0;
 const r=[[0,0,0]];
 const e=(i,j)=>+(x[i]!==0&&x[i]===y[j]);
 for(let k=1;k<=x.length;k++){
  const i=k-1,j=k-2;
  const g1=Math.max(d,g+(j>=0?e(i,j):0)); // k,k-1
  const h1=Math.max(d,h+(j>=0?e(j,i):0)); // k-1,k
  const exch=swap&&j>=0&&e(i,j)&&e(j,i)?prev+2:0;
  [d,g,h,prev]=[Math.max(g1,h1,d+e(i,i),exch),g1,h1,d];
  r.push([d,g,h]);
 }
 return r;
}
let checks=0;
function test(x,y) {
 const f=band(x,y,true),o=band(x,y,false);
 for(let k=1;k<=x.length;k++){
  for(const [j,l,i] of [[k,k,0],[k,k-1,1],[k-1,k,2]]){
   const q=ref(x,y,j,l);
   A(f[k][i]===q[0]&&o[k][i]===q[1]);checks++;
  }
 }
}
for(let w=0;w<4**7;w++) test(
 Array.from({length:7},(_,i)=>(w>>(2*i))&1?1:-1),
 Array.from({length:7},(_,i)=>(w>>(2*i+1))&1?1:-1));
let s=13122026;
function draw(){s=(Math.imul(s,1664525)+1013904223)|0;return ((s>>>8)%3)-1;}
for(let k=0;k<4096;k++)test(Array.from({length:16},draw),Array.from({length:16},draw));
const x=[1,-1,-1],y=[-1,-1,1];
A(ref(x,y,3,3,2)[0]===3&&band(x,y,true)[3][0]===2);
console.log(JSON.stringify({binary:16384,ternary:4096,prefix_rectangles:checks,radius2_fixture:true},null,2));