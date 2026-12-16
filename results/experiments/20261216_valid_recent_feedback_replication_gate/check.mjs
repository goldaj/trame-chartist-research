// node check.mjs directory_avec_fichiers_metrics
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
const keys={"H1 weights":["20261215_h1_prequential_outcome_amplitude_weights","cut",["equal","large","small"]],"D1 weights":["20261215_d1_prequential_outcome_amplitude_weights","twin",["equal","large","small"]],"H1 feedback":["20261216_valid_h1_decisive_feedback_clock","H1 weights",["count7","cal3","cal7"]],"D1 feedback":["20261216_valid_d1_decisive_feedback_clock","D1 weights",["count7","cal3","cal7"]],"D1 route":["20261216_d1_class_balanced_fresh_router","twin",["balanced","raw","brier"]]};
const shas={"D1 weights":"302d04c4e0a80f78cde620975f42eebd2f2bbac4","H1 feedback":"ca2334d17b4c384b5e790b13d6ea7b7bd3641224","H1 weights":"374fc10ac269fb88f60cd9b61d33cb463c1fa254","D1 feedback":"3216283f119f5b8b42a0e1c8667bd650ded37c35","D1 route":"6563946a2f749b51c1a3aadb80d4bdc562097f98"};
function audit(data){
 const edge=(x)=>x.ba??x.ba_pct, years=(m)=>m.years??m.months??m;
 const out={};
 for(const [k,[slug,ref,arms]] of Object.entries(keys)){
  for(const name of arms){
   const yearSet=[2020,2021].map(y=>{
    const yy=years(data[k])[y], m=(yy.scores??yy.arms)[name];
    const base=yy.scores?.[ref]??years(data[ref])[y].scores[k.startsWith("H1")?"cut":"twin"];
    if(yy.native!==undefined && Math.abs(yy.native-edge(base))>1e-10)throw Error("different baseline");
    if(yy.n!==(k.startsWith("H1")?8760:y===2020?366:365))throw Error("different cohort");
    return {gain:edge(m)-edge(base),corrects:(m.repair??m.repairs)-(m.harm??m.harms),brierGain:base.brier-m.brier};
   });
   out[k+"/"+name]={yearSet, retain:yearSet.every(r=>r.gain>1e-10&&r.brierGain>1e-10)};
  }
 }
 return out;
}
if(process.argv[2]){
 const d={};
 for(const [id,[slug]] of Object.entries(keys)){
  const b=Buffer.from(readFileSync(process.argv[2]+"/"+slug+".json","utf8").trimEnd()+"\n","utf8");
  const check=createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex");
  if(check!==shas[id])throw Error("checksum "+id);
  d[id]=JSON.parse(b);
 }
 console.log(JSON.stringify(audit(d),null,2));
}
