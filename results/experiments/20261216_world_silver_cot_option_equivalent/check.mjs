const f=[[167880,66111,23113,28344,9392],[179786,61069,22431,34313,11868]];
const b=[215675,62830,22215,37961,14379],delta=[24925,-4600,-894,7333,3580],a=b.map((v,i)=>v-delta[i]);
if(a[0]!==190750||a[3]!==30628||a[4]!==10799)throw Error("legacy control");
const v=([o,l,s,l2,s2])=>({managed:100*(l-s)/o,nonreportable:100*(l2-s2)/o});
const m={futures:f.map(v),combined:[a,b].map(v),oiGrowth:[100*(f[1][0]/f[0][0]-1),100*(b[0]/a[0]-1)]};
console.log(JSON.stringify(m,null,2));
