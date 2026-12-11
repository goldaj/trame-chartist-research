const record={archive:"2016-06-29",released:"2016-06-30",weekEnding:"2016-06-30",archiveRates:[348,278,270],releaseRates:[348,278,270],prev:[356,283,274]};
function same(x,y){return JSON.stringify(x)===JSON.stringify(y);}
function gate(d){return Date.parse(d)+30*3600000;}
function audit(){if(!same(record.archiveRates,record.releaseRates))throw Error("different record");
let old=gate(record.archive), real=gate(record.released), n=0;
for(let t=old-86400000;t<=real+86400000;t+=3600000)n+=+(t>=old&&t<real);
const ffiec=[{date:"2017-03-30",source:"Freddie Mac furnished",publishedPMMS:false},{date:"2017-04-06",source:"CFPB research",publishedPMMS:false}];
return {...record,naiveGate:new Date(old).toISOString(),conservativeGate:new Date(real).toISOString(),hourlyOriginsShifted:n,deltaBP:record.releaseRates.map((v,i)=>v-record.prev[i]),ffiec};}
console.log(JSON.stringify(audit(),null,2));
