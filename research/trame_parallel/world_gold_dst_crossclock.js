function worldGoldCalendar() {
 const delta=new Map();const fmt=new Map();
 function offset(date,tz){
  if(!fmt.has(tz))fmt.set(tz,new Intl.DateTimeFormat("en",{timeZone:tz,timeZoneName:"longOffset"}));
  const tag=fmt.get(tz).formatToParts(new Date(date+"T16:00:00Z")).find(p=>p.type==="timeZoneName").value;
  return tag==="GMT"?0:(tag[3]==="-"?-1:1)*(parseInt(tag.slice(4,6))*60+parseInt(tag.slice(7,9)));
 }
 for(let ms=Date.UTC(2016,0,1);ms<Date.UTC(2022,0,1);ms+=86400000){
  const d=new Date(ms); if([0,6].includes(d.getUTCDay()))continue;
  const s=d.toISOString().slice(0,10), uk=offset(s,"Europe/London"),us=offset(s,"America/New_York");
  const pm=900-uk, open=570-us, close=960-us, minutes=pm-open;
  if(!delta.has(minutes)) delta.set(minutes,{count:0,years:{},utc:{},min_close_gap:999,max_close_gap:0});
  const j=delta.get(minutes),y=d.getUTCFullYear(),q=pm+":"+open;
  j.count++;j.years[y]=(j.years[y]??0)+1;j.utc[q]=(j.utc[q]??0)+1;
  j.min_close_gap=Math.min(j.min_close_gap,close-pm);j.max_close_gap=Math.max(j.max_close_gap,close-pm);
 }
 return Object.fromEntries([...delta].sort((a,b)=>a[0]-b[0]));
}
console.log(JSON.stringify(worldGoldCalendar(),null,2));