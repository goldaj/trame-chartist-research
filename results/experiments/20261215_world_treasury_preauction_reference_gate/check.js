'use strict';
function ok(c){if(!c)throw Error('assertion')}
const TZ=new Intl.DateTimeFormat("en-CA",{timeZone:"America/New_York",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",hourCycle:"h23"});
const M=60_000,H=60*M,D=24*H;
function local(d,m){
 const base=Date.parse(d+"T"+m+":00Z");
 const hit=[4,5].map(x=>base+x*H).filter(x=>{
   const f=Object.fromEntries(TZ.formatToParts(x).map(z=>[z.type,z.value]));
   return d===f.year+"-"+f.month+"-"+f.day && m===f.hour+":"+f.minute;
 });
 ok(hit.length===1);return hit[0];
}
function main(files){
 const result={events:0,mins_release_to_observation:[],mins_release_to_usual_publication:[],h1_leaks_if_used_at_auction_hour_inclusive_usual_publication:0,h1_leaks_if_used_at_auction_hour_strict_after_usual_publication:0,d1_same_auction_date_origin_early:0,d1_next_midnight_before_usual_publication:0,next_midnight_lag_minutes:[]};
 const seen=new Set(), before=new Set(),after=new Set(),night=new Set();
 for(const x of files){
  const q=x.fields;const d=q.AuctionDate;ok(!seen.has(d));seen.add(d);
  const mid=Date.parse(d+"T00:00:00Z");
  const release=local(d,q.ReleaseTime),obs=local(d,"15:30"),pub=local(d,"18:00");
  ok(local(d,q.CompetitiveClosingTime)<release && release<obs && obs<pub);
  const ceil=(x)=>Math.ceil(x/H)*H, strict=(x)=>(Math.floor(x/H)+1)*H;
  before.add((obs-release)/M);after.add((pub-release)/M);night.add((mid+D-pub)/M);
  result.h1_leaks_if_used_at_auction_hour_inclusive_usual_publication+=(ceil(pub)-strict(release))/H;
  result.h1_leaks_if_used_at_auction_hour_strict_after_usual_publication+=(strict(pub)-strict(release))/H;
  result.d1_same_auction_date_origin_early+=Number(mid<pub);
  result.d1_next_midnight_before_usual_publication+=Number(mid+D<pub);
  result.events++;
 }
 ok(result.events===24);
 result.mins_release_to_observation=[...before].sort();
 result.mins_release_to_usual_publication=[...after].sort();
 result.next_midnight_lag_minutes=[...night].sort((a,b)=>a-b);
 return result;
}
if(require.main===module){
 const fs=require('node:fs'),crypto=require('node:crypto');
 const expected=["f201c8d202054f5c10371c560f6dc58501aa0d0a","eb271b2d98a362b2dc926fca1e9a49cea618aed3"];
 const [y0,y1]=process.argv.slice(2).map((p,i)=>{
  const raw=fs.readFileSync(p);
  ok(crypto.createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex')===expected[i]);
  return JSON.parse(raw);
 });
 console.log(JSON.stringify(main([...Object.values(y0.verified),...Object.values(y1)]),null,2));
}
