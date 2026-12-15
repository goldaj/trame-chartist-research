const editions=[
['2021-03-05', [['2020-11','r',3.9,-.6,5.2],['2020-12','r',2.5,-3.4,4.4],['2021-01','p',-.4,-12.2,3.2]]],
['2021-04-07', [['2020-12','r',2.6,-3.2,4.4],['2021-01','r',0,-10.6,3.3],['2021-02','p',7.9,10.1,7.3]]],
['2021-05-07', [['2021-01','r',.5,-10.6,3.8],['2021-02','r',7.5,10,6.7],['2021-03','p',7.4,7.9,7.2]]],
['2021-06-07', [['2021-02','r',5.2,3.8,5.6],['2021-03','r',5.3,1.7,6.4],['2021-04','p',5.3,-2.4,7.6]]],
['2021-07-08', [['2021-03','r',5.5,1.8,6.6],['2021-04','r',5.7,-1.2,7.7],['2021-05','p',10,11.4,9.5]]],
['2021-08-06', [['2021-04','r',5.4,-1.4,7.4],['2021-05','r',10.4,11.3,10.1],['2021-06','p',10.6,22,7.2]]],
['2021-09-08', [['2021-05','r',9.9,11.6,9.4],['2021-06','r',10.6,22.3,7.2],['2021-07','p',4.7,6.7,4.1]]],
['2021-10-07', [['2021-06','r',10.7,22.4,7.3],['2021-07','r',4.8,7,4.1],['2021-08','p',4,3.6,4.1]]],
['2021-11-05', [['2021-07','r',4.6,6.8,4],['2021-08','r',3.8,3.4,4],['2021-09','p',8.3,11.8,7.2]]],
['2021-12-07', [['2021-08','r',3.7,3.8,3.7],['2021-09','r',7.7,11.7,6.5],['2021-10','p',4.6,7.8,3.7]]],
];
const ny=new Intl.DateTimeFormat("en-US",{timeZone:"America/New_York",hour:"2-digit",hourCycle:"h23"});
const ONE=3600000, DAY=24*ONE, output={}, byMonth={};
const tenths=x=>Math.round(x*10);
function ok(x){if(!x)throw Error('assertion failed')}
function sign(x){return Math.sign(x)}
for(const [d,cols] of editions){
 const start=Date.parse(d+"T00:00:00Z");
 const scheduled=[19,20].filter(h=>ny.format(new Date(start+h*ONE))==='15');
 ok(scheduled.length===1 && cols.map(k=>k[1]).join('')==='rrp');
 const x=cols[2],m=x[0], prev=cols[1];
 const ix=cols.map(k=>Number(k[0].slice(0,4))*12+Number(k[0].slice(5)));
 ok(ix[1]===ix[0]+1 && ix[2]===ix[1]+1 && !(m in byMonth));
 const a=byMonth[prev[0]];
 for(const k of cols.slice(0,2))if(k[0] in byMonth)
   byMonth[k[0]].revisions.push({release:d,total:k[2],spread:(tenths(k[3])-tenths(k[4]))/10});
 byMonth[m]={release:d,total:x[2],spread:(tenths(x[3])-tenths(x[4]))/10,revisions:[]};
 const stamp=start+scheduled[0]*ONE;
 const period=new Date(m+"-01T00:00:00Z");period.setUTCMonth(period.getUTCMonth()+1);
 output[d]={source:'https://www.federalreserve.gov/releases/g19/'+d.replaceAll('-','')+'/g19.pdf',
   monthly:cols,scheduled_utc:new Date(stamp).toISOString(),safe_H1:new Date(stamp+ONE).toISOString(),
   safe_D1:new Date(start+DAY).toISOString(),period_end_lag_days:(start-period.getTime())/DAY+1,
   acceleration_same_edition:sign(tenths(x[2])-tenths(prev[2])),
   acceleration_vs_prior_first:a?sign(tenths(x[2])-tenths(a.total)):null};
}
ok(Object.keys(byMonth).join()===Array.from({length:10},(_,i)=>'2021-'+String(i+1).padStart(2,'0')).join());
ok(Object.values(output).map(x=>x.scheduled_utc.slice(11,13)).join()==='20,19,19,19,19,19,19,19,19,20');
const entries=Object.entries(byMonth);
const summary={strict_spread_inversions:entries.filter(([_,v])=>v.revisions.some(r=>r.spread*v.spread<0)).map(([m])=>m),
 total_strict_inversions:entries.filter(([_,v])=>v.revisions.some(r=>r.total*v.total<0)).map(([m])=>m),
 total_reaches_zero:entries.filter(([_,v])=>v.total!==0 && v.revisions.some(r=>r.total===0)).map(([m])=>m),
 revisions_seen:entries.filter(([_,v])=>v.revisions.length>0).length,
 acceleration_diff:Object.entries(output).filter(([_,v])=>v.acceleration_vs_prior_first!==null && v.acceleration_vs_prior_first!==v.acceleration_same_edition).map(([m])=>m)};
const result={summary,editions:output,months:byMonth};
console.log(JSON.stringify(result,null,2));
