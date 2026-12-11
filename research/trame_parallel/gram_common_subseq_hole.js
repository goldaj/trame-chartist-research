/* node research/trame_parallel/gram_common_subseq_hole.js : fixture only; no market data */
const W=7;
function frontier(a,b) {
 const L=Array.from({length:a.length+1},()=>Array(b.length+1).fill(0));
 const B=L.map(row=>row.map(()=>1));
 for(let i=1;i<=a.length;i++)for(let j=1;j<=b.length;j++){
  const eq=a[i-1]===b[j-1], x=L[i-1][j], y=L[i][j-1], z=eq?L[i-1][j-1]+1:-1;
  const m=L[i][j]=Math.max(x,y,z);
  B[i][j]=(x===m?B[i-1][j]:0)|(y===m?B[i][j-1]:0)|(z===m?B[i-1][j-1]<<a[i-1]:0);
 }
 return [L[a.length][b.length],B[a.length][b.length]];
}
function brute(a,b){let L=0,B=1;
 for(let s=1;s<(1<<a.length);s++){let i=0,k=0,p=0;for(let j=0;j<a.length;j++)if(s>>j&1){while(i<b.length&&a[j]!==b[i])i++;if(i===b.length){k=-1;break}i++;k++;p+=a[j]}
 if(k>L){L=k;B=0}if(k===L)B|=1<<p}
 return [L,B];
}
function hole(L,B){let h=0,seen=false;for(let k=0;k<=L;k++){if(B>>k&1)seen=true;else if(seen&&(B>>k))h++}return h}
function fixture(a,b,f){for(let n=2;n<=a.length;n++){const q=f(a.slice(0,n),b.slice(0,n));if(hole(...q))return [n,...q]}return [0,0,0]}
function audit(){
 let at=Array(W+1).fill(0), different=0, wp=null, checks=0;
 for(let s=0;s<(1<<(2*W));s++){
  let a=[],b=[];for(let i=0;i<W;i++){a.push(s>>(2*i)&1);b.push(s>>(2*i+1)&1)}
  const f=(x,y)=>{const u=frontier(x,y),v=brute(x,y);if(String(u)!==String(v))throw Error("DP mismatch");checks++;return u};
  const u=fixture(a,b,f),v=fixture(a.slice().reverse(),b.slice().reverse(),frontier);at[u[0]]++;
  if(u[0]!==v[0]){different++;if(!wp&&u[0]&&v[0])wp={a:a.join(""),b:b.join(""),u,v}}
 }
 const p=fixture([0,0,1,1],[1,1,0,0],frontier);
 const n=fixture([0,1,0,1],[1,0,1,0],frontier);
 if(String(p)!=="4,2,5"||n[0])throw Error("bad fixed witnesses");
 return {W,words:1<<(2*W),at,reversed_both_changes:different,witness:wp,checks,positive:p,negative:n};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
