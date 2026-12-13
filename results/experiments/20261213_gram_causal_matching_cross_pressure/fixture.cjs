const A=x=>{if(!x)throw Error("fixture");};
function solve(x,y,n){
 const match=Array(n).fill(-1);
 const edge=(i,j)=>Math.abs(i-j)<=1&&x[i]===y[j];
 function aug(i,seen){
  for(let j=Math.max(0,i-1);j<=Math.min(i+1,n-1);j++)if(edge(i,j)&&!seen[j]){
   seen[j]=1;
   if(match[j]===-1||aug(match[j],seen)){match[j]=i;return true;}
  }
  return false;
 }
 let f=0;for(let i=0;i<n;i++)f+=Number(aug(i,Array(n).fill(0)));
 const d=Array.from({length:n+1},()=>Array(n+1).fill(0));
 for(let i=1;i<=n;i++)for(let j=1;j<=n;j++)
    d[i][j]=Math.max(d[i-1][j],d[i][j-1],edge(i-1,j-1)?1+d[i-1][j-1]:0);
 return [f,d[n][n]];
}
function oracle(x,y,n){
 let f=0,o=0;
 function rec(i,mask,prev,k,ok){
  if(i===n){f=Math.max(f,k);if(ok)o=Math.max(o,k);return;}
  rec(i+1,mask,prev,k,ok);
  for(let j=Math.max(0,i-1);j<=Math.min(i+1,n-1);j++)
    if(!(mask&(1<<j))&&x[i]===y[j])rec(i+1,mask|(1<<j),j,k+1,ok&&j>prev);
 }
 rec(0,0,-1,0,true);return [f,o];
}
A(solve([1,0],[0,1],2).join()==="2,1");A(solve([1,0],[1,0],2).join()==="2,2");
const N=7,row={pairs:4**N,checks:0,tokens:0,discordant:0,vanishes_next:0,vanishes_later:0,eligible_next:0,delay_sum:0,first:{}};
const journal=new Map();
for(let w=0;w<row.pairs;w++){
 const x=Array.from({length:N},(_,i)=>(w>>(2*i))&1),y=Array.from({length:N},(_,i)=>(w>>(2*i+1))&1);
 const d=x.findIndex((a,i)=>a!==y[i])+1;
 const xx=x.map(i=>1-i),yy=y.map(i=>1-i);
 const g=[]; let seal=0;
 if(d)row.discordant++;
 for(let n=1;n<=N;n++){
  const p=solve(x,y,n),q=oracle(x,y,n),q2=solve(xx,yy,n);
  A(p[0]===q[0]&&p[1]===q[1]&&p[0]===q2[0]&&p[1]===q2[1]);
  g.push(p[0]-p[1]);row.checks++;
  if(!seal&&p[0]>p[1])seal=n;
  const key=x.slice(0,n).join("")+"|"+y.slice(0,n).join("");
  if(journal.has(key))A(journal.get(key)===seal);else journal.set(key,seal);
 }
 const t=g.findIndex(a=>a>0)+1;
 if(t){A(d&&t>=d);row.tokens++;row.delay_sum+=t-d;row.first[t]=(row.first[t]||0)+1;
  if(t<N){row.eligible_next++;row.vanishes_next+=Number(g[t]===0);row.vanishes_later+=Number(g.slice(t).includes(0));}
 }
}
console.log(JSON.stringify(row,null,2));