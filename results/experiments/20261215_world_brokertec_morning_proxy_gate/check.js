'use strict';
const h=3600000;
const f=new Intl.DateTimeFormat("en-CA",{timeZone:"America/New_York",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",hourCycle:"h23"});
function ny(date,m){
 const z=Date.parse(date+"T"+m+":00Z"), a=[z+4*h,z+5*h].filter(t=>{
  const r=Object.fromEntries(f.formatToParts(t).map(x=>[x.type,x.value]));
  return date===r.year+"-"+r.month+"-"+r.day&&m===r.hour+":"+r.minute;
 });
 if(a.length!==1)throw Error('clock');return a[0];
}
function main(files){
 const result={total:0,after_method:0,after_yield_futures_launch:0,post_method_fixed_utc_mismatch:0,post_futures_fixed_utc_mismatch:0,post_method_new_issue_months:0,post_futures_new_issue_months:0,libel_publication_before_auction_both:0};
 for(const x of Object.values(files)){
  const q=x.fields;const d=q.AuctionDate;const day=Number(d.slice(5,7));
  const now=ny(d,"11:15"),fixed=Date.parse(d+"T16:15:00Z");
  const stop=ny(d,q.CompetitiveClosingTime);
  const a=Math.ceil(now/h)!==Math.ceil(fixed/h);
  if(now<stop&&fixed<stop)result.libel_publication_before_auction_both++;
  if(d>="2021-05-18"){result.after_method++;result.post_method_fixed_utc_mismatch+=Number(a);result.post_method_new_issue_months+=Number([2,5,8,11].includes(day));}
  if(d>="2021-08-16"){result.after_yield_futures_launch++;result.post_futures_fixed_utc_mismatch+=Number(a);result.post_futures_new_issue_months+=Number([2,5,8,11].includes(day));}
  result.total++;
 }
 return result;
}
if(require.main===module){
 const fs=require('node:fs'),crypto=require('node:crypto'),raw=fs.readFileSync(process.argv[2]);
 if(crypto.createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex')!=="eb271b2d98a362b2dc926fca1e9a49cea618aed3")throw Error('index pin');
 console.log(JSON.stringify(main(JSON.parse(raw.toString('utf8'))),null,2));
}
