const run=()=>{
function words(a,n){return n===0?[[]]:words(a,n-1).flatMap(w=>a.map(x=>[...w,x]));}
function out(w,k){let q=0;for(let i=0;i<w.length;i++){if(k===2&&q)return [i,q];if(k===0&&w[i])return [i,w[i]];if(k===1&&i>0&&w[i]&&w[i]===w[i-1])return [i,w[i]];q=w[i];}return null;}
const seen={};
for(let k=0;k<3;k++){
 const M=seen[k]={closed:0,time_sum:0,tests:0,same:0,informative:0,stable_informative:0,same_direction:0,both_closed:0,opposite:0,trace_ticks:0,trace_stable:0};
 for(const w of words([-1,0,1],7)){
   const a=out(w,k);
   if(a){M.closed++;M.time_sum+=a[0]+1;}
   for(let j=1;j<=7;j++){
     const prefix=out(w.slice(0,j),k);
     if(JSON.stringify(prefix)!==JSON.stringify(a&&a[0]<j?a:null))throw Error('lookahead');
   }
   for(let i=0;i<7;i++)for(const p of [-1,0,1])if(p!==w[i]){
     const v=w.slice();v[i]=p;const b=out(v,k);M.tests++;
     const same=JSON.stringify(a)===JSON.stringify(b);M.same+=same;
     M.informative+=!!(a||b);M.stable_informative+=Number(same&&!!a);
     M.both_closed+=!!(a&&b);M.same_direction+=Number(!!(a&&b)&&a[1]===b[1]);
     M.opposite+=Number(!!(a&&b)&&a[1]!==b[1]);
     for(let j=1;j<=7;j++){M.trace_ticks++;M.trace_stable+=JSON.stringify(a&&a[0]<j?a:null)===JSON.stringify(b&&b[0]<j?b:null);}
   }
 }
}
return seen;
};
console.log(JSON.stringify(run(),null,2));
