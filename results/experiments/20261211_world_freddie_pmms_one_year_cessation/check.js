const originals=[['2015-12-24',396,322,306,268],['2015-12-31',401,324,308,268],['2016-01-14',392,319,301,null]];
const ffiec=[['2016-09-15',276,282,'HSH'],['2016-09-22',259,280,'freddie_nonpublic']];
function audit(){return {primary:originals.map(([d,x,y,z,oneYear])=>({d,oneYear,needs_mask:oneYear===null,gate:new Date(Date.parse(d)+30*3600000).toISOString(),fixed_spread:x-y,variable_spread:x-z})),
unsegmented_admin_delta_one:ffiec[1][1]-ffiec[0][1],same_field_5_1_delta:ffiec[1][2]-ffiec[0][2],same_source_one:ffiec[0][3]===ffiec[1][3],qualify_admin_delta_one:false};}
console.log(JSON.stringify(audit(),null,2));
