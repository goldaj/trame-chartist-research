// node budget.cjs metrics-diagnostic-figees.json
const x=JSON.parse(require('node:fs').readFileSync(process.argv[2],'utf8'));
const out={};
for(const [h,S] of Object.entries(x)){
 const base=S.reference,gain=.6-base; if(!(gain>0))throw Error('reference');
 out[h]={base,n:S.n,gain,minBudget:gain,support:{}};
 for(const [k,p] of Object.entries(S.cells.dissent)){
    const R=p.weighted_errors,C=p.weighted_correct,F=R+C;
    if(Math.abs(R/F-p.error_rate)>1e-10)throw Error('support');
    out[h].support[k]={F,R,C,chance:R/F,ceiling:base+R,arms:{}};
    for(const f of [.05,.10,.20]){
       const need=(f+gain)/2;
       const feasible=f<=F&&need<=Math.min(f,R);
       out[h].support[k].arms[f]={feasible,precision:need/f,neededGood:need,maxBad:f-need,
          randomExpected:base+f*(2*R/F-1),optimal:base+2*Math.min(R,f)-f};
    }
 }
}
console.log(JSON.stringify(out,null,2));
