// Node.js; arguments are the published H1 and J1 metrics.json.
const fs=require("node:fs"),hash=require("node:crypto");
const pins=["35a18d86fabe46ef80572d1a7034b12955795109","98ea7aeac874e4c3917c7fd5f390966c869683af"];
const combo={};
for(const [i,h] of ['H1','J1'].entries()){
 const raw=fs.readFileSync(process.argv[i+2]);
 if(hash.createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex')!==pins[i])throw Error('wrong blob');
 const data=JSON.parse(raw);
 combo[h]={};
 for(const [year,v] of Object.entries(data)){
  const modes=v.scenarios, names=Object.keys(i?modes.nominal:modes.nominal.grammars);
  combo[h][year]={n:v.coverage.scored,grammars:{}};
  for(const name of names){
   const get=(k,s)=>i?modes[k][name].scores[s]:modes[k].grammars[name][s];
   const F=get('nominal','frozen'),L=get('nominal','decaying'),B=get('both','frozen'),C=get('both','decaying'),W=get('weights','decaying');
   const d=(key,m=1)=>{
    const total=m*(C[key]-L[key]), frozen=m*(B[key]-F[key]);
    const adaptation=m*((C[key]-B[key])-(L[key]-F[key]));
    if(Math.abs(total-frozen-adaptation)>1e-12)throw Error('identity');
    return {total,frozen,adaptation,weightsOnly:m*(W[key]-L[key])};
   };
   combo[h][year].grammars[name]={top1:d('top1',100),ll:d('logloss'),sign:d('sign_logloss'),amp:d('amplitude_logloss_conditional')};
  }
 }
}
console.log(JSON.stringify(combo,null,2));
