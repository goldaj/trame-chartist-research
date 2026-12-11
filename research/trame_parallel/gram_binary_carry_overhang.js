/* node research/trame_parallel/gram_binary_carry_overhang.js : fixtures only */
const W=10;
function naf(x){let w=0;while(x){if(x%2){x-=x%4===1?1:-1;w++}x/=2}return w}
function solve(){
 const dp=Array.from({length:W+2},()=>Array((1<<(W+1))+1).fill(Infinity));
 for(const row of dp)row[0]=0;
 for(let n=1;n<dp.length;n++)for(let v=1;v<dp[n].length-1;v++){
  dp[n][v]=v%2?1+Math.min(dp[n-1][(v-1)/2],dp[n-1][(v+1)/2]):dp[n-1][v/2];
 }
 return dp;
}
function audit(){
 const dp=solve();let fixtures=0,distinct=0;
 for(let n=1;n<=W;n++){
  const out=Array(1<<n).fill(Infinity);
  function all(i,value,w){
   if(i===n){if(value>=0&&value<out.length)out[value]=Math.min(out[value],w);return}
   all(i+1,value,w);all(i+1,value+(1<<i),w+1);all(i+1,value-(1<<i),w+1);
  }
  all(0,0,0);
  for(let v=0;v<(1<<n);v++){
   if(out[v]!==dp[n][v]||dp[n+1][v]!==naf(v))throw Error("wrong digit weight");
   distinct++;fixtures+=+(out[v]>dp[n+1][v]);
  }
 }
 function front(s){let x=0,seen=false;
  for(let i=0;i<s.length;i++){
   x+=Number(s[i])<<i;
   const closed=dp[i+1][x],open=dp[i+2][x];
   if(seen&&closed-open>=2)return {n:i+1,closed,open};
   if(closed===open&&open>=2)seen=true;
  }
  return {n:0};
 }
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0;
 for(let id=0;id<2**W;id++){
  const s=id.toString(2).padStart(W,"0"),q=front(s);
  counts[q.n]++;rev+=+(q.n!==front([...s].reverse().join("")).n);
  const key=s.match(/1/g)?.length||0;
  if(!patterns.has(key))patterns.set(key,[null,null]);
  const g=patterns.get(key);g[+(q.n>0)]??={s,q};
  if(!witness&&g[0]&&g[1])witness={key,control:g[0],cut:g[1]};
 }
 if(!witness)throw Error("no meaningful collision");
 return {W,distinct,fixtures,words:2**W,counts,rev,witness};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
