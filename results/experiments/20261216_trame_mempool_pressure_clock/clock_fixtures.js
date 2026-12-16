// Offline, synthetic-only admission guard for archived minute snapshots.
const reserve=1640995200;
function qualify(origins,rows){
 for(const [i,r] of rows.entries()){
  if(!Number.isInteger(r.capture)||r.capture>=reserve||r.capture%60!==0||(i&&rows[i-1].capture>=r.capture))throw Error('capture clock');
  if(r.receipt!==null&&(!Number.isInteger(r.receipt)||r.receipt<r.capture||r.receipt>=reserve))throw Error('receipt clock');
 }
 return origins.map(o=>{
  if(!Number.isInteger(o)||o>=reserve)throw Error('origin clock');
  // Two consecutive archived minute rows, both independently visible by the origin.
  const a=rows.filter(r=>r.capture<=o-120).slice(-2);
  if(a.length!==2||a[1].capture-a[0].capture!==60||o-a[1].capture>240)return null;
  if(a.some(r=>r.step!==60||r.receipt===null||r.receipt>o||r.vintage!==a[0].vintage))return null;
  return a.map(r=>r.capture);
 });
}
const O=1609459200, a={capture:O-180,receipt:O-160,step:60,vintage:"v1"},b={...a,capture:O-120,receipt:O-107};
const cases=[
 ["clean",[a,b],[[O-180,O-120]]],
 ["time inferred",[a,{...b,receipt:null}],[null]],
 ["published late",[a,{...b,receipt:O+2}],[null]],
 ["stale",[{...a,capture:O-360},{...b,capture:O-300}],[null]],
 ["sampling gap",[{...a,capture:O-240},b],[null]],
 ["resolution",[a,{...b,step:600}],[null]],
 ["vintage",[a,{...b,vintage:"v2"}],[null]]
];
for(const [name,input,exp] of cases)if(JSON.stringify(qualify([O],input))!==JSON.stringify(exp))throw Error(name);
for(const [name,input,origin] of [["reserve row",[a,b,{...b,capture:reserve,receipt:null}],O],["reserve origin",[a,b],reserve],["duplicate",[a,a],O],["negative lag",[a,{...b,receipt:b.capture-1}],O]]){
 let threw=false;try{qualify([origin],input);}catch(_){threw=true;}if(!threw)throw Error(name);
}
console.log("11 synthetic clock fixtures passed; no actual observations loaded");
