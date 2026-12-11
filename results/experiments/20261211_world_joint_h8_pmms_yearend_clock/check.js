const H=[['2020-12-28T22:00:00Z','2020-12-16'],['2020-12-31T22:00:00Z','2020-12-23']];
const M=[['2020-12-25T06:00:00Z','2020-12-24'],['2021-01-01T06:00:00Z','2020-12-31']];
const asof=(s,t)=>s.filter(([gate])=>Date.parse(gate)<=t).at(-1)?.[1]??null;
function audit(){
 const first=Date.parse(H[0][0]),last=Date.parse("2021-01-02T00:00:00Z"), joint={},midnight=[];let mismatch=0;
 for(let t=first;t<=last;t+=3600000){const d=new Date(t).toISOString(),h=asof(H,t),m=asof(M,t),key=h+"/"+m;
   joint[key]=(joint[key]??0)+1;
   mismatch+=+(h===H[1][1]&&m===M[0][1]);
   if(d.includes("T00:00"))midnight.push({d,h,m});
 }return {hourly_origins:(last-first)/3600000+1,joint,updated_h8_old_pmms_hours:mismatch,midnight};
}
console.log(JSON.stringify(audit(),null,2));
