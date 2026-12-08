export function auditTic(issues){
  const read=(block,n)=>{const l=block.split("\n").find(x=>new RegExp("^L\\d+: "+n+"\\s+\\|").test(x));
    if(!l)throw Error("Numbered row not verified");
    const cells=l.split("|").map(x=>x.trim()).slice(-8).map(Number);
    if(cells.length!==8||cells.some(x=>!Number.isFinite(x)))throw Error("Unexpected columns");
    return cells.slice(-2);
  };
  return issues.map((x,i)=>{
    const p=x.table.split("\n").find(l=>l.includes("2019")&&l.includes("2020")&&l.split("|").at(-1).trim()===x.month);
    if(!p)throw Error("Observation month not verified");
    const components=[read(x.table,5),read(x.table,8), read(x.flow,30)];
    const [treasury,equities,total]=components.map(a=>a[1]);
    const next=issues[i+1];
    const revised=next?[read(next.table,5),read(next.table,8),read(next.flow,30)].map((a,j)=>Number((a[0]-components[j][1]).toFixed(1))):null;
    const d=Date.parse(x.date+"T00:00:00Z");
    if(!Number.isFinite(d))throw Error("Invalid date");
    return {month:x.month,date:x.date,tic_total_usd_bn:total,treasuries_usd_bn:treasury,equities_usd_bn:equities,
      residual_usd_bn:Number((total-treasury-equities).toFixed(1)),revisions_next_usd_bn:revised,
      earliest_daily_boundary_utc:new Date(d+2*86400000).toISOString().slice(0,10)};
  });
}
