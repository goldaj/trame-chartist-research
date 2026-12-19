const assert = x=>{if(!x)throw Error('assert')};
const pairs=Array.from({length:4},(_,a)=>Array.from({length:a},(_,b)=>[a,b])).flat();
function last(t,d){return Math.min(2,t-d);}
function main(){
 const out={trajectories:0,early_missing:0,cases:0,dates_mixed:0,naive_zero:0,naive_negative:0,joint_nonpositive:0,steps_joint_age:{},steps_naive_max_age:{}};
 const bump=(o,k)=>{o[k]=(o[k]??0)+1;};
 for(const a of pairs)for(const b of pairs)for(const c of pairs){
  const x=[a,b,c];
  out.trajectories++;assert(last(1,2)<0);out.early_missing++;
  for(let t=2;t<=4;t++){
   const i=last(t,1),j=last(t,2), k=Math.min(i,j);
   assert(k>=0&&k+1<=t&&k+2<=t);
   const v=x[i][0]-x[j][1],q=x[k][0]-x[k][1];
   out.cases++;out.dates_mixed+=i!==j;
   out.naive_zero+=v===0;out.naive_negative+=v<0;out.joint_nonpositive+=q<=0;
   bump(out.steps_joint_age,t-k);bump(out.steps_naive_max_age,Math.max(t-i,t-j));
  }
 }
 assert(out.joint_nonpositive===0);
 return JSON.stringify(out);
}
const got=main(); assert(got===main());console.log(got);
