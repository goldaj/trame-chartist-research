const rows=[
 ['2016-11-17',394,314,307,4,'direct'],
 ['2016-11-23',403,325,312,4,'direct'],
 ['2016-12-01',408,334,315,null,'next_vintage'],
 ['2016-12-08',413,336,317,5,'direct']
];
function audit(){return rows.map(([d,f,g,v,fee,quality],i)=>{const a=rows[i-1];const days=a?(Date.parse(d)-Date.parse(a[0]))/86400000:null;const next=new Date(Date.parse(d)+30*3600000).toISOString();
return {d,quality,fee_bp:fee===null?null:fee*10,gate:quality==='direct'?next:null,spread_30_15_bp:f-g,spread_30_ARM_bp:f-v,days,delta_30_bp:days<=8&&a?f-a[1]:null,delta_ARM_bp:days<=8&&a?v-a[3]:null};});}
console.log(JSON.stringify(audit(),null,2));
