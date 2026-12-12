const rows=[
 {day:"2021-12-13",total:[167651124300,55998706800],subtotal:[162652775200,51000357700],
  reported:3.19,competitive:[161209499000,49557081500],
  primary:[110495000000,17090665000],direct:[8525000000,858182500],indirect:[42189499000,31608234000]},
 {day:"2021-12-20",total:[146958798900,52810903900],subtotal:[145148202300,51000307300],
  reported:2.85,competitive:[143733803000,49585908000],
  primary:[111375000000,22147655000],direct:[7185000000,2364450000],indirect:[25173803000,25073803000]}];
for(const r of rows){
  if(r.competitive.some((v,i)=>v!==r.primary[i]+r.direct[i]+r.indirect[i]))throw Error("bad subtotal");
  const divide=(a,b)=>a/b, rate=a=>divide(a[1],a[0]), cover=a=>divide(a[0],a[1]);
  if(Math.round(100*cover(r.subtotal))/100!==r.reported)throw Error("wrong cover");
  console.log(JSON.stringify({day:r.day, publishedCover:r.reported, allInCover:cover(r.total),
       indirectFill:rate(r.indirect),indirectShare:divide(r.indirect[1],r.competitive[1]),
       dealerShare:divide(r.primary[1],r.competitive[1])}));
}
