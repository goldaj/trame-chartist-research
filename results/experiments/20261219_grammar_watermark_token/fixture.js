// Run with node fixture.js, or any ES2020 engine.
function build(now, slot, log) {
  const relevant=log.filter(e=>e.receipt<=now && e.slot===slot && e.slot<=now);
  let latest=null;
  for (const e of relevant) {
    if (e.kind==="value" && (latest===null || e.receipt>latest.receipt)) latest=e;
  }
  if (latest) return ["observé",latest.value];
  return relevant.some(e=>e.kind==="sealed-empty")
    ? ["absent_certifié",null] : ["inconnu",null];
}
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error("fixture mismatch")};
let comparisons=0;
for(const now of [1,2,3]) for(const value of [-1,0,1]) for(const kind of ["value","sealed-empty","late"]){
  const events=[{kind:kind==="late"?"value":kind,slot:1,receipt:kind==="late"?now+1:now,value}];
  const expected=kind==="late"?["inconnu",null]:kind==="value"?["observé",value]:["absent_certifié",null];
  eq(build(now,1,events),expected);
  eq(build(now,1,events.filter(e=>e.receipt<=now)),expected);
  eq(build(now,1,[...events,{kind:"value",slot:1,receipt:now+2,value:2}]),expected);
  comparisons+=3;
}
const revised=[{kind:"value",slot:1,receipt:1,value:0},{kind:"value",slot:1,receipt:3,value:1}];
eq(build(2,1,revised),["observé",0]); eq(build(3,1,revised),["observé",1]);
eq(build(1,2,[{kind:"value",slot:2,receipt:1,value:1}]),["inconnu",null]);
const variants=[["observé",0],["absent_certifié",null],["inconnu",null]];
eq(new Set(variants.map(x=>JSON.stringify(x))).size,3);
eq(new Set(variants.map(x=>x[1]??0)).size,1);
eq(new Set(variants.map(x=>x[0]==="observé")).size,2);
comparisons+=6;
console.log(JSON.stringify({cases:27,comparisons,states:3,zero_fill_states_at_zero:1,binary_mask_states:2}));