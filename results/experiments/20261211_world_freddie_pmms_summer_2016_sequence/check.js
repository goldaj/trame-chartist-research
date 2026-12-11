const rows=[['2016-06-23',356,283,274,60,50,50],['2016-06-30',348,278,270,50,40,50],['2016-07-07',341,274,268,50,40,50],['2016-07-14',342,272,276,50,40,40]];
function audit(){return rows.map(([date,x,y,z,f,g,h],i)=>{const a=rows[i-1];return {date,gate:new Date(Date.parse(date)+30*3600000).toISOString(),
days:a?(Date.parse(date)-Date.parse(a[0]))/86400000:null,spread_fixed_bp:x-y,spread_variable_bp:x-z,delta_bp:a?[x-a[1],y-a[2],z-a[3]]:null,fees_bp:[f,g,h],delta_fees_bp:a?[f-a[4],g-a[5],h-a[6]]:null};});}
console.log(JSON.stringify(audit(),null,2));
