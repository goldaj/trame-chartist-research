const N=1826,shifts=[7,14,21,28],burn=28;
function sample(seed){
 const u=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32;};
 let a=0,mask=[],y1=[],y0=[];
 for(let i=0;i<N;i++){
  a=a?+(u()<.79):+(u()<.10);mask.push(a);
  const x=u();y1.push(x<.44+.20*a);y0.push(x<.44+.20*+(i%60<17));
 }
 return {mask,y1,y0};
}
function mean(x){return x.reduce((a,b)=>a+b,0)/x.length;}
function score(v,y){return mean(y.filter((_,i)=>v[i]));}
function avgold(m,s){return m.slice(burn-s,N-s);}
function audit(){
 const gaps=[],coverage=[],leaks=[],dur=[];
 for(let j=1;j<=256;j++){
  const {mask,y1,y0}=sample(j);const a=mask.slice(burn),b=shifts.map(s=>avgold(mask,s));
  const select=y=>score(a,y.slice(burn))-mean(b.map(q=>score(q,y.slice(burn))));
  gaps.push([select(y1),select(y0)]);
  coverage.push(Math.max(...b.map(q=>Math.abs(mean(a)-mean(q)))));
  leaks.push(shifts.map(s=>Array.from({length:s},(_,i)=>(i-s+N)%N>i?1:0).reduce((a,b)=>a+b)));
  const transitions=q=>mean(q.slice(1).map((x,i)=>+(x!==q[i])));
  dur.push(Math.max(...b.map(q=>Math.abs(transitions(a)-transitions(q)))));
 }
 return {samples:gaps.length,expectedFillerLeak:leaks[0],meanRegimeGap:mean(gaps.map(q=>q[0])),meanNullGap:mean(gaps.map(q=>q[1])),maxCoverageGap:Math.max(...coverage),maxTransitionGap:Math.max(...dur)};
}
console.log(JSON.stringify(audit(),null,2));
