const a=[[10817.1,15396.7],[10768.4,15386],[10743.1,15469.7],[10686.9,15564.8]],b=[[10759.1,15407.7],[10734.3,15472.3],[10668.4,15564.9],[10614.9,15633.4]];
const oldDates=['2020-05-27','2020-06-03','2020-06-10','2020-06-17'];
const newDates=['2020-06-03','2020-06-10','2020-06-17','2020-06-24'];
let hour=new Date('2020-07-02T16:15:00-04:00').toISOString();
if(hour!=='2020-07-02T20:15:00.000Z'||new Date(hour).getUTCDay()!==4)throw Error('clock');
const p=x=>100*x[0]/x[1];
const revisions=newDates.slice(0,3).map((w,i)=>{
 const j=oldDates.indexOf(w);if(j<0)throw Error('no matching week');
 return [w,p(b[i])-p(a[j])];
});
const total=p(b[3])-p(a[3]),newweek=p(b[3])-p(b[2]),rev=revisions[2][1];
if(Math.abs(total-newweek-rev)>1e-10||revisions.some(x=>x[1]>=0))throw Error('decomposition');
const out={hour,conservative_first_day:'2020-07-03T00:00:00Z',revisions,total,newweek,rev,fit:false};
if(typeof console!=='undefined')console.log(JSON.stringify(out));out;