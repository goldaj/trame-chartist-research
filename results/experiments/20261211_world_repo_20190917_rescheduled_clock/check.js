const epoch=x=>Date.parse('2019-09-17T'+x+':00-04:00');
const hourAfter=x=>new Date(Math.ceil((epoch(x)+60_000)/3_600_000)*3_600_000).toISOString();
console.log(JSON.stringify({delayMinutes:(epoch('10:10')-epoch('09:45'))/60_000,nominalHour:hourAfter('09:45'),actualLowerBoundHour:hourAfter('10:10'),percentOfCapApprox:100*53/75},null,2));