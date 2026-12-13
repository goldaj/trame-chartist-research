function plan(mask, expire) {
  let balance=0, actions=[];
  for(let i=1;i<=15;i++){
    if(i%4===0) balance=expire?1:balance+1;
    if(balance && (mask & (1<<(i-1)))) { actions.push(i); balance--; }
    if(actions.length>Math.floor(i/4)) throw Error('prefix cap');
  }
  return actions;
}
function burst(a) {
  return Math.max(...Array.from({length:12},(_,i)=>a.filter(k=>i+1<=k&&k<=i+4).length));
}
function check(){
  let diff=0,sameCountDiff=0,more=0,nBurst=[0,0],maxBurst=[0,0],examples={};
  if(plan(32767,false).join()!=plan(32767,true).join())throw Error('control');
  for(let m=0;m<32768;m++){
    const a=plan(m,false),b=plan(m,true);
    if(a.join()!=b.join()){
      diff++;
      if(a.length===b.length){sameCountDiff++; if(!examples.sameCount) examples.sameCount={a,b};}
    }
    if(a.length>b.length)more++;
    if(a.length<b.length)throw Error('unexpected');
    [a,b].forEach((w,i)=>{const j=burst(w);maxBurst[i]=Math.max(maxBurst[i],j);nBurst[i]+=j>=3;});
  }
  return {diff,sameCountDiff,more,nBurst,maxBurst,examples};
}
console.log(JSON.stringify(check()));
