export function auditRailGate(archiveText, portalText) {
  const dates=["2021-04-07","2021-04-14","2021-04-21"];
  const attempted=dates.map(date=>{
    const f=date.slice(5)+"-"+date.slice(2,4);
    return {report_date:date,xlsx_label:archiveText.includes(f+".xlsx"),pdf_label:archiveText.includes(f+".pdf"),public_first_date:null};
  });
  const fields=(portalText.match(/report_period_(?:start|end)_date(?:_analytics)?\b/g)??[]);
  const publicFields=(portalText.match(/\b(?:first_publication_at|first_published_at|publication_timestamp|first_available_at|vintage_timestamp)\b/g)??[]);
  return {attempted,period_fields:[...new Set(fields)].sort(),recognized_public_date_fields:[...new Set(publicFields)].sort(),qualified_daily_origins:0};
}
