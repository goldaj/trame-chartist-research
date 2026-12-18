// Node: 2020/21 prices not used; enumerate civil dates of NYSE planned cash sessions.
const holidays={
2020:['01-01','01-20','02-17','04-10','05-25','07-03','09-07','11-26','12-25'],
2021:['01-01','01-18','02-15','04-02','05-31','07-05','09-06','11-25','12-24']
};
const early={
2020:['11-27','12-24'],
2021:['11-26']
};
const result={};
for(const year of [2020,2021]){
 let n=0,weekend=0,full=0,short=0,removed=0;
 for(let t=Date.UTC(year,0,1);t<Date.UTC(year+1,0,1);t+=86400000){
  let x=new Date(t),md=x.toISOString().slice(5,10),dow=x.getUTCDay();n++;
  if(!dow||dow===6){weekend++;removed+=390;continue;}
  if(holidays[year].includes(md)){full++;removed+=390;continue;}
  if(early[year].includes(md)){short++;removed+=180;}
 }
 result[year]={n,weekend,full,short,removed,open:n-weekend-full,affected:weekend+full+short};
}
console.log(JSON.stringify(result,null,2));