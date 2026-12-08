/* H1-688. UTC times of published schedules, not execution timestamps. */
const H=3600000;
const dates=[["2019-11-29",13,14],["2020-07-02",16,14],["2020-11-27",13,14],["2021-11-26",13,14]];
const fmt=new Intl.DateTimeFormat("en-US",{timeZone:"America/New_York",timeZoneName:"longOffset"});
function calc(){
 return dates.map(([d,e,b])=>{
  const u=Date.parse(d+"T12:00:00Z");
  const o=Number(fmt.formatToParts(new Date(u)).find(p=>p.type==="timeZoneName").value.match(/([+-]\d\d):00/)[1]);
  const ts=k=>Date.parse(d+"T00:00:00Z")+(k-o)*H;
  const iso=n=>new Date(n).toISOString();
  const gate=k=>iso((Math.floor(ts(k)/H)+1)*H);
  return {date:d,ny_offset_h:o,nyse_core_close_utc:iso(ts(e)),sifma_recommended_close_utc:iso(ts(b)),
   nyse_first_strict_h1:gate(e),sifma_first_strict_h1:gate(b),fixed_nyse_16et_gate:gate(16),
   equity_minus_fixed_h:e-16,sifma_minus_nyse_h:b-e,july_equity_status_inferred:e===16};
 });
}
const rows=calc();
if(rows[0].sifma_minus_nyse_h!==1||rows[1].sifma_minus_nyse_h!==-2||
 rows[3].nyse_first_strict_h1!=="2021-11-26T19:00:00.000Z"||
 rows[1].sifma_first_strict_h1!=="2020-07-02T19:00:00.000Z"||
 JSON.stringify(rows)!==JSON.stringify(calc()))throw Error("Contrôle horaire");
console.log(JSON.stringify({protocol:"a9bcf9f6e9da71ca43322ac3696f41c07f4ffbf6",n:4,rows,btc_fit:false},null,2));