const waits=[0,4,8,9,Infinity];
const cases=[true,false].flatMap(a=>["open","closed","unknown"].flatMap(b=>waits.map(lag=>({a,b,lag}))));
function word(r,s,adaptive,visible=Infinity) {
  const bExpected=s.b!=="closed";
  const aIn=s.a&&r<=visible;
  const bIn=bExpected&&s.lag<=8&&r+s.lag<=visible;
  const end=adaptive?r+Math.max(aIn?0:1,!bExpected?0:bIn?s.lag:8):r+8;
  const a=aIn?"seen":"missing";
  const b=!bExpected?"closed":bIn?"seen":s.b==="unknown"?"unknown":"missing";
  return {end,signature:[a,b,s.b].join("/")};
}
let schedules=0,origins=0,quicker=0,totalGain=0,overlap=0,invariant=0,closedOrigins=0,closedGain=0;
for(const a of cases)for(const b of cases)for(const c of cases){
 schedules++;
 const s=[a,b,c];
 for(let i=0;i<3;i++){
  const r=i*5;
  const w=word(r,s[i],true), f=word(r,s[i],false);
  if(w.signature!==f.signature||w.end>f.end)throw Error("different signature or later closure");
  const prefix=word(r,s[i],true,w.end);
  if(JSON.stringify(prefix)!==JSON.stringify(w))throw Error("prefix leakage");
  const laterFailure=(w.end+1<r+s[i].lag)?{...s[i],lag:Infinity}:s[i];
  if(JSON.stringify(word(r,laterFailure,true))!==JSON.stringify(w))throw Error("late rewrite");
  if(i<2&&w.end>r+5)overlap++;
  origins++;invariant++;
  const gain=f.end-w.end;if(gain>0)quicker++;
  totalGain+=gain;
  if(s[i].b==="closed"){closedOrigins++;closedGain+=gain;}
 }
}
console.log(JSON.stringify({schedules,origins,quicker,totalGain,closedOrigins,closedGain,invariant,overlap},null,2));
