// WORLD: separate the metadata, inaccessible backcast, and operational edition.
const ts=x=>Date.parse(x), hr=3600000, day=24*hr;
const items=[
 {kind:'old_vintage',day:'2016-10-05',usable:true},
 {kind:'announcement_only',day:'2016-10-11',usable:true},
 {kind:'backcast_payload',day:'2016-10-11',usable:false},
 {kind:'first_new_vintage',day:'2016-10-13',usable:true}
];
const iso=t=>new Date(t).toISOString();
const gate=x=>ts(x.day)+day+6*hr;
const daily=x=>Math.floor(gate(x)/day)*day+day;
function asof(t,conservative){
    return items.filter(x=>x.usable&&(conservative?daily(x):gate(x))<=t).map(x=>x.kind);
}
function audit(){
    const probes=['2016-10-12T00:00:00Z','2016-10-12T06:00:00Z','2016-10-13T00:00:00Z','2016-10-14T06:00:00Z','2016-10-15T00:00:00Z'];
    const check=probes.map(x=>[x,asof(ts(x),false),asof(ts(x),true)]);
    if(check[0][1].includes('announcement_only')||!check[1][1].includes('announcement_only')||
       check[1][2].includes('announcement_only')||!check[2][2].includes('announcement_only')||
       check[3][2].includes('first_new_vintage')||!check[4][2].includes('first_new_vintage')||
       check.some(x=>x.slice(1).flat().includes('backcast_payload')))throw Error('clock failed');
    return {official:{announcement:'https://www.eia.gov/todayinenergy/detail.php?id=28292',backcast_link_current_redirect:'https://www.eia.gov/petroleum/supply/weekly/testsite.php',new_vintage:'https://www.eia.gov/petroleum/supply/weekly/archive/2016/2016_10_13/pdf/table1.pdf'},
      archived_backcast_payload_verified:false,clock:items.map(x=>({...x,earliest_hour_if_verified:iso(gate(x)),first_daily_if_verified:iso(daily(x))})),check};
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));
