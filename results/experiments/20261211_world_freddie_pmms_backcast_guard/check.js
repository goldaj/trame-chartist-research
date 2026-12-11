const o={cut:"2022-11-17",retro_begin:"2005-01-01",old_example_gate:"2020-12-10T16:00:00Z",noonETDate:"2020-12-10T17:00:00Z",mean_abs_label_unknown:0.066,sigma_difference:0.074};
function accept(observed, available, version){return observed<"2022-01-01"&&Date.parse(available)<Date.parse("2022-01-01")&&version==="original-survey";}
function audit(){return {old_publication:accept("2020-12-10",o.old_example_gate,"original-survey"),retrospective_same_observation:accept("2020-12-10",o.cut,"loan-applications-backcast"),timezone_difference_hours:(Date.parse(o.noonETDate)-Date.parse(o.old_example_gate))/3600000,reported_difference_bp:o.mean_abs_label_unknown*100,reported_std_bp:o.sigma_difference*100,change:o.cut,retrospective_start:o.retro_begin};}
console.log(JSON.stringify(audit(),null,2));
