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

function tiles(x,y,n){
 const q=[true];
 for(let k=1;k<=n;k++){
  const i=k-1,j=k-2;
  q[k]=(x[i]===y[i]&&q[k-1])||(j>=0&&x[i]===y[j]&&x[j]===y[i]&&q[k-2]);
 }
 return q[n]&&x.slice(0,n).some((c,i)=>c!==y[i]);
}
function direct(x,y,n){
 let alternating=0, any=false;
 for(let i=0;i<n;i++){
   if(x[i]!==y[i]){alternating++;any=true;}
   else {if(alternating%2!==0)return false; alternating=0;}
 }
 return any&&alternating%2===0;
}
const row={words:4096,checked:0,activation:0,eligible:0,dies_next:0,dies_later:0,sync_activation:0,one_hole_loses_guarantee:0};
for(let w=0;w<row.words;w++){
 const s=Array.from({length:12},(_,i)=>(w>>i)&1?1:-1);
 const x=s.slice(1),y=s.slice(0,-1);
 const a=band(x,y,true),b=band(x,y,false);
 const syn=band(x,x,true),son=band(x,x,false);
 const h=[];
 for(let n=1;n<=x.length;n++){
  const f=a[n][0],o=b[n][0];
  A(o>=n-1&&f<=n);
  h.push(f>o);
  A(h[n-1]===tiles(x,y,n)&&h[n-1]===direct(x,y,n));
  row.checked++;
  row.sync_activation+=Number(syn[n][0]!==son[n][0]);
 }
 const i=h.indexOf(true);
 if(i>=0){row.activation++;if(i+1<h.length){row.eligible++;row.dies_next+=Number(!h[i+1]);row.dies_later+=Number(h.slice(i+1).includes(false));}}
 const z=s.slice();z[5]=0;
 const Z=band(z.slice(1),z.slice(0,-1),false);
 if(Z[11][0]<10)row.one_hole_loses_guarantee++;
}
A(tiles([-1,1],[1,-1],2)&&!tiles([-1,1,-1],[1,-1,1],3));
console.log(JSON.stringify(row,null,2));