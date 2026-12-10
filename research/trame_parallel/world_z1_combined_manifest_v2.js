function assemble(old1,old2,current){
const zone=new Intl.DateTimeFormat("en-GB",{timeZone:"America/New_York",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",hourCycle:"h23"});
const rows=[...[...old1.sameVintage,...old2.sameVintage].map(r=>({issue:r.released,quarter:r.quarter,current:r.current,prior:r.preceding,source:r.source,table:"L.224"})),...current.map(r=>({issue:r.issue,quarter:r.quarter,current:r.current,prior:r.prior,source:r.source??r.link,table:"L.216"}))];
let changes=0,signChanges=0;
for(let i=0;i<rows.length;i++){
 const r=rows[i];r.quarter=r.quarter.replace(/\s/g,"");const m=/^(\d{4})Q([1-4])$/.exec(r.quarter);if(!m||r.prior<=0||!r.source.startsWith("https://www.federalreserve.gov/"))throw Error("row");const q=+m[1]*4+ +m[2];if(i&&(q!==rows[i-1].q+1||r.issue<=rows[i-1].issue))throw Error("sequence");r.q=q;
 const next=new Date(Date.parse(r.issue)+864e5).toISOString().slice(0,10);
 const data=[4,5].map(h=>new Date(next+"T0"+h+":00:00Z"));const utc=data.filter(t=>{const p=Object.fromEntries(zone.formatToParts(t).map(x=>[x.type,x.value]));return p.year+"-"+p.month+"-"+p.day===next&&p.hour==="00"&&p.minute==="00";});
 if(utc.length!==1)throw Error("timezone");r.availableUtc=utc[0].toISOString();
 r.growth=100*(r.current/r.prior-1);
 r.prior_revised=Boolean(i&&r.prior!==rows[i-1].current);
 if(r.prior_revised){changes++;if(Math.sign(r.growth)!==Math.sign(r.current-rows[i-1].current))signChanges++;}
}
return {count:rows.length,trainIssues:rows.filter(r=>r.availableUtc.slice(0,10)<"2017-01-01").length,monitorIssues:rows.filter(r=>r.availableUtc.slice(0,10)>="2017-01-01").length,priorChanged:changes,signDiffAgainstPreviousRelease:signChanges,rows};
}
if(typeof process!=="undefined"){const f=require("fs");console.log(JSON.stringify(assemble(...process.argv.slice(2).map(p=>JSON.parse(f.readFileSync(p,"utf8")))),null,2));}
