'use strict';
const H=3600000;
function iso(t){return new Date(t).toISOString();}
function main(rows){
 return rows.map(({d,url,rounds})=>{
  const starts=["02:15","07:00"].map(x=>Date.parse(d+"T"+x+":00Z"));
  if(d<"2019-09-16"||d>="2022-01-01"||rounds.length!==2)throw Error('scope');
  const earliest=starts.map(x=>(Math.floor(x/H)+1)*H);
  const model=starts.map((s,i)=>[iso(s+(60+40*(rounds[i]-1))*1000),iso(s+(70+40*(rounds[i]-1))*1000)]);
  return {d,url,rounds,starts_utc:starts.map(iso),first_hour_strictly_after_start:earliest.map(iso),
   nominal_countdown_hypothesis_utc:model,public_historical_received_at:null};
 });
}
if(require.main===module){
 const fs=require('node:fs'),crypto=require('node:crypto'),raw=fs.readFileSync(process.argv[2]);
 if(crypto.createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex')!=="f8bd37c665c6bd5cbe1767eb1011b23b749172f4")throw Error('source pin');
 console.log(JSON.stringify(main(JSON.parse(raw.toString('utf8'))),null,2));
}
