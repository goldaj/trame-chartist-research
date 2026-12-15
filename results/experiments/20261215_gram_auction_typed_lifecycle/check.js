const fs=require('node:fs');
const rd=(s)=>Date.parse(s+'T00:00:00Z'), H=3600000, day=24*H;
const fmt=new Intl.DateTimeFormat('en-CA',{timeZone:'America/New_York',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'});
function local(date,hhmm){
 const [h,m]=hhmm.split(':').map(Number);
 const V=[4,5].map(off=>rd(date)+H*(h+off)+60000*m).filter(t=>{
  const Q=Object.fromEntries(fmt.formatToParts(t).filter(x=>x.type!=='literal').map(x=>[x.type,x.value]));
  return date===Q.year+'-'+Q.month+'-'+Q.day&&hhmm===Q.hour+':'+Q.minute;
 });
 if(V.length!==1)throw Error('timezone ambiguous');
 return V[0];
}
function sum(M){
 const totals={midnight:{early:0,late:0,eventsEarly:0},at_close:{early:0,late:0,eventsEarly:0},fixed18:{early:0,late:0,eventsEarly:0}};
 const phases={announced_preclose_hours:0,closed_wait_hours:0,release_events:0};
 const ids=new Set(),origins=new Set();
 const annual=[rd('2021-01-01'),rd('2022-01-01')];
 for(const row of Object.values(M)){
  const a=row.fields,close=local(a.AuctionDate,a.CompetitiveClosingTime),declare=local(a.AuctionDate,a.ReleaseTime),
   first=(Math.floor(declare/H)+1)*H,known=rd(a.AnnouncementDate)+day;
  if(!(annual[0]<=known&&known<close&&close<declare&&declare<first&&first<annual[1]))throw Error('lifecycle');
  if(origins.has(first))throw Error('duplicate auction');
  ids.add(a.CUSIP);origins.add(first);phases.release_events++;
  phases.announced_preclose_hours+=(close-known)/H;phases.closed_wait_hours+=(first-close)/H;
  for(let [n,w] of Object.entries({midnight:rd(a.AuctionDate),at_close:close,fixed18:rd(a.AuctionDate)+18*H})){
   const t=totals[n];t.early+=Math.max(0,first-w)/H;t.late+=Math.max(0,w-first)/H;t.eventsEarly+=w<first;
  }
 }
 if(phases.release_events!==12)throw Error('archive');
 return {annual_origins:(annual[1]-annual[0])/H,ids:ids.size,phases,totals};
}

console.log(JSON.stringify(sum(JSON.parse(fs.readFileSync(process.argv[2]))),null,2));
