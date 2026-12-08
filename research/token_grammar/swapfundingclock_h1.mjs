export function auditSwap(dates,credit,swaps,reserves,heads){
  function blocks(s){return s.split(/\n-+\n/);}
  function row(block,pat){
    const l=block.split("\n").find(x=>pat.test(x));
    if(!l)throw Error("Table 1 row not verified");
    const a=l.slice(l.match(pat).index).split(/\s{2,}/).at(-1);
    const v=l.replace(/^L\d+(?:@P\d+)?:/,"").replace(/^.*?\s{2,}(?=[\d,])/,"").match(/[\d,]+/g).map(s=>Number(s.replaceAll(",","")));
    if(v.length!==4||!a)throw Error("Unexpected Table 1 columns");
    return [v[0],v[3]];
  }
  const C=blocks(credit),S=blocks(swaps).slice(6,12),R=blocks(reserves).slice(6,12),H=blocks(heads);
  const fmt=new Intl.DateTimeFormat("en-US",{timeZone:"America/New_York",timeZoneName:"longOffset"});
  const one=3600000;
  return dates.map((d,i)=>{
    const g=row(C[i],/Reserve Bank credit\s+[\d,]/),s=row(S[i],/Central bank liquidity swaps \(8\)\s+[\d,]/),r=row(R[i],/Reserve balances with Federal Reserve Banks\s+[\d,]/);
    if(!g.every((x,j)=>x>r[j]&&r[j]>s[j]&&s[j]>=0))throw Error("Misaligned columns");
    const timed=/4:30 P\.M\. EDT/.test(H[i]);
    const utc=Date.parse(d+"T00:00:00Z");
    const offset=Number(fmt.formatToParts(new Date(utc+12*one)).find(x=>x.type==="timeZoneName").value.match(/([+-]\d\d):00/)[1]);
    if(timed && offset!==-4)throw Error("EDT mismatch");
    const boundary=timed?utc+(16.5-offset)*one:utc+(24-offset)*one;
    const floor=Math.floor(boundary/one)+1;
    return {release:d,announced_time:timed?"16:30 EDT":null,
      first_strict_h1_utc:new Date(floor*one).toISOString(),
      sensitivity_h1_utc:timed?new Date((floor+1)*one).toISOString():null,
      swap_share_average:s[0]/g[0],swap_share_wednesday:s[1]/g[1],
      reserve_credit_share_average:r[0]/g[0],reserve_credit_share_wednesday:r[1]/g[1]};
  });
}
