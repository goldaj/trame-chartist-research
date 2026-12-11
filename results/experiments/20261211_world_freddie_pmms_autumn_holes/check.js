const rows=[['2016-10-13',347,276,282,6,6,4],['2016-11-03',354,284,287,5,5,4],['2016-11-17',394,314,307,5,5,4]];
function audit(){return rows.map(([d,x,y,z,f,g,h],i)=>{const prev=rows[i-1];const gap=prev?(Date.parse(d)-Date.parse(prev[0]))/86400000:null;
return {d,fixed_spread:x-y,variable_spread:x-z,points_30_bp:f*10,points_15_bp:g*10,points_ARM_bp:h*10,gate:new Date(Date.parse(d)+30*3600000).toISOString(),gap,weekly_delta:prev&&gap<=8?x-prev[1]:null};});}
console.log(JSON.stringify(audit(),null,2));
