console.log(JSON.stringify((()=>{
const levels=[-2,-1,0,1,2],states=[1,2,3].flatMap(w=>levels.flatMap(a=>levels.map(b=>[a,b,w])));
function mix([a,b,w],[A,B,W]){
 const within=(w+W)*(A-a)+(8-w-W)*(B-b);
 const mix=(W-w)*(a-b+A-B);
 const total=2*(W*A+(4-W)*B-w*a-(4-w)*b);
 if(within+mix!==total)throw Error('identity');
 return [total,within,mix];
}
let core={n:0,agree_native:0,reversed:0,total_zero_when_both_move:0,composition_dominates:0};
let witness;
for(const s of states)for(const t of states){
  const [a,b,w]=s,[A,B,W]=t;
  const [sum,inside,across]=mix(s,t);
  const x=mix([b,a,4-w],[B,A,4-W]);
  if(x[0]!==sum||x[1]!==inside||x[2]!==across)throw Error('exchange');
  if(w===W&&across!==0)throw Error('fixed weights');
  core.n++;
  core.composition_dominates+=+(Math.abs(across)>Math.abs(inside));
  const d=Math.sign(A-a);if(!d||d!==Math.sign(B-b))continue;
  core.agree_native++;
  if(!sum)core.total_zero_when_both_move++;
  if(Math.sign(sum)===-d){core.reversed++;witness??={s,t,sum,inside,across}} 
}
return {core,witness};

})(),null,2));
