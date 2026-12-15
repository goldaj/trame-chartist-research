// Run with Node.js. Primary timestamps on 2021 US Eastern Standard Time.
const z=s=>Date.parse(s),h=3600000;
const f={
  wire_minute:'2021-11-17T16:20:00-05:00',
  edgar_8k_accepted:'2021-11-17T16:20:59-05:00',
  call_planned:'2021-11-17T17:00:00-05:00',
  regular_close_convention:'2021-11-17T16:00:00-05:00',
  edgar_10q_accepted:'2021-11-19T21:16:20-05:00',
  edgar_10q_opening_floor:'2021-11-22T06:00:00-05:00'
};
const published={issuer_release:7103,form_10q:7103};
if(published.issuer_release!==published.form_10q)throw Error('revenue mismatch');
const f8=z(f.edgar_8k_accepted), fw=z(f.wire_minute),f10=z(f.edgar_10q_accepted), floor=z(f.edgar_10q_opening_floor);
const out={utc:Object.fromEntries(Object.entries(f).map(([k,v])=>[k,new Date(z(v)).toISOString()])),
  period_to_wire_calendar_days:(Date.UTC(2021,10,17)-Date.UTC(2021,9,31))/86400000,
  wire_minute_to_close_min:(fw-z(f.regular_close_convention))/60000,
  wire_minute_to_call_planned_min:(z(f.call_planned)-fw)/60000,
  edgar_8k_vs_wire_minute_second_label_gap:(f8-fw)/1000,
  edgar_10q_start_lower_bound_gap_seconds:(floor-f10)/1000,
  hourly_origins_in_between:Math.ceil(floor/h)-Math.ceil(f10/h),gaap_revenue_usd_millions:published};
console.log(JSON.stringify(out,null,2));
