function run(){
 const uk=new Set(['01-01','04-02','04-05','05-03','05-31','08-30','12-27','12-28']);
 const ny=new Set(['01-01','01-18','02-15','04-02','05-31','07-05','09-06','11-25','12-24']);
 const short=new Set(['11-26']);
 const fmt=Object.fromEntries(['Europe/London','America/New_York'].map(timeZone=>[timeZone,new Intl.DateTimeFormat('en-GB',{timeZone,hour:'2-digit',hourCycle:'h23'})]));
 function hour(date,zone,h){const found=Array.from({length:24},(_,u)=>u).filter(u=>+fmt[zone].format(new Date(date+String(u).padStart(2,'0')+':00:00Z'))===h);if(found.length!==1)throw Error('clock');return found[0]}
 const hist=(obj,k)=>obj[k]=(obj[k]||0)+1;
 const out={joint:0,arca:0,lbma:0,delta:{},anchor:{},auction_utc:{},close_utc:{},short_session:null};
 for(let t=Date.UTC(2021,0,1,12);t<Date.UTC(2022,0,1);t+=86400000){
   const d=new Date(t); if(d.getUTCDay()===0||d.getUTCDay()===6)continue;
   const md=d.toISOString().slice(5,10),o=d.toISOString().slice(0,11);
   out.arca+=!ny.has(md);out.lbma+=!uk.has(md);if(ny.has(md)||uk.has(md))continue;
   const a=hour(o,'Europe/London',12), n=hour(o,'America/New_York',16), c=hour(o,'America/New_York',short.has(md)?13:16);
   out.joint++;hist(out.delta,c-a);hist(out.anchor,n-a);hist(out.auction_utc,a);hist(out.close_utc,c);
   if(short.has(md))out.short_session={md,auction:a,arca:c,nav_anchor:n};
 }
 if(hour('2021-01-08T','Europe/London',12)!==12||hour('2021-07-14T','Europe/London',12)!==11||hour('2021-03-19T','America/New_York',16)!==20||out.arca-out.joint!==5||out.short_session.arca!==18)throw Error('fixture');
 return out;
}

console.log(JSON.stringify(run(),null,2));
