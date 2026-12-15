const utc=(h,m=0)=>((h-8+24)%24)*60+m;
const c=utc(9,15),am=utc(10,15),pm=utc(15);
if(c!==75||am!==135||pm!==420)throw Error("clock");
const strictlyBefore=(a,b)=>a<b;
if(strictlyBefore(utc(15),pm)||!strictlyBefore(utc(14),pm))throw Error("tie");
console.log(JSON.stringify({parityToAm:am-c,parityToPm:pm-c,parityFirstHour:Math.floor(c/60+1),spot14CandidateLead:pm-utc(14),spot15CandidateLead:pm-utc(15)}));
