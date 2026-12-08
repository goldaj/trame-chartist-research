export function auditRail(rows) {
  return rows.map(({week,edition,confirmed,wagons,intermodal,total,yoyWagons,yoyIntermodal})=>{
    if (!(wagons>0&&intermodal>0&&wagons+intermodal===total)) throw Error("Inconsistent US total");
    const a=Date.parse(week+"T00:00:00Z"),b=Date.parse(edition+"T00:00:00Z");
    if (!Number.isFinite(a)||!Number.isFinite(b)||a>=b) throw Error("Inconsistent edition");
    return {week,edition,date_evidence:confirmed?"dated_text":"filename_only",
      safe_daily_origin:confirmed?new Date(b+2*86400000).toISOString().slice(0,10):null,
      intermodal_share:intermodal/total,annual_gap_pp:yoyIntermodal-yoyWagons,total_consistent:true};
  });
}
