// Run with Node.js. Rational two-date changes, no data inputs.
const F=[[1,2],[2,3],[1,1],[3,2],[2,1]];
const cmp=([a,b],[c,d])=>Math.sign(a*d-b*c);
function run(){
  let N=0,agree=0,positive=0,negative=0,zero=0,opposite=0,tieOnly=0,wrongMean=0,wrongRaw=0,strict3=0,wrongA=0;
  let witness=null;
  for(const u of F)for(const a of F)for(const b of F){
    N++;
    const s=cmp(u,a), t=cmp(u,b), raw=cmp(u,[1,1]);
    const avg=[a[0]*b[1]+b[0]*a[1],2*a[1]*b[1]],m=cmp(u,avg);
    if(s!==t){wrongA++;if(s===0||t===0)tieOnly++;else opposite++;}
    if(m!==s||m!==t)wrongMean++;
    if(s===t){
      agree++;if(s>0)positive++;else if(s<0)negative++;else zero++;
      if(raw===s)strict3++;
      else{wrongRaw++;if(!witness)witness={u,a,b,s,raw};}
    }
    const inv=([n,d])=>[d,n];
    if(-s!==cmp(inv(u),inv(a))||-t!==cmp(inv(u),inv(b)))throw Error('reflection');
  }
  if(opposite+tieOnly+agree!==N||wrongRaw+strict3!==agree)throw Error('partition');
  return {N,agree,positive,negative,zero,opposite,tieOnly,wrongMean,wrongRaw,strict3,wrongA,witness};
}
console.log(JSON.stringify(run(),null,2));
