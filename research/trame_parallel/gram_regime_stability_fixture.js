// Balanced paired blocks; identical number and mix of directional examples in each regime.
const good=[4,5,7,9], bad=[-8,-6,-5,-4], flat=[0,0,0,0];
const mean=x=>x.reduce((t,v)=>t+v,0)/x.length;
function gate(x){
 const example=(delta)=>Array.from({length:200},(_,i)=>{const y=i<100?1:-1;const j=i%100;return [y,j<50?y:-y,j<50+delta?y:-y];});
 const successes=x.map(d=>example(d).reduce((s,[y,b,a])=>s+(a===y)-(b===y),0)/2);
 if(successes.some((v,i)=>v!==x[i]))throw Error("paired block");
 const n=x.length, distribution=[];
 const f=(depth,sum)=>{if(depth===n)distribution.push(sum/n);else for(const v of x)f(depth+1,sum+v);};
 f(0,0);distribution.sort((a,b)=>a-b);
 const lo=distribution[Math.floor(.05*distribution.length)];
 return {gain_pp:mean(x),lower_pp:lo,admits:lo>0};
}
const baseline=50, cohorts={stable:[good,good],switch:[good,bad],flat:[flat,flat]};
const out={};
for(const [k,[a,b]] of Object.entries(cohorts)){
 const one=gate(a),two=gate(b);
 out[k]={first:one,second:two,first_only:one.admits,both_periods:one.admits&&two.admits,
          first_score:baseline+one.gain_pp,second_score:baseline+two.gain_pp};
}
if(!out.switch.first_only||out.switch.both_periods||!out.stable.both_periods||out.flat.first_only)throw Error("fixture");
console.log(JSON.stringify(out,null,2));