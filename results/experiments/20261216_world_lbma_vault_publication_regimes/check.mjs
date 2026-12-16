const datePairs=[["2016-07-31","2017-07-31"],["2017-03-31","2017-07-31"],["2020-08-31","2020-10-01"],["2020-10-31","2020-12-01"],["2021-02-28","2021-03-05"],["2021-03-31","2021-04-09"],["2021-04-30","2021-05-10"],["2021-06-30","2021-07-07"]];
const d=(a,b)=>(Date.parse(b)-Date.parse(a))/86400000;
const out={initial_months_shared_release:9,observations:datePairs.map(([reference,document])=>({reference,document,days:d(reference,document)}))};
if(out.observations[0].days!==365||out.observations[2].days!==31)throw Error("date");
console.log(JSON.stringify(out,null,2));
