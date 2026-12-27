function run(){
const A=(x,m)=>{if(!x)throw Error(m)};const log=x=>-Math.log2(x);
function entropy(p){return p.reduce((n,x)=>n+(x>0?x*log(x):0),0)}
function ce(p,q){return p.reduce((n,x,i)=>n+(x>0?x*log(q[i]):0),0)}
function qjoint(p,q){return [1-p,p*q,p*(1-q)]}
let trials=0,maxerr=0,weightedTrials=0,properDiff=0;
for(let a=1;a<20;a++)for(let b=1;b<20;b++)for(let c=1;c<20;c++)for(let d=1;d<20;d++){
 let t=a/20,h=b/20,r=c/20,g=d/20,p=qjoint(t,h),q=qjoint(r,g);
 let lhs=ce(p,q),rhs=ce([1-t,t],[1-r,r])+t*ce([h,1-h],[g,1-g]);maxerr=Math.max(maxerr,Math.abs(lhs-rhs));A(Math.abs(lhs-rhs)<1e-12,"chain rule");trials++;
}
for(let a=1;a<100;a++)for(let w of [1,2,5,10,20,50,100]){
 let t=a/100,g=w*t/(1-t+w*t);let wloss=q=>(1-t)*log(1-q)+w*t*log(q);
 A(wloss(g)<=wloss(t)+1e-12,"weighted optimum");
 for(let q of [.001,.01,.05,.1,.25,.5,.75,.9,.95,.99,.999]){A(wloss(g)<=wloss(q)+1e-12,"weighted optimum grid");weightedTrials++}
 if(w>1&&wloss(g)<wloss(t)-1e-10)properDiff++;
}
let cases=[];for(let t of [.001,.01,.03,.1,.2]){
 let h=.7,p=qjoint(t,h);let eventTruth=t,contentTruth=h;let base=qjoint(t,.5),conservative=qjoint(t/2,.7),overactive=qjoint(Math.min(.99,2*t),.7),truth=qjoint(t,h);
 const model=(name,q)=>({name,content_cross_entropy:ce([h,1-h],[q[1]/(q[1]+q[2]),q[2]/(q[1]+q[2])]),state_cross_entropy:ce([1-t,t],[q[0],q[1]+q[2]]),joint_cross_entropy:ce(p,q),top1:p[q.indexOf(Math.max(...q))]});
 let wt=1/t,tilt=wt*t/(1-t+wt*t);cases.push({eventTruth,contentTruth,irreducible_entropy:entropy(p),weight:wt,weighted_optimum:tilt,models:[model("flat_content",base),model("understate",conservative),model("overstate",overactive),model("truth",truth),model("weighted_truth",qjoint(tilt,h))]});
}
return {fixtures:{chain_rule:trials,max_error:maxerr,weighted_grid_comparisons:weightedTrials,strict_truth_distortion:properDiff},cases}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
