// Run with Node.js. Date pairs: https://www.newyorkfed.org/regional-economy/calendar
const dates=[[15,19],[16,17],[15,16],[15,16],[17,18],[15,16],
 [15,16],[16,17],[15,16],[15,18],[15,16],[15,16]];
const windows=dates.map(([a,b],i)=>{
 // The clock offset is unchanged inside each of these twelve short intervals.
 const utcHour=(i===0||i===1||i>=10)?5:4;
 const min=(Date.UTC(2021,i,a+1,utcHour));
 const max=(Date.UTC(2021,i,b+1,utcHour));
 return {month:i+1,dayGap:b-a,hourOrigins:(max-min)/3600000};
});
const out={windows,
 dayGaps:windows.reduce((a,x)=>a+x.dayGap,0),
 hourOrigins:windows.reduce((a,x)=>a+x.hourOrigins,0),
 industryChange:31.9-30.9,servicesChange:14.4-15.9};
if(out.dayGaps!==17||out.hourOrigins!==408||out.industryChange<=0||out.servicesChange>=0)throw Error('fixture');
console.log(JSON.stringify(out,null,2));
