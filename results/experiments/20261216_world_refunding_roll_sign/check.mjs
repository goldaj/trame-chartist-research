const dates=["2021-11-03T08:30:00-04:00","2021-11-03T14:00:00-04:00","2021-11-10T11:00:00-05:00","2021-11-18T13:00:00-05:00"].map(x=>new Date(x).toISOString());
const out={nov_nominal_vs_oct_reopening_billion:39-38,nov_nominal_vs_aug_new_billion:39-41,dec_reopening_vs_sep_billion:36-38,nov_tips_reopening_vs_sep_billion:14-14,treasury_vs_fomc_minutes:(Date.parse(dates[1])-Date.parse(dates[0]))/60000,scheduled_utc:dates};
if(out.nov_nominal_vs_oct_reopening_billion<=0||out.nov_nominal_vs_aug_new_billion>=0||out.treasury_vs_fomc_minutes!==330)throw Error("clock");
console.log(JSON.stringify(out,null,2));
