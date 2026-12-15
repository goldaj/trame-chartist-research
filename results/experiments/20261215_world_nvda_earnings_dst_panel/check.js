// Run with Node.js. Primary timestamps for four 2021 NVIDIA earnings releases.
const entries=[
  ['2021-02-24','-05:00','16:22:27'],
  ['2021-05-26','-04:00','16:20:35'],
  ['2021-08-18','-04:00','16:21:07'],
  ['2021-11-17','-05:00','16:20:59']
];
const formatter=new Intl.DateTimeFormat('sv-SE',{
  timeZone:'America/New_York',year:'numeric',month:'2-digit',day:'2-digit',
  hour:'2-digit',minute:'2-digit',second:'2-digit',hourCycle:'h23'
});
const hour=3600000, date=ms=>new Date(ms).toISOString();
function audit(){
  return entries.map(([D,offset,A])=>{
    const published=Date.parse(D+'T16:20:00'+offset), accepted=Date.parse(D+'T'+A+offset),
      call=Date.parse(D+'T17:00:00'+offset), naive=Date.parse(D+'T16:20:00-05:00');
    if(formatter.format(new Date(published))!==D+' 16:20:00')throw Error('timezone offset');
    const guard=ms=>Math.ceil((ms+60000)/hour)*hour;
    return {D,wire:date(published),accept:date(accepted),call_planned:date(call),
      accept_minus_minute_label_sec:(accepted-published)/1000,
      UTC_hour_after_rounding:date(guard(published)),fixed_offset_utc_hour:date(guard(naive)),
      skipped_hours:(guard(naive)-guard(published))/hour};
  });
}
console.log(JSON.stringify(audit(),null,2));
