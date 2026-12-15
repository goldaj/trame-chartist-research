// Run with Node.js. Primary SIA tables, USD billions.
// Americas, Europe, Japan, China, Asia-Pacific/Other, world.
const data=[
  ['2021-07-31','2021-09-03',[9.77,3.84,3.62,15.85,12.37,45.44],null],
  ['2021-08-31','2021-10-04',[10.30,3.92,3.75,16.46,12.75,47.18],[9.82,3.86,3.63,15.92,12.43,45.66]],
  ['2021-09-30','2021-11-01',[10.70,4.01,3.82,16.72,13.02,48.28],[10.30,3.93,3.75,16.48,12.78,47.24]],
  ['2021-10-31','2021-12-02',[10.98,4.12,3.86,16.77,13.05,48.79],[10.70,4.01,3.82,16.72,13.02,48.28]]
];
const d=(a,b)=>Math.round(100*(a-b))/100, pct=(a,b)=>100*(a/b-1);
function audit(){
  return data.map(([label,issued,now,last],i)=>{
    const lag=(Date.parse(issued)-Date.parse(label))/86400000;
    if(!last)return {label,issued,lag,current:now[5]};
    const old=data[i-1][2], changes=last.map((v,k)=>d(v,old[k]));
    const same=pct(now[5],last[5]), mixed=pct(now[5],old[5]);
    return {label,issued,lag,current:now[5],previous:old[5],previous_republished:last[5],changes,
      repr_pct:pct(last[5],old[5]),same_issue_ratio:same,mixed_ratio:mixed,mixed_bias_pp:mixed-same};
  });
}
console.log(JSON.stringify(audit(),null,2));
