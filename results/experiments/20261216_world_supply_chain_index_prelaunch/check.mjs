function check(){
const editions=[["2021-11",756,722,"2021-12-01T10:00:00-05:00"],["2021-12",722,649,"2022-01-04T10:00:00-05:00"]];
const out=editions.map(([ref,prev,value,release])=>({ref,release_utc:new Date(release).toISOString(),level_minus_50:(value-500)/10,delta:(value-prev)/10,usable_before_2022:Date.parse(release)<Date.UTC(2022,0,1)}));
if(out[0].release_utc!=="2021-12-01T15:00:00.000Z"||out[1].usable_before_2022)throw Error("clock");
return {pre2022_theoretical_months:(2022-1997)*12,gscpi_public_before_2022:0,ism_audit:out};
}
console.log(JSON.stringify(check(),null,2));
