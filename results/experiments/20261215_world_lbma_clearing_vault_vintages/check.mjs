const feb=34996, initial=38859, revised=1143194*1000*31.1034768/1000000;
const pp=x=>100*(x/feb-1);
const days=(a,b)=>(Date.parse(b)-Date.parse(a))/86400000;
if(!(Math.abs(pp(revised)-1.6039206106389425)<1e-10&&days("2021-03-05","2021-04-01")===27))throw Error("fixture");
console.log(JSON.stringify({march_initial_t:initial,march_revised_t:revised,initial_growth_pct:pp(initial),revised_growth_pct:pp(revised),gap_between_feb_editions_days:27},null,2));
