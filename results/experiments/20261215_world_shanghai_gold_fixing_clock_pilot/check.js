'use strict';
const f=new Intl.DateTimeFormat("en-CA",{timeZone:"Europe/London",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",hourCycle:"h23"});
const H=3600000;
const dates=[["2021-10-19","https://www.sge.com.cn/sjzx/shjzjhq/10002002",[2,2],true],
 ["2021-12-16","https://www.sge.com.cn/h5_sjzx/wzxq/10002289?topic=shjzjhq",[2,1],false]];
function london(d,x){
 const z=Date.parse(d+"T"+x+":00Z");
 const hit=[z,z-H].filter(t=>{const p=Object.fromEntries(f.formatToParts(t).map(k=>[k.type,k.value]));return p.year+"-"+p.month+"-"+p.day===d&&p.hour+":"+p.minute===x;});
 if(hit.length!==1)throw Error('clock');return hit[0];
}
function main(){
 const z=m=>new Date(m).toISOString();
 return dates.map(([d,url,rounds,bad_header])=>{
  const next=z(Date.parse(d+"T00:00:00Z")+24*H).slice(0,10);
  const c=[Date.parse(d+"T02:15:00Z"),Date.parse(d+"T06:15:00Z")];
  return {d,url,rounds,bad_header,shanghai_start_utc:c.map(z),nominal_first_hour_bound:c.map(v=>z(Math.ceil(v/H)*H)),
    london_auction_start_utc:["10:30","15:00"].map(x=>z(london(d,x))),public_london_delayed_until:z(london(next,"00:00")),
    historical_shanghai_result_received_at:null};
 });
}

console.log(JSON.stringify(main(),null,2));
