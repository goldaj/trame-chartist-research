const d=(date,clock)=>Date.parse(date+'T'+clock+':00Z');
const rows=[['2020-12-24','2020-12-28'],['2021-12-24','2021-12-27'],['2021-12-24','2021-12-28']];
console.log(JSON.stringify(Object.fromEntries(rows.map(([prior,now])=>[now,{lastLbmAmScheduledUtc:prior+'T10:30:00Z',arcaCloseUtc:now+'T21:00:00Z',clockSeparationHours:(d(now,'21:00')-d(prior,'10:30'))/3600000,lbmaNewAmOrPm:false}]))));