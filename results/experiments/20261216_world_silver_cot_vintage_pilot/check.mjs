const a=[167880,66111,23113,28344,9392],b=[179786,61069,22431,34313,11868];
const expected=[11906,-5042,-682,5969,2476];
if(b.some((v,i)=>v-a[i]!==expected[i]))throw Error("rows disagree with weekly delta");
const ratio=([o,l,s,l2,s2])=>({managed:100*(l-s)/o,nonreportable:100*(l2-s2)/o});
const m={first:ratio(a),second:ratio(b),openInterestChange:100*(b[0]/a[0]-1)};
console.log(JSON.stringify(m,null,2));
