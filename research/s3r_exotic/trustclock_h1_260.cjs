function build() {
  const H=3600000, D=24*H;
  const rows=[
    ["0001564590-21-001769","2021-01-15","2021-01-20","2021-01-21T16:00:37-05:00","gbtc-8k_20210115.htm",37036200,675942800],
    ["0001564590-21-003597","2021-01-27","2021-01-31","2021-02-01T16:37:59-05:00","gbtc-8k_20210127.htm",8174000,684116800],
    ["0001564590-21-007545","2021-02-18","2021-02-22","2021-02-23T16:00:23-05:00","gbtc-8k_20210218.htm",7789400,691906200]
  ];
  const iso=n=>new Date(n).toISOString();
  const available=(release,origin)=>Number.isFinite(release)&&release<=origin;
  let previous=null;
  return rows.map(([accession,period,shares_as_of,accept_et,filename,created,outstanding])=>{
    const t=Date.parse(accept_et), bound=t+D, initial=outstanding-created;
    if(initial<=0||created<=0||!accept_et.endsWith("-05:00")||
       !(Date.parse(period)<Date.parse(shares_as_of)&&Date.parse(shares_as_of)<t))
      throw new Error("Unqualified filing");
    if(previous!==null&&initial!==previous)throw new Error("Share-count continuity");
    previous=outstanding;
    const h=Math.ceil(bound/H)*H, d=Math.ceil(bound/D)*D;
    if(available(null,d)||available(bound,bound-1)||!available(bound,bound)||
       available(bound,h-H)||!available(bound,h)||available(bound,d-D)||!available(bound,d))
      throw new Error("Clock fixture");
    const root="https://www.sec.gov/Archives/edgar/data/1588489/"+accession.replaceAll("-","")+"/";
    return {accession,period,shares_as_of,accepted_et:accept_et,accepted_utc:iso(t),created,outstanding,
      implied_prior_outstanding:initial,created_fraction:created/initial,
      report_day_to_acceptance_day:Math.floor(t/D)-Math.floor(Date.parse(period)/D),
      convention_not_before:iso(bound),first_full_h1_origin:iso(h),first_d1_origin:iso(d),
      index:root+accession+"-index.htm",filing:root+filename};
  });
}
if (typeof module!=="undefined" && require.main===module) console.log(JSON.stringify(build(),null,2));
