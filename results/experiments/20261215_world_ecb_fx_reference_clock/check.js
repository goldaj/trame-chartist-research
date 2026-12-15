function run() {
 const day=86400000;
 const easter=(y)=>{
   const a=y%19,b=Math.floor(y/100),c=y%100,d=b>>2,e=b%4,f=Math.floor((b+8)/25),g=Math.floor((b-f+1)/3);
   const h=(19*a+b-d-g+15)%30,i=c>>2,k=c%4,l=(32+2*e+2*i-h-k)%7,m=Math.floor((a+11*h+22*l)/451);
   const v=h+l-7*m+114; return Date.UTC(y,Math.floor(v/31)-1,v%31+1);
 };
 const clock=new Intl.DateTimeFormat("en-GB",{timeZone:"Europe/Paris",hour:"2-digit",hourCycle:"h23"});
 const out={days:0,nominal_before:0,exact_nominal_boundary:0,utc_midnight_control:0,by_offset:{},first_day:null,last_day:null};
 for(let t=Date.UTC(2016,6,1);t<Date.UTC(2022,0,1);t+=day){
   const dt=new Date(t),key=dt.toISOString().slice(0,10);
   if([0,6].includes(dt.getUTCDay())||["01-01","05-01","12-25","12-26"].includes(key.slice(5)))continue;
   const eas=easter(dt.getUTCFullYear());
   if(t===eas-2*day||t===eas+day)continue;
   const offset=Number(clock.format(t+12*3600000))-12;
   const old=14.5-offset,nou=16-offset,early=[];
   if(![1,2].includes(offset))throw Error("unexpected offset");
   out.days++;
   for(let h=0;h<24;h++){
      if(h>=old && h<nou){out.nominal_before++;early.push(h);}
      if(h>=old && h===nou)out.exact_nominal_boundary++;
   }
   out.utc_midnight_control+=Number(nou>=24 || old>=24);
   out.by_offset[offset]??={days:0,early,nominal:new Date(t+nou*3600000).getUTCHours()};
   out.by_offset[offset].days++;
   out.first_day??=key;out.last_day=key;
 }
 if(out.days!==out.exact_nominal_boundary||out.days!==out.nominal_before||out.utc_midnight_control!==0)throw Error("unexpected contrast");
 return out;
}
console.log(JSON.stringify(run(),null,2));
