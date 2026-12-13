const d=86400000;
const endET=Date.parse("2017-08-04T00:00:00-04:00");
const ts=s=>Date.parse(s+"T00:00:00Z");
const measures={stocks:"2017-07-28",futures:"2017-07-28",retail:"2017-07-31"};
const metrics={release_day:"2017-08-03",age_days_at_release:Object.fromEntries(Object.entries(measures).map(([k,v])=>[k,(ts("2017-08-03")-ts(v))/d])),
latest_reference_gap_days:(ts(measures.retail)-ts(measures.stocks))/d,
conservative_availableUTC:new Date(endET).toISOString(),
first_d1_origin_utc:new Date(Math.ceil(endET/d)*d).toISOString(),
earlier_wpsr_identified_but_not_qualified:true}; console.log(JSON.stringify(metrics,null,2));
