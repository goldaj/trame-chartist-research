console.log(JSON.stringify((()=>{
const s=[-1,0,1],p=s.flatMap(x=>s.map(y=>[x,y]));
const dir=(a,b)=>a*b===-1?b:0;
const unique=g=>[...new Set(g)];
const count={n:0,last_cut:0,flips_reversing_within_groups:0,last_unjustified:0,robust_cut:0,could_cut:0,ambiguous_cut:0,group_only_cuts:0};
let witness;
for(const a of p)for(const b of p){
  count.n++;
  const outcomes=unique(a.flatMap(x=>b.map(y=>dir(x,y))));
  const robust=outcomes.length===1?outcomes[0]:0;
  const last=dir(a[1],b[1]);
  count.last_cut+=+(last!==0);
  count.last_unjustified+=+(last!==0&&robust!==last);
  count.flips_reversing_within_groups+=+(last!==dir(a[0],b[0]));
  count.robust_cut+=+(robust!==0);
  count.could_cut+=+outcomes.some(x=>x!==0);
  count.ambiguous_cut+=+(outcomes.length>1&&outcomes.some(x=>x!==0));
  count.group_only_cuts++; // two timestamps visible, ignores signs
  if(last&&!robust)witness??={a,b,last,outcomes};
  for(let i=0;i<2;i++)for(let j=0;j<2;j++){
    if(robust&&robust!==dir(a[i],b[j]))throw Error("false certificate");
  }
}
return {count,witness};
})(),null,2));
