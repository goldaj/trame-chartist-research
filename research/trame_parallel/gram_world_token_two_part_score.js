function run(){
function score(rows,prob){
   let gate=0,content=0,n=0,correct=0,exact=0,joint=0;
   for(const [update,symbol,calendarExpected] of rows){
      const [m,p]=prob(calendarExpected);
      if(!(m>0&&m<1)||p.some(x=>x<=0)||Math.abs(p.reduce((a,b)=>a+b)-1)>1e-12)throw Error("bad probabilities");
      gate-=Math.log2(update?m:1-m);
      const classes=[1-m,...p.map(x=>m*x)],actual=update?symbol+1:0;
      joint-=Math.log2(classes[actual]);
      exact+=+(classes[actual]===Math.max(...classes)&&classes.indexOf(classes[actual])===actual);
      if(update){content-=Math.log2(p[symbol]);n+=1;correct+=+(p.indexOf(Math.max(...p))===symbol);}
   }
   if(Math.abs(joint-gate-content)>1e-9)throw Error("joint log score law");
   return {n:rows.length,editions:n,gate_bits:gate/rows.length,content_bits:n?content/n:null,
      joint_bits:joint/rows.length,exact:exact/rows.length,conditional_exact:n?correct/n:null};
}
const rows=Array.from({length:300},(_,j)=>[j%25===24,Math.floor(j/25)%3,j%25===24]);
const A=score(rows,()=>[.04,[1/3,1/3,1/3]]);
// Here only the scheduled release flag is supplied; the symbol never is.
const B=score(rows,u=>[u?.95:.01,[1/3,1/3,1/3]]);
if(!(B.joint_bits<A.joint_bits&&B.exact>A.exact&&B.content_bits===A.content_bits&&B.conditional_exact===A.conditional_exact))throw Error("fixture");
return {fixed_clock:A,known_calendar_fixture:B,scope:"synthetic calendar cue, not a market predictor"};
}
console.log(JSON.stringify(run(), null, 2));
