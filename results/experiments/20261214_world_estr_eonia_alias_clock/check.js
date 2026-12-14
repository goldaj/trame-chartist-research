const rows=[
 {series:'EONIA ancien',obs:'2019-09-30',day:'2019-09-30',minutes:19*60},
 {series:'€STR standard',obs:'2019-10-01',day:'2019-10-02',minutes:8*60},
 {series:'€STR republication (hypothétique)',obs:'2019-10-01',day:'2019-10-02',minutes:9*60},
 {series:'EONIA recalibré',obs:'2019-10-01',day:'2019-10-02',minutes:9*60+15}
];
for(const r of rows)r.first_whole_local_hour=Math.ceil(r.minutes/60);
const timing={same_observation_gap_minutes:rows[3].minutes-rows[1].minutes,
 whole_hour_head_start:rows[3].first_whole_local_hour-rows[1].first_whole_local_hour,
 old_rule_early_minutes:24*60+rows[3].minutes-rows[0].minutes};
if(timing.same_observation_gap_minutes!==75||timing.whole_hour_head_start!==2)throw Error('clock');
console.log(JSON.stringify({rows,timing},null,2));