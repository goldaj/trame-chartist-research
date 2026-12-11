/* node research/trame_parallel/valid_binary_carry_complement.js : fixtures only */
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
 const D=solve(),out={values:0,closes:0,gaps:{},runs:{},same_run_gate:0,diff_run_gate:0,reset:0};
 for(let n=1;n<=W;n++)for(let v=0;v<(1<<n);v++){
  const closed=D[n][v],alt=1+D[n][(1<<n)-v];
  if(Math.min(closed,alt)!==D[n+1][v])throw Error("complement");
  if(n<W){if(D[n+1][v]!==D[n+2][v])throw Error("reset");out.reset++}
  out.values++;
 }
 for(let k=0;k<2**W;k++){
  const s=k.toString(2).padStart(W,"0");let v=0,seen=false,run=0,hit=0,hrun=0;
  for(let n=1;n<=W;n++){
   const x=Number(s[n-1]);v+=x<<(n-1);run=x?run+1:0;
   const o=D[n+1][v],gap=D[n][v]-o;
   if(seen&&run>=4&&!hrun)hrun=n;
   if(seen&&gap>=2&&!hit){
    hit=n;out.closes++;out.gaps[gap]=(out.gaps[gap]||0)+1;out.runs[run]=(out.runs[run]||0)+1;
   }
   if(o>=2&&gap===0)seen=true;
  }
  if(hit||hrun)out[hit===hrun?"same_run_gate":"diff_run_gate"]++;
 }
 return out;
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
